# Horde Rogue PvP • action list

**Revision 13 · Publication on hold.** The [revision 10 Foundation reassessment](FOUNDATION.md) remains the baseline. The [current HTML](../../dist/horde-rogue-pvp.html) opens with Rogue PvP fundamentals. [Review](REVIEW.md) and [content audit](CONTENT-QA.md) describe revision 1. The [revision 6 action list](https://github.com/sumatkn/suma-WoW-Forever-guides/blob/89b0928d492c848a860612503f5a1dc345aef4cb/drafts/horde-rogue-pvp/ACTION-LIST.md) preserves the earlier implementation and test record.

## Next action

**Pass 2, levels 20–29.** Start with Shenthul. Walk a new Horde Rogue through the Poisons quests and both Hinott steps. Check what to bring, where to practice Pick Lock if needed and what to do when questing solo. Apply the first poison choice to defending a base in Arathi Basin. Keep Cheap Shot out of earlier instructions until 26. Use the [content checks](../../docs/PRODUCTION.md#content-acceptance).

## Levels 10–19 check • revision 13

- With no entries in the planner, the first Warsong Gulch job is to report the route, separate the escort and return the Horde flag. Solo players call for help. Partners agree who will delay the escort. The city trainer and battlemaster follow the chosen starting route.
- Checked Kick at 12, Garrote at 14, Eviscerate Rank 3 and the Ratchet detour at 16, then Ambush, Poised and Gouge Rank 2 at 18. Show the Garrote positioning exception only when the selected build has Dirty Deeds. Check both dagger and sword instructions.
- Save Honor for the Greater Insignia at Grunt. The [vendor record](../../data/pvp/horde-hall-of-legends.json) preserves the 1g screenshot and the 1g 50s database figure. Both include 5,250 Honor. Verify the price on another character before attributing the difference to discounts. At Honored, fill a weak slot. The ring wins a tie by 0.20 under the all-round weights. Pursuing Revered is optional.
- At 19, play planned matches before handing in marks. With 600 XP left, either 730 XP turn-in reaches 20. [8368](https://www.wowhead.com/forever/quest=8368) and [8389](https://www.wowhead.com/forever/quest=8389) list different reputation gains. Check the live sequence, repeat offers, XP and holiday awards on the Accuracy pass. No scripted reputation rate feeds the planner.
- Ran [Warsong scenarios](warsong.cjs), [starter](starter.cjs), [fundamentals](fundamentals.cjs) and [regression checks](check.cjs) against the rebuilt offline HTML. Reviewed the route, training, combat, purchases and XP decision at phone and desktop sizes. Corrected an early jewelry reminder and checked the original saved task keys. Verified both directions across brackets, all four race selections, explicit and automatic reputation goals, item dialogs and saved rank. The sweep covered 1,080 level/build/Legacy combinations and 131 catalog entries. Live play and release review remain open.
- HTML SHA-256 `8DEAA867E6E9FE5E635F8D7AA4D7B65C4FE8955AE2952EBC4547B24DE508DBF4`.

## Levels 1–9 check • revision 12

- Fresh entry teaches how to spend combo points on one target. The player with a main-hand dagger learns when to use Backstab. The player without one continues with Sinister Strike and saves the cost of buying a dagger.
- At 6 the target must face the Rogue. Gouge stops the attack automatically. The player can watch Energy return and decide when to break the effect. At 8, Evasion buys time against a second melee opponent.
- At 9, identify an off-hand option, the level 10 training visit and a Warsong Gulch battlemaster. The first objective is to help return the Horde flag. Avoid promising immediate travel from Zephras Isle.
- Checked the [starter scenarios](starter.cjs), [fundamentals](fundamentals.cjs) and [regression sweep](check.cjs) against the standalone build. Desktop and mobile scenarios cover direct entry, four races, early Legacy points, checklist persistence and switching to 10 and back. This verifies guide behavior. Live play and final release review remain open.
- HTML SHA-256 `872BBF23066ED720FCBCC9FBFFFE1A8078BA8B38B4B720DD983EF1BEAB542EFF`.

## Fundamentals check • revision 11

- With no saved inputs, level 1 teaches building and spending combo points, practicing Gouge and reaching Warsong Gulch. At 20, learn Poisons to keep enemies in reach before defending a base. The later Cheap Shot exercise now specifies 26. A returning player at 59 retained the selected build and Talented rank.
- All-round PvP is the default. Questing reduces Energy costs and Flag pursuit addresses repeated roots and slows. The highlighted weights match the chosen build. The two level 38 rings change order for Questing. These weights express editorial preferences and still need the planned Mechanics and Optimization work.
- Levels 19, 29, 39, 49 and 59 are recommended stops for longer sessions. The map and reward depend on the desired faction. Call to Arms supplies the documented objective bonus. The guide makes no claim of a level-based reputation bonus. Revision 12 records the confirmed absence of an XP lock. Check actual XP changes before planning another match. The 51–60 Valley exception is explicit.
- Rebuild and stale-output check passed. Ran [opening checks](fundamentals.cjs) at 360 and 1280 px offline, the [existing sweep](check.cjs) across 1,080 combinations and 131 catalog dialogs, and separate Warsong and Darkspear shopping checks. Reviewed the opening, weights and reputation examples on screen. The vendor data is unchanged. Final quality review is pending.
- HTML SHA-256 `D79B7F2C83E7A9F5C78019E255EEBB3DE352288B498AB30ED6CE335AB28B4684`.

## Section tracker

D means done for that pass only. Blank means pending in this reassessment. A marks one active section. B means a specific blocker and needs a note. Prior implementation and tests remain evidence for future checks. The next section is queued until writing begins.

| Section | 1 Foundation | 2 Content | 3 Mechanics | 4 Accuracy | 5 Optimization | 6 Presentation | 7 QA | 8 Polish | Evidence or check result |
|---|---|---|---|---|---|---|---|---|---|
| Start here and fundamentals | D | D | | | | | | | Level 1, 20 and saved 59 passed. See the checks above. |
| 1–9 | D | D | | | | | | | Starting fight, Gouge exercise and first queue checked. See revision 12 above. |
| 10–19 | D | D | | | | | | | First return, training, Grunt purchase, Honored rewards and level 19 XP decision checked. See revision 13 above. |
| 20–29 | D | | | | | | | | Both Hinott steps present. The checklist now says 26. Check the complete quest and preparation sequence. |
| 30–39 | D | | | | | | | | Replace the three-map checklist with a base and flag objective. |
| 40–49 | D | | | | | | | | Reconcile Basin advice with Islands suggestion. Explain the rank check and Shank Rank 2. |
| 50–59 | D | | | | | | | | Distinguish 50 from 51, rank from Frostwolf progress and 55 from 58 purchases. |
| 60 | D | | | | | | | | Diagnosis exists. Teach one return, one adjustment and one retry before shopping. |
| Builds, training and opponents | D | | | | | | | | Put build names and tradeoffs before controls. Bring the relevant lesson into each bracket. |
| Maps, vendors and equipment | D | | | | | | | | Connect each objective to one reward or reason to skip it. Retain 17-slot comparisons. |
| Planner, weights and sources | D | | | | | | | | Explain inputs and limits. Check personalized goals against the new defaults. The fresh 60 suggestion no longer leads with the seal. |

## Revision 6 actions reconciled with revision 10

| Original action | Evidence retained | Remaining work and pass |
|---|---|---|
| 1. Legacy | [Shared evidence](../../data/legacy/talented.json) and advancement schedule retained. | Content. Explain zero investment before optional Well Rested and Talented costs. |
| 2. Unlocks | Both Hinott steps, powders, trap skills and Brave Stonehide are present. | Content. Put prerequisites before combat. Verify individual skill and supply requirements during Accuracy. |
| 3. Builds | Three routes and 51-point schedules remain. | Mechanics. Check prerequisites in game. Compare a Combat alternative in Optimization before making any broad ranking claim. |
| 4. Rank and reputation | Explicit objectives work. Changing standing reset prior progress in the walkthrough. | Content. Explain what changes the written choice. Retain the separation of Valley and rank objectives. |
| 5. Rates and turn-ins | Separate regular and Call to Arms observations exist. | Accuracy. Confirm NPCs, marks, repeatability and experience before assuming payouts. Leave rates blank without map-specific samples. |
| 6. Equipment | Two 17-slot views per PvP band and 131 distinct catalog IDs. | Accuracy and Optimization. Review generic slots, availability, off-hand restrictions, enchants and realistic alternatives, including raid competition at 60. |
| 7. Vendors | Later work added Rogue armor, seals and four faction inventories. Retain the Greater Insignia purchase row and Shadowhide mark evidence. | Accuracy. Reconcile remaining discounts, Mindfang and prior Warsong discrepancies against the newer captures. Keep unknowns out of required totals. |
| 8. Combat math | Editorial weights and examples exist. | Mechanics and Optimization. Check hit thresholds by level, rating conversion, Precision and equivalent-target comparisons before stronger claims. |
| 9. Player route | Seven brackets, trainer data, exit text and tactics exist. | Content. Follow the order above. Include poison use, optional profession and consumable costs, solo and partner tactics and a reason to leave each bracket. |
| 10. Regression | Earlier technical checks remain tied to those builds. [Focused walkthrough](FOUNDATION.md#what-was-checked) covers this reassessment. | QA. Repeat offline, saved-state, mobile, desktop, eligibility and reader checks on the revised HTML. |
| 11. Release | Dedicated renderer remains in use. | Keep release on hold. Resolve material gaps, check shared release integration, rebuild, test and complete [final review](../../docs/QUALITY-REVIEW.md) against the final digest. Obtain owner review before publication. |

## Keep these regression cases

- At 19 with Honored Warsong Outriders, select Revered. The weapon goal stays visible.
- At 25 with Talented 5, the default shows Hemorrhage and ten Legacy points spent. At 26 check Preparation. Compare the two-point Combat opening.
- At 35 compare Talented 5 and 0. Death Mark should be available only on the first default schedule.
- At 51 switch between Rank Points and Frostwolf Clan. Check the map, reason and next objective.
- At 60 compare both loadouts, including weapons and the cost and standing for Don Julio’s Band. Verify that a reputation suggestion cannot masquerade as a personalized upgrade.
