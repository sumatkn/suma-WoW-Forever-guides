# Building and reviewing guides

Python 3.10+ with the standard library builds the artifacts. Readers open a file in dist directly. JavaScript, CSS and original theme ornaments are inline. No host, account, remote script or dependency installation is required for reading.

```sh
python scripts/build.py
python scripts/build.py --check
python -m unittest discover -s tests
python tests/browser.py
python scripts/build.py --release-check --guide mage-fishing-cooking
```

Browser verification uses the Python Playwright package and its Chromium installation. Set CHROMIUM_PATH to use an installed compatible Chromium executable. The release check reads the review for the selected guide. Omitting --guide checks both, including blocked drafts. It does not publish. A different artifact hash or authoring-data digest reopens review.

## Author a guide

1. Resolve the request into a manifest under guides/. Capture the original wording, practical objective, eligibility, theme, edition, range, assumptions, required sections and selected components. Choose switches in actual content when the goal or eligible faction changes.
2. Add edition-specific references in data/sources.json. Research Wowhead editorial coverage, entity records and applicable comments. Distinguish historical comments, preview material and current live information. Put discrepancies in research/. The renderer does no research.
3. Reuse stable internal keys in data/entities.json. Each entity has a type, optional game ID and exact Forever URL, source, publication status and offline description. Structured preview fields have their own source and status. Unknown values may be null. Render only live fields. A mandatory reference to an unsupported entity, offer or source is an error. Keep contested facts out of prose.
4. Use data/recipes.json for the learning scroll, skill, station, reagent IDs/quantities, output item and difficulty boundaries. Null output quantity means the number of dishes per craft is unverified and unavailable for yield calculations. Route estimates count crafts and inputs. Nodes use the same ordered numeric difficulty boundaries. Unlisted late-game thresholds stay null.
5. Vendor offers carry an item or service reference, named seller, scope, location, coordinates when available, pack quantity, currency, purchase basis, status and evidence. The default offer ID matches the entity key. A shopping row may select a different offer ID for the same item. Define an offer-specific reputation policy only for documented standings and prices. Calculate undiscounted subtotals with integer copper and whole packs. Keep optional supplies, trainer fees and gathered ingredients distinct.
6. Select sections by type. A route validates contiguous bands against its scoped skill range, entity thresholds and declared required shopping dependencies. Shopping rows use stable section/item keys. A table is for authored comparisons or instructions. Threshold tables generate labeled values and scaled difficulty bands from the same record. Ranks use canonical records. The calculator sums bounded input values and documents the formula. In prose, double brackets around an entity key insert its local preview. Item references render as literal [Exact Item Name] in verified rarity color without underline; hover/focus/click/tap opens preview and the small Wowhead icon/link footer navigates to the exact Forever item record. Non-items follow their relevant entity conventions. Implementation must match COMPONENTS.md and TOOLTIPS.md; current hover underline/footer asset require correction. A reviewed, non-blocking note specifies a target entity in its section. Multi-faction sections may specify their faction explicitly. Decorative layers never grant access.
7. Edit the shared compiler, JavaScript or theme roles for new presentation needs. Themes assign independent faction, race, class and subject tokens. Existing guides exercise Horde/Mage/angling and Alliance/mining. Race overlays are opt-in. The semantic difficulty palette remains fixed.
8. Generate, run checks, open the actual files and follow docs/QUALITY-REVIEW.md. For each guide retain the exact artifact SHA-256 and source_revision (SHA-256 of UTF-8 Python json.dumps([manifest, database], sort_keys=True, ensure_ascii=False)). Record all rubric results and corrective iterations under reviews/. A changed shared dataset conservatively reopens both reviews even when the HTML is unchanged. Passing tests alone cannot create a passing review.

## Location and acquisition components pending implementation
Extend/reuse canonical entity and acquisition records to represent named subareas, source NPC IDs, fixed coordinate pairs, distributed ranges/routes and relevant evidence/conditions without inventing precision. Reuse them in every relevant reference, including chart labels, quick reference, quest chains, progression and shopping. Implement accessible compact NPC/location or acquisition popovers with hover/focus/click/tap, offline content, exact source links, and no-JS disclosure; preserve the game-item and coin content boundaries. Shopping continues to display per-row seller/zone/coordinates. Test the same record across multiple contexts and check fixed versus distributed sources, missing coordinates, correct faction access, touch, viewport and no-JS. Roaming/distributed records must expose a supported search starting area and optionally an evidence-grounded approximate starting coordinate, clearly distinct from exact spawn points; validate coordinate role and displayed label. See COMPONENTS.md section 9. No renderer or data changes are claimed by this specification.

## Component review additions pending verification
Implement and verify the approved informational icon/popup vocabulary and comparison chart contract in COMPONENTS.md sections 5–6. Chart labels that represent items must support the same bracketed hover/click/tap tooltip as table/prose references; preserve semantic colors and proportional scales. Check the actual content of each popup and link target, not only opening and closing. This documentation approval does not establish that the current components conform.

