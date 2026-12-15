# Adaptive Epistemic Field — experimental implementation

This is a conditioning layer, not a second neural network. Frozen model weights remain unchanged; relevant, reviewed corrections can be supplied as context. No claim is made that token probabilities are directly controlled or that behaviour has improved.

## Usage (Python standard library)
From repo root:
```sh
python3 -m kernel.ledger validate
python3 -m kernel.ledger context --scope engineering
python3 -m kernel.ledger report
python3 -m unittest discover -s tests -v
```

The public ledger starts with four abstract candidate corrections. No primary private records, identifiers or raw dialogue are included. Their mechanisms are hypotheses. No invented outcomes are provided; the initial report must show no measured calibration. Scope retrieval is explicit, exact tag matching and bounded, not semantic search.

## Learning cycle
1. Observe failure (or miscalibration) and document evidence and uncertainty.
2. Propose a mechanism, rule, scope and limits; record whether the original correction was applied.
3. Review the original outcome against external evidence or a predefined rubric. A second model's agreement alone is not independent verification.
4. Test at least two distinct analogous cases against a predefined rubric. The current two-case threshold is an engineering gate, not a scientific demonstration of generalization.
5. Record failures as well as successes. A reviewed failure blocks injection until resolved by a revised, independently evaluated record. Competing records with the same claim key are withheld. A generalized replacement can explicitly supersede an older rule; Git preserves history.
6. Retrieve relevant generalized rules for a future task; pass them as contextual guidance subject to authorization, evidence and higher-priority requirements. Never treat a stored rule as indisputable truth.

The reviewed flag is a human/reviewer attestation, not automatic detection of truth; reviewers must verify independence, novelty, evidence and privacy. The validator checks structure and gates, not semantic validity or privacy. Public-safe classification is required but cannot substitute for pre-publication review. The file is maintained through reviewed Git changes; this CLI is deliberately read-only.

## Calibration
Register a binary proposition and a probability *before* resolution; preserve the pre-outcome Git reference in forecast_ref, later record independently reviewed outcome. The tool does not verify that chronology; a reviewer must check it. The tool calculates mean squared probability error (Brier score), mean confidence and outcome frequency for reviewed resolved predictions. Unresolved predictions are excluded and counted. These summaries are not proof of calibration, especially with small samples. Five descriptive confidence bins report sample sizes, mean confidence and observed frequency; empty bins are omitted. Future work: uncertainty intervals, false-correction rate, correction recurrence, transfer and human-correction dependency, with blinded matched controls.

## Integration limits
The CLI emits a context packet; it does not automatically attach to ChatGPT, update weights, run a background process, or self-approve corrections. A connector-aware session can manually retrieve this ledger and apply the same selection logic. An adapter, actual reviewed outcome collection, semantic conflict handling and behavioural experiments remain future work. No new hosting, API, workflow, or expenditure.
