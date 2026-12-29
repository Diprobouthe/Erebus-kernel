"""Generate diagnostics from explicit JSON input; no network or AI calls."""
import argparse
import json
from pathlib import Path
from math import isinf
from kernel.evidence_calibration import (
    coverage, information_prior, likelihood_ratio, prediction_diagnostics,
    provenance_groups,
)

def report(data):
    result = {"schema": 1, "status": "experimental_diagnostics_not_truth"}
    result["coverage"] = coverage(data["criteria"]) if data.get("criteria") else None
    result["historical_completeness"] = information_prior(data.get("historical_coverage", []))
    result["forecasts"] = prediction_diagnostics(data.get("resolved_forecasts", []))
    result["provenance"] = provenance_groups(data.get("origins", {}))
    ratios = {}
    for key, row in data.get("diagnostic_scenarios", {}).items():
        value = likelihood_ratio(row["sensitivity"], row["false_positive"], row["detected"])
        ratios[key] = {"ratio": "infinity" if value is not None and isinf(value) else value,
                       "parameter_status": "caller_supplied_not_verified"}
    result["diagnostic_scenarios"] = ratios
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = report(json.loads(args.input.read_text(encoding="utf-8")))
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True, allow_nan=False)+"\n", encoding="utf-8")

if __name__ == "__main__":
    main()
