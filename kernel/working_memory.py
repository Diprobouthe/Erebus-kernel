"""Compact, explicit pre-response context; no automatic session integration."""
import argparse
import hashlib
import json
from pathlib import Path
from .ledger import ROOT, require
from .runtime import packet, digest

CARD = "protocols/WORKING_MEMORY.md"

def working_memory(root, scopes, focus=(), limit=3):
    root = Path(root)
    require(len(focus) <= 4 and len(set(focus)) == len(focus),
            "select at most four distinct detailed protocols")
    p = packet(root, scopes, limit)
    raw = (root / CARD).read_bytes()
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
    return {**payload, "packet_digest": digest(payload)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", action="append", required=True)
    parser.add_argument("--focus", action="append", default=[])
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args()
    print(json.dumps(working_memory(ROOT, args.scope, args.focus, args.limit),
                     ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
