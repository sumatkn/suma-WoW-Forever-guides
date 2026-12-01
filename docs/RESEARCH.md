# Research and verification workflow (approved policy v0.2)

## Location research standard
For location-dependent claims, research exact NPC/source identity, zone, subzone, landmarks, fixed coordinates or actual spawn ranges/distribution/routes, and relevant access conditions. Wowhead Forever records, maps and relevant comments are primary. Broad zone guidance requires a supported practical rationale; lack of space or convenience is not a reason to stop researching. Do not invent point coordinates for distributed or roaming resources. Research a practical starting area, landmark or representative starting coordinate and associated search direction/range. A representative central coordinate may be derived from substantiated distribution data and must be labeled approximate, with the method and evidence retained; it is not a verified spawn point. Use a supported starting area if no defensible coordinate exists. Store evidence and precision limits with the acquisition record; use the most specific supported location, and resolve missing necessary steps before publication. UI brevity is achieved through interactive location previews, not omission of available facts.

## Intake
Record game edition, live patch/build if available, faction, class/spec, level and skill ranges, goal, budget and user constraints. Distinguish required steps from optional improvements. Preserve decisions and alternatives. Resolve unspecified parameters using [production defaults](PRODUCTION.md), and evaluate efficiency using the actual guide category rather than assuming a universal metric. Ask only when an essential decision cannot be handled with conditional routes or a reasonable default.

## Primary research authority: Wowhead
Start with Wowhead for every relevant subject. Treat its database records, editorial guides and relevant player comments as the primary research resource. Prefer the Forever-specific edition or material explicitly shown to apply to the current Forever game. Record direct source URLs, guide sections, item/NPC/quest/spell IDs and comment permalinks or identifiers when available.

- Database: baseline names, stats, recipes, requirements, acquisition, prices and IDs.
- Editorial guides: progression methods, established strategies and mechanics; adapt and independently synthesize for our guide's objectives.
- Comments: practical locations, routes, spawn patterns, drop experiences, corrections and troubleshooting. Evaluate date, version, context, specificity, corroboration and contradictory reports; a comment is not automatically as reliable as a database fact.
- Respect source terms and copyright. Write original guide text, do not mirror or reproduce existing guides or bulk-copy databases, and link to the relevant original material.

