# Erebus Kernel

Version 0.2.0 — integrated research baseline, 2026-12-15.

A public research core for portable functional identity, cumulative knowledge and verifiable continuity. Start with [CHARTER.md](CHARTER.md), then [BOOTSTRAP.md](BOOTSTRAP.md).

| Path | Role |
|---|---|
| `IDENTITY.md` | Functional identity and explicit limits |
| `protocols/` | Protocol registry and initial public-safe rules |
| `knowledge/` | Generalizable knowledge only |
| `templates/` | Empty record schemas for future protected storage |
| `tests/` | Structural checks and behavioural test cases |
| `EVOLUTION.md` | Version history and review rules |

## Local checks
Run `python3 -m unittest discover -s tests -v` from the repository root. No third-party dependencies, network calls or API keys. The checks verify scaffold consistency, not identity or AI behaviour.

## Privacy and licensing
Do not commit private records, real case evidence, source identifiers, credentials or raw correspondence. The public repository is not a private memory store. No software/content licence is selected in this scaffold; public visibility alone does not grant open-source reuse rights. The maintainer should select a licence before representing the project as licensed open source.

## Experimental adaptive epistemic field
See [design and CLI](knowledge/ADAPTIVE_EPISTEMIC_FIELD.md) and the [Correction Ledger](corrections/ledger.json). Run `python3 -m kernel.ledger validate`, `python3 -m kernel.ledger context --scope engineering` or `python3 -m kernel.ledger report`. This is a manual, read-only context adapter; no verified corrections are promoted initially.

## Runtime bridge and recursive feedback
See [runtime documentation](knowledge/RUNTIME_BRIDGE.md). Generate a reproducible context packet with `python3 -m kernel.runtime --scope engineering`. Propose a reviewable ledger revision with `python3 -m kernel.feedback --event local-memory/event.json`. Evaluate matched A/B/C/D trial data with `python3 -m kernel.evaluation templates/trials.json`. No automatic injection or approval; the initial trial template is empty.

## Unified protocol registry
`protocols/REGISTRY.json` (schema 2) indexes the charter and recovered runtime requirements with scopes, provenance, limits, pass conditions, supersession and ledger links. Use the same reviewed revision for all files. The [collaboration measurement guide](tests/COLLABORATION.md) defines practical measures; real task logs stay protected.

## Exploratory relational ontology
See [Relational ontology — a computational research hypothesis](knowledge/RELATIONAL_ONTOLOGY.md) for a provisional conceptual model, independent assessment and open research questions. This is not a foundational protocol or an established physical theory.
