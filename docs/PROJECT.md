# Project charter (approved direction v0.2)
Date: 2026-12-01

## Objective
Create practical WoW: Forever guides that players can consult while playing, download for offline use, and share. Support future guide types without forcing all content into a profession-specific format.

## Owner decisions (2026-12-01)
All seven foundation decisions approved:
- Scope: all WoW: Forever guides, not limited to professions.
- Visual identity: common Warcraft-inspired shell with class-specific themes; owner refinement adds Horde, Alliance, neutral/cross-faction and relevant race/subject identity as composable layers.
- Delivery: standalone interactive HTML.
- Data architecture: centralized structured game data.
- Research: Forever-specific, traceable and version-aware, with Wowhead primary for general gameplay; Wowhead and Petopia Forever co-primary for Hunter pets. Wowhead, Warcraft Wiki and Petopia Forever are designated thematic/lore/color authorities in their relevant domains.
- Reference implementation: Mage Fishing & Cooking.
- Hosting direction: potential GitHub Pages and offline downloads; no deployment authorized yet.

Editorial policy (refined by owner): publish information trusted to a reasonable degree. Add a compact amber exclamation-point marker with a short, optionally linked popover for narrowly scoped uncertainty on an otherwise supported entry. Do not use warnings to rescue speculation or incomplete mandatory routes. Maintain full evidence, conflicts, rejected claims and research gaps in development records. Honest estimates, actual gameplay conditions and material limitations still belong in guides. Material restrictions must remain visible rather than hidden in hover-only text.

Interaction direction: in-game-style tooltips following the [preview rule](TOOLTIPS.md#superseding-interaction-approval-2026-12-01) for game entities with Wowhead Forever links, plus evidence-note popovers. Support standalone offline viewing using locally generated tooltip data, with optional Wowhead live enhancement subject to validation. See [TOOLTIPS.md](TOOLTIPS.md).

Pricing direction (owner refinement): show verified vendor purchase costs and applicable reputation discounts through a compact gold coin tooltip. Do not publish Auction House price estimates by default. Keep quantities, acquisition and required/optional status visible, and retain separate vendor-only shopping totals; see [PRICING.md](PRICING.md).

Theme direction: owner-defined order faction, class, race, content. Faction establishes heraldry/structure, class anchors identity/colors, race provides culture/materials, content reflects the activity/objective/location and its heritage. Use the three designated thematic authorities and preserve semantic colors. Use explicit scope and preserve semantic colors, readability and correct faction access. See [THEMES.md](THEMES.md).

Production objective: a short natural-language request (e.g. most efficient Alliance Mining leveling guide) is sufficient to initiate research, route optimization, appropriate component selection, thematic rendering, validation and HTML delivery. Ordinary defaults should not require repeated clarification. See [PRODUCTION.md](PRODUCTION.md). Proposed operational defaults are subject to owner override.

Approval of direction does not authorize merging PR #1. Detailed implementation choices, final visual assets, licensing and actual hosting deployment remain open.

Quality direction (owner requirement): after verifying a rendered guide, conduct a critical, objective evaluation of its actual quality and fit to the original request. Correct deficiencies, regenerate, reverify and reassess until acceptable for publication. A passing technical check is not enough; unresolved material issues block publication. See [QUALITY-REVIEW.md](QUALITY-REVIEW.md).

## Foundation inventory (historical)

For the implemented system, use [the current handoff](../STATUS.md) and [compiler documentation](IMPLEMENTATION.md).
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

## Development handoff
[STATUS.md](../STATUS.md) is the living state and restart reference. [AGENTS.md](../AGENTS.md) is the entry point for AI contributors. Keep them current alongside implementation; this charter records durable objectives rather than per-session progress.

## Milestones
1. Foundation direction approved; refine actual template/components and seek detailed design review.
2. Recover original Mage HTML and full Rogue content; archive drafts unchanged.
3. Audit shared Fishing/Cooking data against current Forever evidence; record discrepancies.
4. Build data model, renderer and common components. Produce Mage guide as reference implementation.
5. Validate offline, mobile, accessibility, arithmetic and state behavior; apply mandatory final quality evaluation and iterative corrections before publication readiness.
6. Validate generalization with an Alliance Mining guide from a one-line request; migrate Rogue and add more classes and guide types as requested. Mage remains the first reference implementation.

## Non-goals for initial release
No accounts/backend, live scraping, automated gameplay, addon development, mandatory dependencies for readers or speculative game database claims. No deployment, licensing choice or public release until approved.

Owner edition authority clarification: only WoW: Forever-applicable data is authoritative for gameplay. Classic may fill missing Forever information only as a visibly marked, non-authoritative fallback with the established amber evidence icon, actual source link and nuance; see RESEARCH.md.
