# Theme palette reference specimens
Owner accepted the previously presented layer samples on 2026-12-01 and subsequently approved the Skyborne palette and design direction. The owner discontinued image reference generation; generated image drafts are not binding assets or required inputs. The hex values below preserve those exact samples. These are reusable approved decorative design directions, not mandatory skins, official game color measurements, final artwork or verified runtime assets. The class-color sample is a historical reference anchor; verify actual Forever values before claiming official game RGB, and follow RESEARCH.md for any Classic-only gameplay fallback. Use independent faction → class → race → content layers per THEMES.md; semantic colors in COMPONENTS.md remain fixed. Research new subjects as necessary rather than requiring an exhaustive palette catalog.

## Layer 1: Faction — approved samples
| Faction | Ground | Deep material | Accent | Trim | Light detail | Direction |
|---|---|---|---|---|---|---|
| Horde | #201315 | #652321 | #A43A35 | #B87551 | #D8B792 | Forged iron, oxblood banners, aged bronze, angular craftsmanship |
| Alliance | #111C30 | #233C72 | #5275A7 | #D0AE66 | #E5D6B4 | Royal blue, gilded steel, carved stone, heraldic ornament |
| Neutral | #201E19 | #39342B | #746854 | #BAA881 | #DDD1B9 | Weathered artisan materials, cartographic details |

## Layer 2: Class — approved design reference, not verified Forever client RGB
| Class | Reference anchor |
|---|---|
| Warrior | #C79C6E |
| Paladin | #F58CBA |
| Hunter | #ABD473 |
| Rogue | #FFF569 |
| Priest | #FFFFFF |
| Shaman | #0070DE |
| Mage | #69CCF0 |
| Warlock | #9482C9 |
| Druid | #FF7D0A |

Reference: https://warcraft.wiki.gg/wiki/Class_colors . Use supporting shades and class-relevant symbols, not a single-color wash. The historical palette as a decorative specimen does not establish current Forever values.

## Layer 3: Race — approved samples
| Race | Deep | Material | Accent | Light | Direction |
|---|---|---|---|---|---|
| Orc | #33332A | #713B2C | #967958 | #C8B091 | Forged iron, hide and clan ornament |
| Darkspear Troll | #253C35 | #476F68 | #8A6544 | #D7C297 | Carved wood, bone, woven cord and Darkspear symbolism |
| Tauren | #493728 | #856047 | #AD976D | #DDC6A0 | Natural materials, ancestral carvings and hide |
| Forsaken | #302B36 | #51425F | #777B55 | #9A9796 | Aged Lordaeron stonework, tarnished iron and alchemical details |
| Human | #303D52 | #536A89 | #B49A62 | #D2C8B5 | Heraldic banners, steel and masonry |
| Dwarf | #403B36 | #786450 | #A57F4D | #C3B9A7 | Runic stonework, engraved metal and forge materials |
| Night Elf | #29273E | #594E77 | #5C8272 | #C3C4D6 | Living wood, botanical ornament and lunar symbolism |
| Gnome | #45403B | #9D7944 | #BC985B | #B5BFC4 | Machined brass, gears and mechanical engraving |

### Skyborne (shen'dorei) — owner approved design direction
| Role | Color | Design direction |
|---|---|---|
| Deep storm slate | #293D50 | Dark structural background, storm shadows |
| Celestial blue | #6C9DB1 | Air/sky accents, cool enamel |
| Aged sun-gold | #B69A60 | Delicate gilded metal and filigree |
| Cloud ivory | #E1E5DE | Pale stone and light fabric |

Visual direction: refined Highborne-derived elven ornament, elemental/air-inspired architecture, wind-carved geometric shapes, feather-like details, pale stone, cool blue and warm gold. The swatches are original complementary design choices, not extracted official RGB or claims about every Skyborne settlement. Keep the shared racial palette usable with either faction: adapt the Windshaper Horde and High Order Alliance accents to their selected faction/class and the guide's content, without treating the race as exclusively aligned with one faction. Do not change scope/eligibility based on decoration.
Evidence checked 2026-12-01:
- https://www.wowhead.com/forever/guide/skyborne-race-overview (updated 2026-11-26, patch 1.60.1; confirms both factions, Windshaper/High Order names, feather customization).
- https://warcraft.wiki.gg/wiki/Skyborne (Forever lore; search result available, full page returned HTTP 403 during review).
- https://worldofwarcraft.blizzard.com/en-us/news/24302071 (official Forever introduction; search excerpt describes elemental architecture and Zephras Isle, full page returned HTTP 403).
No Classic gameplay fallback used for the Skyborne sample. Recheck specific motifs before production use; no final icon, artwork, palette implementation or browser validation performed.

## Layer 4: Content — approved examples, not exhaustive
| Subject | Deep | Material | Accent | Detail | Direction |
|---|---|---|---|---|---|
| Zul'Farrak | #39291F | #987344 | #C5A466 | #587568 | Sandstone, weathered desert masonry, Sandfury ornament |
| Darkspear Islands | #19382F | #426C59 | #846044 | #CCB98C | Tropical foliage, carved wood, Darkspear cultural motifs |
| Mining | #292B2E | #64696E | #98754F | #C2B8A7 | Mineral textures, tool markings, worked metals |
| Fishing & Cooking | #203438 | #487477 | #987855 | #CDB78B | Water, weathered wood, rope, artisan materials |
| Scarlet Crusade | #301D20 | #A43132 | #C6A967 | #E3DBCC | Scarlet heraldry, ecclesiastical stonework, gilded military ornament |

Use Wowhead Forever, Warcraft Wiki and Petopia Forever according to their thematic expertise; validate specific cultural/visual references when producing a guide. Subject examples are not gameplay assertions and are not a substitute for source research. 

## Implementation status (2026-12-01)
All above approved swatches are stored in `data/themes.json` and composed by `src/guide.py`, with actual generic surface application in `src/themes/guide.css`. Class reference anchors remain distinct from supporting readable colors. Existing Mage-specific visual palette remains separate. Geometric bands and generic frames are routine CSS decoration; dedicated race/class/subject artwork and actual visual review are still pending. No generated imagery has been adopted. CI verification of this implementation is pending.
