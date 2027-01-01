# Pétanque technology landscape — PFC comparison register

**Version:** 1.0  
**Review:** 2027-01-01  
**Status:** Evidence-linked, non-exhaustive baseline; not a benchmark, certification, or proof of world leadership.

## Retrieval and maintenance

Read this register BEFORE any international PFC/PetA comparison, competitor search, positioning claim, or supposed discovery of a new competing product. Start with the existing records, refresh the PFC documentation, then investigate changes and genuinely new candidates; do not restart from generic search results. Compare equivalent workflows and evidence, not feature counts or brand language.

Evidence levels (apply per capability, not to an entire product):
- **O** — observed operational workflow or independently corroborated deployment/use (record precisely what was observed).
- **I** — implementation evidence (source code, tests, release artifact; deployment still separate).
- **D** — detailed operational documentation, public app listing or accessible product entry point; no end-to-end testing implied.
- **C** — vendor claim, roadmap, promotional page or self-reported metric; not verified implementation.
- **U** — unknown, inaccessible, or not investigated. Never translate U into absence.
- **G** — gated/pilot status; state scope separately.

Date each review, distinguish retrieval date from source age, and preserve superseded observations. A failed fetch is not proof of absence. Do not equate catalogue entries labelled shipped with live usage, nor assume a logo denotes a customer/partnership. Apply identical standards to PFC. Recheck a material claim against current primary evidence before public use. No global-first/only/best claim from this register alone.

## PFC baseline: public sources

