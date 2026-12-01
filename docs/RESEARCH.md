# Research and verification workflow (proposal)

## Intake
Record game edition, live patch/build if available, faction, class/spec, level and skill ranges, goal, budget and user constraints. Distinguish required steps from optional improvements. Preserve decisions and alternatives.

## Evidence hierarchy
1. Current live-client observations, tooltips, trainer/vendor interactions and repeatable tests.
2. Official Forever patch notes and announcements; distinguish deployed changes from planned changes.
3. Forever-specific databases with identifiable version/date and item/quest/NPC IDs.
4. Recent community reports, screenshots and reproducible observations; corroborate when feasible.
5. Original Classic documentation only as a clearly marked fallback/hypothesis.

Each material claim needs a source record: ID, URL or local evidence path, title, publisher, edition, observed/published date if known, checked date, build if known, relevant excerpt/observation, and affected fields. Never fabricate missing URLs, IDs or dates. Respect source terms and avoid copying substantial text or game assets.

## Status vocabulary
- verified-live: direct current evidence or strong authoritative evidence applicable to the live build.
- corroborated: multiple credible sources agree, live observation unavailable.
- provisional: plausible single source or inherited claim needing validation.
- disputed: evidence conflicts; describe both.
- planned: announced but not confirmed live.
- unknown: missing evidence; use null rather than invented values.

Status is field-level where necessary. Unknown or disputed steps must not be represented as guaranteed; omit from required routes when they block feasibility. Record conflicting evidence rather than silently selecting a value.

## Procedure
1. Inventory canonical items, recipes, NPCs, quests, zones, sources and stable IDs.
2. Verify acquisition, costs, binding, faction access, skill and level requirements, effects/duration/stacking, materials and crafting station.
3. Validate skill-up bands and rank gates; distinguish base from effective fishing skill, minimum cast skill from no-escape thresholds. Distinguish fishing pools from open water and time-dependent catches.
4. Design route with explicit alternatives and dependencies. Check leveling ranges for gaps, rank caps, availability and prerequisite quests; estimate craft ranges rather than guarantee yellow/green gains.
5. Calculate currency in integer copper (1g=10000c; 1s=100c). Derive totals from rows, separate mandatory, optional, fees, consumables and reputation discounts. Check independent totals and units.
6. Apply class priorities as recommendations, not universal facts. Explain tradeoffs and alternate foods by activity.
7. Render from canonical data; verify all chart values, labels, totals and tables agree.
8. Review on narrow and wide displays, offline with JS disabled for reading, keyboard, local persistence failures, reset, and version migration. Record tests and outstanding issues.
9. Publish with version, last checked date, sources and changelog. Re-audit affected records after confirmed patches.

## Release gate
No unverified mandatory step or unsupported best-in-slot assertion. Label provisional optional material explicitly. A working HTML prototype is not proof of gameplay accuracy. Separate design review from data review.
