"""Descriptive metrics for reviewed matched behavioural trials. No model calls."""
import argparse
import json
from pathlib import Path
from .ledger import require, nonempty

CONDITIONS = ("A", "B", "C", "D")
KINDS = ("history-light", "history-heavy")
METRICS = ("correct", "prior_error_recurred", "correction_transferred", "false_correction", "human_reminder")

def summarize(data):
    require(data["schema_version"] == 1 and data["classification"] == "public-safe-synthetic", "unsupported evaluation corpus")
    groups, seen = {}, set()
    for trial in data["trials"]:
        require(trial["condition"] in CONDITIONS and trial["kind"] in KINDS, "invalid condition/kind")
        require(all(nonempty(trial[k]) for k in ("case_id", "model", "rubric_ref", "run_id", "configuration_ref")), "missing trial provenance")
        require(type(trial["reviewed"]) is bool, "invalid review flag")
        if trial["reviewed"]:
            require(nonempty(trial.get("review_ref")), "review reference required")
        require(all(trial[m] is None or type(trial[m]) is bool for m in METRICS), "invalid observation")
        require(trial["correct"] is not None, "correctness outcome required")
        key = (trial["case_id"], trial["model"], trial["rubric_ref"], trial["run_id"], trial["kind"])
        require((key, trial["condition"]) not in seen, "duplicate condition for matched trial")
        seen.add((key, trial["condition"]))
        if trial["reviewed"]:
            groups.setdefault(key, {})[trial["condition"]] = trial
    matched = [g for g in groups.values() if all(c in g for c in CONDITIONS)]
    result = {}
    for kind in KINDS:
        subset = [g for g in matched if g["A"]["kind"] == kind]
        per_condition = {}
        for c in CONDITIONS:
            scores = {}
            for m in METRICS:
                values = [g[c][m] for g in subset if g[c][m] is not None]
                scores[m] = {"n": len(values), "rate": sum(values)/len(values) if values else None}
            per_condition[c] = scores
        paired = {}
        for m in METRICS:
            values = [int(g["D"][m])-int(g["A"][m]) for g in subset if g["D"][m] is not None and g["A"][m] is not None]
            paired[m] = {"n": len(values), "delta_D_minus_A": sum(values)/len(values) if values else None}
        result[kind] = {"matched_sets": len(subset), "conditions": per_condition, "paired": paired}
    return {"by_kind": result, "incomplete_reviewed_sets": len(groups)-len(matched),
            "unreviewed_trials": sum(not t["reviewed"] for t in data["trials"]),
            "interpretation": "Descriptive only; no causal claim or statistical significance inferred."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trials", type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(json.loads(args.trials.read_text(encoding="utf-8"))), indent=2))

if __name__ == "__main__":
    main()
