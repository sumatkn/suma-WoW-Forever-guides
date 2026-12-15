# Mandatory final quality review and correction loop

Date: 2026-12-01. Owner requirement. Applies to every new guide and material revision.

## Purpose
After research, generation and verification of the rendered publication candidate, evaluate whether the finished guide is objectively a good response to the original ask and meets the repository's established standards. Passing source-data checks, a successful build or functional tests is not sufficient. This is a mandatory editorial and product-quality gate before marking a guide done or ready for publication. It does not grant permission to merge, publish publicly or deploy.

## Inputs and reviewer stance
Review the original request and resolved scope/constraints, guide manifest, current evidence records, canonical data, relevant route comparisons, validation results and the exact rendered release-candidate HTML. Read it as a player who has not seen the authoring process. Inspect the actual rendered layout at relevant desktop/mobile widths and exercise relevant interactions, offline behavior and linked information using available tools. Recalculate or cross-check representative values and all material totals/route gates. Seek counterexamples, errors, omitted needs and inconsistent information actively rather than rationalizing the author's choices. Use an independent reviewer or separate review pass where available; a separate agent is not required, and its use must not be fabricated.

## Objective review rubric
For each criterion record Pass, Fail, or Not applicable (with rationale); if a necessary check cannot be performed, record Not verified and treat it as unresolved. Provide concrete evidence, artifact location or test results, not self-congratulatory assertions or arbitrary numerical scores.

