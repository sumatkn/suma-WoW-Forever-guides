# Guide pass checklist

Use this as a working document or adapt the existing action list. Keep one row per section. Add a row only when it serves the requested outcome. See [layered guide development](PRODUCTION.md#layered-guide-development).

## Scope

- Guide, revision and artifact path
- Player outcome and constraints
- Out of scope for this revision and requested stopping point
- Current pass and active section
- Player decision and smallest check that demonstrates progress

## Foundation check

- [ ] State the intended reader, assumed knowledge, starting conditions and objective. Separate explicit requirements from editorial defaults.
- [ ] Map each outcome to a section in reading order. Identify what to keep, move, combine, add or defer and which step depends on another.
- [ ] Trace the route from first action to finish with optional tools untouched. Identify the next section to write.

## Section tracker

Use blank for pending, A for active, D for done for this pass, B for blocked and N/A for inapplicable. Explain exceptions in the notes. Only one A at a time. D applies to one cell. Link the [section decision](PRODUCTION.md#section-decisions) before marking D. Keep existing drafts as pending until assessed. A shared test may supply evidence for a specific check without advancing other cells.

| Section | 1 Foundation | 2 Content | 3 Mechanics | 4 Accuracy | 5 Optimization | 6 Presentation | 7 QA | 8 Polish | Evidence or check result |
|---|---|---|---|---|---|---|---|---|---|
| First section | A | | | | | | | | |

## Content check for the active section

Use the [nine questions](PRODUCTION.md#content-acceptance) as editing prompts. Record a short result in the tracker, with a blocker or a reason for any significant exception.

- [ ] Purpose and context are clear. State the default action and why it fits.
- [ ] Put prerequisites before use. Explain the steps and when a different choice makes sense.
- [ ] Tell the reader when to stop and where to go next.
- [ ] Check game names, build labels, first-use definitions and natural prose against [content voice](GUIDE-STANDARD.md#content-voice).
- [ ] Read without optional tools. Then try a relevant exception and check that any tool explains its inputs, limitations and effect on the recommendation.
- [ ] If progress changes the advice, check the same goal before starting, partway through and after completion. Confirm that the reader knows when to stop and what to do next. Distinguish a completed fixed goal from an automatically advancing target.
- [ ] Name the player action at stake before researching. Keep existing tests and tie any extra coverage to a specific risk or failure.
- [ ] Label superseded instructions and link to the current decision. Retain the earlier evidence.

## Record before moving on

Keep one short record per section and pass in the working tracker. Reuse the fields below or equivalent notes.

| Revision, section and pass | Starting conditions and expected decision | Observed default and reason | Exception tested and result | Evidence and limits | Disposition and next step |
|---|---|---|---|---|---|

- [ ] Check the exit criterion for this pass. For Content, cover all nine questions, including completion and transition. Test direct entry when supported.
- [ ] Distinguish script results, browser checks and in-game observations. Check the meaning of saved choices when revised.
- [ ] Update only the reviewed cell. Record uncertainties, keep blockers visible and stop at any requested review boundary.

## Open questions and deferred findings

Keep one list for the whole guide. Link to evidence or an existing issue when recording a finding.

| Section | Question | What decision could change? | Blocker or deferred, and which pass? | Fallback and check to close |
|---|---|---|---|---|

## Before Mechanics

- [ ] Review the [whole Content route](PRODUCTION.md#keep-content-focused) once all sections are accounted for. Record the blank-input walkthrough, saved-choice transitions, conflicts, blockers and disposition separately from individual section results.

## Handoff

- Last change and observed check result
- Remaining blockers and affected sections
- Next action, section and expected result
- Final review record and exact artifact revision, when available

## Delivery check

- [ ] All requested outcomes are covered. Remove draft placeholders.
- [ ] Required steps and totals have supporting evidence. Resolve release blockers.
- [ ] Recheck affected sections and dependencies after changes.
- [ ] Record actual rendered, interaction and offline results.
- [ ] Record a walkthrough from a fresh start and a mid-guide entry where relevant. Include what the player does next without optional inputs.
- [ ] Complete [final quality review](QUALITY-REVIEW.md) against the exact revision being delivered.
