# General guide component standards
Owner review started 2026-12-01. These are reusable components, not a fixed guide layout. Apply only components appropriate to the request; theme decoration is independently composed under THEMES.md. Approved rules here supersede older conflicting examples, including the historical Mage vendor-grouped shopping design. The Mage archive remains the visual baseline for its own guide except for explicitly approved refinements.

## 1. Shopping and preparation — owner approved with refinements
Begin with a separate cost breakdown table. Divide the purchase checklist into two primary sections:
- **Required for progression:** only the purchases necessary for the chosen efficient route through the requested skill/level range (e.g. 1–300 where applicable). Include training/ranks, route recipes, tools and materials that are necessary. Do not label every useful item required.
- **Optional and class-specific:** alternatives, additional class-appropriate recipes, nonessential training, tools, consumables and other optional purchases. Class usefulness alone does not make a purchase required.

Within each section, use purpose subsections where relevant (Training separated by profession in combined guides, Recipes, Equipment/Supplies). Recipe and other vendor-item lists are flat, preferably in skill/progression order when meaningful. Do **not** nest recipes under separate vendor or zone headers. Each individual vendor item, recipe, book or trainer service has its own row containing exact name, quantity if relevant, skill/level requirement, vendor/trainer name, zone, verified (x, y) coordinates, applicable binding and the compact gold coin price tooltip. The seller/zone/coordinates may occupy a single compact acquisition column with responsive line wrapping. For non-vendor acquisition, show the actual source rather than fictional seller or coordinates. Alternatives for the same item can be shown within one row or in linked reference detail; do not add them as duplicate purchases. Unsupported coordinates must not be invented; keep usable location detail visible.

One recipe appears only once in the shopping checklist, including recipes useful both for progression and class use. Place it in the required section if the selected route needs it, otherwise optional. Sum its purchase once; use stable IDs and a consistent selected offer/quantity. This uniqueness rule is for shopping, not a ban on referencing the recipe again in progression, buff charts or other reference content.

Mark class-appropriate entries with a restrained class-accent indicator independent of required/optional status. Suggested treatment for visual review: subtle class-color edge/glow plus a readable class label; exact effect is not yet mandated. Preserve item rarity text colors and semantic difficulty colors; do not depend on color alone. Do not duplicate a class-appropriate required item in the optional list.

Show required subtotal, optional subtotal and full vendor-only cost at base prices. Track checked/acquired value versus full value and remaining cost, preferably including required-only progress. Use actual verified vendor fees and pack counts; unpriced materials are not free. Preserve persistent checklist state, completion styling, copy remaining and explicit reset. Individual purchase costs belong in coin tooltips; follow PRICING.md. Distinguish actual trainer fees from discounted vendor prices.

## 2. Skill progression — owner approved
Use actionable chronological progression tables with skill ranges, action/recipe/node, estimated quantities and materials, relevant location, prerequisites/rank gates and alternatives. Use a meaningful difficulty label where applicable; distinguish actual skill from effective skill and profession rank gates from character level. Do not impose crafting fields on gathering or unrelated guide categories.

Where skill-up thresholds are relevant, use a horizontal proportional chart with one shared labeled skill axis, aligned recipes/nodes, explicit numeric thresholds accessible in a companion table or labels, and legend. Do not use independently normalized bars for different recipes. Use orange #E99A4C, yellow #E2C75B, green #68B77D and grey #7E8998 as fixed semantic colors across decorative themes. Use the actual in-game skill-up grades, not editorial difficulty scores: orange normally guaranteed for successful eligible crafts (verify profession-specific exceptions), yellow frequent, green infrequent, grey none. Red means below the required skill, not a skill-up probability; use #FF5555 for explicit unavailable requirements when applicable, not fabricated pre-learning chart bands. The previously approved muted chart shades represent the actual game grades; they are display colors, not a claim of exact client RGB. Use verified Forever thresholds and mechanics. Classic Wowhead background references: https://www.wowhead.com/classic/guide/blacksmithing-leveling-1-300-wow-classic and https://www.wowhead.com/classic/guide/professions-overview-wow-classic; do not substitute Classic thresholds for Forever. Do not invent rates or assume a threshold applies to Forever without evidence. Unlearned/below required skill is distinct from grey. Include text/numeric equivalents and responsive overflow confined to chart/table. Actual game difficulty rules and thresholds are verified during guide research.

