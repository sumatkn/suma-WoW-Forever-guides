# Architecture and delivery (approved direction; implementation proposal)

Keep the source maintainable and the reader's artifact simple. A static build can assemble standalone HTML files with embedded CSS, data and JS. Proposed implementation: plain HTML/CSS/JS with a small offline build script (language/tooling not finalized). No framework requirement.

```
docs/                  project standards and decisions
templates/             content and HTML shells
archive/               unchanged historical drafts
data/
  sources/             evidence records
  items/               canonical IDs, names, effects
  recipes/             inputs, outputs, requirements, thresholds
  acquisition/         vendors, quests, drops, zones
guides/
  professions/         guide-specific route and recommendations
  classes/             future class-specific guides
src/
  components/          reusable markup and interactions
  themes/              shared, faction, race, class and subject tokens
scripts/               validation and build
tests/                 data and behavior checks
dist/                  generated self-contained HTML
```

Natural-language guide intake resolves an explicit request manifest (scope, objective, assumptions, route constraints and required components). A research-capable authoring agent populates and validates structured data; a deterministic build renders it. A static renderer alone cannot research or interpret new prompts. See [PRODUCTION.md](PRODUCTION.md) and repository-root AGENTS.md.

The implemented file layout and data contracts are documented in [IMPLEMENTATION.md](IMPLEMENTATION.md). Canonical collections currently use one JSON file per record type in data/. The earlier directory sketch above records the foundation design.

## Data contracts
Stable internal ID separate from game ID; game ID may be null. Use structured fields, not formatted prose, for numerical facts. Store currency as integer copper, duration in seconds, quantities in units, coordinates as numeric x/y plus zone, profession thresholds as explicit orange/yellow/green/grey skill boundaries. Preserve source references and status per field as internal metadata. Use null for unknowns. Build a publication projection that excludes unsupported claims, unapproved provisional records, internal research notes and planned-as-live facts. Allow explicitly reviewed evidence-note objects for non-blocking uncertainties on supported entries; the uncertain fields must not contribute to required steps or numeric calculations. Generate local tooltip previews from canonical data. Optional online Wowhead integration is an enhancement, not a dependency; see [TOOLTIPS.md](TOOLTIPS.md). Validate that filtering leaves complete routes, consistent totals and no dangling references; fail the build for incomplete required content. Distinguish live, planned and historical versions.

Recipes reference item IDs, reagent quantities, output quantity, profession, thresholds, acquisition IDs, level/skill requirements and station. Acquisition records include type, faction, NPC/quest/zone, coordinates, binding and price (if vendor). Guide records reference canonical IDs, define routes, class priorities, required/optional selections, route assumptions and estimated craft quantities. Do not duplicate shared item data by class, race or faction. Guide scope (eligible faction/race/class and route variants) is distinct from presentation metadata (faction, race, class, subject theme IDs). Resolve CSS tokens by explicit role rather than arbitrary last-writer wins; validate compatible combinations and use neutral defaults for broad scope. See [THEMES.md](THEMES.md). Vendor price records and faction-specific discount policies feed coin tooltips and vendor-only cost summaries. Store verified undiscounted purchase price and purchase unit, currency, source/vendor, reputation faction and policy ID; keep unpriced rows distinct from zero. See [PRICING.md](PRICING.md). Use stable checklist IDs including guide/route context where necessary; version persisted state and handle unavailable storage gracefully.

## Git workflow
Default branch holds accepted changes. Use feature branches and reviewable PRs. Keep research updates separate from rendering changes where practical. Use concise commits; record data corrections and design decisions. No credentials, tokens, personal data or unlicensed media. The repository is public.

## Reusable acquisition/location records
Store supported specific source identity, zone/subzone, fixed coordinates or area/range/route, access conditions and field evidence in canonical acquisition/location records, with stable IDs referenced from all relevant guide components. Do not flatten broad zones into false point precision. Local location popovers reuse this data to provide digital-first contextual disclosure independently of game-item and vendor-price tooltips. See COMPONENTS.md section 9; schema and renderer extension pending.

## Theme and layout isolation
Separate the common components and semantic styles from composable role tokens/assets and optional guide-specific layout overrides. Select guide-specific overrides by explicit guide identity or manifest layout ID, never merely by class/faction. Class overlays may supply the class palette and sigil to different guides but must not hardcode a guide's title, section layout or subject. The current renderer has a class-based branch loading mage.css and injecting The Mage’s Grimoire; split guide-specific styling and title from reusable Mage class tokens when correcting the renderer. Do not introduce this coupling for other classes. Preserve existing accepted output where possible; verify a new Mage guide and a class-independent guide can select distinct content layouts without inheriting the reference guide's title or nine chapters. This is an implementation requirement, not a claim the refactor is already complete.

## Validation
The build/release process must support the mandatory final rendered-artifact quality review in [QUALITY-REVIEW.md](QUALITY-REVIEW.md), retaining review evidence and identifying the exact output revision reviewed. Automated tests are necessary where applicable but cannot by themselves establish editorial or visual quality. A changed release candidate must be reverified and reassessed; a failed or incomplete quality review blocks publication-ready status.
Check references, duplicate IDs, valid status/source combinations, nonnegative integer prices/quantities, sorted skill thresholds, rank gates, aggregate totals, guide route gaps, source coverage and generated HTML. Verify accessible table headers and labels, keyboard, no network dependencies, mobile width, print, storage/copy/reset fallbacks, chart and table consistency. Test neutral, Horde, Alliance, race-specific and mixed-faction variants for contrast, semantic color preservation, clear route labels and offline rendering.

## Delivery
Distribute each guide as standalone HTML (no server required); optionally build a browsable index and GitHub Pages later, after approval. Version guides and data separately when appropriate. Preserve previous releases and changelogs. Potential GitHub Pages hosting with offline downloads is approved as a direction; actual deployment, exact build stack, licensing and release authorization remain open. Do not merge the foundation PR without explicit approval.

For roaming/distributed location records, distinguish a search-start area or landmark and optional representative starting coordinate from verified fixed or observed spawn coordinates. Store coordinate role, precision, evidence and derivation where applicable; label approximate search-start coordinates in the guide. See COMPONENTS.md section 9.

Theme-role metadata follows the explicit owner hierarchy faction, class, race, content (existing `subject` field may represent the content layer without a schema rename). Store theme evidence URLs and separate documented values from designed complementary tokens. Resolve by explicit role, not last-writer-wins. See THEMES.md. Runtime conformance remains pending.

## Edition-safe fallback projection
Keep claim-level source edition, applicability, evidence status and fallback reason separate. Represent credible Classic-only fallback distinctly (e.g. `classic-fallback`), record the Forever search and source, and project it only with an adjacent amber evidence marker and exact source link. Never coerce fallback to live/corroborated Forever, use it in authoritative aggregates, or invent a Forever entity link. Validate every rendered occurrence and block release where required mechanics remain unresolved. See RESEARCH.md. Schema/renderer conformance pending.
