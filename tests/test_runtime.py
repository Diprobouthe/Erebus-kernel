import copy
import json
import tempfile
import unittest
from pathlib import Path
from kernel.ledger import ROOT
from kernel.runtime import packet, digest
from kernel.feedback import propose
from kernel.evaluation import summarize, CONDITIONS
from test_ledger import data, evaluation, record

class RuntimeTests(unittest.TestCase):
    def test_packet_stable(self):
        p = packet(ROOT, ["engineering"])
        self.assertEqual(p, packet(ROOT, ["engineering"]))
        self.assertEqual(len(p["source_sha256"]), 4)
        self.assertEqual(p["packet_digest"], digest({k: v for k, v in p.items() if k != "packet_digest"}))
    def test_unverified_fixture_not_promoted(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            registry = json.loads((ROOT / "protocols/REGISTRY.json").read_text())
            for path in sorted({"CHARTER.md", "IDENTITY.md", "protocols/REGISTRY.json"} | {r["file"] for r in registry["protocols"]}):
                dest = root / path
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes((ROOT / path).read_bytes())
            dest = root / "corrections/ledger.json"
            dest.parent.mkdir(exist_ok=True)
            fixture = json.loads((ROOT / "corrections/ledger.json").read_text())
            for r in fixture["records"]:
                r["correction_applied"] = False
                r["evaluations"] = []
            fixture["predictions"] = []
            dest.write_text(json.dumps(fixture), encoding="utf-8")
            p = packet(root, ["engineering"])
            self.assertEqual(p["corrections"]["rules"], [])
            self.assertEqual(p["calibration"]["reviewed_predictions"], 0)
    def test_packet_requires_scope(self):
        with self.assertRaises(ValueError):
            packet(ROOT, [])
    def test_missing_source_fails(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(FileNotFoundError):
                packet(Path(d), ["engineering"])

class FeedbackTests(unittest.TestCase):
    def event(self, d, **kwargs):
        return dict(classification="public-safe-abstract", base_digest=digest(d), basis="synthetic fixture", **kwargs)
    def test_draft_does_not_mutate(self):
        d = data()
        e = self.event(d, kind="evaluation", record_id="r1", evaluation=evaluation("original", "original"), review_ref="synthetic-review")
        before = copy.deepcopy(d)
        p = propose(d, e)
        self.assertEqual(d, before)
        self.assertTrue(p["requires_review"])
        self.assertEqual(p["status_changes"][0]["after"], "validated")
    def test_stale_blocked(self):
        d = data()
        e = self.event(d, kind="correction_applied", record_id="r1")
        e["base_digest"] = "stale"
        with self.assertRaises(ValueError):
            propose(d, e)
    def test_missing_review_ref(self):
        d = data()
        e = self.event(d, kind="evaluation", record_id="r1", evaluation=evaluation("original", "original"))
        with self.assertRaises(ValueError):
            propose(d, e)
    def test_new_candidate_not_promoted(self):
        d = data()
        r = record()
        r.update(id="r2", correction_applied=False)
        p = propose(d, self.event(d, kind="add_candidate", record=r))
        self.assertEqual(p["status_changes"][0]["after"], "hypothesized")
    def test_forecast_resolution_preserves_confidence(self):
        d = data()
        p = dict(id="p1", proposition="synthetic", forecast_ref="pre-outcome", confidence=.8, outcome=None, reviewed=False, provenance="fixture")
        d = propose(d, self.event(d, kind="forecast", prediction=p))["proposed_ledger"]
        r = propose(d, self.event(d, kind="resolve_forecast", prediction_id="p1", outcome=0, review_ref="fixture"))["proposed_ledger"]
        self.assertEqual(r["predictions"][0]["confidence"], .8)
        self.assertEqual(r["predictions"][0]["outcome"], 0)

def trial(c):
    return dict(case_id="synthetic-1", condition=c, kind="history-heavy", model="fixed-model", rubric_ref="fixture-rubric", run_id="rep1", configuration_ref="fixture-"+c, reviewed=True, review_ref="fixture-review", correct=c=="D", prior_error_recurred=c!="D", correction_transferred=c=="D", false_correction=None, human_reminder=False)

class EvaluationTests(unittest.TestCase):
    def corpus(self, trials):
        return dict(schema_version=1, classification="public-safe-synthetic", trials=trials)
    def test_matched_metrics(self):
        r = summarize(self.corpus([trial(c) for c in CONDITIONS]))["by_kind"]["history-heavy"]
        self.assertEqual(r["matched_sets"], 1)
        self.assertEqual(r["paired"]["correct"]["delta_D_minus_A"], 1)
        self.assertEqual(r["paired"]["prior_error_recurred"]["delta_D_minus_A"], -1)
        self.assertIsNone(r["paired"]["false_correction"]["delta_D_minus_A"])
    def test_incomplete_not_scored(self):
        r = summarize(self.corpus([trial("A"), trial("D")]))
        self.assertEqual(r["incomplete_reviewed_sets"], 1)
        self.assertEqual(r["by_kind"]["history-heavy"]["matched_sets"], 0)
    def test_unreviewed_not_scored(self):
        ts = [trial(c) for c in CONDITIONS]
        ts[-1]["reviewed"] = False
        r = summarize(self.corpus(ts))
        self.assertEqual(r["unreviewed_trials"], 1)
        self.assertEqual(r["by_kind"]["history-heavy"]["matched_sets"], 0)
    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            summarize(self.corpus([trial("A"), trial("A")]))
