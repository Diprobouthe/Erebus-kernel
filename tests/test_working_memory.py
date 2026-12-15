import unittest
from kernel.ledger import ROOT
from kernel.runtime import digest, packet
from kernel.working_memory import working_memory, CARD

class WorkingMemoryTests(unittest.TestCase):
    def test_compact_reproducible_card(self):
        p = working_memory(ROOT, ["general"], ["independent-judgement"])
        self.assertEqual(p, working_memory(ROOT, ["general"], ["independent-judgement"]))
        self.assertEqual(p["packet_digest"], digest({k: v for k, v in p.items() if k != "packet_digest"}))
        self.assertIn(CARD, p["source_sha256"])
        self.assertEqual(p["focus"][0]["id"], "independent-judgement")
        self.assertEqual(p["focus"][0]["status"], "recovered-summary")
        self.assertNotIn("charter", p)
        self.assertLess(len(p["card"].split()), 300)

    def test_core_available_without_focus(self):
        p = working_memory(ROOT, ["general"])
        self.assertEqual(p["focus"], [])
        self.assertIn("independent-judgement", p["other_selectable_ids"])

    def test_ineligible_focus_rejected(self):
        for protocol in ("momentum-gate-v1", "occam", "model-independence", "unknown"):
            with self.subTest(protocol=protocol), self.assertRaises(ValueError):
                working_memory(ROOT, ["general"], [protocol])

    def test_focus_limit(self):
        with self.assertRaises(ValueError):
            working_memory(ROOT, ["general"], ["independent-judgement"] * 5)

    def test_correction_gates_preserved(self):
        p = working_memory(ROOT, ["engineering"])
        full = packet(ROOT, ["engineering"], 3)
        self.assertEqual(p["corrections"]["rules"], full["corrections"]["rules"])
        self.assertEqual(p["corrections"]["withheld_count"], len(full["corrections"]["withheld"]))
        self.assertEqual(p["corrections"]["omitted_by_limit"], full["corrections"]["omitted_by_limit"])
