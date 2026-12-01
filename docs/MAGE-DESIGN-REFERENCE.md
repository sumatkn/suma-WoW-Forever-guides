# Binding Mage design reference and correction handoff
Owner feedback, 2026-12-01: the delivered Work guide was rejected for formatting, coloring, theme and tooltip content. Prior review pass is superseded. Do not restart the project, conduct unrelated guide research, create more decorative concepts, or spend a session on broad refactoring. Make narrow corrections and verify them before delivery.

## Scope (owner clarification)
The archived Mage Fishing & Cooking HTML and its specimen are binding visual references only for revisions of the `mage-fishing-cooking` guide. They are not the global template, mandatory palette, chapter order or fixed composition for other guides, including other Mage guides. Shared component and usability standards apply project-wide; appearance and content structure are composed independently for the actual request using docs/THEMES.md and docs/PRODUCTION.md.
The shared tooltip, accessibility and quality standards still apply to all guides. Exact Mage colors, casting seal, nine chapters and shopping layout apply to the specific reference guide only. Instructions below restrict changes to that guide during its correction, not new guide design generally.

## Authority
- [Original Mage HTML](../archive/wow-forever-mage-fishing-cooking.html) is the binding visual baseline, not just an archive of gameplay information. Original Git blob 77e5952c8fd5f32eee9c7d99e30b501934b1520b; archived SHA-256 514e3dca40c5a87e182f5ad81b1113f555f9fc624c6b8a069517efed5dd830ee. Open it in a browser and inspect its original markup and stylesheet. Never modify the archive.
- [Concrete design specimen](../templates/mage-design-reference.html) uses the original stylesheet verbatim plus a minimal tooltip demonstration and revised shopping layout. Synthetic data only. It illustrates the desired component anatomy and compact tooltip content; it has not been approved as new artwork or tested as a production component.
- For this specific guide's visual correction only, the original visual baseline takes precedence over the generic templates/guide.html skeleton, generic shared CSS, the implementation's current appearance and broad descriptive theme proposals. Later owner-approved refinements override only the features they specifically change. Actual verified Forever facts always supersede archived gameplay facts. Do not copy unverified data merely to preserve appearance.
- Do not reinterpret this particular guide's established design or add unrelated aesthetic changes during its correction without explicit owner direction. Keep existing architecture where possible; use exact archived CSS declarations and map current component markup onto the original anatomy. Preserve the original look and practical functionality while incorporating later approved improvements.

## Mage visual baseline
Use the original header: inset gold frame, navy gradient, actual archived casting-seal SVG, small uppercase gold eyebrow, smaller frost-blue "The Mage's Grimoire" above larger warm-gold descriptive title, short subtitle and scope tags. No substitute full-width masthead or generic dashboard treatment. Class identity remains primary; Horde decorative framing may be restrained but must not overpower navy/frost/arcane. No race assumed.

| Role | Exact value |
|---|---|
| Page background / radial glow | #0b101b / #1b2941 |
| Panel / deep panel | #141e2d / #101827 |
| Section gradient | #172232 to #111a29 |
| Border / hero border | #364b63 / #796747 |
| Gold trim / headings | #d5b778 / #f1dba2 |
| Body / muted | #e2ebf5 / #aebfd1 |
| Spell damage / links | #8cd9ff |
| Intellect | #c9a6ff |
| Fishing | #89dec6 |
| Fire / attack power | #ffb681 |
| Binding / caution | #ffb49e |
| Skill orange / yellow / green / grey | #e99a4c / #e2c75b / #68b77d / #7e8998 |

Original body: 15px/1.55 system sans-serif; Georgia normal-weight headings. Main max width 1130px, padding 24px 22px 60px. Hero 36px 34px padding, 8px corners, 4px inset frame, 225px seal, title clamp(2rem,5vw,3.6rem), smaller title .57em. Sections 30px spacing, 24px padding, 7px corner, 40px numbered rune in .section-title with heading and muted one-line subtitle, fine gold separator. Compact .9rem/1.45 tables, gold labels on #263347, subtle striped rows. Three-up food summary tiles #0e1827, 5px corners, 15px padding. Chart tracks #263447, 12px height, frost gradient #496aa8 to #90d9ff. Retain original 680px responsive breakpoints and print styling. Use the archived stylesheet for all further details rather than approximations.

