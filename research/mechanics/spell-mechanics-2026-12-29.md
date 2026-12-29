# WoW: Forever | Spell damage, scaling, hit and critical strikes

**Reviewed December 29, 2026 · Shared mechanics research · Separate from the active audit**

## Quick reference

| Question | Working answer |
| --- | --- |
| What does +1 spell damage (SP) buy? | The applicable coefficient in average damage per eligible hit or tick, before multipliers. At 0.814, +100 SP adds 81.4. |
| How much SP does Intellect give? | Use zero by default. Add explicit conversions such as Champion of the Light or Arcane Blast. |
| Does SP cap? | No general hard cap or declining per-point coefficient identified. The percentage gain shrinks as existing damage grows. |
| How do ranks work? | Use the particular rank and damage effect. Low ranks can have smaller coefficients. The tested damage ranks retain approximately their own coefficient even at level 60. |
| Does hit or crit on gear include spells? | Yes for generic ratings. 10 Hit Rating or 14 Crit Rating adds one percentage point to the corresponding eligible rolls. |
| How much offensive spell hit? | At level 60 use 4% against equal level, 5% against +1 NPCs, 6% against +2 NPCs and 17% against level 63 raid bosses. Subtract applicable bonuses. |
| What is the spell crit cap? | 100% effective chance on a landed, crit-eligible event. No general lower cap or fixed sheet target established. Ordinary magic crits use 1.5× in the PvE model. |

Values are specific to Forever. Client rows establish listed values, published combat analyses establish observed behavior and the examples show the arithmetic. WoWSims links pin the reviewed revision. This is a synthesis of published investigations, without an independent replay of raw logs.

## 1. Intellect, healing and applicable spell damage

Use SP for bonus damage that applies to the effect. Count generic damage plus the applicable school bonus. A Frost-only bonus adds nothing to Fireball. If the character sheet already includes a bonus in its school total, count it once. Treat conditional bonuses separately.

