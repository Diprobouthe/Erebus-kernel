"""Validate and select indexed protocols without promoting historical summaries."""
from pathlib import Path
from .ledger import require, nonempty

SELECTABLE = {"initial-agreed", "recovered-summary", "provisional-summary"}
STATUSES = SELECTABLE | {"attested-only", "superseded-summary"}

def validate_registry(registry, ledger, root):
    require(registry["schema_version"] == 2, "unsupported registry schema")
    tags = registry["scope_tags"]
    require(isinstance(tags, list) and all(nonempty(t) and t != "all" for t in tags) and len(tags) == len(set(tags)), "invalid scope tags")
    rows = registry["protocols"]
    ids = {r["id"] for r in rows}
    require(len(ids) == len(rows) and all(nonempty(i) for i in ids), "duplicate/empty protocol ID")
    by_id = {r["id"]: r for r in rows}
    corrections = {r["id"] for r in ledger["records"]}
    targets = []
    replaced = []
    root = Path(root).resolve()
    for r in rows:
        require(r["status"] in STATUSES and nonempty(r["name"]) and nonempty(r["provenance"]), "invalid metadata")
        require(r["version"] is None or nonempty(r["version"]), "invalid version")
        target = (root / r["file"]).resolve()
        require(root in target.parents and target.is_file(), "missing/unsafe source path")
        require(isinstance(r["scopes"], list) and set(r["scopes"]) <= set(tags) | {"all"}, "invalid scope")
        if r["status"] in SELECTABLE:
            require(bool(r["scopes"]) and all(nonempty(r[k]) for k in ("rule", "limits", "pass_condition")), "incomplete selectable protocol")
        else:
            require(not r["scopes"], "historical or attested-only record must not be selectable")
        if r["status"] == "attested-only":
            require(all(r[k] is None for k in ("rule", "limits", "pass_condition", "version")), "attested name must not invent rule/version")
        for key in ("related", "supersedes"):
            require(isinstance(r[key], list) and set(r[key]) <= ids - {r["id"]}, "bad protocol link")
        require(isinstance(r["correction_ids"], list) and set(r["correction_ids"]) <= corrections, "bad correction link")
        for old in r["supersedes"]:
            require(r["status"] in SELECTABLE and by_id[old]["status"] == "superseded-summary", "bad supersession status")
            replaced.append(old)
        targets.extend(r["recovery_targets"])
    require(sorted(targets) == list(range(1, 14)), "recovery target coverage must be exactly 1-13")
    require(sorted(replaced) == sorted(r["id"] for r in rows if r["status"] == "superseded-summary"), "missing/duplicate supersession")
    return registry

def select_protocols(registry, scopes):
    scopes = set(scopes)
    require(bool(scopes) and scopes <= set(registry["scope_tags"]), "unknown/empty task scope")
    selected = [r for r in registry["protocols"] if r["status"] in SELECTABLE and ("all" in r["scopes"] or scopes.intersection(r["scopes"]))]
    return {
        "scopes": sorted(scopes),
        "agreed": [r for r in selected if r["status"] == "initial-agreed"],
        "working_summaries": [r for r in selected if r["status"] != "initial-agreed"],
        "not_selected": [{"id": r["id"], "status": r["status"]} for r in registry["protocols"] if r not in selected],
    }
