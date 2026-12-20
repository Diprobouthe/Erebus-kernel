# PFC — Living technical defect and scalability register

**Audit date:** 2026-12-19  
**Source:** Diprobouthe/PFC main snapshot [`c26937368db91129e4faa8b01145a5d8ca4ccd0e`](https://github.com/Diprobouthe/PFC/commit/c26937368db91129e4faa8b01145a5d8ca4ccd0e)  
**Owner:** Erebus / PFC workstream  
**Status:** OPEN — initial audit read-only; remediation deployments recorded below. No production database access during audit.

## Scope and evidence standard

Repository inventory: 1166 files; 130 retrieved source, template, test and CI files (~48,235 lines) in the prioritized review. The inventory and targeted source tracing span Courts, Billboard, Home, Friendly, Practice, Community/CB (wallet, coupons and market), Matches, Tournaments, leaderboards, teams, routing/auth, event delivery and selected existing test gates. This is **static triage, not an exhaustive audit of every file or a measured performance/security assessment**. No live tests, migrations, production request tracing, or query plans were run; operational impact and current database cardinalities are unmeasured.

Evidence labels: **CONFIRMED** = behavior visible in pinned source (not necessarily a currently observed incident); **CONDITIONAL** = plausible correctness/security concern requiring controlled reproduction; **BENCHMARK** = design bottleneck or index/recovery hypothesis, quantify before changing. Severity P0 urgent operational review; P1 must address or explicitly resolve before large international import; P2 planned remediation; P3 lower priority. Entries remain OPEN unless a staged remediation is explicitly recorded. This public file deliberately excludes sensitive security reproduction details, personal information, credentials and production logs.

**Totals:** 31 tracked items: 24 confirmed, 3 conditional, 4 benchmark/verification. 1 P0, 17 P1, 12 P2, 1 P3. These are grouped issues, not a claim of independently reproduced production bugs.

## Work queue

| ID | Priority | Evidence | Subject | Status |
|---|---|---|---|---|
| PFC-001 | P1 | CONFIRMED | GPS / I'm Here: scan of every physical complex | DEPLOYED — PR #130; CI passed; production performance unmeasured |
| PFC-002 | P1 | CONFIRMED | Friendly venue selection: database query per complex | DEPLOYED — PR #130; CI passed; production performance unmeasured |
| PFC-003 | P1 | CONFIRMED | Nearby Courts and Nearby Businesses: entire catalog supplied to browser | DEPLOYED — PR #130; CI passed; production performance unmeasured |
| PFC-004 | P1 | CONFIRMED | Home presence prompt and one-tap defaults load global catalog | DEPLOYED — PR #133; opted-in coarse arrival lookup and bounded defaults; initial checks passed |
| PFC-005 | P1 | CONFIRMED | Court directory: unpaginated results and repeated per-complex ORM reads | DEPLOYED — PR #134; all 12 CI workflows passed; Render live |
| PFC-006 | P1 | CONFIRMED | Analytics: per-venue queries and row materialization | OPEN |
| PFC-007 | P1 | CONFIRMED | Venue selectors and creator resolve global pools | PARTIAL — Easy Creator PR #136 LIVE; 11/11 CI passed; invites/billboard/practice open |
| PFC-008 | P1 | CONFIRMED | Tournament allocation has a global court fallback | LIVE — PR #135; 12/13 CI passed; known PETA tie-order issue separately open |
| PFC-009 | P1 | CONFIRMED | Import boundary: discoverability is not operational verification | PARTIAL — PR #137 LIVE; 17/17 CI passed; publication pending |
| PFC-010 | P1 | CONFIRMED | Finite friendly join-number namespace and unbounded retry | DEPLOYED — PR #131; migration and initial smoke checks passed; legacy lab gate tracked separately |
| PFC-011 | P1 | CONDITIONAL | Friendly roster join concurrency | OPEN |
| PFC-012 | P1 | CONDITIONAL | Friendly expiration stale snapshot race | OPEN |
| PFC-013 | P2 | CONFIRMED | Practice history recalculates every session with multiple shot queries | OPEN |
| PFC-014 | P2 | CONFIRMED | Public team pages perform per-team queries and write on GET | OPEN |
| PFC-015 | P2 | CONFIRMED | Leaderboard index and multi-stage rankings N+1 | OPEN |
| PFC-016 | P2 | CONFIRMED | Player leaderboards are not bounded despite batched stats | OPEN |
| PFC-017 | P3 | CONFIRMED | AI Coach report repeated score history queries | OPEN |
| PFC-018 | P2 | CONFIRMED | Routed views reference missing templates (static route/template mismatch) | OPEN |
| PFC-019 | P2 | BENCHMARK | Community ledger intentionally serializes writers | OPEN |
| PFC-020 | P2 | CONFIRMED | Community pilot roster materialized repeatedly | OPEN |
| PFC-021 | P2 | BENCHMARK | Community reward durability and latency on commit | OPEN |
| PFC-022 | P2 | CONFIRMED | Marketplace and task selectors scale with all eligible records | OPEN |
| PFC-023 | P1 | BENCHMARK | Index/query-plan coverage on geospatial and growing presence tables | OPEN |
| PFC-024 | P0 | CONFIRMED | Sensitive credential boundary: restricted follow-up | DEPLOYED — CI passed; historical exposure review pending |
| PFC-025 | P1 | CONDITIONAL | Legacy route authorization review (restricted follow-up) | OPEN |
| PFC-026 | P1 | CONFIRMED | Billboard global live list and per-entry name resolution | OPEN |
| PFC-027 | P2 | CONFIRMED | Legacy appointment response storage constraint | OPEN — verify route usage / retire or migrate |
| PFC-028 | P2 | CONFIRMED | Friendly state-change notification invalid reverse prefetch | OPEN |
| PFC-029 | P1 | BENCHMARK | Smart Router legacy lab raw HTTP burst saturation and outdated A/B gate scope | OPEN |
| PFC-030 | P2 | CONFIRMED | Duplicate TeamProfile model declaration and registry warning | DEPLOYED — PR #132; all 9 workflows passed; startup warning absent in initial production logs |
| PFC-031 | P1 | CONFIRMED | Home live-score preview and public live list materialize all active scoreboards | DEPLOYED — PR #133; all 12 CI passed; migration applied and live verified |

## Evidence and acceptance criteria

### PFC-001 — GPS / I'm Here: scan of every physical complex (P1 · CONFIRMED)

**Evidence:** [billboard/presence_views.py:235–269](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/presence_views.py#L235-L269); [courts/proximity.py:71–80](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/courts/proximity.py#L71-L80); [courts/proximity.py:184–248](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/courts/proximity.py#L184-L248). Default candidate retrieval materializes every non-null coordinate pair, then computes great-circle distance in Python per venue on each valid manual check-in. Also used by [practice/venue.py:27–64](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/practice/venue.py#L27-L64); accuracy assistance in assess_court_proximity can scan again. O(N) row hydration and distance calculations, not N separate SQL queries.

**Proposed remediation / acceptance:** Shared conservative geospatial candidate query (indexed bounding box or spatial index after measuring actual DB capabilities), then retain exact distance, accuracy allowance, ambiguity/tie and authorization rules. Test 10/1k/10k/100k venues, equator/high latitude/date line, overlap, missing/large accuracy, and current GPS regression tests. No change to reward or presence policy.

### PFC-002 — Friendly venue selection: database query per complex (P1 · CONFIRMED)

**Evidence:** [friendly_games/venue_utils.py:19–65](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/friendly_games/venue_utils.py#L19-L65) loops over the whole CourtComplex catalog and executes current_court_presence(...).filter(...).first() for each physical complex. It also scans again to find virtuals. [billboard/presence_query.py:45–76](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/presence_query.py#L45-L76) already exposes the canonical player-oriented query.

**Proposed remediation / acceptance:** Query the player's current physical presence once, with the same case-insensitive identity, ordering, freshness, and location rules; fetch the virtual venue directly. Add query-count regression with increasing number of unrelated complexes, same permitted choices and ambiguity semantics.

### PFC-003 — Nearby Courts and Nearby Businesses: entire catalog supplied to browser (P1 · CONFIRMED)

**Evidence:** [courts/views.py:108–134](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/courts/views.py#L108-L134); [community/business_views.py:26–57](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/community/business_views.py#L26-L57); [static/js/nearby_courts.js:16–24](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/static/js/nearby_courts.js#L16-L24) and [static/js/nearby_courts.js:75–84](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/static/js/nearby_courts.js#L75-L84). All eligible records are serialized; browser computes and sorts all distances, then renders matches. O(N) payload, O(N log N) sorting.

**Proposed remediation / acceptance:** Reuse one bounded discovery mechanism for courts/businesses (geographically partitioned public catalogue or consented range query), retaining existing visitor-coordinate privacy contract; do not silently transmit raw GPS. Preserve nearby and nearest-outside semantics, sorting, ratings and directions. Benchmark payload, browser heap, rendering and p95 on mobile.

### PFC-004 — Home presence prompt and one-tap defaults load global catalog (P1 · CONFIRMED)

**Evidence:** [pfc_core/views.py:163–181](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/pfc_core/views.py#L163-L181) sends all coordinates to signed-in players without current presence; [billboard/presence_views.py:121–146](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/presence_views.py#L121-L146) and [billboard/presence_views.py:200–212](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/presence_views.py#L200-L212) return the full catalog for defaults as well. This is separate from the actual check-in scan.

**Proposed remediation / acceptance:** Replace existence checks with exists(); load only needed venue choices or a bounded catalogue tile; preserve client-side privacy and no automatic check-in / identity leakage. Add Home/defaults response-size regression independent of unrelated venues.

### PFC-005 — Court directory: unpaginated results and repeated per-complex ORM reads (P1 · CONFIRMED)

**Evidence:** [courts/views.py:101–106](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/courts/views.py#L101-L106) supplies every complex. [courts/templates/courts/court_complex_list.html:20–81](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/courts/templates/courts/court_complex_list.html#L20-L81) repeatedly evaluates photos.first, average_rating, rating_count and courts.count; [courts/models.py:99–116](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/courts/models.py#L99-L116) uses related querysets. Multiple queries per rendered complex, including repeated rating queries within the stars loop.

**Proposed remediation / acceptance:** Use bounded pagination/search, annotated Avg/Count, preselected cover (prefetch or subquery) and prepared rating display. Keep actual ratings/cover and unknown counts intact. Assert bounded query count for one page and stable order; test zero reviews and multiple photos.

### PFC-006 — Analytics: per-venue queries and row materialization (P1 · CONFIRMED)

**Evidence:** [billboard/analytics_views.py:18–68](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/analytics_views.py#L18-L68) calculates occupancy, today stats and week aggregates separately for each complex; [billboard/court_analytics_api.py:111–149](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/court_analytics_api.py#L111-L149) performs distinct count, occupancy and hourly bucketing per complex; [billboard/court_analytics_api.py:103–108](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/court_analytics_api.py#L103-L108) materializes history rows for buckets.

**Proposed remediation / acceptance:** Page or filter by region/venue, group queries by venue, aggregate in SQL or use validated snapshots. Preserve court-local time and distinct-player/source-aware definitions; compare output to existing fixtures at DST changes. Benchmark 10k venues with mostly inactive venues.

### PFC-007 — Venue selectors and creator resolve global pools (P1 · CONFIRMED)

**Evidence:** [simple_creator/venue_policy.py:18–38](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/simple_creator/venue_policy.py#L18-L38) materializes all selectable venues even for one explicitly identified venue; [pfc_core/simple_creator.py:156–169](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/pfc_core/simple_creator.py#L156-L169) passes them to the UI. [invites/views.py:87–112](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/invites/views.py#L87-L112), [billboard/views.py:198–203](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/views.py#L198-L203), [practice/views.py:1068–1084](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/practice/views.py#L1068-L1084) also expose global lists.

**Proposed remediation / acceptance:** Use searchable/paginated/region-restricted selects and direct per-ID eligibility query; preserve PFC Virtual Courts default and physical voucher checks. Assert correct foreign venue and unchanged selected-ID validation. No brand-specific geographic hardcoding.

### PFC-008 — Tournament allocation has a global court fallback (P1 · CONFIRMED)

**Evidence:** [matches/lifecycle.py:82–100](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/matches/lifecycle.py#L82-L100) deliberately allows any available Court if neither Poule nor TournamentCourt pool exists; [matches/lifecycle.py:110–159](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/matches/lifecycle.py#L110-L159) implements that fallback and [matches/lifecycle.py:163–173](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/matches/lifecycle.py#L163-L173) documents it when promoting queued matches. [courts/views.py:37–83](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/courts/views.py#L37-L83) also lists global available courts on staff screen. This worked for a single local pool; international venues make it semantically unsafe for a tournament missing its explicit venue pool.

**Proposed remediation / acceptance:** Inventory legacy tournaments with no pool; define transition policy, migrate/assign explicit authorized venues and fail safely if no valid pool. Do not remove lifecycle row locks or unique constraints. Tests with two countries, same-number display labels, missing pool, waiting match and manual/automatic claim.

### PFC-009 — Import boundary: discoverability is not operational verification (P1 · CONFIRMED)

**Evidence:** [courts/models.py:21–95](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/courts/models.py#L21-L95) has geocoordinates, discoverable and many-to-many Court relation but no import provenance/verification state. [courts/proximity.py:71–80](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/courts/proximity.py#L71-L80) uses all physical complexes regardless of discoverable; [friendly_games/venue_utils.py:43–65](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/friendly_games/venue_utils.py#L43-L65) treats non-geolocated complexes as virtual and requires exactly one. [community/friendly_eligibility.py:7–26](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/community/friendly_eligibility.py#L7-L26) checks physical coordinates for eligible completed games. Hence merely inserting imported rows (even not discoverable), or incomplete coordinate rows, can change operational behavior.

**Proposed remediation / acceptance:** Stage external records separately before publication; define independent discovery / verified physical operation / reward eligibility as a domain contract; keep exactly one virtual venue. Stable source IDs, licensing/attribution, deduplication (complex cluster vs individual lanes), coordinate/time zone validation; no fabricated lane counts, ratings or amenities. Test import dry-run idempotency, invalid coordinates, duplicates, reward policy and rollback. Preserve existing legacy venue meanings.

### PFC-010 — Finite friendly join-number namespace and unbounded retry (P1 · CONFIRMED)

**Evidence:** [friendly_games/models.py:19–21](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/friendly_games/models.py#L19-L21) generates 4 decimal digits; [friendly_games/models.py:105–112](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/friendly_games/models.py#L105-L112) global unique match_number; [friendly_games/models.py:323–335](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/friendly_games/models.py#L323-L335) loops until unused. At most 10,000 distinct four-digit strings, including leading zeroes; terminal games retained by [friendly_games/expiration.py:1–41](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/friendly_games/expiration.py#L1-L41) and expiry command. Full saturation would never terminate; collision/retry rate increases before saturation. No current occupancy count was measured and no release mechanism found in the reviewed paths.

**Proposed remediation / acceptance:** Define stable match identity separately from a bounded/reusable active join code, or extend code length with backward-compatible parsing and unique constraints; bound retries and explicitly handle concurrent collisions. Keep existing history and historical QR URLs. Test exhaustion, leading zeros, parallel game creation, and old links. Measure current allocated namespace before rollout.

### PFC-011 — Friendly roster join concurrency (P1 · CONDITIONAL)

**Evidence:** [friendly_games/views.py:1211–1322](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/friendly_games/views.py#L1211-L1322) reads game state/capacity then creates player participation later without a common visible game-row lock around that join path; [friendly_games/models.py:495–537](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/friendly_games/models.py#L495-L537) enforces uniqueness of game/player, not team capacity. Parallel joins or state changes merit a PostgreSQL test; not reproduced on a test database.

**Proposed remediation / acceptance:** Confirm using controlled simultaneous joins/start; unify all roster transitions under existing parent locking/policy, preserving team membership and QR authorization. Assert max configured capacity and no partial/duplicate guest records. No production test.

### PFC-012 — Friendly expiration stale snapshot race (P1 · CONDITIONAL)

**Evidence:** [friendly_games/expiration.py:18–41](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/friendly_games/expiration.py#L18-L41) snapshots stale IDs then updates those IDs excluding only terminal statuses, rather than reapplying the original state/time predicate at update. A concurrent state change between read and write may be overwritten; not reproduced. The current deactivate compatibility hook is a no-op, so do not claim presence deletion.

**Proposed remediation / acceptance:** Recheck original eligibility atomically or use guarded lifecycle per row/transaction; test stale waiting -> legitimate state and active -> pending-validation occurring between selection and update. Preserve historical records and existing expiration criteria.

### PFC-013 — Practice history recalculates every session with multiple shot queries (P2 · CONFIRMED)

**Evidence:** [practice/views.py:1027–1065](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/practice/views.py#L1027-L1065) loads all sessions and calls calculate_session_summary for each; [practice/utils.py:16–84](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/practice/utils.py#L16-L84) performs separate existence/count/outcome queries and iterates shots. [practice/history_progress.py:11–50](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/practice/history_progress.py#L11-L50) limits chart data to recent windows but not the rendered history or all summaries.

**Proposed remediation / acceptance:** Keep separate bounded chart query and paginated session list; batch shot summaries for visible page / reuse trusted projections, preserving practice versus in-game rules. Test equal values, query count and payload with 1k sessions.

### PFC-014 — Public team pages perform per-team queries and write on GET (P2 · CONFIRMED)

**Evidence:** [teams/views.py:21–60](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/teams/views.py#L21-L60) gets profile/statistics/count per visible team; [teams/models.py:882–941](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/teams/models.py#L882-L941) calls statistics sync and saves on mismatch. [teams/views.py:62–100](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/teams/views.py#L62-L100) creates missing PlayerProfile during team detail rendering.

**Proposed remediation / acceptance:** Make public read paths read-only using batch aggregates/projections; move repair/provisioning to explicit lifecycle/migration. Paginate teams and prefetch needed metadata. Test no writes on GET and compare statistics, including legacy missing profiles.

### PFC-015 — Leaderboard index and multi-stage rankings N+1 (P2 · CONFIRMED)

**Evidence:** [leaderboards/views.py:31–71](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/leaderboards/views.py#L31-L71) queries per active tournament and podium; [leaderboards/swiss_ranking.py:238–315](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/leaderboards/swiss_ranking.py#L238-L315) executes counts and match iteration for each tournament team; existing _batched_team_stats covers other paths.

**Proposed remediation / acceptance:** Batch aggregate team participation/match stats and podium data while preserving official frozen podium, ties, Swiss/Buchholz and VS semantics, page the tournament index. Assert query counts vs team/tournament population and ranking equivalence.

### PFC-016 — Player leaderboards are not bounded despite batched stats (P2 · CONFIRMED)

**Evidence:** [teams/views.py:631–754](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/teams/views.py#L631-L754) correctly removes per-player stats queries but materializes all eligible players, sorts in Python and generates three full position lists. [teams/views.py:1483–1574](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/teams/views.py#L1483-L1574) calculates full Friendly aggregate and additional trophy/position aggregates. Not a claim that existing batching is defective.

**Proposed remediation / acceptance:** Measure query plan, sort and response size at realistic large player/game counts; introduce paginated or precomputed read projections if needed while preserving eligibility, privacy and ranks/ties. Verify current minimum-match rules.

### PFC-017 — AI Coach report repeated score history queries (P3 · CONFIRMED)

**Evidence:** [teams/views_ai_report.py:853–899](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/teams/views_ai_report.py#L853-L899) queries scoreboard and score updates per match. Input tournament history is bounded to 50 at [teams/views_ai_report.py:1788–1810](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/teams/views_ai_report.py#L1788-L1810); therefore this is a bounded inefficiency, not an unbounded global scan.

**Proposed remediation / acceptance:** Fetch scoreboards/updates for selected matches in batches, reuse verified timeline across sections. Compare report statistics and PDF data, record generation time/query count.

### PFC-018 — Routed views reference missing templates (static route/template mismatch) (P2 · CONFIRMED)

**Evidence:** At inspected tree, no matching templates for: dashboard.html ([pfc_core/views.py:247–250](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/pfc_core/views.py#L247-L250)); billboard/billboard_edit.html and billboard/billboard_confirm_delete.html ([billboard/views.py:234–276](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/views.py#L234-L276)); leaderboards/team_statistics.html and leaderboards/match_statistics.html ([leaderboards/views.py:162–220](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/leaderboards/views.py#L162-L220)); tournaments/team_assignment_form.html ([tournaments/views.py:333–367](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/tournaments/views.py#L333-L367)). URLs are registered in root and app urls; templates searched across all repository template paths. Other missing-template strings occur in legacy/unrouted functions and are not counted as production failures. No live endpoint was called.

**Proposed remediation / acceptance:** Decide whether each route is still supported; repair template/route or explicitly retire/redirect with compatibility. Add authorized GET smoke tests using realistic fixtures and assert no TemplateDoesNotExist; protect read-only behavior. Do not re-enable obsolete actions without authorization review.

### PFC-019 — Community ledger intentionally serializes writers (P2 · BENCHMARK)

**Evidence:** [community/services.py:117–135](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/community/services.py#L117-L135) and [community/services.py:164–172](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/community/services.py#L164-L172) explicitly lock one issuer row across postings to guarantee correctness in the small pilot. This is a deliberate safety choice, not a financial bug.

**Proposed remediation / acceptance:** Benchmark concurrent independent wallet events, blocking/lock-wait p95 and throughput. If a change is justified, design a proven equivalent concurrency/idempotency mechanism with deterministic lock order, double-entry invariant and recovery tests. Never simply remove the lock.

### PFC-020 — Community pilot roster materialized repeatedly (P2 · CONFIRMED)

**Evidence:** [community/integration.py:23–45](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/community/integration.py#L23-L45) can materialize all eligible player IDs in historical launch mode even on single-player events; [community/integration.py:73–88](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/community/integration.py#L73-L88), [community/integration.py:196–218](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/community/integration.py#L196-L218) call pilot_config without the optional player scope.

**Proposed remediation / acceptance:** Use direct membership check or safely versioned/cached eligibility where appropriate; keep authoritative policy/start/timezone and no NPC eligibility regression. Benchmark with enabled historical mode and 100k players; no change in rewards.

### PFC-021 — Community reward durability and latency on commit (P2 · BENCHMARK)

**Evidence:** [community/integration.py:188–206](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/community/integration.py#L188-L206) executes processors synchronously in transaction.on_commit, logs failure and supports source replay by design. No durable failure queue is evident in this adapter; no lost reward is claimed.

**Proposed remediation / acceptance:** Verify recovery procedures and failure observability, consider persisted outbox / idempotent retry worker if load warrants. Simulate process interruption and retry; confirm exactly-once ledger effects and no coupling to sports operation success.

### PFC-022 — Marketplace and task selectors scale with all eligible records (P2 · CONFIRMED)

**Evidence:** [community/market_views.py:153–161](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/community/market_views.py#L153-L161) creates display rows/order UUID per offer; [community/market_views.py:185–202](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/community/market_views.py#L185-L202) supplies all available offers (optionally category-filtered). [community/task_views.py:32–58](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/community/task_views.py#L32-L58) uses checkbox-select for all eligible players. Wallet history is already limited to 30 and is not included in this finding.

**Proposed remediation / acceptance:** Paginated offer browsing/search and typed user search with unchanged stock, rollout, eligibility, max-team-size and confirmation rules. Measure payload and form cardinality.

### PFC-023 — Index/query-plan coverage on geospatial and growing presence tables (P1 · BENCHMARK)

**Evidence:** [courts/models.py:63–76](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/courts/models.py#L63-L76) coordinate fields have no declared spatial/range index; [billboard/models.py:120–174](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/models.py#L120-L174) / [billboard/presence_query.py:45–76](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/presence_query.py#L45-L76) show current presence predicates and constraints, but actual DB indexes/query plans were not inspected.

**Proposed remediation / acceptance:** Inspect actual PostgreSQL indexes and EXPLAIN (ANALYZE, BUFFERS) in staging. Choose candidate spatial index/deterministic composite or partial indexes only from workloads; ensure migration safety, no data change, and avoid redundant indexes. Include presence history volume and write overhead.

### PFC-024 — Sensitive credential logging: restricted follow-up (P0 · CONFIRMED)

**Evidence:** Static review identified a logging concern involving authentication material. No production log access, secret inspection, or disclosure was performed. Detailed locations and reproduction intentionally omitted from this public register.

**Proposed remediation / acceptance:** Privately confirm exposure, redact sensitive logging, restrict operational logs, assess retention and rotate affected credentials if exposure is established or warranted. Use tests that assert no sensitive values in output.

### PFC-025 — Legacy route authorization review (restricted follow-up) (P1 · CONDITIONAL)

**Evidence:** Legacy mutation/read routes warrant permission and method-guard checks in addition to functional template repair. No live probing or exploit testing was done. Specific hypotheses intentionally withheld from this public registry.

**Proposed remediation / acceptance:** Private authorized staging tests for actor, object ownership, session identity, method and CSRF controls. Remediate privately; report sanitized closure here. Not labeled a confirmed exploitable vulnerability.

### PFC-026 — Billboard global live list and per-entry name resolution (P1 · CONFIRMED)

**Evidence:** [billboard/views.py:137–171](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/views.py#L137-L171) paginates ordinary entries but separately loads all current live entries into Python and deduplicates; [billboard/templates/billboard/billboard_list.html:182–186](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/templates/billboard/billboard_list.html#L182-L186) invokes get_player_name, which queries PlayerCodename for each non-anonymous entry ([billboard/models.py:179–189](https://github.com/Diprobouthe/PFC/blob/c26937368db91129e4faa8b01145a5d8ca4ccd0e/billboard/models.py#L179-L189)).

**Proposed remediation / acceptance:** Scope interactive lists by venue/search/pagination, maintain canonical global counters separately, batch identity resolution with anonymity intact. Compare home/Billboard counts and no codename leakage; test many live users spread across venues.

### PFC-031 — Unbounded Home/live-score list (P1 · CONFIRMED)

**Evidence:** [Home query](https://github.com/Diprobouthe/PFC/blob/a976825871ae5e571dce0a328bae2b669597a755/pfc_core/views.py#L144-L160) constructs all active scoreboards before template slicing; [Home template](https://github.com/Diprobouthe/PFC/blob/a976825871ae5e571dce0a328bae2b669597a755/templates/home.html#L540-L553) renders only three. [Public live list](https://github.com/Diprobouthe/PFC/blob/a976825871ae5e571dce0a328bae2b669597a755/matches/views_scoreboard.py#L176-L206) loads all active rows and resolves relations and updater names on render. User approved bounded Home and paginated View all.

**Acceptance:** SQL predicate preserves active statuses and tournament precedence; exact SQL count plus at most three previews, page size 20, type filters, deterministic order with tie-breaker, no per-row updater lookup. Add recent-active partial index and verify PostgreSQL migration/tests. Existing request-driven expiration remains separate (PFC-012); counts, deep offsets, and expiry maintenance are not claimed O(1). GPS-based venue filtering deferred pending privacy/product decision. No production benchmark yet.

## Execution order / release gates

1. **Urgent private review**: PFC-024 and PFC-025. Do not publish sensitive details. Separate from performance changes.
2. **International expansion gate**: PFC-001–009, PFC-010–012, PFC-023 and PFC-026, starting with shared location resolution, single-query Friendly selection and bounded discovery. Fix allocation/verified-import boundary before enabling new venues for presence, rewards or tournaments. Do not bulk import live data as part of this audit.
3. **History, list and projection performance**: PFC-013–018 and PFC-020–022. Measure first and maintain current product behavior. Prioritize user-visible failure over optimization.
4. **Ledger concurrency**: PFC-019; benchmark before redesigning a correctness safeguard.

### Proposed reproducible test matrix

- Synthetic staging datasets: 10, 1,000, 10,000, 100,000 court complexes; 100, 10k, 100k players depending on test; historical records and concurrent activity at realistic densities. Shapes include mostly empty venues, multiple venues in one radius, differing time zones and high latitudes. These are proposed test scales, not current usage.
- Count SQL queries, candidate rows materialized, p50/p95 latency, DB lock waits, payload bytes, browser rendering/heap, error rate and memory/CPU. Save baseline and after-change results pinned to commit and dataset. Do not invent numerical speedups.
- For check-in and Friendly selection: number of queries and candidate materialization must not grow with unrelated remote complexes; preserve exact match decisions, GPS radius/accuracy adjustment, multiple-venue confirmation, no Virtual Courts rewards, player identity and attendance lifetime. Nearby catalog pages must be bounded and preserve location privacy.
- Validate concurrent join, assignment/release, cancellation, reward issuance, voucher redemption and stock operations on PostgreSQL with transaction-aware tests. Check no duplicate ledger events, no negative/inconsistent balances and no invalid allocation. Legacy 4-digit links remain usable.
- Existing CI includes nearby-courts, friendly-presence-lifecycle, community-economy-foundation, smart-router-query-regression and smart-cta-scale workflows. The reviewed scale workflow seeds 100 players; reviewed nearby test suite covers functional eligibility and proximity. Extend existing gates with large geographically distributed venues and query/payload budgets; do not remove/relax existing tests.

## Maintenance protocol

This is the separate **PFC workstream** in Erebus-kernel, not executable PFC code. For each issue: preserve stable ID, description/evidence, severity, status, reproduction or benchmark, PR link, fixed commit, test evidence, deployment verification if applicable, and closure date. Status: OPEN → TRIAGED → IN_PROGRESS → FIXED_UNVERIFIED → VERIFIED/CLOSED (or DEFERRED with reason). Do not close solely on a patch or green unrelated test; never mark conditional or benchmark items as proven without evidence. Add new findings as separate IDs; update confirmed evidence and retain history. Do not include production secrets or private security details.

**Next action:** establish staging baseline and address the location/presence/venue isolation foundation before bulk import. Remediation deployments are recorded below.

## Remediation log

- **2026-12-19 — PFC-024:** Isolated maintenance patch staged in PFC draft PR #129 (six files, one commit). Seven focused regression tests added; Python syntax checked for all changed files. CI queued; no merge or deployment. Scope includes a related data minimization boundary. Prior production exposure has not been assessed. PFC-025 remains open for separate private review.

- **2026-12-19 — PFC-027:** PostgreSQL CI reproduced a pre-existing incompatibility between the legacy appointment response identifier and a six-character column during regression testing. Normal team names exceed the field constraint. Evaluate whether this route is still used before changing its schema or retiring it. The security regression fixture was adjusted to exercise a supported value without changing the existing behavior; independent legacy-defect evidence retained. PR #129 initial run: 10 successful workflows, one failing regression; new run requested by a test-only commit. No production changes.

- **2026-12-19 — PFC-024 deployment:** PR #129 merged as `70be691f10d7be713139db1742a7bcf6a3e0cc10` after all 11 CI workflows passed. Render deployment `dep-dcjedkl6e07s73clo5tg` confirmed live at 20:21 UTC; public home page loaded successfully and no new error-level logs appeared in the initial check. Historical exposure and separate legacy-route reviews remain open; no retrospective log cleanup or credential rotation performed.

- **2026-12-19 — PFC-001/002/003:** Draft PR #130 (`abb77d8b2c37b25b2bf62354084a904fe40ee7af`) stages the shared indexed geographical filter, source-aware single-query Friendly venue authorization, and bounded public discovery. Exact discovery location stays in browser; coarse 0.01-degree search centre is posted without application persistence. Public business directory paginated. Local Python syntax and Node assertions passed; PostgreSQL CI and synthetic 10,000-remote-venue regression pending. PFC-004 (automatic home location hint and global non-GPS selectors) remains open, to avoid changing automatic location-sharing semantics or selector behavior in this patch. Very large reported GPS accuracy still follows the existing rule; avoid claiming universally bounded work in that case. No merge or deploy.

- **2026-12-19 — PFC-001/002/003 CI:** All 11 GitHub Actions pull-request workflows passed for `abb77d8b2c37b25b2bf62354084a904fe40ee7af`, including PostgreSQL geographic scale tests (10,000 unrelated remote venues, one candidate distance calculation in the designated check-in scenario), Friendly two-query venue selection, Billboard presence, migrations and VS regression. No production latency measurements or EXPLAIN validation; PFC-004 and remaining expansion gates stay open. PR remains draft; no merge or deploy.

- **2026-12-19 — PFC-010:** Draft [PR #131](https://github.com/Diprobouthe/PFC/pull/131) (`28ce2a49a05b01543a70365b2544241aca85bc4b`) implements reusable four-digit codes for joinable games only, underlying permanent game IDs unchanged, bounded retries and database uniqueness for joinable reservations. Existing Smart Router and join preview/submission retain the permanent ID to reject stale entries; historically ambiguous legacy code-only links require fresh manual entry. Local Django and migration checks passed; 91 regression tests ran (90 passed, 1 PostgreSQL concurrency case skipped locally and included in CI). No data migration, merge, or deployment. Reversing the old global unique constraint after reuse would require resolving historical duplicates. PFC-011 and PFC-012 remain open for independent verification.

- **2026-12-19 — PFC-028:** Local Friendly regression runs reproduced an existing invalid reverse prefetch when `notify_game_state_changed()` loads its own game object. The unchanged baseline [pfc_events/signals.py:293–329](https://github.com/Diprobouthe/PFC/blob/cf8ae0d2974823fc2544e1b3ce1c76f6f237ff13/pfc_events/signals.py#L293-L329) uses `players__player__codenames`; the ORM raises an error and the code falls back to the game-channel notification rather than normal participant-aware broadcast. Tests still pass; actual live notification impact is unmeasured. Acceptance: correct/remove the invalid prefetch, test calls both with and without preloaded game, assert equivalent intended notifications, and verify no warning. Not modified in PR #131.

- **2026-12-19 — PFC-010 CI:** 12 of 13 PR #131 workflows passed at `28ce2a49a05b01543a70365b2544241aca85bc4b`, including current-head PostgreSQL Friendly presence/lifecycle (new concurrent-code and historical reuse tests), Smart Router Query, Community CB, match history, VS, P4 and Great Journey. The [Smart Router A/B workflow](https://github.com/Diprobouthe/PFC/actions/runs/50540964142) failed; investigation confirmed it checks out historical lab and fixed older router refs, **not PR #131 code**. No release gate was weakened; no merge or deployment. PFC-010 remains staged pending review.

- **2026-12-19 — PFC-029:** Legacy A/B run #92 reported 500 responses for 150/300 raw concurrent HTTP bursts in both pinned versions, coinciding with 100/100 PostgreSQL connections; browser runs completed (20, 30, 50, 100 sessions, one request per user), and lower HTTP load had no errors. The test uses a historical isolated lab checkout, not the current PR head, so cannot establish current production impact or attribute failures to PFC-010. Investigate actual connection-pool behavior and error logs under controlled current-head load; preserve meaningful rate/burst guardrails; consider a separately maintained current-head benchmark. No CI threshold change or suppression.

- **2026-12-19 — PFC-001/002/003 deployment confirmation:** PR #130 merge `cf8ae0d2974823fc2544e1b3ce1c76f6f237ff13` was confirmed live in Render deployment `dep-dcjelt59el5s739ccje0` from 20:38 UTC until superseded by PR #131. No production performance measurements claimed.

- **2026-12-19 — PFC-010 deployment:** User explicitly approved release after disclosure of the unrelated historical A/B failure. PR #131 squash-merged as `145d74277a4db7b5d8b1cd3899ae52b56785476e`. Render deployment `dep-dcjffiqfngtc73dkr7vg` confirmed live at 21:33:48 UTC. Build log confirmed `Applying friendly_games.0010_reusable_join_codes... OK`; production home and `/friendly-games/join/` returned HTTP 200, and the latter contains the new `fGameId` hidden field. Initial post-live error-level logs empty. No production matches created or modified for verification; actual live code reuse not exercised. PFC-028/029 and independent concurrency/expiry reviews remain open. No reversal of the global uniqueness constraint after reuse without compatibility planning.

- **2026-12-19 — PFC-030:** Render build and app startup reproduced Django RuntimeWarning `Model 'teams.teamprofile' was already registered`. Pinned [teams/models.py:765–1184](https://github.com/Diprobouthe/PFC/blob/145d74277a4db7b5d8b1cd3899ae52b56785476e/teams/models.py#L765-L1184) and [teams/models.py:1188–1605](https://github.com/Diprobouthe/PFC/blob/145d74277a4db7b5d8b1cd3899ae52b56785476e/teams/models.py#L1188-L1605) declare the class twice. Both map the same model/table; the later definition is the active exported model. The first provides an obsolete create-or-get Friendly Team helper; no calls found in repository. Preserve the active later definition, including read-only detection, without resurrecting obsolete creation, and remove only the shadowed class. Acceptance: one declaration, consistent registry and reverse relation, no migration, no warning, profile auto-creation and read-only detection regressions. No evidence of production data loss or rating corruption.

- **2026-12-19 — PFC-030 staged:** Draft [PR #132](https://github.com/Diprobouthe/PFC/pull/132) (`0fb54d6a2d63de2a151c278cd449a92d5a4fd1b0`) removes the shadowed first class and preserves the active class byte-for-byte; no schema or data changes. Django `check` passed with model registration RuntimeWarning promoted to error; `makemigrations --check --dry-run` found no changes. 35 targeted local tests (34 passed; PostgreSQL-only concurrency skipped), including four new canonical-model, reverse relation, profile creation/preservation, and read-only detection checks. Existing match-history PostgreSQL workflow extended with new tests. No merge or deploy; CI pending.

- **2026-12-19 — PFC-030 CI:** All 9 PR #132 workflows succeeded at `0fb54d6a2d63de2a151c278cd449a92d5a4fd1b0`, including Match history and live tracking PostgreSQL checks with four new TeamProfile regressions, VS, P4, CEP Final Four, Billboard and Community/CB gates. Full local `python manage.py test teams` ran 73 tests, all passed. No migration needed. Draft pending merge/deploy approval; production warning not yet verified removed.

- **2026-12-19 — PFC-030 deployment:** PR #132 squash-merged as `a976825871ae5e571dce0a328bae2b669597a755`; Render deployment `dep-dcjfqivavr4c73ctio4g` live at 21:57 UTC. Logs from deployment start through 21:58:32 UTC showed no duplicate-registration warning, error-level entries or HTTP 5xx. No schema change; no live data mutation test performed.

- **2026-12-20 — PFC-004 (partial) / PFC-031 staged:** [Draft PR #133](https://github.com/Diprobouthe/PFC/pull/133) (`bbf377297dfff19efc67c1b9bd038bf6180fcb29`). Removed unused full court payload from `billboard/api/defaults/` and replaced availability check with EXISTS. Automatic Home arrival hint deliberately unchanged pending decision; no new GPS transmission. Shared SQL active scoreboard selector, three-row Home preview plus exact count, 20-row public pages with category filters, updater name subquery, first-visible-page-only automatic refresh and recent-active partial index. 32 focused local Django tests passed (including 500 unrelated venues and 46 active scoreboards across 3 pages, SQL LIMIT assertions, and manual GPS regressions); PostgreSQL CI pending. No merge/deploy. PFC-004 remains open, PFC-031 staged.

- **2026-12-20 — PFC-004 (partial) / PFC-031 CI:** All 12 GitHub Actions pull-request workflows passed for `bbf377297dfff19efc67c1b9bd038bf6180fcb29`, including PWA/Home scale regressions on PostgreSQL, Match history/live tracking and migration checks, nearby discovery, Billboard/Friendly/Community, and VS/P4/CEP gates. No additional model migration changes detected locally. Draft pending merge/deploy approval; Home automatic arrival policy still unresolved. No production query-plan or latency validation yet.

- **2026-12-20 — PFC-004 complete patch staged:** User chose international arrival discovery via coarse position after explicit player opt-in. Updated [draft PR #133](https://github.com/Diprobouthe/PFC/pull/133) to `78e3ca65f545a7e9eefa0d6f007c350e5c5bb931`. Home config has fixed size, no embedded venue catalog; signed-in, CSRF-protected POST uses shared indexed geographic query (0.01-degree grid, rounding margin, bounded result of at most 200, no worldwide nearest fallback); exact position/accuracy remains on device until deliberate check-in. Opt-in is disabled by default, stored per player/browser, revocable even while already present; no automatic browser GPS permission prompt, no location persisted by application; standard session expiry middleware unchanged. In a truncated region, suppress incomplete suggestions and preserve manual check-in. Nearby Courts/Businesses retain shared discovery behavior; business test strengthened to 10,000 unrelated published partners, with response equality. All 56 focused local Django tests plus targeted strengthened business test passed; both arrival and nearby JS regressions passed. Existing Greek translations preserved; added two consent strings. No production changes; latest GitHub CI pending. Remaining global selector/expiry work is separate; no claim of universal constant database cost.

- **2026-12-20 — PFC-004/PFC-031 combined CI:** All 12 GitHub Actions pull-request workflows succeeded for `78e3ca65f545a7e9eefa0d6f007c350e5c5bb931`, including PostgreSQL Home scale and coarse arrival permission/CSRF gates, browser opt-in/revocation/precise-confirmation checks, and Nearby geo regression with 10,000 unrelated courts and 10,000 unrelated businesses. VS real-flow, CEP, P4, Friendly, Billboard, Community and migration drift checks green. Draft PR #133 pending user merge/deploy approval; no live data changes, no production latency measurements.

- **2026-12-20 — PFC-004/PFC-031 deployment:** PR #133 squash-merged as `5c7b090e24d3af001efee1fc245b46424219802d`. Render `dep-dcjgcms0916s73anqavg` live at 22:35:49 UTC on Dec 19 (00:35:49 local). Build log `Applying matches.0019_active_scoreboard_recent_index... OK`; no error-level entries in the initial 22:34:03–22:39:30 UTC window. User confirmed UI visible and requested compact arrival consent copy; retain disclosure/opt-in behavior while hiding long explanation behind an info control in the next patch. No production mutation or latency benchmark performed.

- **2026-12-20 — PFC-005 staged:** [Draft PR #134](https://github.com/Diprobouthe/PFC/pull/134) (`b5b9b7068436282a86befa1549733b85e4ac8d81`). Court directory page 12 with deterministic name/PK ordering and name/description search; group ratings Avg/Count and court counts only for page IDs, sliced one-cover prefetch preserving priority, intended half-star display, lazy cover images. Shared search/pagination with published-only business directory (50 rows, name/address); eligibility/virtual/legacy behavior unchanged. Synthetic 10,012-court fixture: same 12 cards and five directory queries as 12-row fixture; correct cover, reviews and empty cards; filtered links and private business isolation checked. 66 local Django tests plus arrival JS passed. Corrected pre-existing court detail test fixture to use arrival court-local date rather than UTC date; production presence logic unchanged. Home consent compact label and native info disclosure, original text and opt-in preserved; actual headless browser unavailable (missing Chromium binary), structural rendering tested. No schema or data changes, no merge/deploy. CI pending. Search may scan existing name/description or address text, counts/sort/deep offsets are not constant-time. PFC-006/007/008/009 remain open.

- **2026-12-20 — PFC-005 CI:** All 12 GitHub Actions pull-request workflows succeeded for `b5b9b7068436282a86befa1549733b85e4ac8d81`, including Nearby courts discovery with directory scale regressions, PWA navigation, match history/live tracking, Friendly, Billboard, Community, P4, CEP and VS real-flow gates. Draft PR #134 awaiting merge/deploy approval; no production changes or latency measurements.

- **2026-12-20 — PFC-005 deployment:** PR #134 squash merged as `e565dc24a40d57f15cc9523ec50c205a8fd379e6`; Render deploy `dep-dcjgl8c0916s73aonkfg` live at 22:53:50 UTC on Dec 19 (00:53:50 local). User confirmed functionality. No production latency benchmark.

- **2026-12-20 — PFC-008 staged:** User explicitly confirmed distributed single-tournament Poules across different venues/countries must remain supported. [Draft PR #135](https://github.com/Diprobouthe/PFC/pull/135) (`c0e5eb7c6c90e8b05b6c4b6dcec92b1f55a2d9af`). Existing Poule.courts is authoritative for Poule matches, TournamentCourt for non-Poule matches; empty pool waits rather than expanding to any other venue. No global fallback in individual/manual/batch activation or queue promotion; batch loads/locks only explicit pool IDs, recovery selects only courts with compatible waiting matches. Staff assignment view uses same scope and fixed existing form field mismatch. Existing lock/unique constraints and historical records retained; no schema migration. Read-only aggregate production audit: 1 active non-archived tournament, 0 active tournaments/groups without pool, 0 open matches without pool, 0 current assigned outside pool, 0 live tournament matches; 3 historical tournaments without pool untouched. 95 focused local tests passed including 11 new scope tests with Athens/Paris, 1,000 unrelated courts, missing group and tournament pool, manual, batch, queue, and staff form; 1 pre-existing StageForm Round Robin assertion failed in broader suite and independently reproduced on untouched `e565dc24`; separate issue, not altered. P4 gate now includes scope regression and PostgreSQL concurrent claims. CI pending; no merge/deploy.

- **2026-12-20 — PFC-008 CI diagnosis:** 12/13 workflows passed for `c0e5eb7c6c90e8b05b6c4b6dcec92b1f55a2d9af`, including explicit scope/PostgreSQL concurrent claim (P4), VS, CEP and Mêlée deadlock gates. Failed [PETA integration run](https://github.com/Diprobouthe/PFC/actions/runs/50553713398): 47/48 tests passed; `test_peta_twenty_players.PetaTwentyPlayerFiveRoundTwoEventTests.test_twenty_players_five_rounds_two_events` failed at first-event pair identity assertion, before match play. Existing `_generate_snake_draft_teams` sorts by rating only, with stable input order, while test expects `(-entry_rating, player_id)`. `MeleePlayer` has no default ordering; SQL can return ties in arbitrary order. Executed the actual extracted unchanged function from both clean main `e565dc24` and PR local tree, using the test rating cohorts and reversing only the equal-180 group: both reproduced exactly four different pairs vs expected; both pass with ascending input. This is a pre-existing nondeterministic tie-break, not a court allocation regression. Proposed explicit secondary key for certified PETA first draft, with adversarial input ordering regression; do not weaken the assertion or change rating math. No code change or merge/deploy in diagnosis. Full DB suite not yet rerun.

- **2026-12-20 — PFC-008 approved release:** User explicitly approved merge/deploy notwithstanding the diagnosed pre-existing PETA equal-rating tie-order failure. PR #135 squash merged as `77cd2d1dbb2ae14d683083e2e8ad06b6c323a53e`; Render deploy `dep-dcjhne5bedkc73fm0nf0` triggered at 00:05:12 UTC (02:05 local), build in progress. 12/13 CI workflows passed; no assertion suppressed, no Snake Draft or rating change, no schema migration. PETA tie-break and pre-existing StageForm Round Robin assertion remain separate open items. Live verification pending.

- **2026-12-20 — PFC-008 live:** Render confirmed deployment `dep-dcjhne5bedkc73fm0nf0` live, finished 00:06:56 UTC (02:06:56 Athens), commit `77cd2d1dbb2ae14d683083e2e8ad06b6c323a53e`.
- **2026-12-20 — PFC-007 Easy Creator staged:** [Draft PR #136](https://github.com/Diprobouthe/PFC/pull/136) (`48bbdda963aff33f337b3490776f8ac052e3603a`). Only unique virtual default on initial render; on-demand physical venue search using shared directory helper, at most 12 results/page, court counts limited to page IDs, direct selected-ID resolution. Preserves eligibility, vouchers, capacity and timezone; no schema or discoverability policy change. Search uses name/description/timezone, not structured city/country. 28 focused local Django tests passed, including 250 unrelated venues, pagination, direct resolution, ambiguous virtual, voucher and schedule tests; new JS syntax checked, live UI not yet tested. Other selectors (invites, billboard, practice) remain OPEN. CI pending; no merge/deploy.
- **2026-12-20 — PFC-007 Easy Creator release:** User approved merge/deploy. PR #136 squash merged as `4e0882c0cf85fd12ddfd1c7f5b79951d1d099fc0`; all 11 triggered PR workflows passed, including Simple Creator scheduling regression. Render deploy `dep-dcjoh4cs728c7393a5vg` triggered 07:49:37 UTC (09:49 Athens), build in progress. Other selectors remain open.
- **2026-12-20 — PFC-007 Easy Creator live:** Render confirmed `dep-dcjoh4cs728c7393a5vg` live at 07:51:30 UTC (09:51 Athens), commit `4e0882c0cf85fd12ddfd1c7f5b79951d1d099fc0`. Production GET `/simple/venues/` returned HTTP 200 and six eligible physical venues; nonmatching query returned an empty page with HTTP 200. No error-level Render logs found in initial post-live window. Browser UI and actual tournament creation not exercised in production. Remaining selectors open.

- **2026-12-20 — PFC-009 phase 1 staged:** Provider-neutral staging with stable source identity, validation and dry-run; separate operational and venue reward permissions, preserving legacy defaults. Catalogue-only rows excluded from audited play, GPS presence and venue reward paths. Python syntax checked, integrated CI pending. Publication, cross-source duplicate review, explicit activation/reward effective-date policy and remaining selector audit are still open. No real venue imported, no merge or deployment.
- **2026-12-20 — PFC-009 phase 1 approved release:** User approved merge/deploy. PR #137 squash merged `10e7883bfabca499ad92d883c94cf13547104b15`, all 17 triggered workflows passed on `0d3eebc57a9651b715b38b40c551aed09f3d5013`. Render deploy `dep-dcjp3elbedkc738dul80` started 08:28:42 UTC (10:28 Athens). Migration 0014 adds legacy-compatible enabled flags and isolated import staging model; no actual external records introduced. Publication, cross-source/legacy duplicate review, explicit activation workflow and scale test remain pending.
- **2026-12-20 — PFC-009 phase 1 live:** Render deployment `dep-dcjp3elbedkc738dul80` live at 08:30:19 UTC (10:30 Athens), exact commit `10e7883bfabca499ad92d883c94cf13547104b15`. Build logs confirmed `Applying courts.0014_import_boundary... OK`. Production GET `/simple/venues/?q=` returned HTTP 200 and same six eligible physical venues as pre-release. No error-level logs in initial post-live window. No real imports or production match/reward mutations performed. Publication and scale verification remain open.
