# WoW: Forever | AoE damage and spell power

**December 29, 2026 · Research only · Pending shared library audit**

This snapshot preserves the evidence for later review. No shared calculations or guide recommendations depend on it. The figures below come from published analyses and player reports. I checked the linked material and arithmetic without independently replaying the raw logs. The test dates and builds matter. December 29 is the review date.

## What happens when another enemy enters?

SP means applicable bonus spell damage. Values below are per enemy before talents, crits, resistance, piercing and rounding. A coefficient of 0.042 adds 4.2 damage for 100 SP on an eligible tick.

| Spell | SP contribution per enemy | Effect of adding enemies | Evidence limit |
| --- | --- | --- | --- |
| Blizzard R1 and R6 | 0.042 × SP per tick, 0.336 × SP over eight full-strength ticks | Full through 20. Above 20 multiply the entire tick by 20/N for each enemy. | Measured through 103 enemies in the sample |
| Arcane Explosion | 0.143 × SP on average per hit | Per enemy. WoWSims models the same reduction above 20. | Coefficient supported. The cap study reached only 11 with this spell. |
| Consecration R5 | 0.042 × SP per marked tick, 0.336 × SP over eight. Zero observed on ordinary ticks. | First four entrants get bonus damage. Others still take the flat component. | Four-target distinction supported. Additional scaling above 20 remains unverified. |

## What +100 SP adds across a pull

Assume every eligible hit lands, enemies stay in range for all eight ticks, and no other multipliers apply. N is the number of enemies reached per event. These totals count only the increase from SP.

| Spell | Calculation for +100 SP | Total extra damage | Evidence |
| --- | --- | ---: | --- |
| Blizzard | 100 × 0.042 × 8 × 20 | 672 | Measured scaling through 20 and 20/N beyond |
| Arcane Explosion | 100 × 0.143 × 20 | 286 | Expected at 20. A plateau beyond 20 is modeled. |
| Consecration R5 | 100 × 0.042 × 8 × 4 | 134.4 | Four marked enemies, before any large-pull reduction |

For ten enemies the same calculations give 336, 143 and 134.4. At 40, Blizzard still adds 672 total. Under the WoWSims 20/N model Arcane Explosion would add 286 and Consecration would add 67.2 because only four enemies carry the SP component. The latter two predictions lack direct large-pull measurements. If enemies move, calculate each tick with its own count and marks.

## Hit and crit rolls

| Spell | Damage event | Evidence and limits |
| --- | --- | --- |
| Blizzard | Each tick deals a separate hit to each enemy. Crit and piercing resolve per enemy after the cap. | EV-0236 observed independent outcomes. The sample had no misses or full resists, so it cannot settle how a miss changes N. |
| Arcane Explosion | One direct magic hit per enemy per cast. Each can hit, miss or crit separately. | The Mage implementation uses the [area damage helper](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/core/spelldata/hits.go), which selects magic hit and crit for eligible effects. EV-0267 supports per-enemy damage variation. |
| Consecration | A cast can apply marks immediately. The first damage arrives one period later. The simulator rolls spell hit and crit separately per enemy on each tick. | The Paladin implementation explicitly enables tick crits despite the missing periodic-crit flag. Treat the exact roll sequence as modeled. |

The shared cap scales damage. A single crit does not multiply every enemy's damage.

## Blizzard

[WoWSims EV-0236](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0236-blizzard-aoe-cap-past-20-targets-before-crit-and-spell-piercing.md) analyzed two solo level 60 Frost Mage logs against level 38–42 enemies on November 29–30, build 1.60.1.71139 after hotfix 114399. Group damage events for the same triggered spell within 50 ms. Count the damage lines in **each tick** as N. Exclude seven ticks involving evades.

| Session | Included ticks | Ticks above 20 | Largest N | SP |
| --- | ---: | ---: | ---: | --- |
| Nov 29 | 4,086 | 3,218 | 93 | Varied |
| Nov 30 | 2,599 | 2,026 | 103 | 251 |
| Combined | 6,685 | 5,244 | 103 | |

