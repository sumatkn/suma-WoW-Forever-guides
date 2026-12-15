# Guide format and visual standard (approved direction v0.2; detailed visual tokens proposed)

## Default content organization (adapt to the request)
1. Header: project identity, descriptive title, game edition, class/spec/faction/race where applicable, level/skill span, version, verified date and status.
2. Quick reference: primary targets, key choices and prerequisites.
3. Local section navigation.
4. Shopping/preparation: separate required progression and optional/class-specific sections; flat purchase rows with vendor/trainer, zone and coordinates on each row, individual coin tooltips, totals, binding and requirements. See [COMPONENTS.md](COMPONENTS.md).
5. Main progression: chronological, skill/level bands, actions, estimated quantities, alternatives and prerequisites.
6. Mechanics and comparisons: only charts that improve decisions; include numeric table/text equivalents.
7. Equipment, consumables, quests and unlocks.
8. Farming/acquisition reference and class-specific recommendations.
9. Supported exceptions and rare options, sources and changelog. Keep detailed unresolved research in development records; use compact evidence-note markers on supported entries when a specific non-blocking uncertainty is useful to the player.

The sequence is a starting point, not a mandatory chapter count or fixed page layout. Sections and their order are conditional by guide type and user objective; omit irrelevant sections rather than fill them with boilerplate. The Mage Fishing & Cooking chapter structure is specific to that combined profession/class guide, not a global rule. Select appropriate comparison charts, shopping checklists, route tables, equipment, maps or other components according to [production workflow](PRODUCTION.md). Never invent measurements, coordinates or shopping requirements merely to populate a template. A concise quick reference may appear ahead of detailed data; a more comprehensive end reference may be useful instead or additionally. Avoid redundant summaries and use the approved digital-first quick-reference component in COMPONENTS.md section 10.

## Approved component conventions
[COMPONENTS.md](COMPONENTS.md) records owner-approved reusable component requirements and the remaining review queue. Newer approved rules take precedence over older sample layouts.

## Table conventions
| Table | Required columns when relevant |
|---|---|
| Shopping | Item/recipe, quantity, requirement, gold coin price tooltip where verified, binding, acquisition/vendor/zone/coordinates, required/optional |
| Progression | Skill/level range, action, materials or quantity estimate, location, prerequisites, alternative |
| Buffs | Item, effect/value, duration, requirements, reagents, source |
| Farming | Raw item, source, zone/subzone, pool/open water, effective skill/time, intended use |
| Equipment | Item, benefit, requirements, source, binding |
| Quests | Quest, NPC/location, requirements, objectives, reward |

Use exact in-game names; distinguish raw ingredients, learned recipe and crafted output. Use en dash for ranges; gold/silver/copper units, clear coordinate order (x, y), explicit character vs profession level. Mark BoP, BoE or tradeable with text. Do not infer missing binding data; omit unsupported entries or withhold a route where binding matters. Show estimates and assumptions. Do not repeat identical large tables in prose.

## Visual language
Follow approved typography baselines in COMPONENTS.md section 11: serif titles/headings, sans-serif body/tables/tooltips, 15px body, 13–14px tables, 12–14px tooltips and responsive readable scaling. Preserve semantic colors, numeric alignment, unobtrusive textures and themed headings. Quick-reference content and typography are reusable conventions rather than a required fixed chapter layout.
Shared design language: subdued crafted surfaces, restrained ornamental details, readable serif headings and system sans-serif body. Charcoal/ink and antique gold are useful examples, not mandatory colors for every theme. Compose the palette, materials and motifs from the relevant faction, race, class and subject layers. Use CSS and original vector ornaments rather than game asset extraction. Lore-related motifs must fit the class or subject. Avoid decorative overload, glossy SaaS dashboards and generic skull/cathedral styling.

Mage-specific example tokens (not global defaults):
| Token | Mage prototype | Use |
|---|---|---|
| background | #0b101b | page |
| surface | #141e2d | sections |
| border | #364b63 | structure |
| text | #e2ebf5 | body |
| muted | #aebfd1 | supporting information |
| gold | #d5b778 | trim, headings, money |
| class accent | #8cd9ff | mage/frost, links |
| secondary accent | #c9a6ff | mage/arcane |
| warning | #ffb49e | binding, caution |

Preserve semantic skill colors across themes: orange #e99a4c, yellow #e2c75b, green #68b77d, grey #7e8998, with explicit labels/legend. Do not use color alone for meaning. Keep spell damage, intellect, fishing and attack power distinguishable with labels.

Use the composable [theme specification](THEMES.md) in owner-defined order faction, class, race, content (activity/objective/location heritage), based on Wowhead, Warcraft Wiki and Petopia Forever as appropriate. Faction-specific paths must be explicitly labeled in mixed-faction guides, regardless of theme. Race is optional and never inferred from class; a visual preference must not silently change guide eligibility or routes. Semantic colors override all decorative palettes.

Mage motif: arcane sigil, restrained frost/arcane highlights. Rogue motif proposal: leather/iron, shadows, muted amber; Warrior proposal: forged metal, battle-worn red/brown. These are draft directions, not approved individual palettes.

## Digital-first location and reference standard
Follow COMPONENTS.md section 9 throughout every guide. Research and attach precise location/subarea, NPC/source and coordinates or actual routes/ranges wherever applicable. General zones are acceptable only when genuinely representative, not for research or space convenience. Prefer compact interactive previews on names/location controls for detailed contextual data; retain mandatory instructions and the approved per-row shopping acquisition fields inline. Optimize the interactive reading experience first; print is a fallback rather than the design model.