- [Public documentation](https://www.pfc.events/docs/en/) ([Greek](https://www.pfc.events/docs/el/)).
- [Documentation source](https://github.com/Diprobouthe/PFC/blob/main/pfc_core/public_docs_content.json), inspected 2027-01-01, blob `accede49b4c39a20a9f87bb977b31a93b529193c`. This is the primary content, not the supplemental llms.txt representation.
- [Editorial/verification policy](https://github.com/Diprobouthe/PFC/blob/main/docs/PUBLIC_DOCUMENTATION.md) and [repository guidance](https://github.com/Diprobouthe/PFC/blob/main/AGENTS.md). Follow their availability and release distinctions.
- PFC aims to increase physical activity, social contact and cross-generational participation; technology is a means, not the end. The operational decentralization is social/organizational, not a distributed infrastructure.

| Dimension | PFC baseline / distinguishing workflow | Evidence |
|---|---|---|
| Player-led tournaments | Supported automated scenarios: self-registration, attendance, team generation, pairing/courts, results confirmed by participants, progression; organizer is free to play. Snake Draft / Random Super Mêlée support changing partners and minimize repeats as feasible. | D [organization](https://www.pfc.events/docs/en/organization/) |
| Competition and casual play | Persistent player records, friendly matches with opposing-side validation, live scoreboard, supported simultaneous shot tracking, venue pools and tournament check-in. VS final sheet with authorized confirmations, PDF and automatic archival; confirm release status for recent flows. | D [tournaments](https://www.pfc.events/docs/en/tournaments/) and repository docs |
| Player identity and next action | Smart selects a task from sporting state rather than a menu; scoped QR delegation lets a helper act for another player in supported flows, including without that player's smartphone. A physical card is not general account or Wallet authority. | D/I [Smart](https://www.pfc.events/docs/en/smart/); [router](https://github.com/Diprobouthe/PFC/blob/main/pfc_core/smart_router.py), [QR authorization](https://github.com/Diprobouthe/PFC/blob/main/pfc_core/qr_action_auth.py) inspected 2027-01-01 |
| Sporting history and coaching | Dynamic rating, separate certifying-entity ratings, longitudinal match and practice data; shooting/pointing, in-game tracking, structured PDF AI Coach dossier for a coach or AI reader. It is not necessarily a live autonomous AI coach. | D [ratings](https://www.pfc.events/docs/en/ratings/), [training](https://www.pfc.events/docs/en/training/) |
| Physical-world coordination | Courts catalogue distinct from enabled operational venues; presence, intention to visit, nearby games, discovery and optional preference matching. Virtual courts do not establish physical reward eligibility. | D [courts](https://www.pfc.events/docs/en/courts/), [Smart](https://www.pfc.events/docs/en/smart/) |
| Community economy | Eligible verified real-world activity earns Community Benefits (CB); Wallet, Treasury, authorized sporting budgets, QR coupon redemption and partner offers. In Greece CB activate discounts; goods/services paid directly in euros to merchant. Distinguish from payment processing, cash, a conventional shop or loyalty tied to purchases. | D/G [community](https://www.pfc.events/docs/en/community/); eligibility/configuration varies |
| Attendance commitment and referral | Documented optional refundable participation guarantee (distinct from entry fee); eligible referral rewards; verify rollout and terms before asserting availability. | D/G repository docs |
| Local businesses | Partner directory, messaging, coupon reservations, owner/staff roles, optional pilot business presence, qualitative reports; structured reviews and feedback learning are separately gated. | D/G repository docs and [community](https://www.pfc.events/docs/en/community/) |
| Inclusion and AI ecosystem | Physical card assisted workflows; reported KAPI trial is not an outcome study. Specialist assistants petA UMP/GPT/LAW; OpenAI and Manus assisted development; no formal partnership implied. Erebus and Antivaro are complementary organizational/research methods, not automatically embedded agents in PFC. | D [inclusion](https://www.pfc.events/docs/en/inclusion/), [AI](https://www.pfc.events/docs/en/ai/), [Erebus charter](../CHARTER.md), [Antivaro method](ANTIVARO_METHOD.md) |

Public PFC documentation and some implementation files were examined; no new end-to-end production test, adoption census or independent outcome study was performed in this review.

## Competitor register

All entries last reviewed 2027-01-01 unless otherwise stated. URLs are canonical source pointers; the evidence labels refer only to material examined.

| ID / product | Primary source and evidence | Overlap, differentiators, outstanding checks |
|---|---|---|
| PL — Petanque Life | [Platform](https://www.petanque.life/), [applications](https://www.petanque.life/apps), [player guide](https://www.petanque.life/docs/guides/player), [commercial features](https://www.petanque.life/features/11-commercial-marketplace/). C/D, inconsistent release signals, U for production equivalence. Indexed snapshots roughly 4–5 months old. | Ambitious federation/club SaaS with licences, financial administration, rankings, competitions, training and marketplace. Detailed claims deserve review; no equivalent end-to-end operational demonstration established here. Four app listings are marked Coming soon in the retrieved snapshot, notwithstanding the page's production wording and catalogue shipped labels. See dedicated record below. |
| PM-COM — Petanque Manager | [FAQ](https://www.petanque-manager.com/en/faq/), [product](https://www.petanque-manager.com/fr/). D, recent crawl; vendor-published user feedback. | Web tournament generation, numerous formats, courts/byes, live score, rankings, prize distribution, PDFs and organizer accounts open to individuals. Do NOT assert PFC alone supports player-created tournaments or automatic draws. Compare participant validation, cross-session identity, delegated actions and real-world reward integration. |
| P360 — Pétanque 360 | [Detailed manual](https://petanque360.fr/docs.php?lang=fr), crawled on review day. D. | Substantial coaching, per-shot statistics, drills, Academy, match and tournament tools, club/season management, data exchange. Specific coach dashboard accepts player-generated JSON packs manually sent and imported; do not infer all workflows are offline or lack synchronization. Compare automatic longitudinal PFC dossier and integrated participant/community workflows. No end-to-end test. |
| SPORT — SPORT Software | [Pétanque Tournament Manager](https://sport-software.de/en/petanque). D; vendor availability claims. | Windows/Android, multi-discipline scheduling, major formats including Super Mêlée, export and entry fees. Strong specialized tournament comparator; reward-linked community integration U. |
| TOURNA — TournaManager | [Pétanque workflow](https://tournamanager.com/en/petanque-tournament). D. | Automated pools, A–D consolation brackets, court assignment, smartphone score entry, public QR progress, displays. Public viewing QR is not evidence of action-scoped delegation. |
| EPT — ePetanque | [About](https://epetanque.com/about). D. | Worldwide club directory, internet tournaments, registration and live follow-up, balanced/random team formation for training. Community economy and delegated QR U. |
| PW — Petanque World | [Public portal](https://www.petanque-world.com/). D, publicly visible club entries. | Worldwide directory, players/community interaction, event publication, media. Do not treat listing or registration as equivalent to coordinated live presence, verified activity and incentives. |
| BOULAPP — Boulapp | [Vendor](https://boulapp.com/), [club entry point](https://petanque-club.fr/). C/D; mobile app described as forthcoming in snapshot. | Club sites, membership, bookings, accounts, tournaments, shop/bar and AI-assisted minutes/documents. Strong adjacency for club administration; web entry point exists, financial/mobile production scope not established. French CB means carte bancaire, not PFC Community Benefits. |
| PM-APP — Pétanque Manager desktop | [Product](https://www.petanquemanager.app/). D, download/trial advertised. | Offline desktop tournament software focused on Mêlée; a different domain from PM-COM. Identity/relationship unresolved; avoid merging same-name products without evidence. |
| FFPJP-GC — Gestion Concours | [Software](https://www.ffpjp-gestion-concours.com/), [departmental committee install instructions](https://www.ffpjp-cd17.com/installation-et-mise-a-jour), [another committee's version notice](https://www.petanque-aveyron.fr/Installation-Gestion-concours_a1618.html). D + third-party institutional corroboration of distribution. | Established federation competition administration; relevant formal-event comparator, not evidence that PFC replaces federation licensing. |
| GP — Gestion_Pétanque | [Product](https://www.gestion-petanque.fr/). D/C. | Complementary FFPJP software for match paperwork, results, licence administration and indemnities. |
| LIGA — Ligaspel / Tanca League | [Boulebar league](https://www.boulebarstore.se/pages/tanca-league). O limited to public league announcement and registration link; software workflows U. | Actual league relationship is evidenced by venue's publication, which also advertises bar benefits to participants. Do not claim nobody else links boule and local commercial perks. Compare a league-specific discount with activity-earned, portable internal privileges across participating businesses. |
| FITO — Fitofan | [Vendor](https://fitofan.org/). C/D. | Broader multi-sport administration, rankings, bookings/events, judging, payments and AI assistant. Pétanque-specific live use U; not direct evidence of equivalent PetA ecosystem. |
| COCH — Cochonnet | [Product](https://www.cochonnet.app/), [App Store](https://apps.apple.com/gr/app/petanque-measure-cochonnet/id6747945506), [independent hands-on review](https://www.igen.fr/app-store/2025/07/petanque-une-nouvelle-app-iphone-met-fin-aux-debats-autour-du-cochonnet-150921). D/O limited to reviewer's tested measurement. | AI-assisted measurement from imagery, score/history; distinct specialized purpose. Recognize actual AI innovation outside PFC. |
| WATCH — Other candidates | Pétanque+ (identity and product evidence not resolved), petanquemanager.fr (inaccessible on review; relationship to P360 not proven). U. | Keep these as investigation leads, not verified products or necessarily separate competitors. |

### PL — persistent correction

Earlier comparative work (June 2026) identified the gap between the extensive Petanque Life catalogue and evidence of actual usage. A prior review reported the site `https://web.petanque.life/` displayed no active sites; that historical observation is a recovered report, not independently reverified today. On 2027-01-01 that URL could not be opened using the search tool, so current live tenant count is unknown. The applications page currently retrieved from the index shows each of Player App, Admin App, Operator Console and CMS/Federation Sites as Coming soon. The source itself was crawled months earlier. Record the inconsistency but do not claim the product is nonexistent, inactive, fraudulent or incapable.

The commercial catalogue describes equipment retail/resale, payments and related shop operations, including entries marked Shipped. PFC's Community Benefits model has a different mechanism: qualifying participation earns internal benefits which activate privileges with businesses, alongside sporting event budgets and community contributions. The presence of a marketplace in each product is not proof of functional equivalence. Check for any new participation-based benefits in Petanque Life before repeating this differentiation.

Do not count promotional feature totals, number of supported languages, displayed logos or screenshots as verified deployed workflows, paying clients, or proof of superiority. Equally do not claim that PFC outperforms its licensing or corporate administration capabilities without actual comparative tests. Recheck public tenant sites, app-store listings, independently verifiable user activity, release dates and a comparable workflow if access is authorized. Preserve historical findings rather than rediscovering them as new.

## Working comparative conclusion (2027-01-01)

Known alternatives overlap in individual dimensions and can be better suited to specific tasks. The combination of player-led competition, contextual routing, delegated physical QR participation, persistent sporting evidence, participation-linked community benefits and local commerce is the substantive PFC differentiator to test. No reviewed comparator has yet been confirmed to implement that entire combination in equivalent workflows. This is a bounded finding, not evidence of worldwide uniqueness; the sample is non-exhaustive, evidence levels vary, and rollout varies.

The wider PetA/Erebus/Antivaro ecosystem is a separate comparison unit. Do not infer organizational or scientific performance from the PFC codebase. To support a public claim, compare public, observable organizational tools, historical knowledge handling, governance and actual uses; distinguish established artifacts from experimental methods. A defensible provisional description is that PFC/PetA has an internationally interesting, distinctive approach to social sport and AI-supported organization, not a measured world ranking.

## Next review checklist

1. Reload this register and the PFC primary docs; record current revision and compare deltas.
2. Prioritize PL and P360, then the other existing entries; resolve lookalike names by domain and developer identity.
3. For each changed feature record URL, retrieval/source dates, evidence level, explicit availability/gating, and a comparable workflow. Use actual testing or independent deployment evidence when authorized; never infer missing features from silence.
4. Only then add genuinely new candidates, including relevant non-English sources. Preserve previous observations and supersession with dates; update this file and index instead of losing the record.
5. For a public claim, state the comparison scope and uncertainties, and separate software capabilities from measured impact, adoption and broader ecosystem.