Verify quest objective ordering, prerequisite gates, persistent scoped checklist IDs, reset and progress display against COMPONENTS.md section 7. Calculator verification must exercise valid/invalid input, zero/maximum values, actual stacking and caps, immediate updates, reset and offline/manual fallback according to section 8. Reuse canonical facts and distinguish illustrative fixtures from actual game data. These are approval-driven verification requirements, not a claim that the current implementation has passed them.

## Boundaries tested

The browser suite exercises local file URLs with the network offline, three viewport widths, local source previews, coins, evidence notes when present, focus/touch/hover, dismissal, check/reload/reset, unavailable clipboard and storage, numeric validation, PDF generation and reading with JavaScript disabled. Unit tests exercise failed route coverage, missing supplies, incompatible themes and offers, invalid thresholds, exact-edition URLs and pack arithmetic. Live Wowhead scripts, game-client automation and hosting are outside the build.

### Shopping by required and optional purpose
The next renderer revision must follow [COMPONENTS.md](COMPONENTS.md): required efficient progression first, optional/class-specific second, flat lists with per-row seller/zone/coordinates for every vendor purchase and training fee. Class relevance is independent of necessity, with deduplicated items and separate visual emphasis. The old vendor-grouped specimen is superseded. This is a pending implementation change.

The Mage manifest uses ordered shopping groups and budget labels. Each row has one purpose group, one required/optional designation and, for priced rows, one budget category. Keep required and optional budget categories distinct. A dual-purpose recipe appears once with its additional use in the description. The compiler derives the budget and live checklist values from the same quantities, pack sizes and base prices. Gathered rows count toward completion with no purchase value. Preserve item and section identifiers when regrouping to retain saved checkmarks.

## Theme selection boundary
Theme layer choices are independent of guide identity and chapter arrangement. The current Mage class branch in src/guide.py also loads guide-specific CSS and injects a fixed title. This coupling must be removed during targeted renderer correction: keep class tokens and ornaments reusable and select the reference-specific layout/style/title through the guide ID or explicit manifest presentation profile. Do not hardcode nine chapters or Mage colors for unrelated manifests. Test Alliance Mining and a different Mage guide manifest (synthetic layout fixture, not new gameplay research) for absence of reference-specific title and layout leakage; verify class accents and selected faction/race/subject remain correct. This is pending implementation, not a completed test.

## Mage chapters and item facts

The manifest groups individual components into ordered chapters. Food cards and bars read the same item bonus. Quest checks have a separate saved-state key from purchases. Seller scope and reputation faction are independent. Each vendor offer selects the shared documented discount rule; the compiler applies it to its base pack price.


## Binding Mage reference
For revisions of `mage-fishing-cooking` only, follow [MAGE-DESIGN-REFERENCE.md](MAGE-DESIGN-REFERENCE.md). Its archived original governs that guide's visual fidelity; the generic template and rejected implementation are not authority for that correction. Other guides use their own composed visual identity and appropriate content structure under [THEMES.md](THEMES.md) and [PRODUCTION.md](PRODUCTION.md). Owner rejection reopens the affected guide's review. Targeted corrections and rendered comparison, including tooltip-content audit, must precede renewed acceptance.

For theme corrections implement the explicit faction → class → race → content hierarchy, with named token roles and no accidental overrides by object iteration order. The existing subject key may represent content. Retain source evidence for lore/color/appearance choices. For pet data use both Wowhead and Petopia Forever as primary references; verify current live applicability. No runtime change is implied by the documentation approval.

## Strict Forever authority / Classic fallback — pending implementation
Audit existing canonical sources for actual Forever applicability (including Petopia and Wowhead). Reject implicit Classic-as-live substitution. A Classic-only reference must be a separately typed field-level fallback with documented unsuccessful Forever research, actual Classic source, and an adjacent amber ! note on all rendered occurrences. Keep it out of definitive totals and mandatory route guarantees; test rejection of unmarked fallbacks and conflicts with available Forever evidence. See RESEARCH.md. No existing data audit or renderer change is implied by this policy commit.

## Quick reference and typography approval — pending verification
Implement/reuse objective-specific compact quick-reference tiles/tables with canonical values, item and location previews, visible essential restrictions and marked Classic fallback where applicable. Implement responsive typography tokens per COMPONENTS.md sections 10–11, without coupling the style to the Mage guide. Verify numeric alignment, contrast, heading hierarchy, text zoom, desktop/mobile readability and tooltip accessibility in the actual rendered candidate. No production change implied by approval.

## Layout/navigation approval — pending implementation verification
Apply COMPONENTS.md section 13. Test actual section anchors, internal links, compact persistent navigation, return-to-top, narrow-screen behavior, focus and scroll offsets, tooltip interaction, scoped persisted checklist/calculator state, resets and unavailable-storage/no-JS fallback. Select guide-specific section structure and theme; do not hardcode Mage chapters. The completed component design review is not a production pass; existing renderer/data deficiencies remain open.
