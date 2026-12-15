"""Build a bounded, reproducible context packet from a local kernel checkout."""
import argparse
import hashlib
import json
from pathlib import Path
from .ledger import ROOT, context, report, validate, require
from .protocols import validate_registry, select_protocols

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()).hexdigest()

def packet(root, scopes, limit=8):
    root = Path(root)
    require(bool(scopes) and all(isinstance(s, str) and s.strip() for s in scopes), "explicit scope required")
    paths = ["CHARTER.md", "IDENTITY.md", "protocols/REGISTRY.json", "corrections/ledger.json"]
    raw = {p: (root / p).read_bytes() for p in paths}
    ledger = validate(json.loads(raw["corrections/ledger.json"]))
    registry = validate_registry(json.loads(raw["protocols/REGISTRY.json"]), ledger, root)
    protocols = select_protocols(registry, scopes)
    selected = context(ledger, scopes, limit)
    payload = {
        "schema_version": 2,
        "mode": "manual-context-packet",
        "source_sha256": {p: hashlib.sha256(b).hexdigest() for p, b in raw.items()},
        "ledger_digest": digest(ledger),
        "charter": raw["CHARTER.md"].decode("utf-8"),
        "identity": raw["IDENTITY.md"].decode("utf-8"),
        "protocols": protocols,
        "protocol_summary_note": "Working summaries are not canonical historical texts or demonstrated behavioural gains.",
        "corrections": selected,
        "calibration": report(ledger),
        "review_check": [
            "Distinguish source evidence, inference and unknowns.",
            "Apply only relevant rules within their limits; stronger evidence can override a conclusion.",
            "Check whether a relevant prior error recurred; propose a review event if warranted.",
            "Do not claim automatic activation, truth verification or measured improvement."
        ]
    }
    return {**payload, "packet_digest": digest(payload)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", action="append", required=True)
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()
    print(json.dumps(packet(ROOT, args.scope, args.limit), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