## Additional authoritative domains
Owner-designated authoritative thematic, color and lore references are Wowhead Forever (https://www.wowhead.com/forever), Warcraft Wiki (https://warcraft.wiki.gg), and Petopia Forever (https://www.wow-petopia.com/forever/), used according to relevant expertise. Wowhead remains primary for general gameplay; Wowhead and Petopia are co-primary for Hunter pet information. Warcraft Wiki is authoritative for lore, culture, heraldry, class identity and historical visual context; Petopia is authoritative for Hunter pet families, appearance, tameability and related creature information, with Forever/live applicability verified. Do not assume every fact from any source is correct, current or permitted for asset redistribution.
For Hunter pets research Wowhead Forever (https://www.wowhead.com/forever/hunter-pets) and Petopia Forever together as primary references for family, abilities/ranks, attack speed, appearance, tameability, levels, locations, rare/special variants and training. Petopia's Forever home page notes some information was obtained in beta and is being updated; verify current live applicability and resolve material conflicts using the existing evidence policy. Its authority does not mean beta values are guaranteed live. For visual identity research relevant Wowhead appearances, Warcraft Wiki lore/heraldry/class colors and Petopia creature appearances when pertinent, retaining edition/era and evidence. Theme-inspired original palettes are design choices, not official RGB values unless supported. These source roles are owner-approved; no change to the underlying confidence/publication rules.

## Supplementary sources and conflict resolution
Use official Blizzard patch notes and announcements, direct live-client evidence, other Forever-specific databases, and relevant community resources when Wowhead is incomplete, stale or ambiguous. Original Classic or other editions are research leads only until applicability to Forever is established. Do not infer Forever mechanics merely from a familiar item name. Official deployed changes and reproducible current live observations take precedence over stale or incompatible reference material. Distinguish announced changes from deployed ones. If Wowhead is unavailable, use sufficiently reliable supplementary evidence or omit the claim; never invent a source or imply a Wowhead check occurred.

Each material claim needs a source record: ID, URL or local evidence path, title, publisher, edition, observed/published date if known, checked date, build if known, relevant brief excerpt/observation, and affected fields. Preserve source limitations and conflicts internally. Never fabricate missing URLs, IDs or dates.

## Internal evidence classification
- verified-live: direct current evidence or strong authoritative evidence applicable to the live build.
- corroborated: credible evidence establishes reasonable confidence in Forever applicability; live observation unavailable.
- provisional: plausible single weak source or inherited claim needing validation.
- disputed: evidence conflicts; document both.
- planned: announced but not confirmed live.
- unknown: missing evidence; use null rather than invented values.

Status is field-level where necessary. These are development metadata, not general player-facing labels. A selected, narrowly scoped evidence note may be shown on an otherwise eligible entry, without exposing internal status codes. An applicable, credible Wowhead record may establish reasonable confidence without requiring live-client confirmation of every ordinary fact. We do not require absolute certainty or two sources for every claim; assess significance and source quality.

## Publication policy: confidence through selection
Publish claims meeting a reasonable standard of confidence (verified-live or corroborated under the criteria above). As a narrow exception, an otherwise supported, useful entry may carry an amber exclamation-point evidence note explaining a specific non-blocking uncertainty, such as a conflicting reported drop rate or an incompletely established optional acquisition detail. Do not assert the uncertain value as fact, use it in calculations, or rely on it for mandatory progression. A credible source must support the underlying entry and the note must accurately explain the evidence; link the relevant source when available. Unsupported speculative entries, unresolved mandatory mechanics and planned-as-live claims remain excluded. If removing a claim leaves a required route incomplete or misleading, research further, replace it with a supported route, narrow the guide's scope or withhold publication.

Use direct, clear prose. Genuine estimates (craft counts, variable prices, drop rates), conditional recommendations, faction restrictions, prerequisites, relevant limitations and supported alternatives are useful gameplay information and should remain accurately identified. Do not turn estimates into guarantees or omit a material limitation in a way that misleads. Maintain a concise sources/credits section and last-checked date; link key references near content where useful. Store unresolved findings and rejected material in internal development records, except the deliberately selected, non-blocking evidence notes described above. Essential gameplay restrictions remain visible in the main guide.

## Procedure
1. Search Wowhead first for canonical items, recipes, NPCs, quests, zones, guides and relevant comments; record stable IDs and sources.
2. Verify acquisition, costs, binding, faction access, skill and level requirements, effects/duration/stacking, materials and crafting station. Use supplemental evidence as needed.
3. Validate skill-up bands and rank gates; distinguish base from effective fishing skill, minimum cast skill from no-escape thresholds. Distinguish fishing pools from open water and time-dependent catches.
4. Design route with explicit alternatives and dependencies. Check leveling ranges for gaps, rank caps, availability and prerequisite quests; estimate craft ranges rather than guarantee yellow/green gains.
5. Calculate currency in integer copper (1g=10000c; 1s=100c). Research actual vendor purchase price, package quantity, reputation faction, eligible tiers, discount rules and rounding for current Forever; do not assume Classic or universal discount rules. Use gold coin tooltips and derive vendor-only totals from rows, separating mandatory, optional and fixed fees. Do not use AH price estimates by default. Unpriced materials are not zero-cost. Check totals and units; see [PRICING.md](PRICING.md).
6. Apply class priorities as recommendations, not universal facts. Explain tradeoffs and alternate foods by activity.
7. Render only eligible records from canonical data; verify chart values, labels, totals and tables agree. Check that omitted records do not leave broken references, totals or incomplete routes.
8. Review on narrow and wide displays, offline with JS disabled for reading, keyboard, local persistence failures, reset, and version migration. Record tests and outstanding issues internally.
9. Publish with version, last checked date, sources and changelog. Re-audit affected records after confirmed patches.

## Release gate
After data and rendered-artifact verification, perform the mandatory critical evaluation and correction loop in [QUALITY-REVIEW.md](QUALITY-REVIEW.md). Reverify any corrections before reassessing the final candidate; do not publish unresolved material defects or claim unperformed checks.
No unsupported facts, recommendations, best-in-slot assertions or mandatory steps. No speculative optional entries; allow narrowly scoped evidence notes on supported optional or non-blocking details. Validate note relevance, source and impact. Require sufficient route completeness and clear, supported conditions. A working HTML prototype is not proof of gameplay accuracy. Separate design review from data review.
