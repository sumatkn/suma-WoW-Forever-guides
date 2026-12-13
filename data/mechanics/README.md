# Forever mechanics for guide authors

Reviewed 2026-12-13. The [original research notes](../../research/mechanics/primary-stats-2026-12-13.txt) preserve the full theorycrafting document. Treat claims outside the reviewed scope below as research leads. Use [attributes.json](attributes.json) and [combat.json](combat.json) as shared inputs. Bundle them at build time for offline guides.

## Comparing two items

1. Pick the class and actual character level (1–60). Read array index `level - 1`. The [ForeverDB class tables](https://foreverdb.net/stats) report rounded values from build 1.60.1.71346. Null means inapplicable or unknown. Never substitute zero for a missing divisor.
2. Use changes in total stats after applicable buffs. Multiply Strength and Agility changes by their class AP factors. Keep ranged AP separate. The base Druid record excludes forms. The notes propose +1 melee AP per Agility in Cat Form, pending form-specific verification.
3. Physical crit change in percentage points is ΔAgility / agiPerPhysicalCrit[level - 1] + ΔcritRating / 14. For eligible spells use the Intellect table in place of Agility and count only applicable rating. Carry full precision through calculations. Armor increases by 2 per Agility. Divide AP by 14 for the corresponding base weapon DPS contribution before hand modifiers, mitigation and avoidance.
4. For total Stamina above 20 use 15 health per extra point. The [December 1 Blizzard hotfix](https://news.blizzard.com/en-us/article/24315281/wow-forever-hotfixes-december-1-2026) supersedes the 10 still shown in ForeverDB and the [Wowhead Rogue guide](https://www.wowhead.com/forever/guide/classes/rogue/subtlety/stat-priority-pve-dps). For mana users the [client summary](https://foreverdb.net/stats) gives 15 mana per Intellect above 20. For a threshold-crossing estimate use `F(x) = min(x,20) + 15 * max(x-20,0)` and subtract F(old) from F(new). The first 20 points use the supplied notes' assumption. This computes the resource contribution alone.
5. Report changes separately until a specific build, opponent and rotation justify weights.

### Rogue example

Adding 8 Agility gives 8 melee AP, 16 ranged AP and 16 armor. At level 30 it adds about 0.615 percentage points of physical crit (8/13). At 60 it adds about 0.276 (8/29). Adding 8 Strength instead gives the same melee AP. Adding 8 Stamina when already at 20 or more gives 120 health before multipliers.

[Wowhead](https://www.wowhead.com/forever/guide/classes/rogue/subtlety/stat-priority-pve-dps) estimates 14.5 Agility per dodge point at 60. [ForeverDB](https://foreverdb.net/stats/rogue) lacks the server coefficient. Keep leveling dodge unknown. To test, record build, level, talents, total Agility and dodge before and after swapping pure Agility gear. Hold Defense, dodge rating, buffs and other effects fixed. Divide ΔAgility by Δdodge in percentage points. Repeat with a larger change to check rounding.

## Combat assumptions and exceptions

- [Hit table](https://classicwowforever.com/hit-cap/) applies at 60 with 300 weapon skill. Against an equal player, ordinary specials need 5 points and dual-wield swings need 24 before modifiers. With 3 applicable hit points already, the nominal remaining amounts are 20 and 210 rating respectively. Count each hand separately. The source reports conflicting estimates for +1 and +2 NPCs. Leave those open.
- [Shank](https://www.wowhead.com/forever/spell=1329283/shank) explicitly excludes misses. Other avoidance outcomes require separate evidence. [Hemorrhage](https://www.wowhead.com/forever/spell=16511/hemorrhage) uses 145% weapon damage or 210% with a dagger. Equal DPS alone cannot rank those options.
- [Facing](https://warcraft.wiki.gg/wiki/Facing) is cross-edition guidance available through the search index. Model rear player attacks without dodge, parry or block only as a hypothesis pending Forever testing. NPCs may still dodge. Player avoidance varies with gear and talents.
- [Kovarel](https://kovarel.com/wow-forever/tools/stat-caps) documents the disputed frontal boss parry values. Keep both scenarios separate. For the notes' rear boss example, 27% dual-wield miss minus 8% hit leaves 19%. With zero remaining dodge and 40% glancing, 41% of swings remain for crits. A 45.8% sheet target assumes 4.8 points of suppression. Neither number applies to PvP.
- [ForeverDB](https://foreverdb.net/stats/warrior) gives 440 total Defense against raid boss crits and a 75% armor mitigation ceiling. [Wowhead Protection](https://www.wowhead.com/forever/guide/classes/warrior/protection/stat-priority-pve-tank) models 102.4% combined miss, dodge, parry and block for normal swing coverage. These answer different questions. The exact armor curve remains provisional.
- [WoWSims issue 76](https://github.com/wowsims/forever/issues/76) reports combat logs consistent with 10-point partial resist steps and bonus damage at negative resistance. Check eligibility per spell before applying this to poisons. Spirit regeneration, healing conversions and remaining uncited rules in the snapshot still need targeted checks.

Run `python data/mechanics/check.py` after updating the tables. Recheck dated overrides whenever the client build changes.
