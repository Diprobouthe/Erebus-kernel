import copy
import json
import unittest
from kernel.ledger import ROOT
from kernel.protocols import validate_registry, select_protocols
from kernel.runtime import packet

class ProtocolTests(unittest.TestCase):
    def setUp(self):
        self.registry = json.loads((ROOT / "protocols/REGISTRY.json").read_text())
        self.ledger = json.loads((ROOT / "corrections/ledger.json").read_text())

    def test_scope_and_historical_exclusion(self):
        p = packet(ROOT, ["engineering"])["protocols"]
        ids = {r["id"] for r in p["working_summaries"]}
        self.assertIn("momentum-gate", ids)
        self.assertNotIn("momentum-gate-v1", ids)
        self.assertNotIn("occam", ids)
        self.assertNotIn("anomaly-gate", ids)
        self.assertIn("scientific-integrity", ids)
        self.assertTrue(all(r["status"] == "initial-agreed" for r in p["agreed"]))

    def test_general_scope(self):
        p = select_protocols(self.registry, ["general"])
        self.assertTrue(p["agreed"])
        self.assertTrue(all("all" in r["scopes"] for r in p["working_summaries"]))

    def test_unknown_scope_fails(self):
        with self.assertRaises(ValueError):
            packet(ROOT, ["unknown"])

    def test_missing_correction_fails(self):
        r = copy.deepcopy(self.registry)
        r["protocols"][0]["correction_ids"] = ["missing"]
        with self.assertRaises(ValueError):
            validate_registry(r, self.ledger, ROOT)

    def test_missing_recovery_target_fails(self):
        r = copy.deepcopy(self.registry)
        next(x for x in r["protocols"] if x["recovery_targets"])["recovery_targets"] = []
        with self.assertRaises(ValueError):
            validate_registry(r, self.ledger, ROOT)

    def test_name_only_cannot_be_activated(self):
        r = copy.deepcopy(self.registry)
        next(x for x in r["protocols"] if x["status"] == "attested-only")["scopes"] = ["all"]
        with self.assertRaises(ValueError):
            validate_registry(r, self.ledger, ROOT)

    def test_supersession_is_explicit(self):
        r = copy.deepcopy(self.registry)
        next(x for x in r["protocols"] if x["id"] == "momentum-gate")["supersedes"] = []
        with self.assertRaises(ValueError):
            validate_registry(r, self.ledger, ROOT)

    def test_unsafe_source_path_fails(self):
        r = copy.deepcopy(self.registry)
        r["protocols"][0]["file"] = "../outside.md"
        with self.assertRaises(ValueError):
            validate_registry(r, self.ledger, ROOT)