| Criterion | Required assessment |
|---|---|
| Request and scope fidelity | Covers the original objective, specified edition, faction, race/class, level/skill range, restrictions, budget and explicit preferences; no irrelevant substitution or unjustified scope narrowing. |
| Factual and evidentiary integrity | Material claims, links, item IDs, requirements, mechanics and recommendations are supported and applicable to current Forever; uncertainty policy respected. |
| Completeness and playability | Follow the recommended progression as a player: no missing necessary materials, rank gates, trainers, steps, travel/access constraints or essential prerequisites; meaningful alternatives where useful. |
| Optimization quality | Compare practical supported alternatives using the actual objective and category rubric; justify chosen route and tradeoffs; no unsupported superlatives, fabricated precision or dependence on inaccessible or unpriced purchases. |
| Internal consistency | All displayed values, tables, charts, shopping lists, totals, tooltips, item names, costs and text agree with each other and canonical data. Required vs optional and quantities are clear. |
| Information design | Logical sequence, actionable quick reference, appropriate components, concise language, easy scanning and navigation, no unnecessary duplication or clutter. |
| Thematic and visual quality | Correct relevant faction/race/class/subject identity, cohesive Warcraft-inspired styling, consistent semantic colors, readable contrast, spacing and hierarchy; no clipping, overlap or illegible text. |
| Function and accessibility | Test controls, links, saved state, keyboard, mobile, offline and fallback behavior. Verify the [preview rule](TOOLTIPS.md#superseding-interaction-approval-2026-12-01) with click, tap, Enter and Space. Hover and focus alone must leave previews unchanged. Record results. |
| End-user value | Follow the [content checks](PRODUCTION.md#content-acceptance) using the rendered guide. The player can choose a practical route, act, recognize completion and continue without avoidable follow-up research. |

### Reader walkthrough

Record the starting conditions, the section and the action the text leads the reader to take. Start fresh with optional tools untouched. For guides that allow direct entry, repeat from a later decision. Check that the reader can explain the default, prerequisites, reason, stopping condition and next step in their own words. Check game names and unexplained shorthand where each route begins.

Then change a relevant condition. Follow one alternative and, where present, test whether the planner explains what changed and why. If a widget contradicts the written recommendation, hides a prerequisite or requires the reader to invent their own route, log the defect under the applicable rubric criterion. Apply the existing severity and correction rules.

## Iterative correction procedure
1. Generate candidate and complete ordinary data, build and rendered-artifact verification.
2. Independently reassess the actual candidate using the rubric, including original request fidelity. Record specific defects and their severity (blocking, material, minor).
3. Correct each identified defect that affects acceptance; fix its source rather than only patching generated output. If the problem is research, return to evidence and route selection. If a requirement cannot be met, resolve it or report the blocker; do not silently redefine the request.
4. Regenerate the artifact, reverify changed and affected data/behavior, run relevant regression checks and inspect the updated rendered guide.
5. Repeat the critical evaluation against all applicable criteria. Previously passing criteria may fail after changes. Do not accept a new revision solely on the basis of an earlier passing review.
6. Continue correction and reassessment until acceptable for publication. If evidence, access, available tools or other practical constraints prevent resolving a material defect, stop with a blocked status and explicit limitations; retain a draft if useful, not a claimed completed release. Do not promise unperformed future or background work.
7. On pass, retain review evidence and mark the exact candidate publication-ready, subject to existing owner authorization and repository release rules. If an authorized hosted release is made, verify the actual served artifact matches the reviewed revision and check relevant live behavior; discrepancies reopen review.

## Location precision and interactive disclosure check
Review all actionable location-dependent references for the most specific supported source/NPC, subarea and coordinates or appropriate distribution/route; broad guidance must be justified, not a convenience shortcut. Verify that compact location popovers actually expose the associated canonical details offline and across input modes. Confirm that the interface is digital-first, without unnecessary repeated text/columns, while essential instructions and approved shopping-row source fields remain available. Reject fabricated precision, broken references or missing mandatory acquisition steps. See COMPONENTS.md section 9.

## Pass and release criteria
All applicable substantive criteria pass with evidence; no known blocking or material defects, scope gaps or incongruities remain. Correct identified minor defects where feasible and do not let cosmetic perfection delay a genuinely acceptable guide. Document any accepted non-material limitations and why they do not undermine the request or standards. A necessary unverified check is not a pass. Keep blockers visible in the main instructions. Report only the checks performed. A numerical score cannot override a failed requirement. The final guide must be ready for a reader, not merely for another development iteration. Actual publication, merging and deployment remain separately authorized.

## Review record (internal, proposed format)
Store a concise review record alongside guide source/validation records when implemented. Include:
- Guide ID, original request and resolved scope, review date, exact artifact revision or content hash, and source data revision.
- Review method/tools and actual verification performed; explicitly distinguish checks not performed.
- Criterion results and concrete supporting evidence.
- Defects discovered, correction references, and verification/review results for each iteration.
- Final disposition: pass/publication-ready, blocked/draft, or review pending; remaining non-material limitations, if any.
- Update STATUS.md and CHANGELOG.md at appropriate checkpoints; keep detailed records out of the end-user guide unless a limitation materially affects gameplay.

No gameplay review or runtime testing is claimed by this specification itself.

## Mage baseline comparison

Open the archived Mage HTML beside the generated candidate at desktop width and inspect the candidate on a phone viewport. Compare the chapter order, crest, palette, heading hierarchy, food cards, spell-damage bars, skill chart, quest lists and compact vendor controls. Exercise item references and coins independently. A new shopping layout must preserve the surrounding guide. Record omissions and the reason for each intentional difference. Technical checks alone cannot close this review.


## Binding Mage reference
For revisions of `mage-fishing-cooking` only, follow [MAGE-DESIGN-REFERENCE.md](MAGE-DESIGN-REFERENCE.md). Its archived original governs that guide's visual fidelity; the generic template and rejected implementation are not authority for that correction. Other guides use their own composed visual identity and appropriate content structure under [THEMES.md](THEMES.md) and [PRODUCTION.md](PRODUCTION.md). Owner rejection reopens the affected guide's review. Targeted corrections and rendered comparison, including tooltip-content audit, must precede renewed acceptance.

For roaming/distributed targets, verify that the reader has a practical supported area or representative coordinate to begin searching, and that any approximate search-start coordinate is not presented as an exact spawn or guaranteed encounter.

For theme review, check the four owner-defined layers (faction, class, race, content), their role isolation, the guide's actual objective or location heritage, reference evidence from the designated thematic authorities, and unchanged semantic game colors. Hunter pet claims must use Wowhead/Petopia co-primary research with live applicability assessed. Do not claim source-derived RGB for invented decorative shades.

## Edition authority check
Verify every material gameplay claim is supported by Forever-applicable evidence, or is a permitted, separately marked Classic-only reference after no Forever information was found. Check amber marker, source edition/link, nuance, and propagation across all components, including tooltips and charts. Reject silent substitutions, fallback overriding Forever data, fake Forever links, or definitive calculations/mandatory guarantees based on unconfirmed fallback. Review underlying evidence, not just publisher names.

Verify approved quick-reference and typography conventions (COMPONENTS.md sections 10–11): useful objective-specific summary without unnecessary duplication, consistent canonical values and interactive references, readable serif/sans-serif hierarchy and responsive text sizes, fixed semantic colors and unobtrusive decoration. Check actual rendered output at desktop/mobile widths and with text zoom.
