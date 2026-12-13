# Rogue mechanics and PvP decisions

Reviewed December 13, 2026. [Machine-readable ranks and sources](rogue.json) · [Shared rules](README.md)

Use Blizzard for confirmed changes, current rank data for displayed values, and reproducible combat logs for behavior absent from official notes. Treat simulator assumptions as testable. Forum reports identify cases to investigate. PvE guides inform individual interactions without deciding PvP priorities.

## What changed

[Blizzard’s December 7 entry](https://news.blizzard.com/en-gb/article/24315281/wow-forever-hotfixes-december-10-2026) confirms the tuning went live. [ForeverDB’s build review](https://foreverdb.net/article/class-tuning-december-4-7-rogue-buffs-tank-threat-hunter-nerfs) corroborates the change. Audit older builds for Eviscerate (+11%), Garrote and Rupture (+18%), Deadly (+35%) and Instant (+20%). Mutilate now uses 100% weapon damage with a 50% bonus against poisoned targets. Aggression gives 10/20/30% to Sinister Strike and Eviscerate. Death Mark’s storage ceiling grew 50%, which only matters when the previous limit bound. Current tooltips already reflect tuning. Never multiply current values by those historical increases again.

## Energy and combo points

[Poised](https://www.wowhead.com/forever/changes/spellbook/rogue/poised) starts at 18. Budget a 10 Energy discount only for the next qualifying ability at full Energy out of combat. [Player discussion](https://us.forums.blizzard.com/en/wow/t/rogue-beta-discussion/2374518) describes a 10 Energy/s average. Avoid assuming that an old two-second tick will land immediately after opening. [Wowhead Assassination](https://www.wowhead.com/forever/fr/guide/classes/rogue/assassination/stat-priority-pve-dps) separates faster swings from passive Energy regeneration.

| Shank | Level | Spend | Generate | Net before cap | Highest starting Energy without overflow at 100 cap |
|---|---:|---:|---:|---:|---:|
| [Rank 1](https://www.wowhead.com/forever/spell=1329283/shank) | 24–43 | 5 | 15 | 10 | 90 |
| [Rank 2](https://www.wowhead.com/forever/spell=1329549/shank) | 44+ | 5 | 25 | 20 | 80 |

Assumes payment first, no other costs, discounts or regeneration. At 95 Energy either rank ends at 100. At 75 the ranks finish at 85 and 95 respectively. With a 10-second cooldown the theoretical average gains are 1 and 2 Energy/s. [Wowhead Combat’s](https://www.wowhead.com/forever/guide/classes/rogue/combat/overview-pve-dps) 20 net describes maximum rank. Shank excludes misses. Dodge, parry and poison outcomes need independent checks.

[Boot Knife](https://www.wowhead.com/forever/changes/talents/rogue/boot-knife) rank 1 has a 20% proc chance. On success gain two points and save 10 Energy on the next finisher. At four points one point is wasted against a five-point ceiling. At three, both fit. Keep the discount separate from Energy generated. [Wowhead Subtlety rotation](https://www.wowhead.com/forever/guide/classes/rogue/subtlety/rotation-cooldowns-pve-dps) favors frequent Shank use for sustained damage. In PvP, preserve a needed stun window even if some resource gain is lost. [A single-target combo-point reset report](https://us.forums.blizzard.com/en/wow/t/rogue-shank-hemorrhage-and-premeditation-wiping-combo-points-on-a-single-target/2448054) describes a failed finisher with addons disabled. Reproduce with target GUID, talents and before/after resource events before treating it as a rule.

## Dagger versus sword

[A December 13 player question](https://www.reddit.com/r/wowforever/comments/1yjlp6u/hemo_sub_rogue_when_is_it_worth_not_mainhanding_a/) asks when a sword overtakes a dagger. [Hemorrhage](https://www.wowhead.com/forever/spell=16511/hemorrhage) costs 35 and multiplies effective dagger damage by 2.10 versus 1.45 otherwise. Under equal mitigation and outcome probabilities, the non-dagger needs **44.83% more effective weapon damage** to tie on this strike. Compare averages, including the appropriate AP term. Maximum damage alone answers a different question.

For a dagger with effective input 100, a sword at 140 loses 203 to 210. At 150 the sword wins 217.5 to 210. This comparison excludes swing DPS, extra attacks, poison opportunities and access to dagger skills. [Gunba’s beta client audit](https://github.com/gunba/wow-forever-sim/blob/forever/docs/beta-pass/rogue.md) found normalized effect 121. Its old multipliers have been superseded. Verify live AP factors before deriving the crossover from raw item tooltips. A controlled test holds weapon and target fixed, changes AP, and measures the slope of noncrit damage relative to AP after accounting for armor. Repeat with a different speed in the same weapon family.

## Bleeds and time to target loss

Hemorrhage gives the attacking Rogue 40% more Garrote and Rupture damage for 15 seconds. [Garrote](https://www.wowhead.com/forever/spell=703/garrote) lasts 18 seconds. [Level 60 Rupture](https://www.wowhead.com/forever/spell=11275/rupture) costs 25 Energy. Its displayed base values imply the following before AP, talents, crits and rounding.

| Points | Seconds | Ticks | Full base damage | Base through 6 seconds |
|---:|---:|---:|---:|---:|
| 1 | 8 | 4 | 186.32 | 139.74 |
| 2 | 10 | 5 | 260.80 | 156.48 |
| 3 | 12 | 6 | 346.44 | 173.22 |
| 4 | 14 | 7 | 443.24 | 189.96 |
| 5 | 16 | 8 | 551.20 | 206.70 |

Assumes ticks every two seconds beginning at second two, including the tick exactly at six. Five points deliver only 37.5% of full base damage by then. [Wowhead leveling](https://www.wowhead.com/forever/guide/classes/rogue/subtlety/dps-leveling-tips) distinguishes short fights from sustained targets. Compare realized ticks with immediate damage and control before spending points.

Test snapshotting by starting a bleed before Hemorrhage, applying the debuff mid-bleed, then repeating with the debuff about to expire. Compare noncrit ticks under fixed AP. If the bonus updates dynamically, seven boosted ticks and one ordinary tick yield 744.12 on five-point base damage. Eight boosted ticks yield 771.68. These are conditional test predictions.

## Poison mechanics

[ForeverDB leveling](https://foreverdb.net/guide/leveling-rogue) lists older Rank 1 Instant (13–17) and Deadly (24) numbers. Use [Instant 16–20](https://www.wowhead.com/forever/spell=8681/instant-poison) and [Deadly 32 over 12 seconds](https://www.wowhead.com/forever/item=2892/deadly-poison) after tuning. [WoWSims issue 964](https://github.com/wowsims/forever/issues/964) links EV-0087 for Instant at 20% and explicitly lacks measurement for Deadly at 30%. Neither figure alone gives successful applications per second. [Blizzard’s class deep dive](https://news.blizzard.com/en-gb/article/24310968/world-of-warcraft-forever-class-deep-dives-rogue-and-warlock) documents Malice affecting poisons. [Gunba’s model](https://github.com/gunba/wow-forever-sim/blob/forever/docs/forever_rules.md) uses spell stats for poisons and updates existing Deadly stacks under Venom. Test those assumptions separately from weapon hit.

- Rank 1 Instant averages 3.6 raw Nature damage per eligible strike at 20%, excluding crits and resistance. Deadly’s 9.6 expected damage per isolated attempt assumes a complete duration with no overlapping stacks, cleansing or resistance. Never use 9.6 as a sustained per-swing coefficient.
- [Wound I](https://www.wowhead.com/forever/changes/spellbook/rogue/wound-poison) at 32 reduces healing by a flat 67 per stack for 15 seconds, up to 335 at five stacks. This is rank-specific. [Crippling II](https://www.wowhead.com/forever/spell=3421/crippling-poison-ii) at 50 slows by 70% for 12 seconds, versus 50% for rank 1.
- With independent 30% rolls and no secondary failures, the chance of at least one application after n eligible strikes is 1 − 0.7ⁿ. Two strikes give 51%, four 75.99%, seven 91.76%. A faster hand helps only insofar as it delivers more eligible strikes during contact.
- Venom lasts six seconds. For a 30% base proc, additive and relative interpretations of the 20% bonus predict 50% and 36%. Test one coated hand with and without Venom, tracking eligible hits, resisted applications, immunity and refreshes separately.

## Remaining evidence gaps

[PvP discussion](https://www.reddit.com/r/worldofpvp/comments/1yb4jmo/forever_rogue_pvp/) suggests scenarios involving armor and limited uptime, without controlled matchup data. [ForeverDB](https://foreverdb.net/stats/rogue) lacks the server dodge conversion. The [community calculator](https://mattjcr.github.io/wowforeverultimatecalculator/en/classes/rogue/calculator/summary/) discloses Classic-derived inputs, so it cannot independently validate the entire leveling curve. Keep dodge unknown until measured. Run paired Agility swaps at fixed level, Defense and talents. Record displayed precision and repeat at several levels. Avoid a fixed universal PvP stat weight until these scenarios are quantified.
