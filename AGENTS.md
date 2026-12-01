# Agent instructions — Suma's WoW: Forever Guides

## Start here
Read docs/PROJECT.md, docs/PRODUCTION.md, docs/RESEARCH.md, docs/GUIDE-STANDARD.md, docs/THEMES.md, docs/TOOLTIPS.md and docs/ARCHITECTURE.md before authoring or modifying guides. These define the current project policy. Check branch status and current implementation before promising functionality. Do not treat historical drafts or synthetic prototypes as verified data.

## Guide requests
A short request is sufficient, e.g. "Make the most efficient Mining leveling guide for the Alliance." Resolve the scope and ordinary defaults in docs/PRODUCTION.md; record assumptions in the guide manifest. Research Wowhead first (Forever-applicable database, editorial guides, and relevant comments), supplement where needed, evaluate source applicability and current live changes, and record evidence. Do not silently use Classic data as Forever data.

Select a practical primary route for the stated objective; compare credible alternatives, including time/cost/accessibility tradeoffs. Use the relevant reusable tables, charts, checklists, source links, entity tooltips, and evidence-note popovers. Apply faction, race, class and subject theme layers without altering actual route eligibility. Generate standalone responsive offline HTML and deliver the file when available, not merely a prose plan.

Use verified vendor purchase costs and applicable reputation discounts through gold coin tooltips, with labeled vendor-only shopping totals. Omit AH estimates by default; keep non-vendor quantities visible. Follow docs/PRICING.md.

Keep unsupported claims out of routes and calculations. Evidence notes are for specific non-blocking uncertainties on supported entries. Never invent metrics, source URLs, coordinates, prices or availability. Keep essential requirements visible. If data or implementation blockers prevent a complete guide, disclose them and provide the supported portion as a draft rather than claiming release readiness.

## Repository workflow
Reuse canonical data and shared components. Preserve source provenance, original prose, permitted assets and build/test records. Use reviewable branches; never merge PR #1 or deploy/enable hosting without explicit owner authorization. Do not overwrite unreviewed work. Store guide source/data and generated HTML in the agreed structure once implemented; present a preview/download and PR/commit links as applicable. The repository is public; no secrets, personal information, or unlicensed asset redistribution.

## Initial implementation
Mage Fishing & Cooking is the reference implementation; archive historical drafts and audit them first. Alliance Mining from a single-sentence request is a generalization/acceptance test, not yet a researched guide. Do not assume the generator, final themes or live tooltip integration exist until verified.
