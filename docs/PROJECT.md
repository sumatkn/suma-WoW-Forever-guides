# Project charter (proposal v0.1)
Date: 2026-12-01

## Objective
Create practical WoW: Forever guides that players can consult while playing, download for offline use, and share. Support future guide types without forcing all content into a profession-specific format.

## Current inventory
| Asset | State | Notes |
|---|---|---|
| Rogue Fishing & Cooking | Historical conversation draft | Horde 1–300, coordinated skills, shopping by vendor, costs, BoP, melee food, smallfish reservation. Full original text still needs recovery. |
| Mage Fishing & Cooking | Historical conversation draft | Same baseline, caster food, fishing buffs, recipes, Artisan quests, Iron Oven, farming and retained materials. |
| wow-forever-mage-fishing-cooking.html | Existing local prototype, not yet imported | Self-contained HTML, embedded CSS and JS, nine navigation sections, local checklist state, skill calculator, comparison and skill-up charts; no network assets. |
| Shared game data | Not created | Must be verified before production use. |
| Guide templates | Proposed in this branch | Structural/content template and minimal standalone HTML shell. |

## Preserve prior decisions
- Use WoW: Forever-specific mechanics, never silently substitute Classic data.
- Reserve Raw Brilliant Smallfish for Fish Bowls when planning the existing guides; make it an explicit route preference, not a universal rule.
- Include recipe source, cost, coordinates where verified, binding and material totals. Separate mandatory and optional purchases.
- Prioritize class-appropriate food without sacrificing an efficient profession route.
- Use original Warcraft visual craftsmanship, relevant lore symbols and class identity, not generic modern cards or exaggerated Diablo gothic architecture.

## Known data issues / audit backlog
Prototype data is inherited, not independently verified. Its listed twelve recipe prices total 101740 copper (10g 17s 40c); books add 20000 copper (2g). Neither the individual prices nor availability is confirmed. Reconcile raw/cooked item names, recipe source and faction access, binding vs recipe learnability, actual skill thresholds and estimates, live food buffs, stacking, Fish Bowl mechanics, oven access, and the feasibility of fishing routes. Verify exact game build and live vs planned status. Some historical citations lack portable URLs. Rebuild source records rather than treating chat citations as evidence.

## Milestones
1. Approve guide standard and design direction.
2. Recover original Mage HTML and full Rogue content; archive drafts unchanged.
3. Audit shared Fishing/Cooking data against current Forever evidence; record discrepancies.
4. Build data model, renderer and common components. Produce Mage guide as reference implementation.
5. Validate offline, mobile, accessibility, arithmetic and state behavior; release only verified content.
6. Migrate Rogue; then add more classes and guide types as requested.

## Non-goals for initial release
No accounts/backend, live scraping, automated gameplay, addon development, mandatory dependencies for readers or speculative game database claims. No deployment, licensing choice or public release until approved.