## 3. General data tables — owner approved with refinements
Use themed contrasting header surfaces, subtle alternating row shading, restrained hover highlighting, compact aligned columns and readable responsive tables. Align numeric columns consistently; use tabular numerals when useful. Exact game names; ranges 125–150, coordinates (55.9, 73.5) in x/y order, quantities 25 × [Raw Fish], bonuses +10 Intellect, percentages +5%, durations 15 min. Use explicit character/profession requirements and gold/silver/copper denominations. Use BoP (caution red #FF8B82), BoE (teal #89DEC6), or Tradeable text only where verified; do not imply unknown binding is tradeable. Em dash for meaningful unavailable nonessential values, never missing-as-zero.
All item-name instances (including raw materials, recipe items, cooked output, equipment and shopping) use literal [Exact Item Name] with both brackets and name in verified rarity color. No underline, including hover/focus. Name itself is the preview control; hover, click, keyboard activation or tap reveals the tooltip, not immediate external navigation. No additional item information glyph required. Preserve visible accessible focus and source access in the footer. Non-item names are not automatically bracketed as items.

Approved guide stat accents (outside the game-style tooltip; labels always accompany color):
| Stat category | Color |
|---|---|
| Spell Damage | #8CD9FF |
| Intellect | #C9A6FF |
| Attack Power | #FFB681 |
| Strength | #E6A65D |
| Agility | #A3D97C |
| Stamina | #D89494 |
| Spirit | #E1DEBC |
| Profession skill bonus | #89DEC6 |
| Critical Strike | #E7CE83 |
| Hit Chance | #77B9D8 |
| Armor / Defense | #B5BFC9 |
| Healing | #75CB91 |
These semantic accents do not overwrite rarity, skill-up grades or in-game tooltip colors. Preserve adequate contrast on actual themes; use readable labeled equivalents if needed.

## 4. In-game item tooltips — owner approved with refinements
Follow TOOLTIPS.md for compact near-black (#080910 specimen, near-black navy equivalent) game-like tooltip, fine metallic border, actual rarity-colored heading and ordered verified fields (binding, equipment type, stats, speed/DPS, durability, requirements, effects, durations, flavor, relevant recipe details). Preserve the game presentation and distinguish teaching item, learned spell and crafted output. When a recipe preview includes its verified output/reagents, separate them clearly from the scroll's own tooltip lines. Use actual game rarity colors: poor #9D9D9D, common #FFFFFF, uncommon #1EFF00, rare #0070DD, epic #A335EE, legendary #FF8000, artifact #E6CC80 where applicable. Do not add unverified fields or use invented editorial summaries in place of actual tooltip facts.
Bracketed item name is the single visible preview trigger, with no underline. Hover/focus opens; click/tap pins or toggles; Escape/outside dismisses; pointer can move to panel and footer. At the bottom of each item tooltip, a small Wowhead icon with a compact Wowhead text link navigates to the exact verified https://www.wowhead.com/forever/item=ID/... record. Use permitted brand icon asset, embedded for offline rendering; if icon use/availability cannot be established, retain the text link and document the missing asset rather than fabricating the logo or linking the wrong edition. No external navigation on item-name activation. Offline tooltip body remains available, destination requires internet. No purchase price, source speculation or guide advice in item panel; separate informational controls.

## 5. Informational tooltips — owner approved
Use distinct compact controls and near-black information panels, separate from the game-item tooltip. Apply the following consistent icon vocabulary across themes:
| Control | Color | Content/action |
|---|---|---|
| Small gold coin | #E8C46A | "Vendor Price": applicable verified reputation standings and corresponding purchase prices only (or fixed/base price where applicable). Follow PRICING.md. |
| Circled exclamation point | #E2C75B | Evidence nuance: short title, one to three concise sentences about a narrowly scoped non-blocking uncertainty on an otherwise supported entry; relevant source link when available. |
| Circled information i | #8CD9FF | Additional useful but nonessential context; concise title and explanation. |
| External-link arrow | #AEBFD1 | Direct link to a supporting reference, not a popover unless additional context is warranted. |

The informational popover uses the shared compact near-black surface, fine restrained border, appropriate icon/title color, readable body and small reference footer where needed. Hover/focus and click/tap open the popover; pointer can move inside; Escape or outside dismisses; preserve keyboard/touch access and offline body. External-reference controls navigate directly. Keep essential instructions, eligibility, purchase units and prerequisites visible in the guide. Do not put market prices, discount percentages, elaborate calculations or irrelevant vendor metadata inside the coin. Do not use evidence notes to rescue unsupported data or incomplete mandatory routes. Avoid unnecessary repeated information icons. Use the exact relevant reference URL in production, not a generic database homepage. See TOOLTIPS.md and PRICING.md.

## 6. Comparison charts — owner approved
Use horizontal bars as the preferred quantitative comparison format where appropriate, with item/entity names, relevant skill or level requirements, common proportional scales for comparable values, and exact numeric values with units beside bars. Use the approved semantic stat colors in section 3; decorative surface/track/trim styling inherits the selected theme. For example, a spell-damage food progression uses spell-damage accents and labeled Cooking requirements; an equipment comparison can use separate labeled Strength and Stamina bars. Do not conflate different units or combine incomparable statistics into arbitrary scores. Separate scales clearly when different units require them. Item labels retain bracketed rarity-color hover/click/tap tooltips; use accessible HTML labels/controls even if the bars themselves are SVG. Provide accessible numeric table or text equivalents, readable legends and responsive layouts, offline without external chart libraries. Use a zero baseline for ordinary magnitude bars and actual comparable values, no misleading scaling. Line charts, pie charts, stacked bars and other formats are available only when their structure meaningfully suits the verified data. Do not generate charts simply to decorate a guide or invent figures to fill one. Skill-up charts continue to use the dedicated shared-axis format in section 2.

## Review queue (not yet newly approved)
7. Quests and unlocks
8. Calculators
9. Farming and location references
10. Quick reference
11. Typography and formatting
12. Layered themes
13. Guide layout/navigation

Previously approved project policies remain in effect while component reviews proceed. Do not mark queued proposals as newly approved. Update this document and reconcile older examples when owner approves refinements.
