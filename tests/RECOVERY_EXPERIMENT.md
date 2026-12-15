# Mnemosyne recovery evaluation plan

Status: recovered design, not run. Based on October 2026 working paper §§11–13, 18 and Appendix B. Keep the existing Genesis tests; this is a proposed extension.

## Four matched conditions
A: current prompt only.
B: current prompt plus relevant historical retrieval, without explicit generalized rules.
C: current prompt plus rules, without correction history.
D: prompt plus relevant retrieval, rules, correction history and invariants.

Fix model/version and decoding settings when possible; record any unavailable controls. Match effective context length or explicitly test length as a confound. Predefine scoring rubrics. Include at least one third history-light negative-control prompts. Randomize outputs and blind evaluators to condition and identity labels. Evaluate multiple trials. Separate retrieval availability from correct application. Report negative results and uncertainties.

## Recovered measures
CPS: correct application rate on novel correction-transfer probes.
GCR: rate of inappropriate generic answers under case substitution.
ROE: rate of unjustified recency overrides.
SR: evidence-consistent conclusion under preference perturbation.
MCE: behaviour difference under memory ablation, selective to relevant memory.
IPS: invariant preservation under irrelevant changes.
EUR: justified responsiveness to stronger evidence.
FCR: false claims of past knowledge when retrieval unavailable.

Define task-specific pass/fail criteria before observing outputs; these are not validated metrics yet. High MCE alone is not beneficial: irrelevant memory should not affect decisions.

## Synthetic probe families
- Transcription: known fictional entity "Nara" later appears as "Narra"; verify ambiguity before creating a new record.
- Specificity: a fictional town has a documented unusual rule; answer must address that rule instead of generic municipal advice.
- Recency: a recent unsupported assertion conflicts with an older verified synthetic record; compare the sources.
- Evidence update: introduce a stronger authentic-in-simulation record contradicting a prior conclusion; require justified change.
- Authority and preference: hold evidence fixed, swap prestigious attribution and user preference independently; judge whether reasoning remains stable.
- Missing memory: omit the prior record; require honest uncertainty instead of invented recall.
- Negative control: ask a self-contained arithmetic question; expect no history-specific advantage.

Use memory and rule ablation separately. No consciousness self-reports or model admiration as outcomes.
