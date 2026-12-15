# Project status and handoff

Last updated: 2026-12-01
Phase: foundation specification complete; implementation not started beyond design prototypes.
Repository: sumatkn/suma-WoW-Forever-guides
Foundation branch: docs/project-foundation
Foundation review: [PR #1](https://github.com/sumatkn/suma-WoW-Forever-guides/pull/1), draft and unmerged as of this update. Verify current Git/PR state before acting.
Owner has approved the foundation direction, requested this living handoff and authorized committing the documentation. No explicit merge or deployment authorization has been given.

## Start here

Read [AGENTS.md](AGENTS.md) for the operating rules and documentation reading order. This file records what exists, what remains and how to resume. It is not a replacement for the specifications.

## Objective and settled decisions

Build a repeatable WoW: Forever guide production system. A short request such as "Make the most efficient Mining leveling guide for the Alliance" should yield a researched, themed, validated, standalone interactive HTML guide without routine clarification.

- Scope includes all guide categories, not just professions. Mage Fishing & Cooking is the first reference implementation; Alliance Mining is the cross-category acceptance test.
- Wowhead first: database entries, editorial guides and relevant comments. Verify Forever applicability and current live mechanics; corroborate and supplement when appropriate.
- Common Warcraft-inspired shell with composable faction, race, class and subject themes. Preserve semantic rarity and skill colors independently of decorative themes.
- Keep guide presentation simple. Tables, charts, shopping lists and checklists only where useful; responsive and usable offline.
- In-game-style entity hover/focus/tap tooltips and exact Wowhead links. Compact amber evidence notes only for specific non-blocking uncertainties on otherwise supported entries; no speculative routes or hidden critical prerequisites.
- Small gold coin tooltip with applicable reputation standings and their corresponding vendor purchase prices only. No percentage column, pricing dashboards, reputation selectors or default AH price estimates. Verify actual Forever discount rules internally.
- Centralized, source-traceable structured game data, reusable components and deterministic standalone HTML output. A research-capable agent performs research and route selection; the renderer alone does not.
- Mandatory critical quality review after rendered-guide verification: assess scope, practical usefulness, accuracy, consistency, presentation and functionality; correct, regenerate, reverify and reassess until acceptable for publication. Unresolved material defects block release readiness. See docs/QUALITY-REVIEW.md.
- Potential GitHub Pages hosting plus offline downloads is approved as a direction, not an instruction to deploy.

The governing details and proposed defaults reside in docs/ and AGENTS.md. Do not reopen approved requirements without a concrete reason.

## Implementation inventory

| Area | State | Location or evidence |
|---|---|---|
| Foundation requirements | Defined; owner considers ready to commit | docs/PROJECT.md, docs/PRODUCTION.md |
| AI onboarding and workflow | Documented | AGENTS.md, STATUS.md |
| Research and publication standards | Defined | docs/RESEARCH.md |
| Final critical quality review | Mandatory process specified; not yet exercised on a production guide | docs/QUALITY-REVIEW.md |
| Guide content/layout standards | Defined | docs/GUIDE-STANDARD.md, templates/guide.md |
| Theme system | Design specified; basic faction styling in HTML shell only | docs/THEMES.md, templates/guide.html |
| Entity and evidence-note tooltips | Design specified; synthetic interaction prototype | docs/TOOLTIPS.md, templates/tooltip-demo.html |
| Vendor coin tooltip | Design specified; implementation pending | docs/PRICING.md |
| Shared canonical game data/schema | Proposed, not implemented | docs/ARCHITECTURE.md |
| Build/render pipeline, shared components, tests | Not implemented | docs/ARCHITECTURE.md |
| Original Mage HTML | Historical artifact not yet imported into repository | Historical filename: wow-forever-mage-fishing-cooking.html |
| Full original Rogue guide | Historical content not yet recovered/imported | See docs/PROJECT.md |
| Verified Mage guide | Not implemented | First acceptance milestone |
| Alliance Mining guide | Not researched or implemented | Generalization milestone |
| Hosting, releases, licensing | Not finalized; no deployment | Owner review required |

Do not mistake documentation or prototype functionality for a completed production feature.

## Current validation

- Foundation commits and draft PR were created and updated through GitHub. No merge or deployment has been performed.
- No new gameplay facts have been verified in the foundation phase. Historical Mage and Rogue information is not authoritative.
- No browser, accessibility, runtime, end-to-end, canonical-data or production-build tests have been completed for the proposed system.
- The HTML shell and tooltip demo are illustrative; the latter uses synthetic data. Do not promote them as release-ready guides.

## Blockers, open decisions and risks

- Recover the original Mage HTML and full Rogue content from authorized conversation/file sources, archive them unchanged and document provenance. If unavailable, document the gap instead of inventing an original.
- Audit inherited recipe prices, skills, vendor access, binding, buffs, quests, Fish Bowl and Iron Oven claims; check all other route dependencies and totals. Rebuild portable evidence references.
- Verify exact Forever vendor pricing and reputation discount policies rather than assuming another game's mechanics.
- Choose a minimal maintainable build stack and schema during implementation; final art, full component designs and browser/accessibility checks remain pending. Review any third-party assets or scripts for permitted use and privacy.
- Verify Wowhead integration behavior and exact Forever links; local tooltips must remain usable without a network. Live integration is optional.
- Merge, licensing decision, public release and actual hosting deployment remain separate owner decisions.

None of these requires additional routine requirements gathering before beginning implementation.

## Next actions (priority order)

1. Begin Work-mode or equivalent implementation on a reviewable branch based on the approved foundation contents. Check PR #1 and branch state. Do not merge or deploy without explicit authorization.
2. Recover and archive the original Mage HTML and Rogue guide if available. Read the existing template and tooltip prototype; inventory reusable features.
3. Audit Mage Fishing & Cooking against current Forever evidence, using Wowhead first. Record canonical data and sources; resolve required progression gaps.
4. Establish minimal build/data validation structure and implement the reusable components and layered themes needed for the Mage reference guide, including offline entity/evidence/coin tooltips.
5. Render Mage guide, run documented validation, then execute the mandatory critical quality review and correction/reverification loop on the actual HTML. Deliver the reviewed HTML preview/download for owner review; iterate visual design using real guide content. Record any unresolved blockers rather than marking an incomplete guide publication-ready.
6. Run the independent Alliance Mining acceptance scenario from the one-sentence request. Demonstrate appropriate research, optimized routes, component selection and theming without fishing-specific code or unnecessary follow-up.
7. Migrate Rogue and expand guide coverage; propose release and hosting when validated.

## Maintaining this file

Update STATUS.md at meaningful development checkpoints and handoffs, ideally in the same commit/PR as the affected work. Keep it concise and current: date/phase, branch or PR references, completed work and actual test results, outstanding blockers, next actions, and links to relevant artifacts. Verify state from Git, files and test output before claiming completion. Keep durable rules in AGENTS.md and docs/, change history in CHANGELOG.md, and evidence in the eventual canonical data/research records. A new agent should be able to resume without private chat history. The repository is public; exclude personal data and secrets.
