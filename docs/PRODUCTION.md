# Guide production contract (operational defaults proposed)
Date: 2026-12-01

## Target user experience
A request as short as "Make the most efficient Mining leveling guide for the Alliance" should produce a researched, useful, themed, interactive HTML guide without the owner repeating project-wide instructions. This is an authoring-agent workflow plus a deterministic renderer, not a claim that a static site can itself perform research. Follow AGENTS.md and existing project standards.

## Request resolution
Record request text, guide type, scope, objective, constraints, selected components, assumptions, live data version/check date, guide ID and revision in a manifest (exact schema pending implementation). Respect explicit overrides and relevant existing guide preferences; do not apply unrelated character preferences globally.

Proposed defaults:
- Edition: current confirmed live WoW: Forever. Only Forever-applicable data is authoritative. Verify cap and rules rather than assume Classic 1–300. Use Classic only for genuinely missing Forever fields as a clearly marked non-authoritative fallback with an amber ! evidence note, source and nuance. Follow RESEARCH.md; no silently imported values or definitive calculations/mandatory guarantees from unconfirmed fallback.
- Range: minimum starting skill/level through applicable current cap for leveling requests, unless specified. Clearly state range.
- Audience: both factions if unspecified; neutral shell and separately labeled faction-specific routes where needed. No class/race restriction unless requested or intrinsically required by the subject.
- Character access: do not assume maximum character level, epic mount, flight paths, high-level assistance, large bankroll or existing materials. State actual level/rank/zone/mob/travel gates; offer accessible alternatives or defer high-risk stages until feasible. Primary routes can have stated access requirements.
- Efficiency: minimize practical time and effort toward objective; use available evidence, then consider reliability, travel, cost and access. For crafting, prefer economical reliable material/skill-up routes unless speed explicitly overrides cost. Avoid unnecessary expenditures, but no invented budget cap; separate mandatory spend from optional purchases. Auction House shortcut is optional unless the request explicitly permits a purchase-dependent route.
- Prices: verified vendor purchase prices displayed in minimal gold coin tooltips listing applicable reputation standings and their corresponding purchase prices; separate verified trainer/other fixed fees. Do not publish Auction House or realm-market price estimates by default. List quantities and acquisition sources for non-vendor materials; optional player-entered prices only on explicit request, never persisted as canonical facts. Vendor-only totals must be labeled and exclude unpriced materials. See [PRICING.md](PRICING.md).
- Presentation: choose independent thematic layers in the owner-defined order faction, class, race, content (activity/objective/location heritage) from scope and subject, grounding visual/lore choices in Wowhead, Warcraft Wiki and Petopia Forever; adapt layout and section order to the request, apply reusable components only where relevant. Mage Fishing & Cooking is a guide-specific visual reference, not the default palette or format of other guides. Offline interactive HTML by default, with compact source references and Wowhead entity links, local hover/tap tooltips and scoped evidence notes.
- Ask only if a consequential essential detail cannot be resolved with a reasonable default, clearly stated assumption, or conditional route. Do not ask the player to supply routine research data.

## Optimization rubric
| Category | Objective and tradeoffs |
|---|---|
| Gathering | Skill-up potential, accessible node density/routes, competition, travel, level safety, trainer gates, optional processing/smelting if confirmed |
| Crafting | Skill-up probabilities/thresholds, material availability, cost, vendor/trainer access, output value, optional faster purchase routes |
| Character leveling | XP/time, quest density, travel, downtime, prerequisites, level/class/faction restrictions |
| Reputation | Reputation/time, costs, repeatability, caps and prerequisites |
| Gold farming | Net yield/time, consistency, competition, cost, market demand and restrictions |
| Equipment | Performance for stated use, acquisition effort, cost, class/spec/level eligibility |
| Quests/zone | Route consolidation, prerequisite sequencing, accessibility and rewards |

Compare credible candidate routes. Explain the primary recommendation and conditional alternatives. Where timing, spawn rates, yield or prices lack sufficient measured evidence, use a qualitative comparison or transparent estimate with assumptions, not invented precision or universal optimality. Do not make the primary route depend on unsupported claims. Separate self-gathered quantities from purchases and avoid double counting resources.

