import unittest
from kernel.evidence_calibration import (
    coverage, information_prior, likelihood_ratio, prediction_diagnostics,
    effective_sample_size, provenance_groups,
)

class EvidenceCalibrationTests(unittest.TestCase):
    def test_unknown_not_negative(self):
        r = coverage({"a": (3, "supported"), "b": (2, "contradicted"),
                      "c": (5, "unknown")})
        self.assertAlmostEqual(r["coverage"], .5)
        self.assertAlmostEqual(r["lower"], .3)
        self.assertAlmostEqual(r["upper"], .8)

    def test_disputed_not_resolved(self):
        r = coverage({"a": (1, "disputed")})
        self.assertEqual((r["coverage"], r["lower"], r["upper"]), (0, 0, 1))

    def test_prior_neutral(self):
        self.assertEqual(information_prior([]), 1)
        self.assertAlmostEqual(information_prior([.5]), 5.5/6)

    def test_negative_likelihood(self):
        self.assertAlmostEqual(likelihood_ratio(.95, .05, False), .05/.95)
        self.assertAlmostEqual(likelihood_ratio(.2, .05, False), .8/.95)
        self.assertIsNone(likelihood_ratio(1, 1, False))

    def test_forecast_diagnostics(self):
        r = prediction_diagnostics([(.8, 1), (.2, 0)])
        self.assertAlmostEqual(r["bias"], 0)
        self.assertAlmostEqual(r["brier"], .04)
        self.assertAlmostEqual(r["rmse"], .2)
        self.assertIsNone(prediction_diagnostics([])["brier"])

    def test_effective_sample_size(self):
        self.assertAlmostEqual(effective_sample_size([1, 1, 1]), 3)
        self.assertAlmostEqual(effective_sample_size([1, 2]), 1.8)

    def test_shared_and_unknown_origins(self):
        r = provenance_groups({"a": ["x"], "b": ["x", "y"], "c": ["y"],
                               "d": ["z"], "e": None})
        self.assertEqual(r, {"groups": [["a", "b", "c"], ["d"]], "unknown": ["e"]})

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            likelihood_ratio(1.1, .2, True)
        with self.assertRaises(ValueError):
            coverage({"a": (-1, "supported")})
        with self.assertRaises(ValueError):
            prediction_diagnostics([(.5, 2)])

if __name__ == "__main__":
    unittest.main()
