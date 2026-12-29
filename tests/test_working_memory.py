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

    def test_task_snapshot_isolated(self):
        state = dict(task_id="task-a", objective="Verify engine", decisions="Instant",
                     last_verified_result="Code written", blocker="Tests pending",
                     next_action="Run tests")
        p = working_memory(ROOT, ["general"], state=state, task_id="task-a")
        self.assertEqual(p["task_state"], state)
        self.assertEqual(p["packet_digest"], digest({k:v for k,v in p.items() if k != "packet_digest"}))
        self.assertNotIn("task_state", working_memory(ROOT, ["general"]))
        with self.assertRaises(ValueError):
            working_memory(ROOT, ["general"], state=state, task_id="task-b")
        with self.assertRaises(ValueError):
            working_memory(ROOT, ["general"], state=state)
        for change in ({"next_action": ""}, {"objective": "word " * 201}, {"extra": "x"}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                working_memory(ROOT, ["general"], state={**state, **change}, task_id="task-a")

    def test_task_snapshot_replaces_previous(self):
        state = dict(task_id="a", objective="Verify", decisions="", last_verified_result="old",
                     blocker="", next_action="Test")
        first = working_memory(ROOT, ["general"], state=state, task_id="a")
        second = working_memory(ROOT, ["general"], state={**state, "last_verified_result":"new"}, task_id="a")
        self.assertEqual(first["task_state"]["last_verified_result"], "old")
        self.assertEqual(second["task_state"]["last_verified_result"], "new")
        self.assertNotEqual(first["packet_digest"], second["packet_digest"])