Per tick, use `(base + 0.042 × SP) × min(1, 20/N)` for N ≥ 1. The [triggered damage spell](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/mage/blizzard.go) supplies the coefficient. R1 (1279976) starts at 24.5 and R6 (1279949) at 146. At 251 SP these give 35.042 and 156.542 before buffs or the cap. With 40 enemies each takes half of that tick. If 20 remain for the next tick, each gets full damage again.

The fixed-SP session matched every logged base after accounting for buffs and flooring. One buffed R6 example fell from 189 at 20 to 180 at 21. The variable-SP session had 1,769 ambiguous matches across possible base values. The fixed-SP session provides the stronger check.

Across 138,006 hits on November 30, crit rates ranged from 8.05% to 8.41% across four target-count bands. Crit and Spell Piercing applied separately per enemy after scaling. Only the logged base was consistently floored. Neither session established whether misses or full resists count toward N.

## Arcane Explosion

[ForeverDB, rank comparison](https://foreverdb.net/spell/8439) lists 0.143 across ranks 1–6. At 200 SP the expected gain is 28.6 per enemy, or 286 across ten hits before modifiers.

- [EV-0246](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0246-damage-spell-low-ranks-keep-their-coefficient-at-level-60.md) used Forever Warcraft Logs from November 10–December 1, builds 1.60.1.70888 through 1.60.1.71139 by date. R1 at level 60 had 877 hits in 26 groups from 22 casters. The fitted share of the listed coefficient was 0.98 (95% interval 0.95–1.04). This supports retaining the coefficient at low rank. **0.98 is a ratio**, not the spell coefficient.
- [EV-0267](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0267-spell-school-hits-roll-base-and-power-apart.md) examined 2,719 R6 hits (10202) at 251 and 267 SP against level 41–42 enemies. Separate rolls for base and SP explain the spread. A single hit cannot establish the average coefficient.
- [Mage implementation](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/mage/arcane_explosion.go) and [WoWSims ruling R-0061](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/rulings/R-0061-areas-without-maxtargets-take-the-aoe-cap.md) explain the modeled cap. The ruling generalizes from Blizzard and two Frost Nova casts. Eleven is the largest Arcane Explosion sample in EV-0236, not a target limit.

## Consecration

[Blizzard's Paladin class deep dive](https://worldofwarcraft.blizzard.com/en-us/news/24302099) describes the first four entrants and reduced damage to additional enemies. The numerical split comes from the [Paladin implementation](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/paladin/consecration.go) and [EV-0143](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0143-seal-of-fury-versus-and-consecration-crusader.md).

| R5 component | Per second | Eight ticks |
| --- | --- | --- |
| Ground damage to everyone | 12 | 96 |
| Extra on a marked enemy | 27 + 0.042 × SP | 216 + 0.336 × SP |
| Total on a marked enemy | 39 + 0.042 × SP | 312 + 0.336 × SP |

At 250 SP the model gives 49.5 per marked tick before rounding. The fifth enemy still gets 12. With four enemies marked for all eight ticks, the total SP contribution is 1.344 × SP across the group before any further cap or modifiers.

- [EV-0015](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0015-consecration-mark-lands-at-cast.md) recorded hidden mark 1280353 at cast, lasting about 0.6 seconds past the last tick. This was an October 17 R2 test with Consecrated Ground 2/2 and an unknown build. Treat the timing as historical evidence.
- EV-0143 includes a November 13 Stratholme log on 1.60.1.70938. The +10 Humanoid spell damage test matched the bonus on 266/266 marked Humanoid ticks and 0/30 Undead controls. The flat tick showed no scaling. The analysis treats Judgement of the Crusader separately from caster damage multipliers.
- An [independent December 4 player test](https://eu.forums.blizzard.com/en/wow/t/bug-paladin-consecration-spell-damage-bonus-not-working/648152) reported 12 per tick beyond four at 0, roughly 100, roughly 150 and 250 SP. The author's proposed bug explanation is unconfirmed.

## After the audit

Check subsequent hotfixes and the audited library before incorporating individual findings. For Arcane Explosion and Consecration, seek matched pulls at 20, 21 and 40 enemies with constant SP and buffs. Compare ordinary noncrit hits, separating marked and unmarked Consecration ticks. A shared 20/N rule predicts 100%, 95.24% and 50% of uncapped damage respectively. Keep this prediction separate from measured results.

The [WoWSims cap discussion](https://github.com/wowsims/forever/pull/1306) records the modeling decision. All WoWSims file links above pin the version reviewed. The linked studies contain the underlying methodology and sample summaries. No raw combat logs are bundled here.

## Source records and confidence

All records apply to WoW: Forever, checked 2026-12-29. Dates below are in 2026. Build numbers omit 1.60.1. Client rows marked 71619 use the December 28 ForeverDB extract. WoWSims code links pin revision `af82f5636f70f6e505d255b19d88f8f8a6f3e776`. A dash indicates a date or build unavailable for that source. A rating applies only to the stated field and sample. Derived examples inherit the assumptions of their inputs.

| Record and publisher | Source | Observation date / build | Field and evidence |
| --- | --- | --- | --- |
| A01 Wowhead and WoWSims | [Blizzard 1279949](https://www.wowhead.com/forever/spell=1279949/blizzard), [WoWSims EV-0236](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0236-blizzard-aoe-cap-past-20-targets-before-crit-and-spell-piercing.md), [triggered damage spell](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/mage/blizzard.go) | Nov 29–30 / 71139, hotfix 114399 | Verified-live · R1 and R6 tick behavior, 20/N, crit and piercing. 672 follows at full coverage. Miss counting unknown. |
| A02 Wowhead and ForeverDB | [Arcane Explosion 10201](https://www.wowhead.com/forever/spell=10201/arcane-explosion), [ForeverDB, rank comparison](https://foreverdb.net/spell/8439) | Dec 28 / 71619 (client) | Corroborated · 0.143 across ranks. Expected 286 per 100 SP at 20 full hits. |
| A03 WoWSims | [EV-0246](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0246-damage-spell-low-ranks-keep-their-coefficient-at-level-60.md), [EV-0267](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0267-spell-school-hits-roll-base-and-power-apart.md) | Nov 10–Dec 1 / 70888–71139, Nov 29–Dec 4 / 71139 (Mage) | Verified-live · R1 coefficient retention and R6 variance in their samples. |
| A04 WoWSims | [Mage implementation](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/mage/arcane_explosion.go), [Area hit resolution](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/core/spelldata/hits.go), [WoWSims ruling R-0061](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/rulings/R-0061-areas-without-maxtargets-take-the-aoe-cap.md), [WoWSims cap discussion](https://github.com/wowsims/forever/pull/1306) | Nov 30 ruling / pinned code | Corroborated · separate eligible magic rolls. Provisional · 20/N for Arcane Explosion and Consecration. |
| A05 Blizzard and Wowhead | [Blizzard's Paladin class deep dive](https://worldofwarcraft.blizzard.com/en-us/news/24302099), [Consecration 1280349](https://www.wowhead.com/forever/spell=1280349/consecration) | — / — | Corroborated · first four entrants and marked bonus of 27 + 0.042 × SP. |
| A06 WoWSims | [Paladin implementation](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/paladin/consecration.go), [EV-0143](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0143-seal-of-fury-versus-and-consecration-crusader.md) | Nov 6–16 logs, Nov 13 Stratholme / 70938 for Stratholme | Verified-live · marked and flat distinction in sample. Corroborated · R5 split and derived 134.4. Provisional · exact tick hit and crit sequence in code. |
| A07 WoWSims | [EV-0015](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0015-consecration-mark-lands-at-cast.md) | Oct 17 / — | Provisional for current builds · historical R2 mark timing. |
| A08 Blizzard EU forums | [independent December 4 player test](https://eu.forums.blizzard.com/en/wow/t/bug-paladin-consecration-spell-damage-bonus-not-working/648152) | Dec 4 / — | Corroborated with A06 · 12 damage on extra targets at four SP levels. Bug attribution unknown. |
