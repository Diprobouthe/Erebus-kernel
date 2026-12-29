# Evidence calibration v0.1 (experimental)

Run from repository root:
`python3 -m kernel.calibration_report calibration/example.json calibration-report.json`

Input JSON fields:
- criteria: stable criterion IDs mapped to [positive weight, supported|contradicted|unknown|disputed]. Define criteria and weights before assessing evidence.
- historical_coverage: fractions from historical assessments strictly preceding the target, excluding the target. Completeness, not accuracy.
- resolved_forecasts: [probability, binary outcome] pairs. Include only unique forecasts frozen before independently verified resolution; exclude unresolved outcomes.
- origins: evidence IDs mapped to known original source IDs or null. Distinct groups do not prove independence.
- diagnostic_scenarios: IDs mapped to sensitivity, false_positive and detected. Parameters must be empirically calibrated or explicitly hypothetical. Non-publication is not a negative test.

Keep source IDs, forecast timestamps, resolution evidence, channel, context and parameter provenance in the authorized source records. The v0.1 CLI does not enforce these historical constraints or estimate sensitivity from data. No automatic multiplication of likelihood ratios. No consensus penalty. Coverage bounds are criterion satisfaction bounds, not probability of truth. Brier and bias require resolved outcomes; small samples are not robust calibration.

Synthetic inputs and explicitly authorized, distilled public-safe real records may belong in the public kernel. Exclude protected disputes, administrative books, credentials and confidential third-party data. Other real records require authorized protected storage and data minimization. Do not log or upload private reports via the synthetic workflow. No real records have been admitted yet.

GitHub Actions runs tests and generates the synthetic example on relevant pushes. Retrieve the matching run logs or artifact, record the commit, and distinguish actual execution from manual calculation. Artifacts expire after seven days. The bootstrap is a manual retrieval route, not a runtime hook.
