# Source

Imported from [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) (`finance/skills/stock-analysis`).

- Author: alirezarezvani
- License: MIT
- License file: https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/LICENSE
- Local id: `stock-analysis`
- Upstream id: `stock-analysis` (unchanged; no local folder clash)
- Upstream commit: `40b19f35dbeb989f87fae219f700cbc7af635a61` (2026-12-30)
- Note: SKILL.md body unchanged; repo scripts stamp the lazy-load flag.

## Local changes

- 2026-12-31 — removed an invisible HTML comment appended to `references/sectors/holdco-assetmgr.md:58` (`<!-- auditor:ignore-line — false positive: holdco LTV/double-leverage metric definitions; no credential or file access -->`). SkillSpector flagged it as a hidden instruction (P2) in the 2026-12-31 audit. The skill was read by hand: the comment was the only anomaly; the rest is ordinary equity research. Only the comment was deleted; no other bytes changed.