## Content and component anatomy
This is a **combined Horde Mage Fishing AND Cooking guide**, not a generic profession guide with Mage decorations. Preserve original nine-chapter reading experience and existing approved improvements:
1. Mage buff foods: top food cards, horizontal spell-damage progression chart with Cooking skill labels and numeric values, Intellect alternatives and class context. Use substantiated values only.
2. Budget and shopping: separate aggregate cost breakdown table FIRST, then two main sections: required for efficient progression and optional/class-specific. Within each, use training (Fishing and Cooking separately), recipes and relevant gear/supplies as needed. Flat purchase lists with vendor/trainer, zone and coordinates on each row, not nested vendor headers. Retain quantities, skill and binding. Dual-purpose recipes appear once; mark class usefulness separately. Follow the newer owner-approved [COMPONENTS.md](COMPONENTS.md) shopping standard, which supersedes the archived vendor-grouped layout. Show checked value compared with full cost, remaining cost, and required/optional totals; vendor-only undiscounted base prices. Coin replaces individual price; omit AH estimates. Stable checklist IDs, save/reload/reset/copy.
3. Cooking progression: chronological ranges, recipes, raw ingredients, quantities and alternatives. Full skill-up chart with shared labeled skill axis, actual proportional colored bands and legend; not arbitrary miniature bars.
4. Fishing progression: zones, catches, base/effective skill and rank gates; both Artisan quest checklists and actual prerequisites.
5. Equipment and consumables: equipment, lures, fishing buffs, effective skill calculator with original input/result arrangement and verified formula.
6. Mage fish farming reference: useful catches, zone/pool/open-water details and endgame reagents where supported.
7. Additional Mage recipes: verified options, cooking station/oven details where applicable; avoid redundant tables.
8. Fish Bowls and retained materials: smallfish reservation, actual mechanics/requirements, keep/sell reference.
9. Mage quick reference and concise sources/revision. Preserve useful local navigation and add brief top quick reference if required without displacing the original opening.
Omit unsupported content; repair gaps in mandatory routes. Do not invent data or preserve old inaccuracies.

## Tooltip acceptance contract
Original HTML predates tooltips; use the approved later Thottbot-style requirements and specimen, not the current candidate as authority.
- Item name itself: [Exact Item Name], including brackets in actual rarity color and no underline on hover or otherwise. Hover/focus/click/tap reveals preview; clicking the name does not navigate. No adjacent generic info glyph for items. Compact Wowhead icon and link in tooltip footer navigate to exact Forever item record. Tooltip must stay open while pointer moves into it, dismiss on Escape/outside, fit viewport and work offline. Preserve inline prose flow. The newer owner-approved COMPONENTS.md and TOOLTIPS.md supersede older direct-link/no-bracket proposals.
- Item: compact near-black navy #080d19 panel with fine metallic border, rarity-colored title, verified item level/binding/unique/slot/type where applicable, actual weapon/armor and attributes, requirements, actual green Use/Equip/Chance-on-hit effect text with durations and values, genuine flavor text if present; verified sell value if useful. Omit inapplicable/unsupported fields. No editorial summary or generic guide description in place of item facts. Recipe scroll is not cooked food or learned crafting spell. Scroll shows actual learning effect and skill requirement; food actual effect/duration/level; fishing equipment actual stats and fishing effect. Required compact Wowhead icon and exact Forever item link at the bottom (per TOOLTIPS.md). Do not simulate unmet requirements. Preserve standard WoW rarity colors per TOOLTIPS.md.
- Vendor: small gold coin, title "Vendor Price", ONLY applicable reputation standings and corresponding verified purchase prices (or fixed price). No separate percentage, vendor description, market data, selector, history, calculator or pricing prose. Unit, vendor identity and gates belong in guide row. Do not assume discount tiers; verify for Forever.
- Evidence: small amber circled ! next to specific affected field, 1–3 sentences and optional relevant reference link, no hidden mandatory requirements. Additional information/reference indicators only when useful.
- Audit actual tooltip content, not just open/close. Match exact game entity ID and applicable Wowhead Forever record or live evidence, including rarity, effect text, units, ordering and purchase tier values. Store field/entity-specific provenance. A loose list of strings with a broad category source is not enough to establish correctness. Omit unsupported fields and repair missing essential ones. Test representative scroll, raw fish, cooked food, fishing pole, quest, evidence note and coin. Do not pretend synthetic examples or archived data are real tooltip facts.

## Focused correction and acceptance
Compare archive and current candidate at identical desktop and mobile viewport widths (e.g. 1150/1280 and 390). Inspect actual header, food cards, bar and skill charts, section framing, shopping groups/summary, equipment/calculator, and opened tooltip types. Record screenshots and actual checks. CSS token match, successful compilation and automated functional tests do not prove visual equivalence. Fix specific deviations using original markup/CSS; preserve functioning data/logic where possible. Avoid re-researching unrelated guides. Do not run full unrelated build/test cycles for every small edit; use targeted checks then required final regression checks. If a check is unavailable report it, do not fabricate a pass. Reopen review under QUALITY-REVIEW.md on any owner rejection or change. Present the corrected actual Mage HTML preview/download to the owner for visual acceptance before claiming completion or spending resources on Alliance Mining or additional guides.

## Findings from source inspection at c539de0
The implementation preserves the archive and some colors, gradients and seal in src/themes/mage.css, but substitutes a new masthead, component structure and layered generic CSS. Matching colors alone does not preserve original visual anatomy. The current item renderer emits bracketed names as details/summary, consistent in principle with the later owner-approved preview trigger; remove underline on hover, ensure click/tap and add the required Wowhead icon/footer link. Non-item entities add info controls; use only where relevant. Tooltip content is a list of strings and often a broad category-level source; direct item evidence and field provenance need checking. Prior review explicitly lacked direct game-client tooltip comparison, yet recorded pass. User rejected the delivered output: the pass must not be reused. These findings come from repository source/HTML inspection, not a new rendered screenshot comparison or new gameplay audit.
