# Horde Rogue PvP • action list

**Revision 23 · Publication on hold.** The [revision 10 Foundation reassessment](FOUNDATION.md) remains the baseline. The [current HTML](../../dist/horde-rogue-pvp.html) opens with Rogue PvP fundamentals. [Review](REVIEW.md) and [content audit](CONTENT-QA.md) describe revision 1. The [revision 6 action list](https://github.com/sumatkn/suma-WoW-Forever-guides/blob/89b0928d492c848a860612503f5a1dc345aef4cb/drafts/horde-rogue-pvp/ACTION-LIST.md) preserves the earlier implementation and test record.

## Review checkpoint

**Stopped for owner review.** All 11 Foundation decisions and 9 of 11 Content decisions are recorded in the [section tracker](#section-tracker). No section is active. Maps, vendors and equipment is next after approval. Two Content sections and the whole-guide review remain before Mechanics. All six later passes and the release review remain open.

## Builds, training and opponents

**Revision 23 · 15 December 2026 · Accepted for Content.** A returning Rogue can spend the next point, train a skill and use it in a fight. The planned check was to follow Kidney Shot from the trainer to a Warrior pursuit, then change the talent route against a Mage. The [compiled guide](../../dist/horde-rogue-pvp.html) kept the trained skill at the same level and changed the tactics where the builds diverged.

| Reader check | Observed in the guide |
|---|---|
| Purpose and context | A Rogue protecting a carrier needs to know when to spend combo points on a stun and when to stop chasing. The training links open a specific opponent and offer a way back to the fight. |
| Default and reasoning | With optional inputs blank, All-round PvP starts in Subtlety at 10. Master of Deception helps the Rogue approach unseen. Preparation later gives a second chance to intercept. The current point, next point and full order agree. |
| Prerequisites and execution | Entering at 30 as an Orc, take Hemorrhage, visit Shenthul in Orgrimmar (43.1, 53.5) and learn Kidney Shot Rank 1. An Undead entry showed Carolyn Ward in Undercity. Against a Warrior from Stealth, use Premeditation and Cheap Shot on the same enemy. If the carrier needs more time, keep 25 Energy and spend at least one combo point on Kidney Shot as Cheap Shot ends. |
| Alternatives | In combat at 30, All-round builds points with Hemorrhage. Questing uses Sinister Strike until 32. Both can train Kidney Shot at 30. With no Talented ranks, Flag pursuit showed ordinary Sprint at 40, a 50% root break at 41 and reliable removal at 42. All-round still needed cover or a separate escape. With Talented 5 the two talent ranks moved to 36 and 37. The level 37 training panel still showed the level 36 visit. |
| Completion and transition | Once the teammate gets clear, return to the objective. If timing solves the problem, keep the build. A returning player can stop at the displayed point and check training. At the 51-point cap the guide stops assigning points, including after an early finish at 55. |

**Corrections.** The first Improved Sprint point previously appeared beside the single-point milestones. Both ranks now have separate levels. The displayed maximum comes from the [talent rules](talent-rules.json), so Precision ends at 2/3 and Improved Poisons at 2/5 on the applicable routes. Blood Splatter now explains longer bleeds and when to avoid them. This supersedes its old Eviscerate and Ambush tip. The [deferred findings](#deferred-findings) retain the timing question.

**Evidence.** Checked the Forever records for [Kick](https://www.wowhead.com/forever/spell=1766/kick), [Kidney Shot](https://www.wowhead.com/forever/spell=408/kidney-shot), [Hemorrhage](https://www.wowhead.com/forever/changes/talents/rogue/hemorrhage), [Vanish](https://www.wowhead.com/forever/spell=1856) and Improved Sprint [at one point](https://www.wowhead.com/forever/changes/talents/rogue/improved-sprint) and [at two](https://www.wowhead.com/forever/spell=13743/improved-sprint). The guide retains the existing point orders and the player-supplied Talented assumptions.

### Verification and limits for revision 23

- Rebuilt the standalone HTML. Stale check, [route simulation](route-logic.cjs), [campaign](campaign.cjs), [smoke](check.cjs), [50–59](valley-browser.cjs) and [60](level60-browser.cjs) tests passed. Level 60 passed with screenshots off and on. Added focused campaign regressions for skill timing, build changes, partial ranks, Blood Splatter and the trainer link.
- Compared all 51 points in order and ten unaffected panels against revision 22 across 1,080 combinations. No differences. The simulation also checked 131 item previews.
- Inspected the rendered training, talent and opponent panels offline in Chromium at 360 and 1280 pixels. At each width, 192 sampled combinations across three builds and both ends of the Talented setting passed link, skill availability and width checks. Verified the Priest lesson before and after Kick, build selection, an open opponent changing with the route, reload, return links and the early talent cap.
- Touch was emulated. No physical device, live character, trainer transaction or match was tested. This decision covers Content for this section only.

### Revision 23 fingerprints

- horde-rogue-pvp.html SHA-256 `ce7efac16e8aae7745ca11992936934ad254d13a7c815431aaf61e9e6c4b1d2e`
- guide.json SHA-256 `6e4aed00ed5e4eb7478e8221379c500e55ea0a81f9191f95b9573a7ff362fe92`
- template.html SHA-256 `ea4cad074225161ca26f40b8dd3a6059a0a28d6e5be14ee1e8d075a5b5bdd168`
- talent-rules.json SHA-256 `992e8426dd3ddd34a76f5ac9f10c80e517bdc72790a47d7270ded5d980eff689`

## Saved goals from 50 to 60

**Revision 22 · 15 December 2026 · Accepted for Content.** This recheck covers the end of a reputation goal and the transition to 60. The other decisions for [50–59](#content-decision-for-levels-50-to-59) and [60](#level-60-correction-and-reassessment) still apply.

**What the player needs.** With a saved standing, decide whether another match earns anything toward the selected reward. At 59, revision 21 could say “Target met” while the first instruction still sent the player to Alterac Valley for reputation. A completed goal should lead to the seller, the required level and a decision to buy or save.

| Player decision | Observed result in the compiled guide |
|---|---|
| Where do I start with blank inputs? | With All-round PvP and zero Talented ranks, defend Farm in Arathi Basin for marks and rank progress. A Frostwolf selection at 50 waits for 51. Finish desired smaller-map games at 59 before gaining XP. At 60, check rank, Honor and trinkets, then practice a Warsong flag return. |
| Is another match useful? | Frostwolf Exalted from Neutral showed 42,000 remaining. With 20,800 into Revered and 100 per match, the estimate fell to two matches. At Exalted the estimate and reputation instructions ended, including after reload. The lesson, planner and shopping advice agreed. |
| Can I use the reward yet? | At 51, wait until 55 to compare Don Julio’s Band. At 59, check Jekyll Flandring and keep the gold if the gain is small. The bracers and gloves use the level 50 versions until 60. The Defilers comparison waits for the level 60 cloak or shoulders. A standing with no listed Rogue reward says so. |
| What if my priorities change? | A fixed Warsong Honored goal stayed complete at Revered. Next reward advanced to Exalted. Rank Points remained separate. The catalog retains Mindfang and Rune of Perfection. The Rogue comparison favors the Defilers armor and Rune of Duty. |
| Can I stop at 60? | Yes. Continuing from 59 with Frostwolf complete showed Alterac Valley and the vendor first. The Warsong exercise and checklist opened only on request. Saved checks survived switching goals and reloading. With all four factions Exalted the guide explicitly ends the reputation grind. |

**Rank Points.** Both displays attribute the 150/35 figures to Wowhead and ask the player to compare PvP-tab totals. The [Call to Arms discrepancy](#deferred-findings) remains open. No event multiplier enters the recommendation.

### Verification and limits for revision 22

- Rebuilt the [standalone draft](../../dist/horde-rogue-pvp.html) and passed the stale check. [Route checks](route-logic.cjs) covered 1,080 combinations and 131 previews. [Campaign](campaign.cjs), [smoke](check.cjs), [50–59](valley-browser.cjs) and [level 60](level60-browser.cjs) tests passed offline. The outside tap now avoids controls and asserts that level and rank remain unchanged. The level 60 test passed with screenshots both off and on.
- In Chromium 158 at 360 and 1280 pixels, inspected the rendered handoff and checked each of the four factions, four fixed targets and five standings at 51, 59 and 60. All 240 cases per width agreed on completion, including 120 met or exceeded targets. Compared 16 default panels at each level from 1 through 59 against revision 21. No text changed in those panels.
- Touch was emulated. Live payouts, vendor prices, discounts and physical devices remain unverified. This review covers the two affected Content decisions only.

### Revision 22 fingerprints

- horde-rogue-pvp.html SHA-256 `d1947cf76a18501381dfb4bae6a34e4ce7dd23e36bde507b81b5a45ea6f7ed46`
- guide.json SHA-256 `3cdb189852b225eef53119f7f58f7befb466ff269b2084017cedb4005eb581ef`
- template.html SHA-256 `3500223351b0cd9e65640572a9679420fc376bfcaac67e78d22174ba51d32f92`

## Level 60 correction and reassessment

See [revision 22](#saved-goals-from-50-to-60) for the updated completed-goal display and optional checklist.

**Revision 21 · 14 December 2026 · Accepted for Content only.** Reopened level 60 because a saved, completed reputation goal could still send the player back to the battleground. The first action, lesson, spending advice and planner now use the same completion decision. This supersedes the [revision 20 decision](#content-decision-for-level-60). Its source record still applies.

| Reader check | Result in the compiled guide |
|---|---|
| Purpose and context | A solo Horde Rogue at 60 can help return the Horde flag and decide whether to spend Honor. One chase gives a reason to change timing, ask for help or replace gear. |
| Recommendation and reasoning | Entering directly with All-round PvP, no Talented ranks and blank inputs, check rank, Honor and trinkets. Practice a Warsong Gulch flag return. A stun that prevents the return justifies prioritizing the Greater Insignia at Grunt. A late Sprint alone does not. |
| Prerequisites and execution | Below Grunt, save Honor and earn Rank Points. The lesson names Brave Stonehide, shows 5,250 Honor and flags the gold price difference. It gives queue locations, training and supplies. Call the carrier’s exit, wait for help, stun and right-click the dropped flag. If a heal saved the carrier, save 25 Energy for Kick and try again. |
| Alternatives | Keep the current boots if better timing solves the chase. If Sprint still ends too soon, compare constant speed and set losses with the Walkers. At Rank 9, buy just the Feet Seal if the Walkers are owned. Compare both levels of the bracers and gloves before spending gold. |
| Completion and transition | A teammate’s return counts. After a failed return, check whether the change got you there or stopped the heal. A completed standing leads to the vendor. Compare the reward, keep the gold if the upgrade is marginal and stop. Pursue rank separately while below the cap. |

### What changed the decision

- **Saved progress.** Carrying Frostwolf Clan with an Exalted target from 59 to 60 showed 42,000 reputation remaining from Neutral. At 20,800 into Revered and 100 per match, the estimate fell to two games. At Exalted, including after reload, the guide directed the player to Jekyll Flandring and Don Julio’s Band. It stopped suggesting another Valley match for that target. A fixed Warsong Honored goal stayed complete at Revered. Next reward advanced, and Automatic stopped at Exalted. All four vendors, the all-Exalted state and the separate Rank Points goal were checked.
- **Two purchases with identical names.** The level 50 and 60 [Forest Stalker’s Bracers](../../data/pvp/horde-warsong.json) and [Raider Gloves](../../data/pvp/horde-darkspear.json) now have separate level labels, stats, observed prices and exact item links. Checked both previews in each pair. The cost shown is the entire item price. The stat changes describe the gain over the lower tier.
- **Armor navigation.** The jump focuses the Walkers with the Feet Seal and total visible. All 16 choices appear once. The seal costs 1,500 Honor, shows a rank warning at 8 and clears it at 9. Both pieces total 9,000 Honor and ten Darkspear Islands marks. Reopening the panel after reload preserved both choices and the total.
- **Interaction.** Aligned the evidence and fallback instructions with the [preview rule](../../docs/TOOLTIPS.md#superseding-interaction-approval-2026-12-01). The focused tests cover accidental hover or focus activation, deliberate activation, switching items, same-control dismissal, outside click or tap, Close, Escape and keyboard focus return.

### Verification and limits for revision 21

Rebuilt and checked the generated HTML. [Focused](level60-browser.cjs), [campaign](campaign.cjs) and [50–59](valley-browser.cjs) checks passed offline in Chrome at 1280 and 360 pixels. The new cases cover the reported failures and the risks of moving inputs and changing the shared preview. The [route simulation](route-logic.cjs) passed 1,080 combinations and 131 preview records. The [browser smoke test](check.cjs) also passed. Compared default lesson, planner, training, combat, purchase and equipment text against revision 20 at every level below 60. No differences were found in the compared panels.

Touch was emulated. No live purchases, discounts, match payouts or physical devices were verified. See [deferred findings](#deferred-findings). These checks do not approve another section or the release.

### Revision 21 fingerprints

- horde-rogue-pvp.html SHA-256 `804fa2be0045260663851cbd5d29a0ca0e1940a2d40c446e11100ed8af9bc62f`
- guide.json SHA-256 `4166b49e9ef420f8864a123e2169e9f5c96758232c18c5554cee09bb7334959a`
- template.html SHA-256 `3bbd8acbe4fb518024267ff7f7b3c2569e49f4ccd09bf72adba50489eeaa9705`

## Content decision for level 60

**Historical decision.** See the [revision 21 reassessment](#level-60-correction-and-reassessment) and [revision 22](#saved-goals-from-50-to-60) for the current result.

**Revision 20 · 14 December 2026.** A solo Horde Rogue arriving directly at 60 with All-round PvP, zero Talented ranks, no assumed reputation or rank and blank planner inputs should know what to check, what to try and when to save Honor. This supersedes the revision 14 draft requirement to win a flag return before any purchase.

| Reader check | Observed in the compiled guide |
|---|---|
| Purpose and context | Help bring the Horde flag home so the team can score. A chase lets the player distinguish a missed interrupt or late Sprint from a gear problem. |
| Recommendation and reasoning | Check rank, Honor and trinkets. Below Grunt, play Warsong Gulch for Rank Points. At Grunt, prioritize the Greater Insignia if a stun would otherwise prevent the return. Keep a suitable trinket already owned. |
| Prerequisites | The route names Brave Stonehide, the battlemaster and the trainer. Check poisons, powders and the applicable level 60 skills. Wizzik Dustfizz offers separate Field of Honor quests. No quest or planner estimate is required for practice. |
| Execution | Call the exit, stun the carrier as help arrives and right-click the dropped flag. If a heal saves the carrier, stay near the healer with 25 Energy for Kick on the next attempt. |
| Alternatives | If timing fixes the problem, keep the gear. If Sprint still runs out, compare the Walkers against current speed and set bonuses. At Rank 9 the seal alone costs 1,500 Honor. Buying both costs 9,000 Honor plus ten Darkspear Islands marks at the recorded prices. |
| Completion and transition | A teammate can make the return. After a failed attempt, check whether the change got you there or stopped the heal. Stay for rank while points rise. At the cap choose one usable reward or stop. Exalted is optional. |

### Evidence and limits for level 60

- Rebuilt the offline HTML and passed the stale check. Compared both the authoring data and the embedded data with revision 19. Only level 60 entries and appended sources changed. The [existing script](route-logic.cjs) passed its 1,080 cases and 131 dialog checks. These checks confer no other pass decisions.
- [Level 60 browser checks](level60-browser.cjs) passed offline in Chrome at 1280 and 360 pixels. Read the compiled default, inspected the rendered lesson, combat and purchase panels, and checked the Grunt exception, a build without Death Mark, the seal budget and return to Automatic. The [existing campaign check](campaign.cjs) passed at both widths after opening collapsed combat notes before checking their text. The earlier check missed Vanish at 50 and Death Mark at 35.
- The new regression covers two specific failures. A Frostwolf Exalted goal carried from 59 previously surfaced Don Rodrigo’s Band at 60 solely because it required a higher level. The planner now offers Don Julio’s Band for a weak ring and explains why the Warsong exercise stays separate. The old positional keys `c60`, `c61` and `c62` each had different meanings in revisions 13 and 14. Leave them unread. The three revised tasks start clear, and a new check, two armor selections and the saved goal survived reload.
- No live character or purchase was used. Confirm the Insignia gold price, applicable discounts, active quest and upgrade exchange in game during Accuracy. The [deferred findings](#deferred-findings) retain the other open checks.

### Evidence used for the level 60 decisions

Forever sources checked 14 December 2026. The suggested first purchase, chase and stopping rule are editorial choices.

- [Blizzard on rank rewards and seasonal tasks](https://news.blizzard.com/en-us/article/24303316/how-pvp-progression-in-world-of-warcraft-forever-works) and [Wowhead on battlegrounds and Field of Honor](https://www.wowhead.com/forever/guide/pvp-overview-ranking-rewards). [Wizzik Dustfizz](https://www.wowhead.com/forever/npc=267525/wizzik-dustfizz), [duels](https://www.wowhead.com/forever/quest=96912/field-of-honor-week-1) and [Warsong matches](https://www.wowhead.com/forever/quest=96913/field-of-honor-week-2).
- [Warsong flag rules](https://www.wowhead.com/forever/guide/pvp/warsong-gulch-overview-guide), [Kick](https://www.wowhead.com/forever/spell=1766/kick), [Rogue spell ranks](https://www.wowhead.com/forever/gear-planner/rogue) and [Death Mark Rank 4](https://www.wowhead.com/forever/spell=1325758/death-mark).
- [Greater Insignia](https://www.wowhead.com/forever/item=274444/greater-insignia-of-the-horde) and [Brave Stonehide](https://foreverdb.net/npc/12793-brave-stonehide). The [December 13 capture record](../../data/pvp/horde-hall-of-legends.json) showed 1g and ForeverDB lists 1g 50s. Both indicate 5,250 Honor. [Walkers](https://www.wowhead.com/forever/item=272608/premier-shadowhide-walkers), [Feet Seal rank](https://www.wowhead.com/forever/item=275243/premier-emboldened-feet-seal) and [seal cost](https://foreverdb.net/item/275243-premier-emboldened-feet-seal) support the example. [Frostwolf vendor evidence](../../data/pvp/horde-frostwolf.json) distinguishes the two rings.

**Disposition** — Superseded by the [revision 21 decision](#level-60-correction-and-reassessment).

### Revision 20 fingerprints

- horde-rogue-pvp.html SHA-256 `04889508e152210115d1a32ba081a63df56976021047293098efe8c0411a3f21`
- guide.json SHA-256 `9a75db694e2a30597751d91fb4b49a01c1634837eb6c201156ef195000661492`
- template.html SHA-256 `038215190bd5def8a8c9571ee285f76e9c13aca803b3689ea142a75a5915b458`

## Deferred findings

This is the current list for the reassessment. Earlier records preserve observations and test cases. Close a row with evidence in the corresponding section decision. Publication remains on hold.

| Revisit during | Affected decision and check to close |
|---|---|
| Content · Maps, vendors and equipment | Start from a weak slot. Trace the named seller, requirements, cost and a fallback if the player cannot buy it. |
| Content · Planner, weights and sources | At 40, choosing Outriders changes the estimate while the lesson stays at Farm. At 50 the selection changes the lesson. At 60 the planner labels the saved goal separately from the exercise. Follow saved goals across brackets, explain or reconcile differences and confirm that Automatic restores the written recommendation. |
| Content · whole guide | After the last section, trace 1–60 without a planner and repeat affected transitions with saved settings. Resolve conflicting advice and identify outstanding blockers before Mechanics. |
| Mechanics | Validate talent prerequisites, Legacy timing, skill and poison interactions, hit and rating assumptions, combo points and gear calculations for the level in question. |
| Accuracy | Verify current trainer requirements, rank limits, map and event rewards, quest offers and mark turn-ins. Reconcile observed and listed prices including Greater Insignia, Mindfang, Warsong costs, mark icons and seller-specific discounts. Keep unconfirmed amounts out of required totals. |
| Accuracy · Blood Splatter | The [Forever talent page](https://www.wowhead.com/forever/changes/talents/rogue/blood-splatter) and [spell record](https://www.wowhead.com/forever/spell=1329256/blood-splatter) agree on longer Rupture and Garrote but display different durations. Compare the current in-game talent tooltip and effect durations before and after taking it on an otherwise unchanged Rogue. Until then, avoid a timed bleed sequence based on this talent. |
| Accuracy · Call to Arms | Checked 15 December 2026. [Blizzard’s Rank Points section](https://news.blizzard.com/en-us/article/24303316/how-pvp-progression-in-world-of-warcraft-forever-works) describes a holiday-week boost. [Wowhead Forever’s Call to Arms section](https://www.wowhead.com/forever/guide/pvp-overview-ranking-rewards) reports bonus objective Honor and reputation with unchanged Rank Points. A [player report](https://us.forums.blizzard.com/en/wow/t/blizzard-needs-to-re-evulate-ranking-points/2431924) describes differing payouts across two maps. Both displays now qualify the 150/35 figures. Check whether both sources describe the same event. Prefer current, specific Blizzard guidance. If unresolved, compare dated PvP-tab changes below cap for the same map, bracket and result in ordinary and event weeks, excluding quests and turn-ins. Keep Honor, reputation and Rank Points separate. No multiplier assumed. |
| Accuracy · shared records | Match material claims to dated sources and affected fields. Resolve duplicate Legacy and vendor definitions and ten overlapping item IDs in the draft against the shared inputs. Check generated item facts and build precedence before removing any fallback. |
| Optimization | Compare credible build alternatives and practical equipment per bracket, including set changes, off-hand restrictions, enchants and raid competition at 60. Keep weights editorial until supported by comparisons. |
| Presentation and QA | Review actual desktop and mobile layouts, source access, offline behavior, keyboard and touch, dismissal and saved state across sections. Verify deliberate activation under the [preview rule](../../docs/TOOLTIPS.md#superseding-interaction-approval-2026-12-01). Retain the [existing regression cases](#keep-these-regression-cases). |
| Polish and release | Confirm shared release integration and repeat the [mandatory review](../../docs/QUALITY-REVIEW.md) on the exact candidate. Publication requires separate approval. |

## Content decision for levels 50 to 59

See [revision 22](#saved-goals-from-50-to-60) for the updated advice after reaching a saved standing.

**Revision 19 · Targeted correction.** This replaces revision 18’s automatic switch to Alterac Valley at 51. The [earlier decision and test record](https://github.com/sumatkn/suma-WoW-Forever-guides/blob/03344661a767f61d4c0a8be138fa6e5e431bb405/drafts/horde-rogue-pvp/ACTION-LIST.md#content-decision-for-levels-50-to-59) remain available for comparison.

**Expected result.** A solo Horde Rogue with the all-round build, no Talented ranks, no assumed standing and blank planner fields can keep earning marks and working on rank after 50. A player aiming for Frostwolf Clan can still select a complete Valley route. At 59 the reader can decide when to leave.

| Content check | Observed result in the compiled guide |
|---|---|
| Purpose | Choose a battleground for a useful reward and decide whether more games at 59 are worth the time. |
| Context | Warsong Gulch, Arathi Basin and Darkspear Islands separate 50–59 from 60. The Valley groups 51–60 together. Its battle quest opens at 58. |
| Recommendation | At 50, train Kidney Shot Rank 2 and Crippling Poison II. Check Rank Points before and after one match. Defend Farm in Arathi Basin. At 51 the same route continues unless the player chooses another goal. |
| Reasoning | The Basin offers rank progress up to the applicable cap, marks toward the Mantle and reputation with The Defilers. The Valley also puts lower-level Rogues against level 60 players and gives no match Rank Points. |
| Prerequisites | The guide names the trainer, battlemaster and portal. The Shadowhide pair needs 10 Basin marks for the Mantle and 10 Islands marks for the Walkers in addition to Honor. At 55 check an eligible Frostwolf neck before spending Honor. |
| Execution | Call the incoming attack, hit the player taking Farm and protect the flag until it stays red. For the optional quest at 58, visit Voggah Deathgrip before queuing, help defeat Vanndar Stormpike and return for Hero of the Frostwolf. |
| Alternatives | Switch to Darkspear Islands for the Walkers or Warsong Gulch for the level 58 ring. Select Frostwolf Clan for the bunker lesson, tower defense and Armor Scraps. A selection at 50 waits until 51. Rank Points stays on Farm. |
| Completion | At 58 compare the Defilers boots with the Shadowhide bonus. At 59 compare reputation per hour including queue time. The three-mark, 100-reputation Basin offer exists at both 59 and 60. No automatic reputation multiplier is assumed. |
| Transition | With 2,000 XP left, delay a displayed 6,400 XP turn-in until ready to leave. Level when the reward is secured, further gains are marginal, rank has stalled at the reported limit or only Frostwolf remains. The Valley queue continues and Field of Honor opens at 60. |

### Evidence and limits for 50–59

- Read the default with the planner blank. The opening, queue location, checklist, fight and estimate keep the same map when moving from 50 to 51. Selecting Frostwolf gives a different checklist, opponents, vendor and XP behavior. Reverting to Automatic restores Farm. At 59 the guide separates the benefit of gear and matchup from the reputation payout.
- The build and stale-output check passed. [Script checks](valley.cjs) exercised 1,080 combinations confined to levels 50–59, three builds, six Talented settings and six goals. They also covered the level 58 quest gate, saved task inputs, direct entry by race, marks, gear and estimated matches. The two shared test files only change the expected automatic map at 51–58.
- [Offline Chrome checks](valley-browser.cjs) passed at widths of 1280 and 360 pixels. Each width covered all ten defaults and 30 selected-goal cases, a saved Frostwolf task across reload, switching back to Automatic, a pendant tooltip and the XP warning. Checked internal links, horizontal overflow and script errors in those cases. Inspected the rendered 51 and 58 lessons and read the 59 exit advice. These are desktop browser viewport tests.
- Comparing the guide data with revision 18 shows only campaign 5, exit 5 and appended sources changed. No other chapter or tracker cell advanced. Live queue performance, quest variants, rank limits, vendor currencies and discounts still need in-game checks. No publication review was performed.

### Sources for this correction

- [Wowhead Forever battleground brackets and Rank Points](https://www.wowhead.com/forever/guide/pvp-overview-ranking-rewards), [ForeverDB entry requirements](https://foreverdb.net/guide/pvp-guide) and [Wowhead’s Valley guide](https://www.wowhead.com/forever/guide/pvp/alterac-valley-overview-guide). The Rank 7 limit is a player report. The default map is an editorial recommendation.
- [Blizzard’s November 17 hotfix](https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-december-11-2026/2403040/12), [Voggah Deathgrip](https://www.wowhead.com/forever/npc=13817/voggah-deathgrip), [The Battle for Alterac](https://www.wowhead.com/forever/quest=7142/the-battle-for-alterac) and [Hero of the Frostwolf](https://www.wowhead.com/forever/quest=8272/hero-of-the-frostwolf).
- [Mark offer at 59](https://www.wowhead.com/forever/quest=8442/conquering-arathi-basin), [matching offer at 60](https://www.wowhead.com/forever/quest=8443/conquering-arathi-basin), [Field of Honor](https://www.wowhead.com/forever/quest=96915/field-of-honor-week-4) and the [captured Hall of Legends prices](../../data/pvp/horde-hall-of-legends.json).

**Disposition** — Accepted for Content only. Await owner review before any further work.

### Revision 19 fingerprints

- horde-rogue-pvp.html SHA-256 `3c21063ed9e5ad2214d5f98cfc9f16bd372dff5e412630c361e63b07c91c7ba6`
- guide.json SHA-256 `16baeadf48d7c519b0eda575aa2001b64415c6f2359f5e728940ab7ef2b892e1`
- template.html SHA-256 `cdf75833704e983ea39104b86fe875ffab5e9f20ccf3a0aae78cbbd1f6a8e4cd`
- valley.cjs SHA-256 `993442213c0640ec7db0073271177873cf6eab8e267ef16a0b3001ac19f5ec5c`
- valley-browser.cjs SHA-256 `028f07880190c54d66d1b637332c49b5de80b8ed3ad9c206b760c25d364a338c`

## Content decision for levels 40 to 49

**Expected result.** A solo Horde Rogue at 40 with the all-round build, no Talented ranks, no assumed reputation and blank planner fields can protect Farm against two attackers. The reader can decide what to pursue if rank stalls and when to switch from The Defilers to the Darkspear Raiders.

| Content check | Observed result in the compiled lesson |
|---|---|
| Purpose | Keep Farm earning resources through the second attack or reclaim it. Success is a solid red map icon and a clear approach. |
| Context | Farm is close to the Horde start. Arathi Basin offers a chance to check rank progress and build reputation toward the level 48 belt. |
| Recommendation | Train Stealth Rank 3 and Eviscerate Rank 6, note Rank Points and the weekly cap, play one Basin match and compare the total. |
| Reasoning | A player who chases the first attacker can lose the flag to the second. Switching to the player taking Farm takes priority even with five combo points on the other target. |
| Prerequisites | The page names trainers, the two city battlemasters, the Hammerfall portal, powders and weapon coatings. Wound Poison III appears at 48. The reminder for Death Mark Rank 2 also requires the talent. |
| Execution | Call the attack, hit the player taking the flag and use Blind on a second enemy free of ongoing damage. If red turns half blue, complete the defensive action before the 60 seconds expire. If it turns solid blue, regroup and retake the base. |
| Alternatives | Use Gouge without powder if the opponent faces you. With a partner, split flag and road duties. Skip the optional Revantusk elite quest without a group. If rank stalls, check reputation and gear needs. |
| Completion | At 48, prioritize the Friendly Talisman against physical damage or the Honored belt for a weak waist. Compare movement speed before pursuing the boots. A good belt, a use for the gloves and a short remaining climb to Exalted justify switching maps. |
| Transition | Save the longer session for 49. With 2,000 XP left, a displayed 6,100 XP reward ends the stay. Finish the games first. At 50, train Kidney Shot Rank 2 and recheck rank after another Basin match. |

### Evidence and limits for 40–49

- Read the built route with optional controls untouched and extra sections closed. Checked direct entry at 44 for all four races, the no-group option at 46 and equipment choices at 48–49. At 44, Shank Rank 2 takes 70 Energy to 90 before natural recovery. Rank 1 leaves 80. At 48, the all-round weights score the level 38 belt at 21.10 and the level 48 belt at 26.90 before Armor. These are editorial comparisons. No best-in-slot finding is implied.
- Used the planner at 49. Ten matches needed for the belt with four or ten left before 50 warned against expecting to wear it in this bracket. Twelve left two to use it. For the gloves, 300 Raiders reputation at 100 per match takes three games. With one left, continue after leveling. With three or four left, the planner still waits until 50 for equipment. With the Islands XP rate blank, no Basin rate carries over.
- Ran `python3 build.py --check` and [`node farm.cjs`](farm.cjs) in this directory. All 180 combinations of ten levels, three builds and six Talented settings passed the focused script checks. Verified ten generated text outputs, local navigation and item references. Only chapter index 4 and supporting references changed in the authoring data.
- Training Shank Rank 2 still uses `c41`. The revised defense and reward decisions have their own keys. Supplied values for older `c40` and `c42` tasks did not complete them. The new values restored the matching tasks. Other brackets retain their existing keys.
- The script uses a minimal document. Chromium was unavailable. Layout, real browser persistence and live gameplay remain unverified. Check the level-specific rank limit, exact turn-in availability, XP adjustments and vendor discounts during the relevant later passes. The level shown for the Rune is the quest entry level. Its equipment requirement still needs a live tooltip check.

### Sources for the 40–49 decisions

- [Blizzard on Rank Points and Honor](https://worldofwarcraft.blizzard.com/en-us/news/24303316) and [Wowhead on Arathi Basin](https://www.wowhead.com/forever/guide/pvp/arathi-basin-overview-guide) cover progression and base rules. [A player report on Blizzard’s forum](https://us.forums.blizzard.com/en/wow/t/pvp-rank-5-characters-not-receiving-rank-points-after-cap-increase/2419525) and [Wowhead currency comments](https://www.wowhead.com/forever/currency=3468/rank-points) describe Rank 5. The guide treats that ceiling as reported and asks the reader to check their own result.
- [ForeverDB training](https://foreverdb.net/guide/leveling-rogue), [Shank Rank 2](https://www.wowhead.com/forever/spell=1329549/shank), [Death Mark Rank 2](https://www.wowhead.com/forever/spell=1325756/death-mark), [poison recipes](https://foreverdb.net/class/Rogue/poisons) and [Wound Poison III](https://www.wowhead.com/forever/spell=13229/wound-poison-iii) support the level checks.
- The [Defilers](../../data/pvp/horde-defilers.json) and [Darkspear Raiders](../../data/pvp/horde-darkspear.json) captures supply comparisons. The [Raider Gloves listing](https://www.wowhead.com/forever/item=272100/raider-gloves) agrees on level and standing. Its price differs from the capture, so use the character’s purchase window. See [the Rune quest](https://www.wowhead.com/forever/quest=7862), [observed positions](https://foreverdb.net/fr/quest/7862-job-opening-guard-captain-of-revantusk-village) and [the conditional XP example](https://www.foreverdb.app/en/forever/quests/7862/job-opening-guard-captain-of-revantusk-village).
- Compare [8437](https://www.wowhead.com/forever/quest=8437/conquering-arathi-basin) and [8441](https://www.wowhead.com/forever/quest=8441/conquering-arathi-basin) for the Basin with [98889](https://www.wowhead.com/forever/quest=98889/conflict-at-darkspear-islands) and [98890](https://www.wowhead.com/forever/quest=98890/conflict-at-darkspear-islands) for the Islands. Neither payout is used as a default match rate.

**Disposition** — Accepted for Content only. Await owner review.

### Revision 17 fingerprints

- horde-rogue-pvp.html SHA-256 `22ed628274451d885167aafb6172cd629c1d76c3df3b35b2b16cedd78540840e`
- guide.json SHA-256 `13d648d66cd0bc4ea5a62565ee45fd8642c9c670c922625df30a87f09201758d`
- template.html SHA-256 `705453dc489d9ea05ae6af09dc023503fa213fc8a25c7b32ffa7404706c46ab8`
- farm.cjs SHA-256 `347fc360d805da73573c9a3280ecbd0ce1fbcfcbffc7ae2e031f36627b4f4478`

## Content decision for levels 30 to 39

**Expected result.** An unranked solo Horde Rogue at 30, with the all-round build, no Talented ranks and no planner entries, can defend a base on Darkspear Islands. The player can recover when the intended destination falls and decide whether another reward is worth staying for at 39.

| Content check | Observed result in the compiled lesson |
|---|---|
| Purpose | Secure a place to deliver the middle flag. The solo task succeeds when Camp or Ruins belongs to the Horde, even if nobody has taken the flag. |
| Context | Holding a base generates points and gives the carrier a destination. A Rogue who leaves to chase an attacker can lose both advantages. |
| Recommendation | Train Kidney Shot and Disarm Trap, queue for one game and go to Camp. Cover Ruins if Camp has several players and Ruins has none. |
| Reasoning | The two southern bases are close to the Horde start. A sole defender protects the banner. With a partner, one can intercept the chase while the other protects the destination. |
| Prerequisites | The lesson names trainers, battlemaster locations, the Merchant Coast portal, coatings and powders. A player missing Poisons can defend with stuns and return to the embedded quest instructions. |
| Execution | Check the banner, guard the player taking it and wait for the map to show ownership. Report the count and base. Premeditation, Cheap Shot and Initiative fill five points. Reserve 25 Energy for Kidney Shot if the carrier needs more time. Choose Eviscerate for an immediate finish. |
| Alternatives | Redirect the carrier if Camp falls. With no friendly base, take one first. At 34, Blind can stop a second pursuer if damage will not break it. Without powder, use Gouge on an enemy facing you. |
| Completion | Recognize ownership on the map. At 38, the extra 6 Stamina on Insurgent’s Band favors surviving a counterattack. Compare Legionnaire’s Band for offense and keep a main-hand dagger if relying on Ambush or Backstab. |
| Transition | Plan the longest session for 39. With 100 reputation and 1,200 XP left, a 150 reputation and 1,500 XP offer unlocks the purchase as the player leaves the bracket. Play first, then check the rank limit and queue Arathi Basin at 40. |

### Evidence and limits for 30–39

- Read the generated level 30 route with optional controls untouched and extra sections closed. Checked direct entry at 34 for all four races, the expanded equipment comparison at 38 and the XP decision at 39. Verified that the default does not invent a match rate. Tested an empty approach, an occupied banner, the loss of the destination and missing powder as reading scenarios.
- The planner with 1,000 reputation left and 100 per game needs ten games. With 600 XP left at 150 per game it allows about four. Four or ten games remaining triggered the warning. Twelve left two to use the reward. Also checked the automatic Honored and Revered targets and an explicit Friendly goal.
- Ran `python3 build.py --check` and [`node islands.cjs`](islands.cjs) from this directory. All 180 combinations of levels 30–39, three builds and six Talented settings passed the focused assertions. At 35, Talented 5 on the all-round route exposed Death Mark. With zero extra points it stayed absent. Checked the generated chapter links and purchase buttons at all ten levels and compared the data with revision 15. Changes are limited to this chapter, its Darkspear turn-in and supporting references.
- The new tasks measure southern base ownership, a second pursuer and the ring decision. Revision 13 and 15 used the same positional keys for different activities. Supplied old `c30`, `c31` and `c32` values leave all three new boxes clear. Supplied named values restore the matching tasks. Old data remains stored. Other brackets’ tasks are unchanged.
- The check uses a minimal document and parsed HTML fragments. Chromium was unavailable. No browser persistence, layout, in-game timing or live reward verification is implied. Recheck the banner interaction and defense prompts in the client. The lesson uses the map for completion and gives a guard role when the banner is unavailable. Confirm turn-in order, repeat rewards and any modifiers before projecting reputation rates. Optimization, including bracket-specific weights, remains open.

### Sources for the 30–39 decisions

- [Blizzard’s objectives and queues](https://news.blizzard.com/en-gb/article/24307308/battle-for-the-darkspear-islands-in-world-of-warcraft-forever), [Wowhead’s Forever PvP guide](https://www.wowhead.com/forever/guide/pvp-overview-ranking-rewards), [ForeverDB map positions](https://foreverdb.net/guide/battleground-strategies), [Horde starting area](https://wowforeverinfo.com/guides/darkspear-islands/) and [player documentation of assault and defense states](https://www.curseforge.com/wow/addons/battleground-map-forever). Camp first is an editorial recommendation. No exact capture timer is assumed.
- [Kidney Shot](https://www.wowhead.com/forever/spell=408/kidney-shot), [Blind](https://www.wowhead.com/forever/spell=2094), [Disarm Trap](https://www.wowhead.com/forever/changes/spellbook/rogue/disarm-trap), [Initiative](https://www.wowhead.com/forever/guide/classes/rogue/subtlety/overview-pve-dps), [Boot Knife](https://www.wowhead.com/forever/spell=1329286/boot-knife) and [poison recipes](https://foreverdb.net/class/Rogue/poisons).
- The [Darkspear Raiders](../../data/pvp/horde-darkspear.json) and [Warsong Outriders](../../data/pvp/horde-warsong.json) records supply the item comparisons. The identically named quests [98887](https://www.wowhead.com/forever/quest=98887/conflict-at-darkspear-islands) and [98888](https://www.wowhead.com/forever/quest=98888) list 150 and 100 reputation respectively. The [1,500 XP example](https://www.foreverdb.app/en/forever/quests/98887/conflict-at-darkspear-islands) is conditional on the actual offer.

**Disposition** — Accepted for Content only. Await owner review.

### Revision 16 fingerprints

- horde-rogue-pvp.html SHA-256 `519b8f93a29fe64c2865f508024db94c96373f84427cdbac1571ef0e3d357ec4`
- guide.json SHA-256 `4ed2525a77e2e6e12cc4b28a46adb127d08dea6ccf88df61107d126fd3a86e8d`
- template.html SHA-256 `001103ca4c80cbf14b6cc98c55dee11f69c9dbeb057c36d7d3970de6d78d5fe8`
- islands.cjs SHA-256 `275b90a4f2de73965823e1230f2be362313a8e88f2611fd987e7bf5c2e7245be`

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

Restored the revision 13 acceptance baseline. All eleven Foundation entries and the first three Content entries retain their evidence. Reopened eight Content entries before reviewing 20–29 and cleared 26 unsupported completions across Mechanics, Accuracy and Optimization. The other chapters remain drafts. The following entries describe revision 14. See the [current deferred findings](#deferred-findings) and section decisions for their disposition.

- Check bracket-specific stat priorities and practical gear options. Existing build weights span every bracket. No best-in-slot claim has been established.
- Resolved in revision 18 and [rechecked in revision 19](#content-decision-for-levels-50-to-59). At 51, choosing Rank Points now directs both the lesson and checklist to Farm. Other faction goals have matching tasks.
- [Resolved for level 60 in revision 20](#evidence-and-limits-for-level-60). The old build completion key `c60` could mark a flag return done. Preserve this example when checking other saved tasks during QA.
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
| Builds, training and opponents | [Revision 23](#builds-training-and-opponents) supersedes this draft. Compared all-round, questing and flag pursuit schedules. Checked prerequisites, the five-point opening, powders and the different Talented timings. Nine opponent lessons, solo and partner choices and revised racial tips accompany the route. |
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
| 20–29 | D | D | | | | | | | [Revision 15 decision](#content-decision-for-levels-20-to-29). Default and exceptions checked. |
| 30–39 | D | D | | | | | | | [Revision 16 decision](#content-decision-for-levels-30-to-39). Base defense, carrier route and XP decision checked. |
| 40–49 | D | D | | | | | | | [Revision 17 decision](#content-decision-for-levels-40-to-49). Farm, rank, faction switch and XP checked. |
| 50–59 | D | D | | | | | | | [Default and route choices](#content-decision-for-levels-50-to-59). [Revision 22](#saved-goals-from-50-to-60) checked completed goals, level requirements and the transition to 60. |
| 60 | D | D | | | | | | | [Default, purchases and navigation](#level-60-correction-and-reassessment). [Revision 22](#saved-goals-from-50-to-60) checked optional practice and saved progress. |
| Builds, training and opponents | D | D | | | | | | | [Revision 23](#builds-training-and-opponents). Trainer to fight, direct entry, build changes and partial ranks checked. |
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
