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
- Presentation: choose independent thematic layers in the owner-defined order faction, class, race, content (activity/objective/location heritage) from scope and subject, grounding visual/lore choices in Wowhead, Warcraft Wiki and Petopia Forever; adapt layout and section order to the request, apply reusable components only where relevant. Mage Fishing & Cooking is a guide-specific visual reference, not the default palette or format of other guides. Offline interactive HTML by default, with compact source references and Wowhead entity links, local tooltips activated by click, tap, Enter or Space and scoped evidence notes.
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

## Layered guide development

Apply this workflow to every guide, including revisions. The requested player outcome defines the scope. Keep one active section and one pass objective at a time. Cover the guide at the current level of detail before deepening any one section. Preserve completed work when resuming. A targeted correction can start at the affected pass.

### Working loop

1. Read the request, current artifact and action list. Write one sentence describing what the player will be able to do. List the sections in player order and identify the first gap that affects that outcome.
2. Choose one section. State the player decision, the change needed and a small observable check for this pass. Reuse the existing action list or copy the [pass checklist](GUIDE-CHECKLIST.md).
3. Make the change in the guide. Research only questions that could change this decision or are required for this pass. Use [research standards](RESEARCH.md). Record reusable evidence as a byproduct. Defer unrelated systems, other classes and broad audits.
4. Run the stated check and record a [section decision](#section-decisions) before advancing. Continue within the authorized scope without waiting between routine steps. If the owner requests one section, an assessment or a pause, stop at that boundary. A handoff sentence may name the next destination. Leave that destination untouched. Advance the pass only after accounting for every applicable section.
5. On interruption, leave a single concrete next action with the section, pass and check. At handoff, reconcile the tracker with the actual artifact. Never infer completion from a prior plan or a percentage.

### Section decisions

At the outset, name the active section, pass, reader decision and stopping point. Set a small check with an expected result. If an existing tracker already contains that information, use it. Keep a single active entry.

Before starting the next section, add a short dated or revision-specific record to that tracker. Include the starting conditions, expected and observed behavior, the consequential exception tested, evidence, remaining uncertainty and disposition. For Content, check all [nine questions](#content-acceptance) against the actual words the reader sees. Follow the default with optional inputs untouched, then change one important condition. Check a direct entry where applicable. Explain what the reader does, why, when to stop and where to go next. For other passes, test the applicable exit criterion below.

- Mark only the reviewed section and pass done when the record demonstrates its criterion. A written draft, link count, successful compilation or test of shared code cannot establish acceptance elsewhere. Record the limits of any simulation separately from browser inspection and live evidence.
- Keep incomplete work active, or record a blocker with its effect and the evidence needed to clear it. Continue independent work only within the requested scope. When the owner requested an assessment, give the disposition and outstanding questions before doing more work.
- Preserve useful drafts and prior evidence. Reopen affected cells when a change invalidates the evidence. Recheck saved choices by meaning when an existing task changes. Separate prior results from checks on the current artifact. Keep unrelated findings in the action list.
- A section decision does not certify release. Complete the [final review](QUALITY-REVIEW.md) on the exact release candidate.

### Keep Content focused

Before looking anything up, finish the sentence “If the answer changes, the player will …”. Verify what could change that action, its prerequisites or the fallback. Stop when the reader can act safely on the evidence. Assign deeper rules and calculations to Mechanics, field verification to Accuracy and comparative ranking to Optimization. Keep an essential unresolved step blocked.

Read the compiled default with optional inputs blank. Try the exception most likely to change the advice and check direct entry where relevant. When progress changes the recommendation, follow one goal from a fresh start through partial progress to completion. Check that the lesson and the planner agree on when to stop. A fixed target stays complete even if the player passes it. Explain when an automatic target advances. Keep existing regression tests. Expand them during Content only for a specific failure or risk introduced by the change. Record the reason for any expansion. Leave broad coverage to QA and retain the release review.

Keep one list of deferred findings per guide. For each, identify the affected decision, the pass that will resolve it and the check that will close it. Refer back to the entry instead of copying it across handoffs. When a recommendation changes, label the earlier guidance as superseded where a reader could mistake it for current advice. Link to the replacement and keep the original evidence.

Once all Content sections are accounted for, follow the whole route with optional fields blank. Then revisit transitions affected by a saved choice. Check names, prerequisites, competing recommendations, stop conditions and open blockers. Record the result before starting Mechanics. Reopen only decisions whose evidence no longer holds. Respect the agreed review boundary.

### Passes and exit criteria

| Pass | Work | Ready to move on when |
|---|---|---|
| 1. Foundation | Specify the reader, prior knowledge, outcome and default route. Map current content, gaps and dependencies in reading order. | Every requested outcome has a home. A reader can trace the proposed route from entry to completion without configuring optional tools. |
| 2. Content | Write one section at a time in player order. Apply the [content checks](#content-acceptance) to decisions and transitions. | The default route works in prose. Each applicable section passes a reader check and the [whole route has been reviewed](#keep-content-focused). Mark an unresolved essential step blocked, then continue independent work. |
| 3. Mechanics | Check the rules and calculations behind each decision. | Each material recommendation has a defensible rationale and its assumptions are recorded. |
| 4. Accuracy | Check edition, patch, ranks, eligibility, prices and sources as applicable. | Material claims have evidence, a supported fallback or an explicit blocker. |
| 5. Optimization | Compare realistic alternatives for the stated objective. | A practical default and the conditions that change it are clear. |
| 6. Presentation | Render and inspect hierarchy, navigation, interactions and readability. | The player can find and follow the instructions at desktop and mobile widths. |
| 7. QA | Exercise the rendered guide and check cross-section consistency. | Applicable tests have recorded results and failures have actionable entries. |
| 8. Final polish | Resolve defects and perform the [mandatory final review](QUALITY-REVIEW.md). | The exact final revision passes the release criteria and has a review record. |

### Content acceptance

**The player must be able to follow the recommended route without configuring a planner, scoring gear, interpreting a database or opening another guide.** Retain ordinary navigation and relevant level or character selection. Essential instructions belong on the route. A tool may tailor the advice or explain a tradeoff. Where a tool itself is the requested deliverable, show a usable starting example and explain the result.

For each instructional section, answer these questions in the course of the writing. Use the questions to review the section, without imposing a heading or repeated paragraph for each one.

| Check | What the reader should understand |
|---|---|
| Purpose | What will I accomplish? |
| Context | Why does this matter at this point? |
| Recommendation | What should I do first given the stated starting conditions? |
| Reasoning | Which benefit or tradeoff makes this the practical choice? |
| Prerequisites | What must I know, have, unlock or be able to reach before I start? |
| Execution | Where do I go, what do I do and in what order? |
| Alternatives | What specific condition changes the recommendation, and what do I do then? |
| Completion | How do I recognize success, or know when to stop investing? |
| Transition | What do I do next, and when? |

Read the section once using only the stated starting conditions. Record the action a new reader can take, the reason and the next step in the existing tracker. Try the most consequential exception if there is one. If the text amounts to “compare these choices,” supplies a label with no explanation or depends on an optional field, fix that gap before marking the section done. For reference sections, check that the player can identify when to consult them, interpret the result and return to the route.

Apply [content voice](GUIDE-STANDARD.md#content-voice) throughout. Explain optional tools beside their first use. State what decision the tool helps with, what inputs mean, what happens if they are blank, how to interpret the result and what it cannot infer. Put the written default before customization. Keep saved preferences and automatic suggestions distinguishable from that default.

Make a small supporting change when needed to teach the current step. Track unrelated features and deeper comparisons for the appropriate pass. A pass can move forward around a blocked section, but the block stays visible until resolved. Neither a successful build nor a working calculator establishes that the instructions are usable.

### When to stop researching

Ask whether the missing fact can change the next player action, invalidate a required step or materially change a result. If it can, check the narrowest relevant source or test. If the question remains open, use a supported alternative or mark the affected decision blocked. Continue independent work. If it cannot, capture the question with a reason to revisit it and move on.

Keep provisional claims visibly labeled in working notes. Only publish uncertainties allowed by the research policy. Never make a required step or total depend on an unverified value. A blocked section stays open across passes. A release blocker prevents release, even when other sections advance.

For example, a Rogue guide can explain when to spend Energy without first resolving every dodge coefficient. A profession guide cannot count an unidentified vendor recipe as its only route through a required skill range. Provide a verified alternative or flag that step as blocked.

### Revisions and delivery

If later evidence changes a decision, reopen the affected section and dependent calculations, instructions and tests. Preserve independent results. Repeat relevant checks after corrections and rerun final review on the actual delivery artifact. The procedure below defines obligations across the passes. Its research and comparison steps recur within sections. The eight passes do not require eight separate reports or releases.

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
