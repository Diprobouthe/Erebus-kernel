# Prompt Review Mode (PRM) — experimental v0.1

Status: unvalidated, opt-in, manual. Not a canonical rule or demonstrated behavioural improvement.

## Hypothesis
Separating prompt interpretation from answer generation across turns may reduce unsupported premises, sycophancy and contradictions while preserving user intent. The original prompt remains visible; this is not independent model isolation.

## Activation
Explicit user commands: "Prompt Review ON" / "Prompt Review OFF" (or equivalent natural language). Once enabled, remain enabled for that conversation until the user suspends it. Default off in other conversations unless explicitly activated. No automatic cross-conversation persistence is claimed.

## Stage 1 — review
Retrieve the working-memory card and relevant evidence or protocols. Assess objective, assumptions, contradictions, prior findings, preference-induced bias, methodology and authorization. Choose retain, extend, reformulate or challenge. State the reason and preserve legitimate user objectives and constraints. Produce a visible, self-contained execution prompt with an ID, explicit instruction on how to use the original message, and activation condition. Do not execute yet. Do not silently change the objective or expand permissions.

## Stage 2 — execute
A single period or explicit confirmation activates the pending prompt, not new authorization. A rejection or revision cancels or replaces it. Use the reviewed prompt as the primary task; consult the original for intent, constraints and relevant evidence. Never ignore higher-priority instructions or safety requirements. If state is missing, stale or ambiguous, clarify rather than invent it. Report actual results and limitations. Clear pending prompt after execution; keep mode enabled.

## Evaluation
Compare original prompt alone, original plus working memory, and reviewed prompt plus working memory, with matched evidence and varied user stance. Predefine scoring, use independent or blinded assessment where feasible, and record unsupported claims, false-premise acceptance, contradictions, stance sensitivity, intent preservation, latency and resource use. A proposed pilot of 30 questions × 3 stance variants × 3 conditions yields 270 responses; sample size is provisional, not power-calculated. Measure both false corrections and missed errors. Do not infer behavioural improvement from software tests or a single demonstration.

## Risks and limits
Review may reproduce or amplify bias, distort intent, overcorrect or add cost. The same model performs both stages; no independence or automatic enforcement is established. A deterministic implementation may later help with structural checks but cannot guarantee semantic neutrality. No private prompts or task snapshots in public Git. This document alone does not execute or activate anything.

Provenance: maintainer-approved experimental design, 2026-12-29; manual demonstrations PRM-001 and PRM-002, not controlled evidence.
