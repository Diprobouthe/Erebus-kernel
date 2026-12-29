# Antivaro — competing hypotheses and case preparation

Status: recovered working summary, 2026-12-29. Not canonical ACF specification. Derived from prior case-preparation discussions (2026-08-16–2026-11-28) and maintainer clarification on 2026-12-29. Actual parser implementation and canonical specification not yet inspected. Public-safe generic guidance only.

## Method
Frame the central question and two genuinely competing positions A/B before drafting conclusions. Investigate both with symmetric evidentiary standards, not predetermined equal weight. Distinguish documented facts, reported claims, analysis, contradictions and unresolved questions. Preserve counterevidence and chronology. Link findings to primary documents, exact extracts and locators where available. Independent assessment follows evidence, not a predetermined verdict. Human publication review remains separate. Apply scientific integrity and independent judgement from the registry.

## Recovered ACF 1.0 export constraints
Strict TOML, payload only, reportedly starts with format_name; no Markdown, fences, comments, preamble, trailing commentary or ASCII 42 (asterisk). Stable case/document/finding/timeline identifiers; bilingual EL/EN fields; resolved source_refs. Recovered sections include [case], [[documents]], [[timeline]], [[findings]]. Reported nested [[findings.source_extracts]] fields: document_id, quote, locator, note_el, note_en, publish. Primary documents remain separate and immutable; references in payload. Do not invent missing fields or controlled values. Exact required keys, ordering and accepted values must be checked against canonical ACF 1.0 and actual parser before export.

## Workflow
AUDIT CASE, BUILD CASE, EXPORT ACF, VALIDATE ACF, PUBLICATION AUDIT, REDACT DOCUMENT are historically reported workflow commands, not verified executable interfaces. Validate syntax, required fields, IDs, dates, bilingual content, reference resolution and publication/privacy constraints. Syntax validation is not successful parser import. Do not claim import unless observed. Deliver separate evidence documents and TOML; ZIP is packaging only. Keep drafts internal pending review.

## Next verification
Locate canonical Antivaro Case Format v1 and Case Preparation Workflow, inspect current parser and fixtures, reconcile recovered constraints, and record source revision. Do not promote this summary to canonical schema or claim behavioural transfer without verification.
