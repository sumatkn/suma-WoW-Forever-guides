# Layered visual identity (design specification)
Date: 2026-12-01. Owner requested faction and race themes in addition to class themes. The owner accepted the previously presented layer samples as design references. See [THEME-PALETTES.md](THEME-PALETTES.md) for their exact preserved hex values and proposed Skyborne addition awaiting approval. These are design references, not final assets or verified client RGB.

## Objective
Maintain a recognizable Suma guide identity while expressing the relevant Warcraft faction, racial culture, class and guide subject. Aim for original-era Warcraft interface craftsmanship, rich but restrained materials and lore-appropriate symbolism. Avoid generic modern UI, excessive Gothic architecture and clutter.

## Authoritative reference sources
Owner-designated authoritative thematic, color and lore references are Wowhead Forever (https://www.wowhead.com/forever), Warcraft Wiki (https://warcraft.wiki.gg), and Petopia Forever (https://www.wow-petopia.com/forever/), used according to relevant expertise. Wowhead remains primary for general gameplay; Wowhead and Petopia are co-primary for Hunter pet information. Warcraft Wiki is authoritative for lore, culture, heraldry, class identity and historical visual context; Petopia is authoritative for Hunter pet families, appearance, tameability and related creature information, with Forever/live applicability verified. Do not assume every fact from any source is correct, current or permitted for asset redistribution. Only Forever-applicable data is authoritative for current gameplay claims; Classic-only factual fallback follows RESEARCH.md and must be visibly marked. Historical lore and decorative inspiration are not current gameplay claims; do not present them as such. Distinguish design palette choices from actual Forever game color values.
Record direct source URLs and evidence for each material theme direction (colors, symbols, motifs, materials, history and relevant game era). Use the source material as visual/lore reference, not authorization to redistribute copyrighted assets. Distinguish documented color values from newly designed complementary palettes. Use original CSS/SVG/artwork or permitted assets; no generic invented Warcraft lore.

## Composition roles
Owner-defined thematic hierarchy, in this order: **1. Faction → 2. Class → 3. Race → 4. Content of guide**. The shared base and semantic information system are infrastructure, not additional thematic layers. Compose by role rather than indiscriminate CSS overwrite. Higher layers supply the governing identity; lower layers enrich context without erasing it. When a layer is unspecified or irrelevant, omit it or use a neutral role; do not infer class or race. Content can be the activity, objective, organization, creature, zone, dungeon, regional culture or history. Its artwork may be prominent where it is the primary subject, while relevant faction/class/race identities remain distinguishable. Exact visual weights and newly proposed palettes are subject to the ongoing component design review; preserve established approved guide identities unless changed by owner.
| Layer | Role | Examples |
|---|---|---|
| Suma/base | Stable layout, headings, body typography, spacing, navigation, table structure, reusable controls | Common shell, readable contrast, responsive layout |
| Faction | Structural trim, heraldry, header materials, banner motifs | Horde, Alliance, neutral/cross-faction |
| Class | Class colors, title/accent, class sigil, character-specific visual treatment | Mage frost/arcane, Rogue shadows, Warrior forged steel |
| Race | Cultural ornament, materials, historical symbols and regional patterns | Forsaken, Orc, Troll, Tauren, Human, Dwarf, Night Elf, Gnome; examples, not an exhaustive game roster |
| Content (subject) | Activity, objective, organization, place and its cultural heritage; relevant artwork, materials and contextual ornament | Fishing/cooking, dungeon, zone, raid, reputation, creature or collection goal |
| Semantic | Game information colors and accessible labels | Item rarity, skill difficulty, currency, requirements, evidence markers |

Assign tokens by role. Do not recolor the entire document for each layer or allow a race/faction overlay to replace the class accent. Semantic colors and accessible contrast take precedence over decoration. Use one dominant decorative motif per area; subordinate details should be subtle. Keep decorative elements away from table cells and charts when they impede reading. Typography and interaction remain consistent.

## Approved faction palette specimens
| Theme | Ground | Deep material | Accent | Trim | Light detail |
|---|---|---|---|---|---|
| Horde | #201315 | #652321 | #A43A35 | #B87551 | #D8B792 |
| Alliance | #111C30 | #233C72 | #5275A7 | #D0AE66 | #E5D6B4 |
| Neutral | #201E19 | #39342B | #746854 | #BAA881 | #DDD1B9 |

Horde: forged iron, oxblood, worn bronze, angular geometry, clan-inspired ornament.
Alliance: royal blue, gilded steel, carved stone, heraldic geometry.
Neutral: parchment, brass, weathered wood, cartographic and artisan motifs. Use neutral for broad professions or both-faction guide shell; individual routes still carry explicit faction labels.

## Illustrative race motif directions
| Race | Materials and motifs |
|---|---|
| Orc | Hammered iron, hide, angular clan geometry |
| Darkspear Troll | Carved wood, bone, woven cord, jungle-inspired geometric ornament |
| Tauren | Hide, carved wood, stone, plains and ancestral motifs |
| Forsaken | Tarnished iron, aged stone, dark violet, alchemical and Lordaeron remnants |
| Human | Carved stone, heraldic steel, formal banners |
| Dwarf | Runic stone, engraved metal, mountain and forge motifs |
| Night Elf | Silver, living wood, moon and kaldorei botanical motifs |
| Gnome | Brass, mechanical engraving, precise gears and compact engineering detail |
| Skyborne (proposed) | Highborne-derived ornament, pale stone, wind/feather motifs, cool celestial blue, aged gold and ivory; both faction variants; see THEME-PALETTES.md for source evidence and proposed swatches |

Choose a culture appropriate to the specific guide; do not imply racial or class eligibility from examples. Validate lore context and exact game roster during implementation. Race decoration is optional, not mandatory for general faction or class guides. No blanket fantasy stereotypes or unsupported lore symbols. Other races and subcultures can be added as relevant to Forever.

## Class colors and content palette specimens
See [THEME-PALETTES.md](THEME-PALETTES.md) for the accepted reference swatches and directions; exact official Forever values, final artwork and renderer remain subject to verification.
Use era-appropriate documented Warcraft class color references as the identity anchor, not an arbitrary class hue; verify Forever-specific differences. Warcraft Wiki class color reference: https://warcraft.wiki.gg/wiki/Class_colors. It documents historical color changes, so avoid silently treating Retail values as Classic/Forever values. Use adapted supporting shades for surfaces and ornament, retaining semantic rarity, stat, currency, requirement and skill-up colors from COMPONENTS.md. Content themes should draw from the specific relevant culture and environment, e.g. Zul'Farrak's Sandfury/Farraki heritage and desert city rather than a generic troll or dungeon palette (https://warcraft.wiki.gg/wiki/Zul%27Farrak_(original), https://warcraft.wiki.gg/wiki/Troll_Compendium/Sand_Trolls). Proposed decorative shades are not official game RGB unless directly substantiated. Record and reuse theme role tokens and reference evidence; do not force a generic subject overlay or a single visual skin onto every guide.

## Example compositions
- Horde Mage, general race: Horde structural frame + blue/arcane Mage accent + subtle fishing/cooking motifs.
- Forsaken Mage: Horde framework + weathered Lordaeron/alchemical detail + Mage accent.
- Gnome Mage: Alliance framework + engraved brass and precision gear details + Mage accent.
- Cross-faction Fishing & Cooking: neutral artisan shell; Horde and Alliance routes explicitly named and separately scoped.
- Zone/dungeon guide: neutral or eligible faction frame; relevant zone/dungeon motif; no class/race layer unless pertinent.

## Scope vs visual selection
Store audience and guide eligibility separately from visual theme IDs. Proposed audience fields: faction (horde/alliance/both/neutral subject), race IDs if restricted, class/spec IDs if restricted, and route IDs with explicit eligibility. Proposed presentation fields: faction theme ID, optional race theme ID, optional class theme ID, optional subject theme ID. Use neutral/general defaults for unspecified layers. Validate incompatible combinations against supported game data. Never infer gameplay eligibility from decorative choices. A visual theme change must not silently switch routes, vendors, quests, requirements or totals. A faction route selector (if implemented) must update actual filtered content, cost, and checklist scope, not simply change colors. Race-specific restrictions and class requirements must remain visible in relevant content.

## Assets, implementation and tests
Proposed path src/themes/ with shared tokens and role-specific overlays; no requirement to implement every combination separately. Original CSS/SVG ornaments and permitted assets preferred; no extracted or redistributed assets without appropriate permission, and no online dependency in offline builds. Design drafts may use abstract placeholder heraldry, not represent it as official faction marks.

Test neutral, Horde, Alliance, race-specific and mixed-faction designs at mobile and desktop widths, keyboard focus, contrast, color-independent labels, printing and offline. Verify tooltip rarity, skill difficulty, evidence notes and currency colors survive theme changes. Verify generated guide metadata and all faction/race/class routes remain correctly scoped. Final artwork, palettes and runtime testing pending.

## Shared identity versus guide-specific identity
The common system supplies component anatomy, consistent interaction, information hierarchy, craftsmanship, readability and fixed semantic game colors. It is not a fixed visual skin. Faction, class, race and guide content contribute independently to a coherent composition; not every guide needs every layer. Select palette, material, ornament, illustration, title, chapter arrangement and component mix based on the actual scope and subject. Do not merely recolor a Mage document. Alliance Mining may emphasize gilded steel, blue faction heraldry and stone/forge motifs; a Forsaken Rogue guide may use worn iron, Lordaeron remnants and shadow/leather accents; neither inherits Mage frost/arcane colors, casting seal, food cards or the nine-chapter structure. These are illustrative directions, not final mandatory art assets. A new guide may choose appropriate new ornaments or theme tokens within the approved design language without needing separate owner approval for routine design decisions. Preserve an established guide's accepted visual identity when revising that guide unless the owner requests a change.

## Approved Mage reference

The Mage’s Grimoire in archive/wow-forever-mage-fishing-cooking.html establishes the visual baseline for that specific reference guide only. Use its dark navy panels, antique-gold rules and headings, frost and arcane accents, teal Fishing bonuses and casting seal. Its nine chapters lead with Mage food decisions and end with compact production targets. Preserve this guide's previously established class-forward visual balance as its specific reference; it does not redefine the global faction/class/race/content hierarchy. Shared item quality and skill-difficulty colors retain their game meanings.


## Binding Mage reference
For revisions of `mage-fishing-cooking` only, follow [MAGE-DESIGN-REFERENCE.md](MAGE-DESIGN-REFERENCE.md). Its archived original governs that guide's visual fidelity; the generic template and rejected implementation are not authority for that correction. Other guides use their own composed visual identity and appropriate content structure under [THEMES.md](THEMES.md) and [PRODUCTION.md](PRODUCTION.md). Owner rejection reopens the affected guide's review. Targeted corrections and rendered comparison, including tooltip-content audit, must precede renewed acceptance.
