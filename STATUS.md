# Project status • 29 December 2026

## Guide workflow and active branch

**Stopped for owner review.** [Revision 23 of the Horde Rogue PvP guide](dist/horde-rogue-pvp.html) is on `guide/horde-rogue-pvp`. The [tracker](drafts/horde-rogue-pvp/ACTION-LIST.md#section-tracker) records 11 Foundation and 9 Content decisions. No section is active. Publication remains on hold.

[Builds, training and opponents](drafts/horde-rogue-pvp/ACTION-LIST.md#builds-training-and-opponents) now connects the current talent and trainer visit to an opponent and a return to the objective. Build, stale check, 1,080 route cases, 131 previews and browser checks at 360 and 1280 pixels passed. The three talent orders are unchanged. The [deferred findings](drafts/horde-rogue-pvp/ACTION-LIST.md#deferred-findings) include Blood Splatter durations, live trainer checks, Call to Arms and vendor prices.

**Next action** — After owner review, assess Maps, vendors and equipment for Content. Start with a weak slot and follow the recommendation to the seller, requirements, price and fallback. Follow the [Content procedure](docs/PRODUCTION.md#keep-content-focused). Two sections and the whole-guide review remain before Mechanics.

## Shared mechanics validation

The [WoW: Forever reference manual](https://github.com/sumatkn/wow-forever-mechanics/blob/main/README.md) is the source for mechanics and research. Its [validation workflow](https://github.com/sumatkn/wow-forever-mechanics/blob/main/.github/workflows/validate-shared-mechanics.yml) runs on relevant pull requests to `main` in that repository. The guide review hold remains in effect.

All 12 retired files matched the [preserved snapshot](https://github.com/sumatkn/wow-forever-mechanics/tree/39c1a0d1aafe70171d3340193dcd8567bd818e48) by path, file mode, size and Git blob ID. The December entries below describe the original checks and paths. Their links open the archived versions.

## Shared mechanics research • December 29

[Spell and area effects](https://github.com/sumatkn/wow-forever-mechanics/blob/39c1a0d1aafe70171d3340193dcd8567bd818e48/data/mechanics/README.md#spell-damage-and-area-effects) are recorded in `data/mechanics/spells.json`. The offline checker passed with both research snapshots and rejected seven deliberate errors in a temporary copy. Source references were checked against all 26 rows. No independent combat log replay or guide build. Review the shared data separately. Keep large-pull predictions for Arcane Explosion and Consecration provisional pending matched measurements. The guide review hold is unchanged.

## Shared mechanics research • December 28

[Stats and gearing](https://github.com/sumatkn/wow-forever-mechanics/blob/39c1a0d1aafe70171d3340193dcd8567bd818e48/research/mechanics/primary-stats-2026-12-28.txt) preserves the nine posts, including the itemization preface. [Shared mechanics](https://github.com/sumatkn/wow-forever-mechanics/blob/39c1a0d1aafe70171d3340193dcd8567bd818e48/data/mechanics/README.md) records the qualifications for guide authors. The December 13 archive and Rogue revision 23 remain unchanged. No guide pass advanced.

Before the consistency pass, `python data/mechanics/check.py` passed. The source fields resolved and all nine posts passed the length, code fence and URL checks. No rendered artifact changed. Review the research changes separately. Keep +1/+2 NPC values provisional pending leveling evidence.

The consistency pass distinguishes measured raid results, modeled targets and unresolved Forever behavior. The preface is unchanged. Static checks covered all nine posts, class values and evidence paths. The expanded `data/mechanics/check.py` passed at [171d7c4](https://github.com/sumatkn/suma-WoW-Forever-guides/commit/171d7c4175bc4809340fb34c6d2d0b5acc1f6bf4) with exit code 0 (`Mechanics checks passed`). The script and both JSON inputs matched their GitHub blob hashes. Leveling benchmarks remain deferred. Rogue revision 23 remains paused for owner review.

## Earlier Rogue implementation and tests

Revision 10 • Darkspear Raiders. Indexed 43 tooltips from a 53-offer vendor and added 14 Rogue options to data/pvp/horde-darkspear.json. Rebuild and stale checks passed. Verified all 14 Darkspear and 33 Warsong entries at 360 and 1280 px offline, saved selections, the level 48 total and 1,080 build cases. Personal discounts unknown.

Revision 9 • Warsong Outriders. Reviewed 62 captures and recorded 33 Rogue choices in data/pvp/horde-warsong.json. Verified all 33 shopping entries at 360 and 1280 px offline, saved selections, rune warning, jewelry total, 1,080 build cases and the stale check. Discounts remain unconfirmed. Full release review pending.

Rogue PvP vendor content pass • reviewed 139 screenshots. Updated data/pvp, draft template, builder and dist/horde-rogue-pvp.html. Rebuild and stale checks passed. Offline vendor panels checked at 360 and 1280 px, including Don Julio’s price. Revision 8 reconciled the bracket kits with vendor inventory. All eight Shadowhide mark types match the ForeverDB vendor listing. Mindfang price remains a reference only. Offline checks passed for 1,080 build combinations and 560 kit interactions at each of 360 and 1280 px, including requirement changes and armor navigation. Also corrected Shank and Poised energy guidance, removed the duplicate low-level opener and checked ability transitions across 1,080 combinations. Remaining price discrepancies and release review are tracked above.

## Earlier Mage work • 1 December 2026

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

## Targeted tranche 3 — preview input arbitration and theme library
Pricing build fd6339a passed generation and 13 contract tests, but browser focus transition remained intermittent. Downloaded its generated HTML and ran a local Chromium set_content interaction reproduction (file:// blocked by local browser policy): the pinned-item to coin-focus sequence passed in both guides at 360/390/1280. Applied a proposed fix on the downloaded HTML to use actual pointer movement rather than layout-induced pointerenter, supersede stale focus and avoid unrelated leave timers; the same six targeted checks passed. This is targeted local testing, not a full local build or conclusive reproduction of the CI failure. Committed the matching source change and expanded focus test. Added all approved decorative palette tokens and generic surface composition while retaining the binding original Mage palette, existing motif assets and semantic colors. Added theme coverage and cross-faction Skyborne fixture tests. CI pending for this revision. Exact pricing/item evidence audit, custom ornament coverage, navigation/persistence and final visual acceptance remain outstanding. No merge/deployment.

## Targeted tranche 4 — navigation and persistent state
Both palette/preview-arbitration CI runs 46716325177 and 46716310474 succeeded on 3b9c06c: 14 contract tests and both guides' offline browser checks. Implemented compact sticky anchor navigation with active section and return-to-top, explicit internal cross-reference tokens, scoped quest progress/reset and calculator settings/reset, changed-data checks and storage-denial behavior; preserve existing shopping progress and migrate legacy state. Reconciled COMPONENTS.md's stale navigation review queue with the previously recorded owner approval. Added tests for new markup, persistence, independent reset, anchor navigation and no-JS/storage denial. New CI pending. Factual evidence audit, unresolved location precision and artwork/visual review remain outstanding. No publication or merge authorization.

## Targeted tranche 5a — factual item-record audit
Phase 4 CI runs 46717410305 and 46717390937 passed at f0b0960 (15 contract tests and both browser suites). Directly compared 13 Forever recipe records, their 13 embedded crafted outputs and 9 selected equipment/book/material records (35 unique item records with reviewed fields). Existing item text matched in the compared fields; omitted stack limits added to 17 observed stackable records. Separate recipe scroll and crafted output records, preserving distinct sell values and canonical output link. Added field-specific audit provenance and direct source links, Nat Pagle location (58.6,60), Feralas Ahi search start (63.5,53.6), raw smallfish area from a Forever-specific comment, and removed unsupported guarantee of no escapes at high-level water above 425 after conflicting Forever report. Price policy rechecked against Reddit and ForeverDB changelog; vendor specific purchase prices, trainer rank transactions and rounding still unresolved; no new rate asserted. Exact rarity and icon denominations not independently verified from plain text; TheWoWDB documented structured endpoint could not be opened with web tool. Both editorial records explicitly blocked; remaining item/material/ore audit and visual review pending. New CI pending. No merge/deploy.

## Condensed presentation (owner-approved specimen)
Prior audit commit 546b7e8 passed both CI runs. Owner approved local mage-condensed-progression-review.html after consolidated tables, click-only panels, aligned colored progression and removal of direct entity external links. Integrated the direction in shared renderer, compact.css, both manifests and browser/contract tests. Additional sections and Alliance adaptation require actual visual review. New CI pending. Evidence and publication gates remain blocked; no merge or deploy.

Initial condensed build 724fa90 rendered deterministically but three contract tests failed: stale chapter fixture, old training-only budget assertion, and lost threshold ordering validation. Corrected the fixture, asserted the full Mining total of 55520c (55510c training + 10c pick), restored primary/alternative threshold validation. Mining targets and their bars now form paired rows inside the same cell to avoid ambiguous associations. New CI pending.

Run 46763664259 passed all 17 contract tests and both guides' browser suites on 78ecdeb. Desktop/mobile visual inspection of the rebuilt artifacts showed the first scale tick rounding to 76, repeated alternate-node thresholds in route prose, and redundant Mage opening text. Adjusted ticks to match the approved 1/75/150/225/300 scale and grid lines, removed repeated Mining instructions and second Mage opening summary, and kept names and pins inline. New build verification pending; no publication.

Shopping visual comparison also caught the previous escaped requirement regex and missing Mage trainer skill labels. Restored the approved display (Cooking/Fishing skill prerequisites, concise quest/camp use, binding below supply, no self-gather text squeezed into coin column); labels taken from the existing draft/specimen, not independent new factual verification. Added regression assertions. New CI pending.