## Production procedure
1. Resolve request and check for existing related guides/canonical data; define objective and scope.
2. Research current game with Wowhead first; record exact evidence and update only relevant canonical records, resolving contradictions and live applicability.
3. Compare plausible routes against rubric. Choose a practical primary route, document rationale, and provide alternatives for cost/access/competition as warranted.
4. Plan progression gates and dependencies; calculate totals and material lists from data. Verify all routes including faction access, class/race restrictions and current cap.
5. Compose content using standard sections and conditional components. Generate visual theme, item/entity links and local tooltips, relevant evidence notes, meaningful charts and persistent checklists. Use compact table/text equivalents for charts. Avoid redundant or empty sections.
6. Render standalone responsive HTML; validate source coverage, calculations, completeness, interactions, keyboard/touch, print and offline behavior. Verify no unsupported claims, broken IDs or incorrect editions.
7. Conduct the mandatory post-verification critical quality review of the actual rendered release candidate against the original request and the criteria in [QUALITY-REVIEW.md](QUALITY-REVIEW.md). Correct errors, scope gaps, inconsistencies and other material deficiencies; regenerate, reverify and repeat the quality review until acceptable for publication. Keep a review record tied to the final artifact revision. Unresolved blockers prevent a publication-ready designation.
8. Deliver downloadable HTML, with concise summary of scope, meaningful assumptions, and actual limitations. Where repository workflow is authorized, preserve source, evidence, generated output, validation record and changelog in a reviewable branch; do not merge or deploy without approval. A blocked or incomplete guide is a clearly identified draft, not a production release.

## Component selection
Digital-first: follow COMPONENTS.md section 9, attaching specific location/acquisition records to all relevant references, preferably exposing rich details through accessible local previews. Research precision is not limited by visible table space; keep the main action and essential requirements visible. Preserve the approved shopping-row source fields.
Follow [COMPONENTS.md](COMPONENTS.md) for approved component rules, including two-section shopping lists with per-row acquisition details, deduplication and proportional skill charts. Select relevant components without forcing a fixed guide structure.
All guides: header/scope/version, quick reference, navigation where useful, structured actionable content, source links and revision history.
Progression: chronological table, skill/level ranges, gates, alternative routes; skill difficulty chart if relevant.
Gathering: resource/node thresholds and zone routes, trainer/rank reference, required/optional tools and purchases, material retain/sell reference if useful. Include a route map/diagram only with defensible location data and permitted assets; otherwise use clear textual routes/zone tables.
Crafting: recipe threshold chart, materials and vendor shopping lists, expected craft counts and cost calculator where useful, binding and station requirements.
Character/quests: ordered objectives, prerequisite chains, travel, checklists.
Equipment/class: stat comparisons, requirements, sources and role-specific recommendations; talent data only if verified.
Farming/reputation: route comparison, repeatability, prerequisites, yield ranges only if supported.
Do not force charts or shopping lists for guide types without meaningful data or purchases; omit irrelevant sections. Interactions must degrade gracefully offline.

## Acceptance scenarios
### A — Mage Fishing & Cooking (first reference implementation)
Rebuild historical Mage guide using independently audited Forever data. Include coordinated progression, class buff foods, skill charts, vendor shopping totals, equipment, rank quests, fishing bonuses/calculator, Fish Bowl retention preference if verified, tooltip previews and appropriate faction/class/subject theme. Validate actual scope and preserve original draft. Historical claims are not automatically accepted.

### B — Alliance Mining (generalization test)
Input only: "Make the most efficient Mining leveling guide for the Alliance."
Expected without routine follow-up:
- Verify current live cap, rank training, node/smelting requirements and any Forever changes; no assumption of cap 300.
- Compare gathering routes and any supported smelting shortcuts; primary practical route with explicit access requirements and alternatives for competition, character level or cost.
- Alliance-accessible trainers/vendors with locations and verified coordinates where available; clear zone-by-skill progression, nodes and expected skill difficulty; practical loop descriptions and maps only if supported.
- Required tools, rank fees, optional material purchases, relevant ore quantities/estimates and derived vendor-only totals with coin tooltips and applicable reputation discounts. Gathering-only route need not buy ore; separate optional purchase-dependent route by quantity without AH prices unless explicitly requested.
- Appropriate Alliance + mining/artisan theme, no arbitrary class/race, semantic skill colors, links, offline tooltips and selected evidence notes.
- Deliver a validated self-contained HTML guide and repository artifacts when authorized. No copied Fishing/Cooking-specific sections, fabricated times, invented routes, inaccessible mandatory trainers, or silent Classic assumptions.

### C — Overrides
A request for cheapest rather than fastest, low character level, specific race/class, or no Auction House must adjust the route and actual eligibility as well as its presentation. No faction-only recoloring of unchanged content. Same canonical facts reused.

## Definition of done
The post-verification critical review and correction loop in [QUALITY-REVIEW.md](QUALITY-REVIEW.md) must pass on the exact final release candidate. Technical validation alone is insufficient. A material unresolved defect blocks publication; a draft may be supplied with an honest limitation. 

The guide is useful without revisiting the prompt: clear primary recommendation and scope, actionable complete progression where applicable, meaningful alternatives, derived consistent shopping totals, charts only from supported data, theme correct, tooltips and interactions tested, references current and traceable, standalone file opens offline, no unsupported claims or hidden essential restrictions. Retain evidence internally and selected non-blocking notes in the guide. Owner can download the artifact and inspect the repo changes. No automatic merge, release or deployment implied.
