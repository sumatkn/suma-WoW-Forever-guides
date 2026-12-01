# Vendor pricing and reputation tooltips
Date: 2026-12-01. Owner requirement: vendor prices and faction reputation discounts accessible through a small gold coin hover tooltip; avoid potentially stale Auction House prices.

## Default policy
- Publish verified NPC vendor purchase costs (not vendor sell values), including required tools, ingredients, recipes, books and other purchasable items. Verified trainer or other fixed fees may use the same coin treatment with an accurate fee label. Do not assume fees receive vendor discounts.
- No AH or player-market price estimates by default. Non-vendor items still appear with quantities and acquisition options; no vendor coin if no verified vendor offer. Do not treat missing price as zero or suggest an unavailable vendor.
- Keep route guidance, quantities, vendor locations, binding, required/optional status and material restrictions visible. Prices for individual entries reside in the gold coin preview. If the user explicitly requests market estimates or enters personal prices, keep those separate from canonical vendor costs and do not imply current market data without evidence.
- Use Wowhead first, supplemented as required by current Forever sources. Verify base purchase price, vendor identity, faction/access, package quantity, alternative currencies, stock restrictions, reputation requirement, actual applicable reputation faction, discount policy and rounding. Do not assume any universal 5/10/15/20 percent ladder, or import Classic rules without Forever applicability. A vendor with no applicable discount should display the established rule, not fictitious tiers. If only base price is substantiated, show only that price; an evidence note may explain a meaningful non-blocking uncertainty, and unsupported discount rows are omitted.

## Coin interaction
Use a small original or permitted gold coin icon, consistent across all themes, with accessible name such as "Vendor price: [item name]". Hover/focus shows the preview; tap/click opens or pins it; Escape/close/outside click dismisses. Follow docs/TOOLTIPS.md for viewport positioning, focus, touch and offline operation. A larger hit target may surround the small visual coin. Do not rely on color or title attribute alone. No external dependency.

Contents where applicable:
- Vendor name, reputation faction and exact source link.
- Undiscounted purchase price with actual gold/silver/copper units; distinguish individual unit, vendor pack and required quantity.
- Each verified applicable reputation tier, percentage discount and resulting purchase price. Identify base/no-discount and any reputation purchase gates. If multiple vendor offers differ, separate them; do not combine cheapest vendor prices from inaccessible routes.
- Cost for the required purchase quantity, if useful. Include pack rounding and spare quantity where applicable.
- Use gold/silver/copper glyphs or explicit text labels; show alternative currency separately where relevant rather than inventing an exchange rate.

## Totals and checklist behavior
The requested icon treatment covers per-item pricing. As a proposed usability decision, retain compact overall vendor-only required/optional/remaining totals (or a coin-triggered summary if layout benefits), with a stated base-price assumption by default. Do not present a vendor subtotal as the complete gold cost of leveling. Keep trainer fees separate or explicitly include them with a clear label. Unpriced or market-dependent materials are quantities, not zero-cost entries. If a reputation selector is later added, apply it per vendor reputation faction or explicitly scoped group; do not use one global rank as the player's actual standing with every vendor. Update remaining and aggregate costs from the same computed values as each coin preview. No selector is required for initial implementation.

## Data and validation
Price records reference offer/vendor ID, item/service ID, currency and integer copper amount (or separate alternative currency), purchasable pack quantity, relevant reputation faction ID, discount policy/version ID, price basis and source/evidence status. Discount policies describe applicable tiers, percentage/basis points, eligibility, order of operations and rounding verified for the game; do not derive a base price from an already-discounted listing without evidence. Distinguish unknown, no vendor offer, no discount and genuinely free. Use integer currency arithmetic and verify exact per-transaction rounding/pack behavior before deriving totals. Record alternative offers independently.

Test base price, each supported discount tier, no discount, reputation-gated purchases, pack sizes, multi-vendor faction differences, unpriced rows, mandatory vs optional totals, checklist remaining costs, keyboard/touch and offline operation. Verify chart/table/tooltips share canonical values. Render fallback price text in print or no-JS view if needed for access. No actual game price or reputation rates have been established by this specification.
