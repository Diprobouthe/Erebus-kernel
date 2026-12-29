"""Compact, explicit pre-response context; no automatic session integration."""
import argparse
import hashlib
import json
from pathlib import Path
from .ledger import ROOT, require
from .runtime import packet, digest

CARD = "protocols/WORKING_MEMORY.md"

STATE_FIELDS = ("task_id", "objective", "decisions", "last_verified_result", "blocker", "next_action")

def validate_state(state, task_id):
    """Explicit task-local snapshot; never persisted by this module."""
    require(isinstance(state, dict) and set(state) == set(STATE_FIELDS),
            "invalid task state fields")
    require(isinstance(task_id, str) and bool(task_id.strip()), "task ID required")
    require(all(isinstance(v, str) for v in state.values()), "state fields must be strings")
    require(state["task_id"] == task_id, "task state belongs to another task")
    require(bool(state["objective"].strip()) and bool(state["next_action"].strip()),
            "objective and next action required")
    require(sum(len(v.split()) for v in state.values()) <= 200, "task state exceeds 200 words")
    return dict(state)

def working_memory(root, scopes, focus=(), limit=3, state=None, task_id=None):
    root = Path(root)
    require(len(focus) <= 4 and len(set(focus)) == len(focus),
            "select at most four distinct detailed protocols")
    p = packet(root, scopes, limit)
    raw = (root / CARD).read_bytes()
    require(len(raw.decode("utf-8").split()) < 300, "core card exceeds word budget")
    require((state is None) == (task_id is None), "state and task ID must be supplied together")
    selected = p["protocols"]
    available = {r["id"]: r for r in selected["agreed"] + selected["working_summaries"]}
    require(set(focus) <= set(available), "focus protocol is not selectable in task scope")
    fields = ("id", "status", "rule", "limits", "pass_condition", "file")
    corrections = p["corrections"]
    payload = {
        "schema_version": 1,
        "mode": "manual-turn-working-memory",
        "scopes": selected["scopes"],
        "source_sha256": {**p["source_sha256"], CARD: hashlib.sha256(raw).hexdigest()},
        "source_packet_digest": p["packet_digest"],
        "card": raw.decode("utf-8"),
        "focus": [{k: available[i][k] for k in fields} for i in focus],
        "other_selectable_ids": sorted(set(available) - set(focus)),
        "corrections": {
            "rules": corrections["rules"],
            "withheld_count": len(corrections["withheld"]),
            "omitted_by_limit": corrections["omitted_by_limit"],
        },
        "note": "Explicit selection, not automatic activation. Retrieve further relevant rules or full packet when needed. No behavioural gain is established."
    }
    if state is not None:
        payload["task_state"] = validate_state(state, task_id)
    return {**payload, "packet_digest": digest(payload)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", action="append", required=True)
    parser.add_argument("--focus", action="append", default=[])
    parser.add_argument("--limit", type=int, default=3)
    parser.add_argument("--state", type=Path, help="Explicit local task snapshot; not written by this tool")
    parser.add_argument("--task-id")
    args = parser.parse_args()
    state = json.loads(args.state.read_text(encoding="utf-8")) if args.state else None
    print(json.dumps(working_memory(ROOT, args.scope, args.focus, args.limit, state, args.task_id),
                     ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