## Layout and interaction
Single column reading flow; limited multi-column summaries when space permits. Table wrappers scroll horizontally without overflowing the entire page. Use readable sizing, visible keyboard focus, labeled controls, semantic headings and table headers, contrast checks, responsive and print styling. No autoplay or distracting motion.

Shopping lists use compact gold coin price controls listing only applicable reputation standings and corresponding verified purchase prices, not per-row inline prices or default Auction House estimates. Keep quantities, source and required/optional status visible; provide labeled vendor-only totals and explicitly distinguish unpriced materials. See [PRICING.md](PRICING.md).

Shopping lists use stable item IDs, derived totals and locally saved state, with copy remaining and explicit reset. No hidden state tracking or telemetry. Calculators show formula/units and valid ranges. Charts must be readable offline and without color alone; static data should remain usable without JS. Prefer HTML/CSS/SVG and native controls; no external CDNs.

## Content voice

Write for the stated reader, including the returning player who may know a different edition. Apply the [instructional checks](PRODUCTION.md#content-acceptance) to new work and revisions.

- Begin each decision with a practical recommendation and the reason to follow it. Give the exception where it changes the action. If the choice depends on circumstances, name those circumstances.
- Use complete, natural sentences for instructions. Short labels work in tables and controls. Keep the explanation proportional to the decision. Give a worked example for a difficult choice and avoid repeating obvious steps.
- Use the exact Forever names of abilities, items, quests, NPCs, factions, locations and systems. Check the relevant edition and rank. Label author-created builds and categories by purpose. Do not imply that an editorial label is a game term.
- Explain unfamiliar mechanics and abbreviations at first use, including when a player can enter a guide midway. Prefer the action to shorthand. Name the interface panel before giving a default key. Explain the consequence of a mistake.
- Use descriptive headings. Keep implementation notes, unresolved research tasks, test results and editorial scoring out of player-facing prose. Show necessary conditions and supported caveats where the player makes the decision.

For example, replace “Keep your Gouge target clean” with “If you need Gouge to keep an enemy out of the fight, stop attacking them and avoid applying bleeds. The next damage tick can break Gouge early.”

Use thematic titles alongside descriptive headings where helpful. Avoid unsupported superlatives. Give concise source links and last-checked dates. Keep internal evidence classifications and speculation out of the guide. Omit weakly supported claims. For a supported entry with a specific non-blocking uncertainty, use an amber exclamation-point marker with a short note and optional source link. Follow the [preview rule](TOOLTIPS.md#superseding-interaction-approval-2026-12-01) for this marker. Open it only by click, tap, Enter or Space. Keep essential gameplay conditions inline. Retain genuine estimates and supported alternatives. Use Wowhead as the primary reference, write original prose and credit sources.

## Comparison charts and informational controls
Apply approved COMPONENTS.md sections 5–6. Prefer proportional horizontal comparison bars with exact numeric labels, consistent units, approved stat colors, requirements and item previews. Other chart types are conditional on the data. Use distinct gold vendor coin, amber evidence, blue context and neutral reference controls; keep essential information inline.

## Quests, unlocks and calculators
Apply approved COMPONENTS.md sections 7–8. Quest requirements and objective sequence must be actionable and visible; use persistent objective checklists for involved chains and compact tables for simple quests. Calculators are conditional, compact, immediate, canonical-data-driven and offline; display formula, units, valid input ranges and relevant stacking restrictions.

## Final guide quality
Apply [QUALITY-REVIEW.md](QUALITY-REVIEW.md) after the generated guide is verified. Judge the actual reader experience against the original request, not just conformity to the template. Correct omissions, inconsistency, visual or functional defects, and unnecessary clutter before publication readiness.

## Entity tooltips and evidence notes
Apply [the tooltip specification](TOOLTIPS.md) throughout guide types. All item names use [Exact Item Name] in rarity color without underline, open the local item tooltip by click, tap, Enter or Space under the [preview rule](TOOLTIPS.md#superseding-interaction-approval-2026-12-01), and have a small Wowhead icon/link to the exact Forever item record at the bottom of the preview. Other supported entities expose their exact records and relevant previews. See COMPONENTS.md and TOOLTIPS.md. Provide keyboard and touch interaction, offline fallback and a clear route to the source. Distinguish evidence notes from game quest icons and do not use color alone.


## Binding Mage reference
For revisions of `mage-fishing-cooking` only, follow [MAGE-DESIGN-REFERENCE.md](MAGE-DESIGN-REFERENCE.md). Its archived original governs that guide's visual fidelity; the generic template and rejected implementation are not authority for that correction. Other guides use their own composed visual identity and appropriate content structure under [THEMES.md](THEMES.md) and [PRODUCTION.md](PRODUCTION.md). Owner rejection reopens the affected guide's review. Targeted corrections and rendered comparison, including tooltip-content audit, must precede renewed acceptance.

Edition authority: only Forever-applicable gameplay data is authoritative. A credible Classic-only fallback for an unavailable Forever field is visibly marked by the adjacent amber ! evidence note explaining the source edition, absence of confirmation and practical nuance; see RESEARCH.md and COMPONENTS.md. Do not silently merge editions.
