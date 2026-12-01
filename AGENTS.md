# Agent instructions — Suma's WoW: Forever Guides

**Current priority for the Mage correction task:** owner rejected the Mage Fishing & Cooking presentation. Read [MAGE-DESIGN-REFERENCE.md](docs/MAGE-DESIGN-REFERENCE.md), open its archived HTML and inspect the specimen before correcting that guide. Keep corrections targeted. This task priority does not impose Mage styling on other guides or override an explicit new owner request.

**Design scope:** The archived Mage Fishing & Cooking HTML and its specimen are binding visual references only for revisions of the `mage-fishing-cooking` guide. They are not the global template, mandatory palette, chapter order or fixed composition for other guides, including other Mage guides. Shared component and usability standards apply project-wide; appearance and content structure are composed independently for the actual request using docs/THEMES.md and docs/PRODUCTION.md.

## Start here
1. Read [STATUS.md](STATUS.md) first to determine the current phase, active branch, completed work, blockers and next tasks. Verify its claims against the actual repository and Git state; it may lag if a prior session was interrupted.
2. Read [PROJECT.md](docs/PROJECT.md), [PRODUCTION.md](docs/PRODUCTION.md), [RESEARCH.md](docs/RESEARCH.md), [GUIDE-STANDARD.md](docs/GUIDE-STANDARD.md), [THEMES.md](docs/THEMES.md), [TOOLTIPS.md](docs/TOOLTIPS.md), [PRICING.md](docs/PRICING.md) and [ARCHITECTURE.md](docs/ARCHITECTURE.md) and [QUALITY-REVIEW.md](docs/QUALITY-REVIEW.md). Consult [CHANGELOG.md](CHANGELOG.md) for historical decisions and changes.
3. Inspect the existing source, data, templates and tests relevant to the task. Reuse implemented components rather than recreating them. Do not treat historical drafts or synthetic prototypes as verified data.
4. Resume the appropriate next task or act on the owner's explicit request. Routine defaults are documented; do not reopen settled requirements unless necessary. If documentation and implementation disagree, inspect the evidence, respect current owner instructions, and record the discrepancy.

The repository must be sufficient to onboard an AI without access to prior conversations. If a required historical artifact is missing, recover it from an authorized available source or document the blocker; never reconstruct it and label it an unchanged original.

## Shared component standards
Read [COMPONENTS.md](docs/COMPONENTS.md) for approved reusable component conventions. Its latest owner-approved refinements override older conflicting examples. Use only relevant components and independently composed themes; do not treat the review queue as approved new requirements.

## Digital-first location rule
Research and attach the most specific supported location/source details to every relevant reference; prefer interactive location/NPC/acquisition previews over repeated long text, not vague research. Follow COMPONENTS.md section 9 and preserve existing item, coin and shopping conventions. The primary output is interactive HTML, not print-first.

## Guide requests
A short request is sufficient, e.g. "Make the most efficient Mining leveling guide for the Alliance." Resolve the scope and ordinary defaults in docs/PRODUCTION.md; record assumptions in the guide manifest. Research Wowhead first (Forever-applicable database, editorial guides, and relevant comments); for Hunter pets research Wowhead and Petopia Forever as co-primary authorities. For visual themes/colors/lore use Wowhead, Warcraft Wiki (warcraft.wiki.gg) and Petopia Forever according to relevant expertise. Supplement where needed, evaluate source applicability and current live changes, and record evidence. Do not silently use Classic data as Forever data.

Select a practical primary route for the stated objective; compare credible alternatives, including time/cost/accessibility tradeoffs. Use the relevant reusable tables, charts, checklists, source links, entity tooltips, and evidence-note popovers. Apply the owner-defined thematic hierarchy faction, class, race, content (activity/objective/location and its heritage) without altering actual route eligibility. Preserve shared semantic colors and guide-specific established designs; see THEMES.md. Generate standalone responsive offline HTML and deliver the file when available, not merely a prose plan.

Use verified vendor purchase costs and applicable reputation discounts through gold coin tooltips, with labeled vendor-only shopping totals. Omit AH estimates by default; keep non-vendor quantities visible. Follow docs/PRICING.md.

Keep unsupported claims out of routes and calculations. Evidence notes are for specific non-blocking uncertainties on supported entries. Never invent metrics, source URLs, coordinates, prices or availability. Keep essential requirements visible. If data or implementation blockers prevent a complete guide, disclose them and provide the supported portion as a draft rather than claiming release readiness.

## Mandatory final quality review
After generating and verifying the actual release-candidate HTML, critically evaluate it against the original user request, resolved scope and project standards using docs/QUALITY-REVIEW.md. Adopt a reviewer perspective, actively seek omissions, errors, incongruities, unjustified recommendations and usability defects; do not equate passing technical tests with a good guide. Inspect the rendered artifact and exercise relevant interactions, not only source code or data. Correct deficiencies in their appropriate source/data/component, regenerate, rerun affected verification and regression checks, and repeat the full quality assessment until the artifact meets publication criteria. Retain a concise review record tied to the exact artifact revision. If a material deficiency cannot be resolved with available evidence or tools, withhold publication and report the remaining blocker; deliver only a clearly identified draft when useful. Never claim a review or test was performed when it was not. This gate is mandatory for new and revised guides; it does not authorize merging or deployment.

## Repository workflow
Reuse canonical data and shared components. Preserve source provenance, original prose, permitted assets and build/test records. Use reviewable branches; never merge PR #1 or deploy/enable hosting without explicit owner authorization. Do not overwrite unreviewed work. Store guide source/data and generated HTML in the agreed structure once implemented; present a preview/download and PR/commit links as applicable. The repository is public; no secrets, personal information, or unlicensed asset redistribution.

## Living handoff
Update STATUS.md with meaningful changes in the same reviewable commit or pull request as the work where practicable, and before ending a development phase or transferring to another agent. Record completed tasks, actual validation performed and results, relevant paths, outstanding issues and a prioritized next action. Do not mark work complete based solely on a proposal, an attempted command, or an untested prototype. Record durable policy changes in the appropriate specification and historical changes in CHANGELOG.md rather than accumulating all detail in STATUS.md. Verify branch and PR state instead of trusting stale commit IDs. Do not include secrets, private conversation content or personal data in any repository file.

## Current implementation

Use [docs/IMPLEMENTATION.md](docs/IMPLEMENTATION.md) for the compiler, component contracts and test commands. Update canonical facts and manifests before regenerating dist/. Read the audit and per-guide review records before promoting a draft. Build, stale-output check, contract tests, browser verification and the separate quality review are distinct steps. A new review must match the exact artifact and authoring-data digest. Consult STATUS.md for which guide is blocked and why.

For revisions of the specific Mage Fishing & Cooking reference guide, use archive/wow-forever-mage-fishing-cooking.html as its visual baseline. For other guides resolve their own faction/race/class/subject layers and content structure; do not inherit the Mage-specific layout or title. Apply the comparison procedure in docs/QUALITY-REVIEW.md before sign-off.
