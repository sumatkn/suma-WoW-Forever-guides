# Horde Rogue PvP • action list

**Revision 18 · Publication on hold.** The [revision 10 Foundation reassessment](FOUNDATION.md) remains the baseline. The [current HTML](../../dist/horde-rogue-pvp.html) opens with Rogue PvP fundamentals. [Review](REVIEW.md) and [content audit](CONTENT-QA.md) describe revision 1. The [revision 6 action list](https://github.com/sumatkn/suma-WoW-Forever-guides/blob/89b0928d492c848a860612503f5a1dc345aef4cb/drafts/horde-rogue-pvp/ACTION-LIST.md) preserves the earlier implementation and test record.

## Review checkpoint

**Stopped for owner review after levels 50–59.** The owner accepted the Content recommendation through 49. Only the 50–59 Content entry advanced in revision 18. No section is active. Level 60 and all later passes remain open. Publication is on hold.

## Content decision for levels 50 to 59

**Expected result.** A solo Horde Rogue entering at 50 with the all-round build, no Talented ranks, no assumed standing and the planner blank can decide which match to play, what to do there and when to move on. Choosing a different goal at 51 must change the entire lesson, including the checklist.

| Content check | Observed result in the compiled lesson |
|---|---|
| Purpose | Earn rank or faction rewards while saving the last smaller battleground sessions for 59. |
| Context | The first match at 50 tests whether Rank Points are rising. At 51, Alterac Valley opens in a shared 51–60 queue. It awards Honor and Frostwolf Clan reputation without match Rank Points. |
| Recommendation | Train Kidney Shot Rank 2 and Crippling Poison II, note Rank Points and defend Farm in Arathi Basin. At 51 follow a group into Stonehearth Bunker. Stay in the Basin for rank. |
| Reasoning | A Rogue at the low end of the Valley bracket can protect a teammate taking the flag. Burning an Alliance bunker removes a Marshal from the final fight. A solo duel on the stairs can leave the flag open. |
| Prerequisites | Each route names a queue location. Training covers the current visit, off-hand slow, anti-healing poison, powder and recovery of the Horde poison quest. At 56, Wound Poison IV appears for every build. Death Mark Rank 3 requires the talent. |
| Execution | Go upstairs, complete the 10-second action or guard the player taking it, interrupt attempts to reclaim the flag and stay until the four-minute timer ends. If the Alliance retakes it, clear the room and restart. Return 20 Armor Scraps to Smith Regzar when passing Frostwolf Village. |
| Alternatives | If outleveled, help retake Iceblood Tower or return to the Basin. A partner covers the stairs. Without powder, use Gouge against a facing enemy. Warsong Outriders leads to a flag return, Darkspear Raiders to a safe delivery and Rank Points to a Farm defense and rank check. |
| Completion | At Honored with Frostwolf Clan, compare the neck at 55 before paying for the Exalted ring. Keep the Shadowhide boots if replacing them would lose the two-piece bonus. At 58, count the Defilers pair’s 5 Stamina bonus once. |
| Transition | Finish the smaller maps at 59 while the level 58 gear is usable. With 2,000 XP remaining, a displayed 6,400 XP quest ends the stay. There is no XP lock. If only Frostwolf reputation remains, level when ready. |

### Evidence and limits for 50–59

- Read the compiled default with the planner blank and optional sections closed. Exposed the Honored neck recommendation before 55. A Neutral player at 59 now sees the Honored belt goal first. After Honored, the next target is the Revered boots. The gear comparison explains when to keep the existing boots. No best-in-slot claim is implied.
- Switching from Rank Points to Frostwolf at 51 changes the opening, queue, task list, tactics, shopping advice and estimate together. Choosing Frostwolf at 50 gives a temporary Farm assignment and retains the choice at 51. At 59, a deliberate Frostwolf choice keeps the Valley lesson. With separate saved values, the unchanged talent check retains `c52`. Old `c50` and `c51` values cannot complete the new tasks.
- Checked the level 55 Shadowhide pair at 13,850 Honor plus ten marks each from the Basin and Islands. One Sergeant back piece raises the total to 18,350 Honor, twenty Basin marks and ten Islands marks. With only the Walkers and Mantle equipped, changing boots costs the 40 Attack Power set bonus and three seconds of Sprint. The level 58 Defilers pair gives 28 Stamina including the bonus. Verify the vendor icons and actual discounts before buying.
- At 59 with 1,000 reputation left and 100 per game, four or ten games before 60 both warn against counting on the reward in this bracket. Twelve leave two to use it. A Revered Frostwolf target identifies Glacial Blade as a level 60 purchase. At Exalted from Neutral the estimate shows 42,000 reputation and Don Julio’s Band. Blank rates give no match count.
- Ran `python3 build.py --check` and [`node valley.cjs`](valley.cjs) against the rebuilt HTML. The 1,080 combinations here cover **only** ten levels, three builds, six Talented settings and six goal options. Additional checks covered four race choices, switching within one session, saved task inputs, level gates, item links and the XP examples. Only the 50–59 chapter data changed, apart from appended references.
- These are a reading review and script checks with a minimal document. Chromium was unavailable. Desktop and mobile layout, actual browser persistence and live gameplay remain unverified. Treat Rank 7 before 60 as a player report. Confirm the current quest version, XP, reputation and rank behavior in game. Later verification and publication review remain open.

### Sources for the 50–59 decisions

- [Blizzard on the 20-minute threshold](https://us.forums.blizzard.com/en/wow/t/alterac-valley-adjustments-november-25/2429074/567), [Wowhead on the Valley](https://www.wowhead.com/forever/guide/pvp/alterac-valley-overview-guide), [PvP ranking](https://www.wowhead.com/forever/guide/pvp-overview-ranking-rewards) and the [ForeverDB map](https://foreverdb.net/pvp/battleground/alterac-valley) cover objectives, rewards and locations. [Enemy Booty](https://www.wowhead.com/forever/quest=7224/enemy-booty) and [More Booty!](https://www.wowhead.com/forever/quest=6741/more-booty) are separate offers.
- [Training schedule](https://foreverdb.net/guide/leveling-rogue), [Crippling Poison II](https://www.wowhead.com/forever/spell=3421/crippling-poison-ii), [Wound Poison IV](https://www.wowhead.com/forever/spell=13230/wound-poison-iv), [Death Mark Rank 3](https://www.wowhead.com/forever/spell=1325757/death-mark) and [Cold Blood](https://www.wowhead.com/forever/spell=14177/cold-blood) inform the level and talent checks.
- [Frostwolf](../../data/pvp/horde-frostwolf.json), [Hall of Legends](../../data/pvp/horde-hall-of-legends.json), [Defilers](../../data/pvp/horde-defilers.json), [Outriders](../../data/pvp/horde-warsong.json) and [Raiders](../../data/pvp/horde-darkspear.json) records supply the player captures. See [Walkers](https://www.wowhead.com/forever/item=272608/premier-shadowhide-walkers), [Leather Boots](https://www.wowhead.com/forever/item=20186/defilers-leather-boots) and [Don Julio’s Band](https://www.wowhead.com/forever/item=19325/don-julios-band).
- The guide links both reputation offers for [Arathi Basin](https://www.wowhead.com/forever/quest=8438/conquering-arathi-basin) (8438, 8442), [Warsong Gulch](https://www.wowhead.com/forever/quest=8434/battle-of-warsong-gulch) (8429, 8434) and [Darkspear Islands](https://www.wowhead.com/forever/quest=98892/conflict-at-darkspear-islands) (98891, 98892). Check the offered quest before surrendering marks reserved for gear.

**Disposition** — Accepted for Content only. Await owner review.

### Revision 18 fingerprints

- horde-rogue-pvp.html SHA-256 `8d69031e05a2c1b4b5ef3737b243934d10159545eb8512d3a28e0161f8bae23c`
- guide.json SHA-256 `4a68ff5e3b6fb3d74912f1d93122af4979486bc922689ca4e993c1fa4090fedb`
- template.html SHA-256 `415838db7221628014d0d6c967032c026216da96aee2eba91f30aea9be2b8b86`
- valley.cjs SHA-256 `793a7b666af20e50459055deb4b2732e434d1ddec4b7b7a1b42eebe66aecb4d6`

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

Restored the revision 13 acceptance baseline. All eleven Foundation entries and the first three Content entries retain their evidence. Reopened eight Content entries before reviewing 20–29 and cleared 26 unsupported completions across Mechanics, Accuracy and Optimization. The other chapters remain drafts. The following open items belong to separate reviews.

- Check bracket-specific stat priorities and practical gear options. Existing build weights span every bracket. No best-in-slot claim has been established.
- Resolved in [revision 18](#content-decision-for-levels-50-to-59). At 51, choosing Rank Points now directs both the lesson and checklist to Farm. Other faction goals have matching tasks.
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
| 20–29 | D | D | | | | | | | [Revision 15 decision](#content-decision-for-levels-20-to-29). Default and exceptions checked. |
| 30–39 | D | D | | | | | | | [Revision 16 decision](#content-decision-for-levels-30-to-39). Base defense, carrier route and XP decision checked. |
| 40–49 | D | D | | | | | | | [Revision 17 decision](#content-decision-for-levels-40-to-49). Farm, rank, faction switch and XP checked. |
| 50–59 | D | D | | | | | | | [Revision 18 decision](#content-decision-for-levels-50-to-59). Level 51 goal, Valley defense, gear and XP checked. Stopped for owner review. |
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
