import copy
import unittest
from kernel.ledger import context, report, status, validate

def record():
    return dict(id="r1", claim_key="reuse", classification="public-safe-abstract",
                failure="synthetic failure", mechanism="hypothesis", rule="inspect first",
                limits="only equivalent functionality", scopes=["engineering"],
                original_case_id="original", provenance="synthetic", correction_applied=True,
                supersedes=None, evaluations=[])

def evaluation(case, kind="transfer", outcome="pass", reviewed=True):
    return dict(case_id=case, kind=kind, outcome=outcome, reviewed=reviewed,
                evidence="synthetic fixture", review_basis="synthetic independent rubric")

def data(r=None):
    return dict(schema_version=1, records=[r if r is not None else record()], predictions=[])

def generalized():
    r = record()
    r["evaluations"] = [evaluation("original", "original"), evaluation("t1"), evaluation("t2")]
    return r

class LedgerTests(unittest.TestCase):
    def test_candidate_withheld(self):
        d = data()
        self.assertEqual(status(d["records"][0]), "corrected")
        self.assertEqual(context(d, ["engineering"])["rules"], [])
    def test_transfer_required(self):
        r = generalized()
        r["evaluations"].pop()
        self.assertEqual(status(r), "validated")
        self.assertEqual(context(data(r), ["engineering"])["rules"], [])
    def test_generalized_scope(self):
        d = data(generalized())
        self.assertEqual(len(context(d, ["engineering"])["rules"]), 1)
        self.assertEqual(context(d, ["research"])["rules"], [])
    def test_unreviewed_not_counted(self):
        r = generalized()
        r["evaluations"][2]["reviewed"] = False
        self.assertEqual(status(r), "validated")
    def test_failure_blocks(self):
        r = generalized()
        r["evaluations"].append(evaluation("t3", outcome="fail"))
        self.assertEqual(status(r), "disputed")
        self.assertEqual(context(data(r), ["engineering"])["rules"], [])
    def test_conflict_blocks(self):
        d = data(generalized())
        r = copy.deepcopy(d["records"][0])
        r["id"] = "r2"
        r["rule"] = "different rule"
        d["records"].append(r)
        self.assertEqual(context(d, ["engineering"])["rules"], [])
    def test_reviewed_supersession(self):
        d = data(generalized())
        r = generalized()
        r["id"] = "r2"
        r["supersedes"] = "r1"
        d["records"].append(r)
        self.assertEqual(context(d, ["engineering"])["rules"][0]["id"], "r2")
    def test_private_rejected(self):
        d = data()
        d["records"][0]["classification"] = "private"
        with self.assertRaises(ValueError):
            validate(d)
    def test_duplicates_rejected(self):
        r = generalized()
        r["evaluations"].append(r["evaluations"][0])
        with self.assertRaises(ValueError):
            validate(data(r))
    def test_calibration(self):
        d = data()
        d["predictions"] = [
            dict(id="p1", proposition="synthetic event", forecast_ref="fixture-before-outcome", confidence=.8, outcome=1, reviewed=True, provenance="synthetic", review_basis="fixture"),
            dict(id="p2", proposition="synthetic event", forecast_ref="fixture-before-outcome", confidence=.8, outcome=0, reviewed=True, provenance="synthetic", review_basis="fixture"),
            dict(id="p3", proposition="synthetic event", forecast_ref="fixture-before-outcome", confidence=.9, outcome=None, reviewed=False, provenance="synthetic")]
        self.assertAlmostEqual(report(d)["brier_score"], .34)
        self.assertEqual(report(d)["reviewed_predictions"], 2)
        self.assertEqual(report(d)["observed_frequency"], .5)
        self.assertEqual(report(d)["classification_accuracy_at_0_5"], .5)
        self.assertEqual(report(d)["reliability_bins"][0]["n"], 2)
        self.assertEqual(report(d)["reliability_bins"][0]["observed_frequency"], .5)
    def test_empty_calibration_unknown(self):
        self.assertIsNone(report(data())["brier_score"])
    def test_invalid_probability(self):
        d = data()
        d["predictions"] = [dict(id="p", proposition="synthetic event", forecast_ref="fixture-before-outcome", confidence=1.5, outcome=None, reviewed=False, provenance="synthetic")]
        with self.assertRaises(ValueError):
            validate(d)
    def test_supersession_cycle(self):
        d = data(generalized())
        r = generalized()
        r["id"] = "r2"
        r["supersedes"] = "r1"
        d["records"][0]["supersedes"] = "r2"
        d["records"].append(r)
        with self.assertRaises(ValueError):
            validate(d)

    def test_scope_change_not_silent(self):
        d = data(generalized())
        r = generalized()
        r.update(id='r2', supersedes='r1', scopes=['research'])
        d['records'].append(r)
        with self.assertRaises(ValueError):
            validate(d)
