# Suma's WoW: Forever Guides

Unofficial, player-focused guides for WoW: Forever, with composable faction, race, class and subject themes, practical reference tables and offline interactive HTML.

**Implementation for review.** Download [Mage Fishing & Cooking](dist/mage-fishing-cooking.html) or the [Alliance Mining draft](dist/alliance-mining.html) and open the HTML locally. [STATUS.md](STATUS.md) tracks the quality gate for each edition.

Research starts with Wowhead (database entries, editorial guides and relevant comments). Publish reasonably substantiated, Forever-applicable guidance. Use discreet linked evidence-note popovers for narrowly scoped uncertainty on otherwise useful, supported content; keep unsupported claims and unresolved mandatory steps out of published routes.

## Request a guide
Example: "Make the most efficient Mining leveling guide for the Alliance." A guide-producing agent should resolve ordinary defaults, research current Forever mechanics, compare practical routes, select relevant components and theme, validate the result, and deliver a standalone HTML guide. See [guide production workflow](docs/PRODUCTION.md) and [agent instructions](AGENTS.md). Production combines agent-led research with the [offline compiler](docs/IMPLEMENTATION.md).

## Start here
- [AI agent entry point](AGENTS.md)
- [Current project status and handoff](STATUS.md)
- [Project charter and inventory](docs/PROJECT.md)
- [Research and verification workflow](docs/RESEARCH.md)
- [Guide production workflow and acceptance tests](docs/PRODUCTION.md)
- [Mandatory final quality review and correction loop](docs/QUALITY-REVIEW.md)
- [Guide format and visual standard](docs/GUIDE-STANDARD.md)
- [Architecture and delivery](docs/ARCHITECTURE.md)
- [Entity tooltips and evidence notes](docs/TOOLTIPS.md)
- [Vendor price and reputation tooltips](docs/PRICING.md)
- [Approved reusable component standards and review queue](docs/COMPONENTS.md)
- [Layered visual themes](docs/THEMES.md)
- [Interactive tooltip design prototype](templates/tooltip-demo.html)
- [Content authoring template](templates/guide.md)
- [HTML layout template](templates/guide.html)
- [Changelog](CHANGELOG.md)

Each material revision needs a fresh [artifact review](reviews/).

No affiliation with Blizzard Entertainment is implied. Game names and related intellectual property belong to their respective owners. Do not distribute extracted game assets without appropriate permission. Licensing and hosting decisions remain pending owner approval.

Current priority: [Mage design correction and binding reference](docs/MAGE-DESIGN-REFERENCE.md). The original [Mage HTML](archive/wow-forever-mage-fishing-cooking.html) and [design specimen](templates/mage-design-reference.html) are the visual reference, not the generic layout skeleton. Owner rejected the current candidate; publication readiness reopened.

The Mage visual baseline is guide-specific, not the global template. New guides compose independent faction/race/class/subject themes and select relevant content structure under docs/THEMES.md and docs/PRODUCTION.md.

Authoritative thematic and lore references: [Wowhead Forever](https://www.wowhead.com/forever), [Warcraft Wiki](https://warcraft.wiki.gg), [Petopia Forever](https://www.wow-petopia.com/forever/). Wowhead and Petopia are co-primary for Hunter pet information. Theme order: faction, class, race, content. See docs/THEMES.md and docs/RESEARCH.md.

[Theme palette reference specimens](docs/THEME-PALETTES.md): accepted samples for faction, class, race and content; proposed Skyborne addition pending owner approval.
