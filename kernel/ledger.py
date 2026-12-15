"""Deterministic, local correction retrieval. No LLM, network or credentials."""
import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "corrections" / "ledger.json"
OUTCOMES = {"pass", "fail"}
STAGES = {"observed", "hypothesized", "corrected", "validated", "generalized", "rejected", "disputed"}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def nonempty(x):
    return isinstance(x, str) and bool(x.strip())

def probability(x):
    return type(x) in (float, int) and math.isfinite(x) and 0 <= x <= 1

def status(record):
    """Derive status from reviewed evidence, never from self-reported confidence."""
    evidence = [e for e in record["evaluations"] if e["reviewed"]]
    if any(e["outcome"] == "fail" for e in evidence):
        return "disputed" if any(e["outcome"] == "pass" for e in evidence) else "rejected"
    if not record["rule"]:
        return "observed"
    if not record["mechanism"]:
        return "hypothesized"
    if not record["correction_applied"]:
        return "hypothesized"
    passed = {e["case_id"] for e in evidence if e["outcome"] == "pass" and e["kind"] == "original"}
    transfer = {e["case_id"] for e in evidence if e["outcome"] == "pass" and e["kind"] == "transfer"}
    if not passed:
        return "corrected"
    return "generalized" if len(transfer - passed - {record["original_case_id"]}) >= 2 else "validated"

def validate(data):
    require(data["schema_version"] == 1, "unsupported schema")
    ids = set()
    for r in data["records"]:
        require(r["classification"] == "public-safe-abstract", "private records not supported")
        require(nonempty(r["id"]) and r["id"] not in ids, "duplicate/empty record ID")
        ids.add(r["id"])
        for k in ("claim_key", "failure", "original_case_id", "provenance"):
            require(nonempty(r[k]), "missing " + k)
        for k in ("rule", "mechanism", "limits"):
            require(isinstance(r[k], str), "invalid " + k)
        require(not r["rule"] or nonempty(r["limits"]), "rule requires limits")
        require(type(r["correction_applied"]) is bool, "invalid correction flag")
        require(isinstance(r["scopes"], list) and r["scopes"] and all(nonempty(t) for t in r["scopes"]), "missing scope")
        require(r["supersedes"] is None or nonempty(r["supersedes"]), "invalid supersession")
        seen = set()
        for e in r["evaluations"]:
            require(nonempty(e["case_id"]) and e["case_id"] not in seen, "duplicate/empty evaluation case")
            seen.add(e["case_id"])
            require(e["kind"] in {"original", "transfer"}, "invalid evaluation kind")
            require((e["case_id"] == r["original_case_id"]) == (e["kind"] == "original"), "case kind mismatch")
            require(e["outcome"] in OUTCOMES and type(e["reviewed"]) is bool and nonempty(e["evidence"]), "invalid evaluation")
            if e["reviewed"]:
                require(nonempty(e.get("review_basis")), "review basis required")
        require(status(r) in STAGES, "unknown status")
    by_id = {r["id"]: r for r in data["records"]}
    for r in data["records"]:
        target = r["supersedes"]
        if target is not None:
            require(target in by_id and target != r["id"], "invalid supersession target")
            require(by_id[target]["claim_key"] == r["claim_key"], "supersession must preserve claim key")
            require(set(by_id[target]["scopes"]) == set(r["scopes"]), "supersession must preserve scope; review scope changes separately")
        visited = {r["id"]}
        while target is not None:
            require(target not in visited, "cyclic supersession")
            visited.add(target)
            target = by_id[target]["supersedes"]
    for p in data["predictions"]:
        require(nonempty(p["id"]) and nonempty(p["proposition"]) and nonempty(p["forecast_ref"]) and probability(p["confidence"]), "invalid prediction or confidence")
        require(p["outcome"] is None or type(p["outcome"]) is int and p["outcome"] in (0, 1), "invalid outcome")
        require(type(p["reviewed"]) is bool and nonempty(p["provenance"]), "invalid prediction")
        if p["reviewed"] and p["outcome"] is not None:
            require(nonempty(p.get("review_basis")), "resolved prediction needs review basis")
    require(len({p["id"] for p in data["predictions"]}) == len(data["predictions"]), "duplicate prediction")
    return data

def context(data, scopes, limit=8):
    validate(data)
    require(type(limit) is int and limit > 0, "positive limit required")
    scopes = set(scopes)
    eligible = [r for r in data["records"] if scopes.intersection(r["scopes"])]
    # Only a tested replacement may retire an older record. No silent overwrite.
    superseded = {r["supersedes"] for r in eligible if r["supersedes"] and status(r) == "generalized"}
    eligible = [r for r in eligible if r["id"] not in superseded]
    groups = {}
    for r in eligible:
        groups.setdefault(r["claim_key"], []).append(r)
    rules, withheld = [], []
    for key, group in sorted(groups.items()):
        if len(group) > 1:
            withheld.append({"claim_key": key, "reason": "unresolved competing records", "ids": [r["id"] for r in group]})
            continue
        r = group[0]
        if status(r) == "generalized":
            rules.append({k: r[k] for k in ("id", "rule", "limits", "provenance")})
        else:
            withheld.append({"claim_key": key, "reason": status(r), "ids": [r["id"]]})
    return {"scopes": sorted(scopes), "rules": rules[:limit], "withheld": withheld, "omitted_by_limit": len(rules[limit:])}

def report(data):
    validate(data)
    counts = {s: 0 for s in sorted(STAGES)}
    for r in data["records"]:
        counts[status(r)] += 1
    scored = [p for p in data["predictions"] if p["reviewed"] and p["outcome"] is not None]
    brier = sum((p["confidence"] - p["outcome"]) ** 2 for p in scored) / len(scored) if scored else None
    bins = []
    for i in range(5):
        group = [p for p in scored if min(4, int(p["confidence"] * 5)) == i]
        if group:
            bins.append({"lower": i / 5, "upper": (i + 1) / 5, "n": len(group), "mean_confidence": sum(p["confidence"] for p in group) / len(group), "observed_frequency": sum(p["outcome"] for p in group) / len(group)})
    return {"reliability_bins": bins, "status_counts": counts, "reviewed_predictions": len(scored), "unscored_predictions": len(data["predictions"]) - len(scored), "brier_score": brier, "mean_confidence": sum(p["confidence"] for p in scored) / len(scored) if scored else None, "observed_frequency": sum(p["outcome"] for p in scored) / len(scored) if scored else None, "classification_accuracy_at_0_5": sum((p["confidence"] >= .5) == bool(p["outcome"]) for p in scored) / len(scored) if scored else None}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", type=Path, default=DEFAULT)
    parser.add_argument("command", choices=["validate", "context", "report"])
    parser.add_argument("--scope", action="append", default=[])
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()
    data = validate(json.loads(args.ledger.read_text(encoding="utf-8")))
    result = {"valid": True} if args.command == "validate" else report(data) if args.command == "report" else context(data, args.scope, args.limit)
    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
