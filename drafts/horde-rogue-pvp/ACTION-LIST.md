# Horde Rogue PvP • action list

**Revision 15 · Publication on hold.** The [revision 10 Foundation reassessment](FOUNDATION.md) remains the baseline. The [current HTML](../../dist/horde-rogue-pvp.html) opens with Rogue PvP fundamentals. [Review](REVIEW.md) and [content audit](CONTENT-QA.md) describe revision 1. The [revision 6 action list](https://github.com/sumatkn/suma-WoW-Forever-guides/blob/89b0928d492c848a860612503f5a1dc345aef4cb/drafts/horde-rogue-pvp/ACTION-LIST.md) preserves the earlier implementation and test record.

## Review checkpoint

**Stop here for owner review.** The levels 20–29 Content pass is complete. No other section is active. The handoff at level 30 is the final line of this lesson. No later chapter or pass has been advanced. Publication remains on hold.

## Content decision for levels 20 to 29

**Expected result.** A solo Horde Rogue at 20 with no assumed reputation, Legacy points, special equipment or partner can prepare for Arathi Basin, keep Farm red and decide whether to stay at 29. Optional inputs stay blank. A stalled quest must leave the player with a useful job.

| Content check | Observed result in the compiled lesson |
|---|---|
| Purpose | Stop a capture at Farm and hold it until reinforcements arrive. Success is visible on the map even without a kill. |
| Context | The nearest Horde base earns resources. Crippling Poison slows a runner so the Rogue can turn back toward the flag. |
| Recommendation | Visit Shenthul first. Queue for Arathi Basin, claim Farm if unclaimed, or protect the player taking it. |
| Reasoning | Attacking the player at the flag interrupts the capture. Leaving to pursue a wounded opponent exposes the flag. |
| Prerequisites | Before the tower, check Pick Pocket, Pick Lock and Thieves’ Tools. About 75 Lockpicking is a practice target. The route explains the ship, trainer, materials and separate training fee. |
| Execution | Follow the two flares and salute, take the key, clear the tower, loot the head and cache, return to Shenthul and complete both Hinott quests. Prepare the first coating. Read the map colors, call the attack, interrupt the flag attempt and recover a contested base. |
| Alternatives | If Gallywix is too hard, defend without poison. Return with help or more levels and use Fizzule’s Whistle on approach. The direct-entry route keeps recovery steps accessible. With a partner, split road and flag duties. |
| Completion | Check for Poisons in the spellbook and watch the Farm icon turn solid red. At 28, look for the Friendly Talisman against physical damage or the Honored belt for a weak waist slot. Skip a long wait for boots. |
| Transition | Play the longer session at 29. With 1,200 XP to go, a displayed 2,000 XP hand-in ends the stay. Check the live reward, play first and turn in when ready. The handoff names the next training visit and destination. |

### Evidence and limits for 20–29

- Read the generated default from level 20 with optional sections closed. At 25, all four race choices retained the tower instructions. The default build gave Ghostly Strike advice, while Cheap Shot remained a future training step until 26. A player with Talented 5 received the all-round build’s Ghostly Strike at 20. The Questing route with no extra points waited until 27.
- Tried the stalled tower, no dagger, a guarded flag and an XP shortfall. With 1,000 reputation left at 100 per game and 600 XP left at 150 per game, the planner estimates ten games needed and only four before leveling. It recommends finishing the desired matches without counting on that reward. Separately checked the targets after changing standing.
- Ran `python3 build.py --check` and [`node basin.cjs`](basin.cjs) in this directory. All 180 combinations of 10 levels, 3 builds and 6 Talented ranks passed the focused script assertions. Checked three existing task meanings with supplied saved values. Inspected generated HTML fragments for the ten levels, including collapsed sections and local link targets. Compared authoring data with revision 14. Only bracket index 2 and its source records changed.
- These are a reading review and script tests with a minimal document. They do not establish visual quality, real browser persistence or live game behavior. The Chromium executable was unavailable. Check actual turn-in rewards, discounts and skill thresholds in their respective later passes. The known issues outside this bracket remain open.
- The guide links the [Horde quest sequence](https://foreverdb.net/quest-chain/deep-cover), [tower recovery](https://polestar.guide/guides/class/rogue/poisons-horde), [poison recipes](https://foreverdb.net/class/Rogue/poisons), [Arathi Basin rules](https://www.wowhead.com/forever/guide/pvp/arathi-basin-overview-guide), [Ghostly Strike](https://www.wowhead.com/forever/spell=14278/ghostly-strike) and [quest 8162](https://www.wowhead.com/forever/quest=8162/cut-arathor-supply-lines). The reward example uses the initial version only. Equipment choices follow the [captured Defilers inventory](../../data/pvp/horde-defilers.json).

**Disposition** — Accepted for Content only. Await owner assessment before any further work.

### Revision 15 fingerprints

- horde-rogue-pvp.html SHA-256 `95fdf7f8d6a97403e7f4119391fbcc58b4179ccdbfd762f8307a1a02651c9b99`
- guide.json SHA-256 `b999961a0a647e7c845c04e1ee30a975c40244a7e580c49cac60ec8999ec2604`
- template.html SHA-256 `b62a8f5b76373f1e641aedfe5c7aa5df8dbbbdc8e881f98b940e791e61afdbf3`

## Reassessment of revision 14

Restored the revision 13 acceptance baseline. All eleven Foundation entries and the first three Content entries retain their evidence. Reopened eight Content entries before reviewing 20–29 and cleared 26 unsupported completions across Mechanics, Accuracy and Optimization. The other chapters remain drafts. The following open items belong to separate reviews.

- Check bracket-specific stat priorities and practical gear options. Existing build weights span every bracket. No best-in-slot claim has been established.
- At 51, choosing Rank Points directs the player to Farm while the checklist still asks about Frostwolf standing. Reconcile before approving that section.
- Saved tasks changed meaning after revision 13. For example, the old build completion key `c60` now checks off a flag return. Verify migration of changed tasks and preservation of unchanged ones before accepting persistence.
- Final offline desktop and mobile checks remain unverified. The previous successful script checks are useful technical evidence only.

## Historical draft and test notes • revision 14

The notes below describe [revision 14](https://github.com/sumatkn/suma-WoW-Forever-guides/commit/2488bad04e7127cb6f3cc25795ea49e55d0497bc). The current tracker supersedes its completion claims.

| Section | Decision and check |
|---|---|
| 20–29 | Follow Shenthul through the tower and both Hinott quests. Practice to about 75 Lockpicking if needed. This is a preparation target because player reports vary. Check the first poison recipe and cost, then stop the capture at Farm. At 24 Shank appears, at 26 Cheap Shot appears and at 28 the defensive trinket and belt choices are explained. |
| 30–39 | Keep a base, call a clear destination and delay the pursuer. Kidney Shot appears at 30, Wound Poison at 32 and Blind at 34. Compare the two rings at 38 and leave a long mace grind for later. |
| 40–49 | Check rank progress, protect Farm and compare the Honored belt against a switch for level 50 gloves. The 39 → 40 default moves from the Islands to the Basin. Shank Rank 2 at 44 leaves 90 Energy from 70 before regeneration. |
| 50–59 | At 50 start in Arathi Basin. At 51 the default switches to a Frostwolf bunker. Rank Points keep the Farm lesson. Separate Honored gear and Shadowhide at 55 from the level 58 Defilers pair. At 59 finish the smaller battlegrounds first. |
| 60 | Return the flag, identify one reason the chase failed and change one thing for the next attempt. Compare one weak slot, check the matching armor and seal, then compare rank and faction alternatives. |
| Builds, training and opponents | Compared all-round, questing and flag pursuit schedules. Checked prerequisites, the five-point opening, powders and the different Talented timings. Nine opponent lessons, solo and partner choices and revised racial tips accompany the route. |
| Maps, vendors and equipment | Checked 12 loadouts of 17 slots for level, duplicates and slot types including hand restrictions. Compared the four observed faction price lists with the separate Shadowhide and seal budget. Mantle and Walkers together cost 13,850 Honor, 10 Arathi Basin marks and 10 Darkspear Islands marks. |
| Planner, weights and sources | Checked standing changes, custom goals, rank versus Valley, budget totals and the XP example. From 1,000 remaining at 100 per game, ten games are needed. With 600 XP left at 150 per game only four fit. The level and map changes now restore the correct inputs. Editorial weights are starting preferences. Source search covers 108 distinct links. |

### Evidence and remaining work

- **Exact HTML SHA-256** `8D446ECA4E293533FBDB545F8B0EBB75C00D8DBCC75853DB79652F8A11505DAE`.
- **Completed on these bytes** — Ran the compiled script with the minimal document in [route-logic.cjs](route-logic.cjs) in V8. Passed all 60 levels × 3 builds × 6 Talented settings, all 131 item dialog targets, the gated abilities and build splits, the planning cases and shopping totals. Checked campaign stages, source keys, reward levels and all equipment slots against the compiled data. All six test scripts parsed. The alternate assembly reproduced the prior revision byte for byte before generating this build.
- **Earlier browser evidence** — During this revision, checked bracket changes and sample shopping totals in Chrome. Starter, fundamentals and Warsong ran at both widths on an intermediate build. The full sweep caught a level 60 build split display issue. The corrected split passed the script test. The desktop disconnected before final browser verification. These results do not certify the final layout.
- **Remaining build and browser checks** — From this directory, run `python build.py --check`, then `node route-logic.cjs`. With Playwright and Chromium available run `node check.cjs`, `node starter.cjs`, `node fundamentals.cjs`, `node warsong.cjs` and `node campaign.cjs`. Check the saved session after reload, navigation with closed panels, gear dialogs and shopping totals. Inspect the screenshots at both widths and repeat the [reader walkthrough](../../docs/QUALITY-REVIEW.md#reader-walkthrough). Record the resulting hash after any fixes.
- **Live evidence** — The Greater Insignia purchase row shows 1g plus 5,250 Honor. Database listings show 1g 50s plus the same Honor. Verify the current Brave Stonehide row alongside Bartering rank and standing before applying any discount formula. Keep the observed vendor prices distinct from resale values. Check Mindfang and remaining Warsong price differences. Do not infer repeatable reputation or XP from a single quest. Compare first and repeat offers on the same character and record regular and Call to Arms sessions separately.
- **Optimization still open** — Confirm the three talent paths against live spending, check comparable-level hit and avoidance before assigning any simulated weights, and compare enchants, off-hand options and realistic endgame alternatives. The recommended kits are practical comparisons. A best-in-slot claim and a final release decision remain open.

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

D means done for that pass only. Blank means pending in this reassessment. A marks one active section. B means a specific blocker and needs a note. Prior implementation and tests remain evidence for future checks.

| Section | 1 Foundation | 2 Content | 3 Mechanics | 4 Accuracy | 5 Optimization | 6 Presentation | 7 QA | 8 Polish | Evidence or check result |
|---|---|---|---|---|---|---|---|---|---|
| Start here and fundamentals | D | D | | | | | | | Revision 11. Revisit bracket-specific weights in the relevant later pass. |
| 1–9 | D | D | | | | | | | Revision 12. First fight and handoff to Warsong Gulch. |
| 10–19 | D | D | | | | | | | Revision 13. Flag return and exit decision. Price verification remains open. |
| 20–29 | D | D | | | | | | | [Revision 15 decision](#content-decision-for-levels-20-to-29). Default and exceptions checked. Stopped for owner review. |
| 30–39 | D |  | | | | | | | Draft. Check how a new player takes and defends the first base. |
| 40–49 | D |  | | | | | | | Draft. Check when the faction switch is worthwhile. |
| 50–59 | D |  | | | | | | | Draft. Resolve the level 51 objective mismatch. |
| 60 | D |  | | | | | | | Draft. Recheck the retry exercise and previous saved tasks. |
| Builds, training and opponents | D |  | | | | | | | Draft. Check which learned skills change a decision. |
| Maps, vendors and equipment | D |  | | | | | | | Draft. Verify acquisition advice and price exceptions. |
| Planner, weights and sources | D |  | | | | | | | Draft. Check recommendations against the written defaults. |

## Historical baseline • revision 6 actions reconciled with revision 10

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
