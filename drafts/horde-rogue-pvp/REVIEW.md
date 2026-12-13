# Horde Rogue PvP • 13 December 2026

Review draft at dist/horde-rogue-pvp.html. SHA256 D0BFBE9761AE47D8D93C16233A264897D4DCD68A3B9BE72202533EEB6E6B5F5A.
Build locally using python drafts/horde-rogue-pvp/build.py and repeat with --check. Use node drafts/horde-rogue-pvp/check.cjs with Playwright and CHROMIUM_PATH for browser checks.

This draft uses a dedicated bracket renderer. Its self-contained JSON manifest and template reproduced the HTML in a string comparison against the GitHub copy. Shared compiler integration and release validation remain open. The existing guides were left untouched.

- Scope • Pass for a practical Horde 1–60 PvP route. Level 30–39 resolves the 3–39 typo. Slot comparisons cover selected upgrades.
- Evidence • Not verified in full. Each item tuple contains level, faction index, standing, Forever item ID, name, slot, stat highlights, optional listed copper and optional notes. Item IDs link to Wowhead Forever. Use its map guides for standings and vendor locations, ahead of historical comments. For example AB waist 20191 is level 28, 20193 is level 48. Supply prices use vendor inventories. No verified discount ladder. Outriders pricing, full vendor terms and in-client talent prerequisites remain open.
- Playability • Pass for first queue through 60. Four faction tracks, training milestones, maps and acquisition details. Valley is separate from small-map rank progression.
- Optimization • Not verified as exhaustive BiS. Control and efficiency are editorial paths. No simulated weights, win-rate claim or comprehensive all-slot comparison.
- Consistency • Pass on 720 level, perk and build combinations for budgets. Full allocations 19/0/32 and 16/3/32. Friendly 5000 at 100 per game returned 10 games to Honored. Raw weapon examples 49.5 × 2.10 and 82 × 1.45 round to 104 and 119.
- Information design • Pass. Route and next points precede vendor table. Level and standing filters distinguish gates.
- Visual quality • Pass on reviewed Chrome screenshots at 1280 and 360 pixels. Crimson pennant, crossed blades and gold headings. All chapter widths checked at 360.
- Function and accessibility • Offline load, item and price dialogs, local checkbox persistence and level changes passed. Full keyboard and assistive technology audit not verified.
- End-user value • Pass as an offline planning draft. No release approval or deployment.
