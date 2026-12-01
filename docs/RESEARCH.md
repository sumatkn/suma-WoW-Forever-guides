# Research and verification workflow (approved policy v0.2)

## Intake
Record game edition, live patch/build if available, faction, class/spec, level and skill ranges, goal, budget and user constraints. Distinguish required steps from optional improvements. Preserve decisions and alternatives.

## Primary research authority: Wowhead
Start with Wowhead for every relevant subject. Treat its database records, editorial guides and relevant player comments as the primary research resource. Prefer the Forever-specific edition or material explicitly shown to apply to the current Forever game. Record direct source URLs, guide sections, item/NPC/quest/spell IDs and comment permalinks or identifiers when available.

- Database: baseline names, stats, recipes, requirements, acquisition, prices and IDs.
- Editorial guides: progression methods, established strategies and mechanics; adapt and independently synthesize for our guide's objectives.
- Comments: practical locations, routes, spawn patterns, drop experiences, corrections and troubleshooting. Evaluate date, version, context, specificity, corroboration and contradictory reports; a comment is not automatically as reliable as a database fact.
- Respect source terms and copyright. Write original guide text, do not mirror or reproduce existing guides or bulk-copy databases, and link to the relevant original material.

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

Status is field-level where necessary. These are development metadata, not player-facing labels. An applicable, credible Wowhead record may establish reasonable confidence without requiring live-client confirmation of every ordinary fact. We do not require absolute certainty or two sources for every claim; assess significance and source quality.

## Publication policy: confidence through selection
Only publish claims meeting a reasonable standard of confidence (verified-live or corroborated under the criteria above). Keep provisional, disputed, unknown and planned-as-live claims out of published gameplay guidance, including optional recommendations, tables, charts and calculators. Do not substitute confidence badges, speculative alternatives, unknown acquisition listings or repeated unverified disclaimers for adequate research. If removing a claim leaves a required route incomplete or misleading, research further, replace it with a supported route, narrow the guide's scope or withhold publication.

Use direct, clear prose. Genuine estimates (craft counts, variable prices, drop rates), conditional recommendations, faction restrictions, prerequisites, relevant limitations and supported alternatives are useful gameplay information and should remain accurately identified. Do not turn estimates into guarantees or omit a material limitation in a way that misleads. Maintain a concise sources/credits section and last-checked date; link key references near content where useful. Store unresolved findings and rejected material in internal development records, not in the rendered guide.

## Procedure
1. Search Wowhead first for canonical items, recipes, NPCs, quests, zones, guides and relevant comments; record stable IDs and sources.
2. Verify acquisition, costs, binding, faction access, skill and level requirements, effects/duration/stacking, materials and crafting station. Use supplemental evidence as needed.
3. Validate skill-up bands and rank gates; distinguish base from effective fishing skill, minimum cast skill from no-escape thresholds. Distinguish fishing pools from open water and time-dependent catches.
4. Design route with explicit alternatives and dependencies. Check leveling ranges for gaps, rank caps, availability and prerequisite quests; estimate craft ranges rather than guarantee yellow/green gains.
5. Calculate currency in integer copper (1g=10000c; 1s=100c). Derive totals from rows, separate mandatory, optional, fees, consumables and reputation discounts. Check independent totals and units.
6. Apply class priorities as recommendations, not universal facts. Explain tradeoffs and alternate foods by activity.
7. Render only eligible records from canonical data; verify chart values, labels, totals and tables agree. Check that omitted records do not leave broken references, totals or incomplete routes.
8. Review on narrow and wide displays, offline with JS disabled for reading, keyboard, local persistence failures, reset, and version migration. Record tests and outstanding issues internally.
9. Publish with version, last checked date, sources and changelog. Re-audit affected records after confirmed patches.

## Release gate
No unsupported facts, recommendations, best-in-slot assertions or mandatory steps. No provisional optional material in published guides. Require sufficient route completeness and clear, supported conditions. A working HTML prototype is not proof of gameplay accuracy. Separate design review from data review.