[ForeverDB class tables](https://foreverdb.net/stats) give these level 60 denominators. Divide additional Intellect by the denominator for the gain in spell crit **percentage points**.

| Class | INT for +1 point of spell crit |
| --- | ---: |
| Shaman | 59.2 |
| Mage, Priest | 59.5 |
| Druid, Paladin | 59.9 |
| Hunter, Warlock | 60.6 |

Intellect also supplies 15 mana per point above 20 for mana users. ForeverDB models the first 20 at one each. For example, the [Mage table](https://foreverdb.net/stats/mage) gives 27.3 INT per point of spell crit at level 30 and 59.5 at 60. +10 INT gives about 0.366 or 0.168 points respectively.

**Explicit conversions**

- [Champion of the Light](https://worldofwarcraft.blizzard.com/en-us/news/24303313) adds 12% of Intellect as spell damage per talent rank. At 5/5, 200 applicable INT gives 120 SP. [EV-0266](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0266-champion-of-the-light-intellect-share.md) examined December 1–5 Warcraft Logs, builds 71139 and 71309. For 47 Paladins and 4,607 hits, the initial fitted share was 57.7%. Allowing a common multiplier adjustment yielded 59.6% (57.7–61.4%). Without the talent, 34 Paladins and 1,387 hits gave 0.5% (−3.1 to 4.8%). Combat-log SP omitted the talent. The study could not isolate all temporary INT buffs.
- [Arcane Blast buff 1337226](https://foreverdb.net/spell/1337226) lists 12% of INT per stack, up to four stacks for 18 seconds. At 200 INT that gives 24, 48, 72 or 96 SP while active. This is a buff calculation, not a permanent Mage conversion.

**Healing gear.** The useful rough comparison is about one point of damage for three points of healing on items budgeted that way. [EV-0112](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0112-caster-weapon-implicit-spell-power-tooltips.md) checked 150 weapon tooltips. Simone's Cultivating Hammer (22380) shows 139 healing and 46 damage. Use 46 once. For +60 healing, +20 damage is a reasonable estimate for that pattern. A healing-only effect needs its own evidence before adding damage. The tooltip study did not establish a universal conversion of character-sheet healing.

## 2. Damage per hit and why +80 SP feels different while leveling

For a landed direct hit, or one eligible periodic tick, use this simplified model.

```text
Normal amount  = (B + SP × C) × M
Damage dealt   ≈ Normal amount × K × R
Gain from ΔSP  ≈ ΔSP × C × M × K × R
```

B is the rank's base damage at the caster's level, C its coefficient for this event, M applicable damage multipliers, K the crit multiplier (1 on a normal event), and R the resistance or piercing factor (1 when neutral). Use an average B for an average estimate. Handle misses separately. Target-side flat additions, absorbs, conditional components and rounding can require extra steps.

- For a hypothetical 500 base, 200 SP and C = 0.814, both `500 + 200 × 0.814` and `200 × 0.814 + 500` give **662.8**. A 1.5× crit gives 994.2 before mitigation. Only the SP term uses C.
- Hold C at 1 to isolate the effect of base damage. +80 SP takes 8 to 88 (11 times the original, +1,000%) and 500 to 580 (+16%). These are illustrative bases. Actual low ranks can scale differently.
- At C = 0.814, adding 80 SP gives 65.12 each time. Starting at 500, the first gain is 13.02% and the second is 11.52% of 565.12. The absolute gain stays constant. Overkill can further reduce the practical benefit.

[EV-0267](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0267-spell-school-hits-roll-base-and-power-apart.md) found independent base and power rolls for effects with variance. For example, 2,719 Arcane Explosion R6 hits at 251 and 267 SP on level 41–42 enemies supported this model. A coefficient describes the average slope. Individual combat numbers can vary.

## 3. Cast time, instants and ranks

A useful first estimate for a simple direct spell is untalented cast time divided by 3.5 seconds. A common instant uses 1.5/3.5 ≈ 0.429. Always prefer the recorded damage effect. Haste or a faster cast from a talent does not by itself justify recalculating the coefficient. The client rows below show why rank number alone cannot predict it.

| Rank | [Fireball direct](https://foreverdb.net/spell/8400) | [Frostbolt](https://foreverdb.net/spell/8406) |
| --- | ---: | ---: |
| 1 | 0.429 | 0.407 |
| 2 | 0.571 | 0.489 |
| 3 | 0.714 | 0.597 |
| 4 | 0.857 | 0.706 |
| 5–11 | 1.000 | 0.814 |

ForeverDB build 1.60.1.71619, December 24–28 extracts. Fireball R5 takes 3.5 seconds and lists 116–156 direct plus 16 over eight seconds. At 200 SP the mean direct hit is 336 before modifiers. Treat the burn separately. Frostbolt R5 takes three seconds. Its 0.814 is close to 3/3.5 × 0.95. That fit alone does not establish a universal slow penalty. Its tooltip and rank table differ by one at the high end (108 versus 109). Both support the same 162.8 gain at 200 SP.

| Instant damage effect | C | Average gain at 200 SP |
| --- | ---: | ---: |
| [Fire Blast R4](https://foreverdb.net/spell/8412) | 0.429 | 85.8 |
| [Arcane Explosion](https://foreverdb.net/spell/8439), per enemy before cap | 0.143 | 28.6 |

## 4. Downranking damage spells

Use the selected rank's own base and coefficient. Do not apply a second generic low-level penalty borrowed from healing. For example, 200 SP gives a nominal 81.4 to Frostbolt R1 versus 162.8 to R5. R5 and R10 have different base damage but the same SP contribution.

[EV-0246](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0246-damage-spell-low-ranks-keep-their-coefficient-at-level-60.md) examined 1,953 Forever Warcraft Logs reports from November 10–December 1, builds 70888–71139 by date. It estimated power from comparison ranks and compared observed low-rank damage with the listed scaling. The level 60 analysis had 2,939 data points, mostly between 150 and 450 SP. Intervals are 95% caster bootstrap estimates. **Share** means observed scaling divided by the listed coefficient. A share near 1 means the rank kept approximately its listed scaling.

| Damage rank | C | Casters | Hits or ticks | Share (interval) |
| --- | ---: | ---: | ---: | --- |
| Earth Shock 1 | 0.386 | 283 | 14,408 | 0.96 (0.96–0.97) |
| Frostbolt 1 | 0.407 | 107 | 3,498 | 1.08 (1.06–1.10) |
| Arcane Explosion 1 | 0.143 | 22 | 877 | 0.98 (0.95–1.04) |
| Shadow Word: Pain 1 | 0.200 | 20 | 941 | 0.97 (0.87–1.00) |
| Corruption 5 | 0.200 | 18 | 19,790 | 0.99 (0.96–1.02) |

The Priest healing model would retain just 0.10 of the coefficient for the first three rows. The damage observations strongly favor using the rank's own value. Frostbolt R1's fitted share varied with SP, so keep 0.407 as the client value rather than applying 1.08 as a permanent multiplier. Below level 60 the study had only 3–69 points per level gap. Triggered channels such as Blizzard were outside this study. Healing requires separate treatment.

## 5. Damage over time and channels

For equal ticks, use `B_tick + SP × C_tick` and sum the ticks that land. If a source gives a full-duration coefficient, divide it by the tick count once. If it already gives the per-tick value, use it directly. Duration divided by 15 seconds is a useful check for some single-target DoTs. Triggered spells, mixed effects and AoEs can use different rules.

[Corruption R6](https://foreverdb.net/spell/11672) deals 342 over 18 seconds, one tick every three seconds. Its 0.200 is per tick, consistent with the R5 log analysis above. At 200 SP each tick averages 57 + 40 = **97**. Six ticks give **582**, including 240 from SP. Three give 291. The full coefficient is 6 × 0.200 = 1.2, matching 18/15. R1 lasts 12 seconds and gives four ticks for 0.8 total. [WoWSims Corruption](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/warlock/corruption.go) rolls hit on application and crit on eligible ticks. Check each spell before extending that behavior.

For comparison, [Blizzard's triggered damage](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0236-blizzard-aoe-cap-past-20-targets-before-crit-and-spell-piercing.md) uses 0.042 per enemy per tick, or 0.336 for eight ticks through 20 enemies. See the [separate AoE investigation](aoe-spell-scaling-2026-12-29.md) for targeting, caps and Consecration's marked targets.

## 6. Paladin Judgements

Use the damage effect triggered by the active seal. The seal's weapon proc, the Judgement cast and the resulting damage can have different coefficients and combat rolls.

| Judgement | Working coefficient | Average SP contribution at 200 SP |
| --- | ---: | ---: |
| [Righteousness R1–8](https://foreverdb.net/spell/20282) | 0.429 | 85.8 |
| Fury [R1](https://foreverdb.net/spell/1311650) and [R3–7](https://foreverdb.net/spell/20414) | 0.352 | 70.4 |
| Command [R1 damage](https://foreverdb.net/spell/20467) and [R4–5 comparison](https://foreverdb.net/spell/20425) | 0.429 | 85.8 in the model |

- **Righteousness.** R8 lists 162–178 base, averaging 170. With 200 SP the mean is 255.8 before modifiers.
- **Fury.** [November logs, EV-0143](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0143-seal-of-fury-versus-and-consecration-crusader.md) used 0.429 on build 70938. [Build 71309](https://foreverdb.net/changelog/1.60.1.71309) changed R3–7 to 0.352, still listed in 71619. That is about 18% less SP contribution. R1 independently lists 0.352. R2 was not independently resolved. The older study also places Judgement of the Crusader's added damage outside the caster's damage multipliers.
- **Command.** The [R5 client tooltip](https://foreverdb.net/spell/20920) lists 178 ordinary damage and 339–373 against stunned or incapacitated targets. The [simulator](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/paladin/seal_of_command.go) halves the base for an unstunned target before adding SP. It does not double the SP term. Treat the conditional SP behavior as modeled. Use the client for base values where older code comments differ.
- **Hit and crit.** The simulator uses ranged rolls for [Righteousness](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/paladin/seal_of_righteousness.go) and [Fury](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/paladin/seal_of_fury.go) and melee special rolls for Command. Holy damage alone does not establish a 17% spell hit requirement. [EV-0249](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0249-conviction-crit-misses-the-paladin-ranged-attacks.md) examined 14,219 reports from November 25–December 2. With 3/3 Conviction, Righteousness and Fury crit on 8.44% of 1,833,452 landed hits against 13.94% reference crit. Command had 16.46% on 954,461 against 16.24%. The observed talent exception is specific to those builds.

## 7. Spell hit and resistance

[Generic hit on gear](https://www.askmrrobot.com/forever/mechanics) benefits melee, ranged and offensive spells. The required amounts differ. At 10 rating per percentage point, use `max(0, target % − applicable non-rating bonus %) × 10` for total rating needed. Count a bonus only once and only for spells it covers.

| Target for a level 60 caster | Total offensive spell hit | Rating before bonuses | Basis |
| --- | ---: | ---: | --- |
| Equal-level NPC or player | 4% | 40 | Baseline before target-specific effects |
| Level 61 NPC | 5% | 50 | Reference estimate |
| Level 62 NPC | 6% | 60 | Reference estimate |
| Level 63 raid boss | 17% | 170 | Mage direct-spell logs |

The [Forever target table](https://wowforever.info/guides/hit-cap) supplies the level comparisons. Use the +1/+2 figures as planning references. They have less direct evidence than the raid figure. Do not extend the boss result to every three-level gap. With 6 points from Mage Precision, the raid requirement falls to 11 points or 110 rating.

[Ask Mr. Robot, December 15](https://www.askmrrobot.com/forever/mechanics/spell-hit-cap) counted 20,427 Mage direct spells in 146 boss fights on December 9–14, matching gear, enchants, sets and Precision to each pull. Full resists were excluded.

| Total hit | Casts | Misses |
| --- | ---: | ---: |
| 16% to below 16.5% | 2,113 | 7 |
| 16.5% to below 17% | 780 | 3 |
| 17% or higher | 1,751 | 0 |

That is 10/2,893 below the threshold in the last percentage point versus 0/1,751 at or above it. An unavoidable 1% miss floor would predict about 17.5 misses in the latter group. The evidence strongly supports 17% with no such floor. The study also found a similar pattern in 17,839 Rogue poison applications across 121 fights. Other caster classes were not individually sampled.

**Hit and resistance are separate.** A capped spell can still be resisted. [Spell Piercing observations](https://github.com/wowsims/forever/issues/76) show that effective resistance can go below zero and produce bonus damage. [EV-0092](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0092-spell-piercing-on-dot-ticks.md) found major differences by effect in November 19–27 logs. Devouring Plague showed 3,454 bonus events against 3,332 expected at the direct-hit rate. Corruption showed only 201 against 16,032 expected. Do not assign the same piercing benefit to every tick.

## 8. Spell crit chance and damage

Generic Crit Rating benefits eligible melee, ranged and spell events, including eligible heals. Their final chances can differ. For an eligible spell, the estimated gain in percentage points is `ΔINT / class denominator at this level + ΔCrit Rating / 14`, plus applicable bonuses. At 60, a Mage gaining 20 INT and 28 Crit Rating gains about 2.34 points.

[WoWSims spell rolls](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/core/spell_result.go) compare the modified spell crit chance to a separate random roll. The practical ceiling is 100% of eligible landed events. The dual-wield white-swing cap does not apply. With a conditional +20 points active, 80% before that effect reaches 100% for those eligible events alone. This is arithmetic, not a universal gearing target. No lower general Forever spell crit ceiling was established in the sources reviewed.

[Base PvE multipliers](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/sim/core/spell.go) are 1.5× for ordinary magic and 2× for melee/ranged in the simulator. Specific talents change them. [EV-0236](https://github.com/wowsims/forever/blob/af82f5636f70f6e505d255b19d88f8f8a6f3e776/docs/evidence/EV-0236-blizzard-aoe-cap-past-20-targets-before-crit-and-spell-piercing.md) observed Frost crits with Ice Shards averaging 1.999× the unrounded capped amount without a piercing bonus.

For a simple spell with landing probability H, conditional crit probability P and crit multiplier K, use `average per cast ≈ H × normal landed damage × [1 + P × (K − 1)]` at fixed mitigation. At 95% landing, 20% crit and 1.5× crit damage, a 500 normal hit averages **522.5 per cast**. Only 19% of attempts crit. Hit affects how often damage lands, crit affects the share of landed events that deal extra damage.
