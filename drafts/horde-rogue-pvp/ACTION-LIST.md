# Horde Rogue PvP • action list

**Revision 11 · Publication on hold.** The [revision 10 Foundation reassessment](FOUNDATION.md) remains the baseline. The [current HTML](../../dist/horde-rogue-pvp.html) opens with Rogue PvP fundamentals. [Review](REVIEW.md) and [content audit](CONTENT-QA.md) describe revision 1. The [revision 6 action list](https://github.com/sumatkn/suma-WoW-Forever-guides/blob/89b0928d492c848a860612503f5a1dc345aef4cb/drafts/horde-rogue-pvp/ACTION-LIST.md) preserves the earlier implementation and test record.

## Next action

**Pass 2, levels 1–9.** Expand the practice fight into a short training sequence that works both with and without a dagger. Check the level 1 opener and level 6 Gouge exercise, then confirm a player at 9 can identify the next trainer visit, equipment and first Warsong Gulch job. Keep the other brackets for their own turns. Apply the [content checks](../../docs/PRODUCTION.md#content-acceptance).

## Fundamentals check • revision 11

- With no saved inputs, level 1 teaches building and spending combo points, practicing Gouge and reaching Warsong Gulch. At 20, learn Poisons to keep enemies in reach before defending a base. The later Cheap Shot exercise now specifies 26. A returning player at 59 retained the selected build and Talented rank.
- All-round PvP is the default. Questing reduces Energy costs and Flag pursuit addresses repeated roots and slows. The highlighted weights match the chosen build. The two level 38 rings change order for Questing. These weights express editorial preferences and still need the planned Mechanics and Optimization work.
- Levels 19, 29, 39, 49 and 59 are recommended stops for longer sessions. The map and reward depend on the desired faction. Call to Arms supplies the documented objective bonus. The recommendation assumes neither a level-based reputation bonus nor guaranteed XP suppression. Check actual XP changes before planning another match. The 51–60 Valley exception is explicit.
- Rebuild and stale-output check passed. Ran [opening checks](fundamentals.cjs) at 360 and 1280 px offline, the [existing sweep](check.cjs) across 1,080 combinations and 131 catalog dialogs, and separate Warsong and Darkspear shopping checks. Reviewed the opening, weights and reputation examples on screen. The vendor data is unchanged. Final quality review is pending.
- HTML SHA-256 `D79B7F2C83E7A9F5C78019E255EEBB3DE352288B498AB30ED6CE335AB28B4684`.

## Section tracker

D means done for that pass only. Blank means pending in this reassessment. A marks one active section. B means a specific blocker and needs a note. Prior implementation and tests remain evidence for future checks. The next section is queued until writing begins.

| Section | 1 Foundation | 2 Content | 3 Mechanics | 4 Accuracy | 5 Optimization | 6 Presentation | 7 QA | 8 Polish | Evidence or check result |
|---|---|---|---|---|---|---|---|---|---|
| Start here and fundamentals | D | D | | | | | | | Level 1, 20 and saved 59 passed. See the checks above. |
| 1–9 | D | | | | | | | | Keep the first quest pull. Define auto-attacks and explain the Gouge exercise. |
| 10–19 | D | | | | | | | | Split first return, rank goal and optional level 18 purchase. |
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
