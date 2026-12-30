# Forever mechanics for guide authors

Attributes and combat reviewed 2026-12-28. Spell effects reviewed 2026-12-29. The [original research notes](../../research/mechanics/primary-stats-2026-12-13.txt) preserve the full theorycrafting document. Treat claims outside the reviewed scope below as research leads. Use [attributes.json](attributes.json) and [combat.json](combat.json) as shared inputs. Bundle them at build time for offline guides.

## A few words about gearing and itemization

Start with [the December 28 stats reference, including the full preface](../../research/mechanics/primary-stats-2026-12-28.txt). Both dated references preserve the wording used for players. Follow the qualifications below when using a claim in a guide or calculation.

Compare what the character actually gains. Item level, armor type and a conventional role label cannot tell you that on their own. A Marksmanship Hunter using Sniper and Lone Wolf may value a different mix of stats than a Hunter who relies on a pet. Before valuing Intellect or bonus healing, identify which talent or ability uses it, what the player is trying to accomplish and what they give up. Do not assign a universal weight by class or specialization.

## Comparing two items

1. Pick the class and actual character level (1–60). Read array index `level - 1`. The [ForeverDB class tables](https://foreverdb.net/stats) report rounded values from build 1.60.1.71346. Null means inapplicable or unknown. Never substitute zero for a missing divisor.
2. Use changes in total stats after applicable buffs. Multiply Strength and Agility changes by their class AP factors. Keep ranged AP separate. The base Druid record excludes forms. For [Cat Form](https://www.wowhead.com/forever/guide/classes/druid/feral/stat-priority-pve-dps), use the form override of 1 melee AP per Agility instead of the base factor. Leave other forms unchanged.
3. Physical crit change in percentage points is ΔAgility / agiPerPhysicalCrit[level - 1] + ΔcritRating / 14. For eligible spells use the Intellect table in place of Agility and count only applicable rating. Carry full precision through calculations. Armor increases by 2 per Agility. Divide AP by 14 for the corresponding base weapon DPS contribution before hand modifiers, mitigation and avoidance.
4. For total Stamina above 20 use 15 health per extra point. The [December 1 Blizzard hotfix](https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-1-2026) supersedes the 10 still shown in ForeverDB and the [Wowhead Rogue guide](https://www.wowhead.com/forever/guide/classes/rogue/subtlety/stat-priority-pve-dps). For mana users the [client summary](https://foreverdb.net/stats) gives 15 mana per Intellect above 20. For a threshold-crossing estimate use `F(x) = min(x,20) + 15 * max(x-20,0)` and subtract F(old) from F(new). The first 20 points use the supplied notes' assumption. This computes the resource contribution alone.
5. Report changes separately until a specific build, opponent and rotation justify weights.

At level 60, [10 haste rating adds 1% haste and 10 expertise rating removes one percentage point each of eligible dodge and parry](https://maxdps.com/forever/stat-caps). Apply expertise to both outcomes separately. Use the level-specific entries in `attributes.json`. Spirit regeneration, the first 20 resource points and bonus healing conversions in the archive still require targeted checks.

### Rogue example

Adding 8 Agility gives 8 melee AP, 16 ranged AP and 16 armor. At level 30 it adds about 0.615 percentage points of physical crit (8/13). At 60 it adds about 0.276 (8/29). Adding 8 Strength instead gives the same melee AP. Adding 8 Stamina when already at 20 or more gives 120 health before multipliers.

[Wowhead](https://www.wowhead.com/forever/guide/classes/rogue/subtlety/stat-priority-pve-dps) estimates 14.5 Agility per dodge point at 60. [ForeverDB](https://foreverdb.net/stats/rogue) lacks the server coefficient. Keep leveling dodge unknown. To test, record build, level, talents, total Agility and dodge before and after swapping pure Agility gear. Hold Defense, dodge rating, buffs and other effects fixed. Divide ΔAgility by Δdodge in percentage points. Repeat with a larger change to check rounding.

## Combat assumptions and exceptions

Use rating conversions only within their supported level range. The reported +1 and +2 NPC targets are reference values pending verification. Do not use them to calculate guaranteed leveling requirements. Treat single-weapon raid auto hit as an inferred target until isolated observations are available.

- [Hit table](https://classicwowforever.com/hit-cap/) applies at 60 with 300 weapon skill. Against an equal player, ordinary specials need 5 points and dual-wield swings need 24 before modifiers. With 3 applicable hit points already, the nominal remaining amounts are 20 and 210 rating respectively. Count each hand separately. The [reported +1 and +2 NPC rows](https://maxdps.com/forever/stat-caps) are preserved separately in `combat.json` as provisional. They remain outside leveling calculations.
- [December raid analysis](https://www.askmrrobot.com/forever/mechanics/hit-cap) supports 8% for melee specials and Hunter shots. The 27% dual-wield auto target uses a modeled 19-point penalty. The analysis did not isolate single-weapon autos. No Hunter shot in the sample was dodged or parried. Frontal blocking remains unresolved.
- At maximum Furious Precision, subtract 10 points from the off-hand auto target only. Queuing Heroic Strike did not remove the penalty. These findings concern raid bosses with level 60 attackers, not PvP.
- [Mage spell logs](https://www.askmrrobot.com/forever/mechanics/spell-hit-cap) strongly disfavor an unavoidable 1% miss floor at 17% hit. Resistance is separate. Rogue poison misses followed the same pattern, consistent with [Wowhead’s Assassination guidance](https://www.wowhead.com/forever/guide/classes/rogue/assassination/stat-priority-pve-dps). Other casters and leveling targets were not individually tested.
- [Shank](https://www.wowhead.com/forever/spell=1329283/shank) explicitly excludes misses. Other avoidance outcomes require separate evidence. [Hemorrhage](https://www.wowhead.com/forever/spell=16511/hemorrhage) uses 145% weapon damage or 210% with a dagger. Equal DPS alone cannot rank those options.
- [Facing](https://warcraft.wiki.gg/wiki/Facing) is cross-edition guidance available through the search index. Model rear player attacks without dodge, parry or block only as a hypothesis pending Forever testing. NPCs may still dodge. Player avoidance varies with gear and talents.
- [Kovarel](https://kovarel.com/wow-forever/tools/stat-caps) documents the disputed frontal boss parry values. Keep both scenarios separate. For the notes' rear boss example, 27% dual-wield miss minus 8% hit leaves 19%. With zero remaining dodge and 40% glancing, 41% of swings remain for crits. A 45.8% sheet target assumes 4.8 points of suppression. The Cat sample ranged from 34% to 43% glancing blows. Neither crit estimate applies to PvP.
- [ForeverDB](https://foreverdb.net/stats/warrior) gives 440 total Defense against raid boss crits and a 75% armor mitigation ceiling. [Wowhead Protection](https://www.wowhead.com/forever/guide/classes/warrior/protection/stat-priority-pve-tank) models 102.4% combined miss, dodge, parry and block for normal swing coverage. These answer different questions. The exact armor curve remains provisional.
- [WoWSims issue 76](https://github.com/wowsims/forever/issues/76) reports combat logs consistent with 10% partial resist steps and bonus damage at negative resistance. Mind Flay and Insect Swarm ticks showed the full interaction. Immolate’s initial hit benefited much more than its ticks. These results are specific to the observed build. Partial resistance increments and bonus damage increments below zero resistance are separate observations, even where both use 10% steps. Check eligibility separately for poisons.

## Spell damage and area effects

[spells.json](spells.json) indexes the [spell research](../../research/mechanics/spell-mechanics-2026-12-29.md) and [area study](../../research/mechanics/aoe-spell-scaling-2026-12-29.md). S and A IDs resolve to the source rows in those files. The review date belongs to the snapshots. Read observation dates as 2026 and numeric client builds as 1.60.1 suffixes. A dash means unreported. Original links are preserved. Two Blizzard articles also have direct News links.

- `inputs` holds corroborated values within each stated scope. Follow `file.json#key/subkey` relative to this directory for existing ratings, class arrays and hit tables. Use rank minus one for `byRank`. An absent rank has no default.
- `observations` holds verified-live results for the cited samples only. Recheck the build and effect before reuse. Fury uses 0.352 in the reviewed data. The 0.429 observation and Courier’s Clasp exceptions belong to build 70938.
- `researchOnly` contains provisional models, disputed alternatives and unknowns (null). Exclude these from published calculations. The checker uses some as labeled predictions to detect drift.

For each eligible landed event, start with base + applicable SP × coefficient. Apply effect-specific multipliers and mitigation. For fixed mitigation, expected damage per attempt is landing probability × normal landed damage × (1 + conditional crit probability × (crit multiplier − 1)). Keep resistance separate from misses. Never apply a fitted retention ratio as another rank penalty. Use the paired damage printed on an item once.

Count enemies again each tick. For Blizzard R1 and R6, multiply the entire tick by min(1, 20/N) for N positive damage lines before individual crit and piercing. The sample reached 103 enemies. Whether misses count is unresolved. Arcane Explosion's 11 enemies describe sample coverage. Consecration R5 deals 12 per tick to everyone and adds 27 + 0.042 × SP to each of the first four entrants. Track actual marks as enemies move.

At +100 SP with full coverage, Blizzard adds 336 across ten enemies and 672 across forty. At forty, 286 for Arcane Explosion and 67.2 for Consecration are **model predictions only**. Seek matched pulls at 20, 21 and 40 before adopting either reduction.

Run `python data/mechanics/check.py` after updating the tables. Recheck dated overrides whenever the client build changes.
