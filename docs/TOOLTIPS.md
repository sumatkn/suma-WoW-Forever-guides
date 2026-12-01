# Entity tooltips and evidence notes (design specification)
Date: 2026-12-01. Owner-requested interaction direction; implementation details proposed.

## Purpose
Thottbot-style progressive disclosure: show the name, comparison value and actionable data in the guide; expose full entity details without opening another page. Provide the exact database link for deeper research. Apply to items, recipe items, crafting spells, abilities, buffs, NPCs, quests and other supported game entities.

## Wowhead integration
Primary reference: https://www.wowhead.com/forever/tooltips (checked 2026-12-01). Wowhead documents its embeddable script at https://wow.zamimg.com/js/tooltips.js, configurable name/color/icon handling and hover/tap previews across entity types. Prefer exact verified https://www.wowhead.com/forever/... URLs and test the resulting version and entity. Do not assume the default domain is Forever. Keep recipe teaching items, crafting spells and crafted outputs distinct.

Use local tooltips as the default for self-contained HTML; derive them from verified, permitted canonical facts, not wholesale copies of third-party tooltip HTML or asset caches. Optional online Wowhead-powered tooltips may be offered on the hosted edition after live tests and review of provider terms/privacy. Do not require the script for offline operation; no external script in the offline build by default. Preserve exact links whether enhancement works or not. Keep locally verified labels and prevent unwanted auto-renaming or duplicate icons. Only one preview provider active per trigger; avoid duplicate overlays. Never silently display a different WoW edition. Online mode is not yet tested; the documentation confirms capability, not end-to-end behavior.

