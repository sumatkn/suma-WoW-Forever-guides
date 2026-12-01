# Project status • 1 December 2026

**Owner correction: Mage v0.3 rejected for formatting, colors, theme and tooltip content. Previous pass superseded. Current priority is a targeted Mage design correction, not additional guide production. Read [binding visual reference](docs/MAGE-DESIGN-REFERENCE.md) and open the original archive before proceeding. Avoid redundant research or rebuilding the project.**

Implementation branch: `feat/standalone-guide-production`, based on `docs/project-foundation` at `795755e`. Foundation [PR #1](https://github.com/sumatkn/suma-WoW-Forever-guides/pull/1) was open and unmerged at the implementation handoff. Changes are for review only.

| Deliverable | State |
|---|---|
| Data, compiler, themes and components | Implemented in data/, src/, scripts/ and guides/. See [build and authoring](docs/IMPLEMENTATION.md). |
| Archived Mage HTML | Unchanged original under archive/, with SHA-256 and provenance. |
| Horde Mage Fishing & Cooking | [Standalone HTML](dist/mage-fishing-cooking.html). Earlier recorded pass superseded by owner rejection; [review record](reviews/mage-fishing-cooking.json) reopened. |
| Alliance Mining | [Standalone draft](dist/alliance-mining.html). The same compiler renders its circuits, training, tools, costs and forge alternative. Low-level character gates at Expert/Artisan remain disputed; [review record](reviews/alliance-mining.json). |
| Rogue historical text | Prior consolidated response identified, but a partial retrieval returned only a summary. No unchanged source available to archive. Rogue migration remains a later milestone. |

## Owner clarification: design system scope
The original Mage guide is binding only for its own revisions. The project's general layered faction/race/class/subject system remains authoritative for new guides; no Mage-wide default layout or visual palette. The current renderer's class-based CSS/title injection couples class identity with the reference-specific design; separate these in the targeted renderer correction. No implementation change or new runtime test in this clarification commit. Explicit new owner requests can supersede the current correction priority.

## Component design review
Owner approved shopping and skill progression with refinements: required efficient route vs optional/class-specific, flat purchase rows with seller/zone/coordinates, recipes once and class relevance independently marked. See [COMPONENTS.md](docs/COMPONENTS.md). Shopping renderer changes remain pending. Components 1–4 approved: shopping, actual game skill-up grades, general tables/stat accents, bracketed non-underlined item names opening tooltips on hover/click/tap, and small Wowhead icon/link to exact Forever item record at tooltip bottom. Item hover underline and footer icon remain implementation work. Components 5–6 additionally approved: compact gold/amber/blue informational controls and neutral direct references; proportional quantitative comparison bars with labeled values, stat colors, requirements and item previews. Components 7–8 additionally approved: actionable quests and unlocks with ordered persistent objective checklists, and compact offline calculators with canonical inputs, visible formulas, validation, immediate results and reset. Components 1–8 approved. Component 9 revised per owner feedback: specific areas/subareas, source NPCs and coordinates or genuine distribution/route, with digital-first location/acquisition previews throughout guides. Owner clarified roaming/distributed targets must include a supported starting area or approximate representative search-start coordinate, not false spawn precision. This guide-wide location requirement is authoritative; location-control visual treatment is flexible within the approved visual language; quick reference and all remaining component requirements are now established. Production conformance and browser verification remain pending.

## Verification

Mage v0.2 groups training by profession, separates route and additional Mage recipes, and shows checked and remaining base-price value. Offline Chromium regression tests cover a required purchase, optional purchase, gathered item, reload and reset.

Deterministic rebuild and checked-in artifact comparison; seven contract tests; Playwright Chromium offline at 360, 390 and 1280 pixels; JS-disabled reading, keyboard/touch, storage-denial and clipboard fallback, print PDF. Visual review at 390 and 1150 pixels. At the initial v0.1 review, axe WCAG 2 A/AA and 2.1 AA rules reported zero violations on both guides at those two review widths. Chromium emulation does not constitute a physical iOS/Safari or screen-reader test.

## Resume here

0. Correct Mage using [MAGE-DESIGN-REFERENCE.md](docs/MAGE-DESIGN-REFERENCE.md), [the original guide](archive/wow-forever-mage-fishing-cooking.html) and [the specimen](templates/mage-design-reference.html). Compare actual rendered design and tooltip content. Deliver only the corrected Mage candidate for review before taking on subsequent work. The steps below remain later priorities.

1. Consult [research audit](research/2026-12-01.md). Resolve the Mining training conflict with unambiguous live Forever trainer requirements at base Mining 125 and 200. Rebuild and repeat the complete review before changing its disposition.
2. Check out this branch for owner review of the Mage candidate. Preserve the evidence, thematic roles, interaction semantics and exact-artifact review gate on revisions.
3. Recover the complete historical Rogue source if it becomes available. Separate future decisions include licensing, release and hosting. Merge and deployment require explicit authorization.

## Mage v0.3 review candidate

Rebuilt the original nine-chapter layout with the archived casting seal, class palette, food cards, chart and Artisan checklists. Corrected item data and seller-specific coin displays. Offline Chromium checks passed on both generated guides. Desktop reference comparison and narrow-screen inspection completed. Owner visual review rejected this candidate; corrections and renewed review required. Confirm the fractional-copper pole price and profession-trainer tiers in game.

## Theme authority refinement
Owner defined four thematic layers in order: faction, class, race, content (activity, objective, location and its lore/heritage). Designated Wowhead, Warcraft Wiki and Petopia Forever as authoritative thematic references; Petopia and Wowhead co-primary for Hunter pets. Recorded in THEMES.md and RESEARCH.md; palette review and implementation conformance pending. No new guide or asset generated.

## Edition authority clarification
Owner required only WoW: Forever data to be authoritative; Classic only when no Forever information is found, with the established amber ! icon, source and explained nuance. Updated binding research, rendering and review standards. Existing game-data audit and production enforcement remain pending; no guide data was changed in this commit.

## Palette specimen review
Owner accepted previously presented layer samples. Exact faction/class/race/content sample swatches saved in docs/THEME-PALETTES.md. Skyborne palette and design direction subsequently owner-approved; Forever Wowhead guide checked, Warcraft Wiki and Blizzard full pages were unavailable (HTTP 403, search excerpts available). No production theme or asset changes. Class-color anchors are historical decorative references, not verified Forever client RGB.

Owner discontinued image-reference generation and returned to format/color review. Component 12 layered themes approved, including Skyborne direction. Do not treat generated image drafts as binding references. Quick reference (10) and typography (11) subsequently approved. Layout/navigation (13) subsequently approved; component 9 location-control styling remains a flexible routine design choice. No renderer changes or browser tests.

## Quick reference and typography approval
Owner approved components 10 and 11. Recorded digital-first objective-specific quick references and responsive typography baselines in COMPONENTS.md. Components 1–8 and 10–13 approved; component 9 location requirements established with flexible visual control treatment. Production implementation and verification remain pending.

## Component design review complete (2026-12-01)
Owner approved component 13 layout/navigation. All thirteen component categories now have established requirements in docs/COMPONENTS.md, alongside approved four-layer theme palette references and Forever-only authority policy. No further component approval round is required for routine styling choices. Next implementation priority remains the targeted correction of the rejected Mage reference guide using the shared standards and its archived visual baseline, followed by actual rendered verification and critical quality review. Existing renderer, gameplay-data audit, and browser verification gaps remain unresolved. No merge or deployment authorized by this approval.

## Targeted implementation tranche 1 — source changes, not a rendered candidate
Implemented explicit guide-ID selection for the archived Mage reference CSS/title; explicit faction/class/race/subject token order and overlap check; shared stat colors; required/optional shopping sections with budget first, per-row seller/coordinates, checked-value tracking for all shopping lists, and class-relevance marker; non-underlined item triggers and compact text Wowhead footer. Preserved existing data and price policy; no gameplay verification implied. Mage manifest marked review draft and shopping purpose groups adjusted. Added regression tests for Mage isolation, shopping separation and tooltip trigger/footer. The local runtime could not clone the repository (DNS failure); GitHub connector source edits were possible but Python build and browser tests were not run. Checked-in dist HTML and old review records do not reflect this source revision; rebuild before testing, keep release gate closed. Wowhead icon asset, exact item field audit, location previews, broader theme library, navigation/state and remaining component conformance are outstanding. Next: obtain runnable checkout, build both existing outputs and run contract/browser checks; inspect archived Mage and candidate side by side, then make targeted corrections. No merge or deployment.

## Targeted implementation tranche 2 — acquisition previews
GitHub Actions run 46702543244 on a930245 succeeded: both draft builds, deterministic build check, all 10 previous contract tests and offline browser tests. See https://github.com/sumatkn/suma-WoW-Forever-guides/actions/runs/46702543244. This verifies tranche 1 only; generated artifacts reside in Actions, checked-in dist remains stale. Added separate seller/location previews using existing offer/source records, reusable fixed/area/distributed location records and manifest mappings, named location tokens, faction checks and search-start validation. Initial route/catch migration preserves existing evidence and does not establish fresh gameplay verification or full location coverage. New contract/browser checks added; results pending for this commit. Item-tooltip accuracy, reputation pricing audit, omitted source precision, theme implementation, navigation/state and visual comparison remain outstanding. Both guides remain drafts; no merge/deployment.

## Owner review corrections — tooltip positioning and currency
Both tranche-2 verification runs succeeded (46704453999 and 46704472267; 11 contract tests and both guides' offline browser tests). Owner reviewed generated draft and identified next-row links blocked by below-anchor tooltips and missing denomination colors. Implemented right-first/left-fallback placement with non-intercepting transient vertical fallback and pinned interaction; gold/silver/copper styling for static prices, sell values, totals and live balances. Added targeted contract/browser tests and documentation. New CI results pending; no claim of visual or factual acceptance. Generated dist remains stale until regenerated. No merge/deployment.

Owner approved the lateral tooltip and denomination-color design specimens. This is design approval, not acceptance of a regenerated guide. CI run 46712870521 at d67175a passed generation and all 12 contract tests but failed browser verification on focusing the next coin trigger after the new item-preview interaction sequence. Updated focus handling to supersede stale pins and added an explicit regression assertion for moving focus to another trigger while pinned. Retest pending; keep publication gate closed.

## Owner review — reputation discount coverage
Actual fc18987 Mage HTML has Honored rows for vendor items but base-only trainer fees; preceding change removed the seller reputation faction heading. Restored heading, expanded supported vendor standing groups, and applied separate provisional Honored policy to nine profession rank fees based on ForeverDB observed profession recipe discounts and general Forever training evidence. Trainer projections explicitly approximate with separate evidence note; rank transaction and precise rounding not confirmed. No 5/10/15/20 ladder or Bartering added. Source/offer coverage tests added. Prior browser focus failure remains unresolved; new CI pending. No publication acceptance.
