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

## 2. Skill progression — owner approved for now
Use actionable chronological progression tables with skill ranges, action/recipe/node, estimated quantities and materials, relevant location, prerequisites/rank gates and alternatives. Use a meaningful difficulty label where applicable; distinguish actual skill from effective skill and profession rank gates from character level. Do not impose crafting fields on gathering or unrelated guide categories.

Where skill-up thresholds are relevant, use a horizontal proportional chart with one shared labeled skill axis, aligned recipes/nodes, explicit numeric thresholds accessible in a companion table or labels, and legend. Do not use independently normalized bars for different recipes. Use orange #E99A4C, yellow #E2C75B, green #68B77D and grey #7E8998 as fixed semantic colors across decorative themes. Orange highest skill-up potential; yellow reduced; green low; grey none. Do not invent rates or assume a threshold applies to Forever without evidence. Unlearned/below required skill is distinct from grey. Include text/numeric equivalents and responsive overflow confined to chart/table. Actual game difficulty rules and thresholds are verified during guide research.

## Review queue (not yet newly approved)
3. Data tables
4. Item/entity links and in-game tooltips
5. Informational tooltips (cost, evidence nuance and context)
6. Comparison charts
7. Quests and unlocks
8. Calculators
9. Farming and location references
10. Quick reference
11. Typography and formatting
12. Layered themes
13. Guide layout/navigation

Previously approved project policies remain in effect while component reviews proceed. Do not mark queued proposals as newly approved. Update this document and reconcile older examples when owner approves refinements.