## Presentation
Near-black navy panel, fine metal border, restrained shadow, left-aligned compact text, standard WoW rarity colors (poor #9d9d9d, common #ffffff, uncommon #1eff00, rare #0070dd, epic #a335ee, legendary #ff8000; check contrast on actual background), green beneficial effects, red unmet requirements only when known, gold flavor or source notes. Match the game hierarchy, do not invent absent fields. Use optional small icons only from permitted assets; no extracted or cached art without permission. Rarity independent of class color. Use title, binding, slot/type, stats, requirements, effect/duration and source where relevant and substantiated. Keep crucial comparison values and mandatory requirements in main tables. No simulated character state.

## Evidence notes
For permitted Classic-only fallback (RESEARCH.md), use the established amber circled ! adjacent to the specific affected field. The note title is 'Classic reference'; explain that the cited value comes from Classic, no applicable Forever confirmation was found, and why that matters. Link the exact Classic source, not a fabricated Forever equivalent. Keep item facts and source links edition-correct; if a fallback appears inside an item or other preview, expose its marker/note with accessible interaction or a compact distinct evidence disclosure rather than pretending it is a verified Forever tooltip line. No mandatory guarantees or definitive totals based on fallback.
A small amber circled exclamation point adjacent to the specific affected field, not the whole guide. Accessible label: Evidence note (field name). Short title, one to three sentences explaining precisely what is established and what is not; link to relevant Wowhead page/comment or supplementary evidence if available. Use rarely and only when meaningful. Example: a known item has conflicting player-reported drop-rate estimates; omit the number from the table and explain the disagreement in the note. Do not use the icon to include fabricated or weakly supported items. If uncertainty affects a mandatory route, resolve it or choose a supported route; never hide a material prerequisite or a condition that changes the recommended action. Keep full research records separate. The repository is public; internal means not rendered to the player, not confidential.

## Vendor price coin
A small gold coin opens a compact "Vendor Price" tooltip containing only applicable reputation standings and corresponding verified purchase prices (or the fixed price when no discount applies). No separate discount percentages, vendor metadata, selectors, calculators, market information or elaborate price breakdowns. Keep relevant purchase unit and requirements in the guide itself. Use the same accessible hover/focus/tap interaction contract, independent of rarity and evidence-note markers. No coin for an unverified or AH-only price; see [PRICING.md](PRICING.md).

## Approved informational controls
Follow COMPONENTS.md section 5: gold coin #E8C46A for vendor price, amber circled ! #E2C75B for evidence nuance, blue circled i #8CD9FF for concise additional nonessential context, neutral external-link arrow #AEBFD1 for a direct supporting reference. Information panels are compact near-black with restrained border and distinct title color. Link the actual supporting source when available. Essential data stays inline; avoid gratuitous icons. All popovers open on hover/focus or click/tap; the direct external-reference arrow navigates rather than opening a redundant popup.

## Location and acquisition disclosure
Owner requires digital-first location specificity across the guide. See COMPONENTS.md section 9. Attach supported specific subarea, source NPC/entity, coordinates or distributed spawn/route detail, relevant conditions and exact reference to location-dependent references. Prefer hover/focus/click/tap location/NPC-name previews or a small location control to verbose repeated descriptions. Keep authentic item panels and price-only coin panels separate. Inline shopping rows still identify seller, zone and coordinates; their acquisition trigger reveals deeper detail. Other inline content may be compact as long as the action and essential restrictions remain clear. Never manufacture spawn coordinates; preserve actual distributed/roaming location semantics and no-JS access. For such targets show a practical search starting area/landmark or evidence-grounded representative coordinate, explicitly labeled 'Search start' or 'Approx. search start', with roaming area/search route when available. Do not present the starting coordinate as a guaranteed spawn. Use one canonical record rather than duplicated prose.

## Interaction and accessibility
Hover/focus reveals a preview after a short delay; move pointer into the preview without closing it. Tap or click the bracketed item name itself (or the informational control for non-item popovers) to pin/open; click/tap outside, close control or Escape dismisses. Source link always navigates normally. Keep interactive links focusable inside a nonmodal popover (not role=tooltip if it contains interactive content); explicit control, aria-expanded and aria-controls; keyboard focus may enter links and returns appropriately on dismissal. Pure read-only previews may use tooltip semantics. Position within viewport, flip and clamp when needed, avoid overflow clipping in scrollable tables. Touch users must not need hover or a precision tap. Do not rely on title attributes or color alone. Without JS, maintain working links and readable essential data; print evidence notes if needed for meaning.

## Proposed data contracts
Entity preview: stable entity ID, type, game ID if known, verified Forever URL, display name, rarity if established, typed fields with evidence references and status. Field-level publication projection excludes unsupported values.
Evidence note: stable note ID, target entity/field, concise title/body, optional source IDs/URLs, review status, impact (non-blocking only for publication). Validate note targets and source URLs. Never put arbitrary HTML from sources into tooltip markup; escape text and allowlist link schemes/hosts where appropriate.
 
## Acceptance criteria
- Desktop pointer, keyboard and touch reveal/dismiss; item click/tap opens the local preview rather than navigating; no underlines; footer Wowhead icon and exact Forever item link work. Verify the source target and permitted icon separately.
- Correct Forever entity/type, not Retail/Classic fallback; spell rank and recipe ID tested where relevant.
- Popover stays inside viewport and is not clipped by tables; no duplicate previews.
- Offline artifact operates without network requests or external dependencies; normal links still available when online.
- Optional live integration tested for blocked scripts, unavailable service, mobile, version mismatches, privacy and duplicate UI.
- Evidence marker appears only where useful; notes short, source-linked where available, cannot hide required information or enter uncertain numbers into totals.
- No unsupported data, source claims or unlicensed assets introduced.

See templates/tooltip-demo.html for a synthetic offline interaction concept, not a final reusable component or gameplay guide.

## Item references

Owner approved: every item reference is [Exact Item Name], brackets and name in actual verified rarity color, without underline even on hover. The item name itself is the hover/focus/click/tap preview control, not a navigation link; no adjacent info icon required. Render actual ordered verified item facts locally. Where relevant, clearly separate verified recipe output and reagent details from teaching-item facts. Footer contains a small Wowhead icon and compact text link to that exact Forever item database record (https://www.wowhead.com/forever/item=ID/...). Use a permitted locally embedded icon, or retain a text link and record the asset limitation if it cannot be sourced/used. The footer is the external navigation action. Keep buying prices, route advice, drop estimates and evidence notes outside the item panel. See COMPONENTS.md for approved formatting, stat accents and rarity values.


## Binding Mage reference
For revisions of `mage-fishing-cooking` only, follow [MAGE-DESIGN-REFERENCE.md](MAGE-DESIGN-REFERENCE.md). Its archived original governs that guide's visual fidelity; the generic template and rejected implementation are not authority for that correction. Other guides use their own composed visual identity and appropriate content structure under [THEMES.md](THEMES.md) and [PRODUCTION.md](PRODUCTION.md). Owner rejection reopens the affected guide's review. Targeted corrections and rendered comparison, including tooltip-content audit, must precede renewed acceptance.

## Owner correction — lateral placement
Prefer an item/control's right side aligned to its top; flip to the left when the complete popup fits there instead. Avoid covering the next item links directly below the trigger. Clamp to the viewport on scroll and resize. If neither side fits (typically narrow screens), permit an above/below fallback, non-intercepting for transient hover; click/tap pins the panel and enables its interactive links. Preserve keyboard focus, Escape/outside dismissal and pointer access to side-placed links. Apply to all shared preview types. Test placement geometry, successive item interactions, pinning and narrow-view fallback.

Price headings include the relevant seller reputation faction. Standing groups with the same supported price may share one row. Keep uncertainty about projected fees in a separate amber evidence note, not a long explanation inside the coin preview.

## Direct-record audit and recipe projection
Separate recipe scroll fields (including its sell value) from a visually divided crafted item panel referencing the canonical output record and its own Wowhead link, sell value, and recorded stack size. Do not duplicate output text in recipe data. `tooltip.audit` records the exact source and reviewed field names, not blanket verification of all item fields. Database text is not a direct game-client comparison: where extraction loses coin-icon denominations or rarity colors, retain the draft gate until independently checked. See research/2026-12-01-item-audit.json.

## Superseding interaction approval (2026-12-01)
All tooltip types are click/tap/Enter/Space only. No pointer-hover/focus activation or delayed dismissal. One open at a time, toggle, outside click and Escape dismiss. Non-item name and information glyph constitute one native summary; external reference inside the panel opens a new tab (noopener noreferrer). Lateral positioning remains preferred; narrow vertical fallback remains accessible. This supersedes all earlier hover-preview instructions.
