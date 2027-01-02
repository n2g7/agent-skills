# Attribution & provenance

This repository is a curated, agent-neutral snapshot of agent skills written by many people. We are grateful to every author below. Every skill folder keeps its own provenance, and every change we make is logged.

## Where the records live

- **`LICENSE`** — this repo's MIT licence plus notices for upstream/third-party material.
- **`<skill>/SOURCE.md`** — one per directly imported skill: source repo, upstream path, upstream commit, author, licence + licence link, local id, and any local change ("Merged content" when we folded another skill in).
- **`sources.json`** — machine-readable list of source collections (repo, commit, licence, skill count).
- **`CHANGES.md`** — the change ledger: every import, merge, rename, edit and deletion done after import, with ids, sources and reason.
- **`license-audit.md`** — licence counts and the list of non-standard / missing licence values.
- **`README.md` → Credits** — the human-readable source list.

## Direct source collections (December 2026 import)

| Source | Licence | Commit | Skills |
|---|---|---|---:|
| [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | 558baad362 | 22 |
| [anthropics/skills](https://github.com/anthropics/skills) | See LICENSE.txt in each skill | 719bc4d770 | 2 |
| [garrytan/gstack](https://github.com/garrytan/gstack) | MIT | 31a43f67d7 | 62 |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | MIT | 47035bbd89 | 25 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT | cf1d86a151 | 161 |
| [tech-leads-club/agent-skills](https://github.com/tech-leads-club/agent-skills) | MIT | 5f4930b79f | 90 |
| [microsoft/skills](https://github.com/microsoft/skills) | MIT | a50fc3f32c | 73 |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | MIT | 40b19f35db | 345 |
| [TerminalSkills/skills](https://github.com/TerminalSkills/skills) | Apache-2.0 | 7e76370418 | 1021 |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | MIT | eddb3e287e | 366 |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT | b5aa19e15c | 295 |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Apache-2.0 | c9308d8f85 | 44 |
| [huggingface/skills](https://github.com/huggingface/skills) | Apache-2.0 | a369959478 | 11 |
| [expo/skills](https://github.com/expo/skills) | MIT | 759923e0f3 | 13 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT | 0930287aff | 1 |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT | 522986dabe | 1 |

| [NVIDIA/skills](https://github.com/NVIDIA/skills) | Apache-2.0 AND CC-BY-4.0 | c158da35d32 | 554 |

## Earlier imports and other sources

- **[sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills)** (formerly antigravity-awesome-skills) — MIT — the upstream snapshot this library started from (4,148 skills after PR #10 sync).
- **[phuryn/pm-skills](https://github.com/phuryn/pm-skills)** — MIT, Pawel Huryn — PM workflows (`pm-*` ids and pm-imported skills), 103 skills.
- **[ferdinandobons/startup-skill](https://github.com/ferdinandobons/startup-skill)** — MIT, Ferdinando Bons — `startup-design`, `startup-competitors`, `startup-positioning`, `startup-pitch`.
- **[apple/coreai-models](https://github.com/apple/coreai-models)** — BSD-3-Clause — `working-with-coreai`, `model-authoring`, `model-compression-exploration`.
- **[anthropics/claude-code plugin-dev](https://github.com/anthropics/claude-code/tree/main/plugins/plugin-dev)** — MIT per plugin README — `agent-development`, `command-development`, `hook-development`, `mcp-integration`, `plugin-settings`, `plugin-structure`, `skill-development`, `create-plugin`, `plugin-validator`, `skill-reviewer`, `plugin-dev-agent-creator`.
- **[aicodeking/leanrea](https://github.com/aicodeking/leanrea)** — MIT — `leanrea` (imported 2026-12-29, commit `09ba4aa`).

## What this repo changes, and how that is recorded

- **Import:** `SOURCE.md` + frontmatter `source_repo` / `license` / `license_source`; collection added to `sources.json` and docs/CREDITS.md.
- **Merge/rename/edit:** surviving skill's `SOURCE.md` gets a **Merged content** / change note naming the absorbed copy and its source; `CHANGES.md` gets the entry.
- **Delete (dedupe):** recorded in `CHANGES.md` with the kept twin and both sources.
- **Lazy-load stamp / description tweak:** noted in the skill's `SOURCE.md` ("description extended…; upstream procedure text unchanged").
- We never relicense third-party work: the repo `LICENSE` is MIT for our own additions, third-party licences stay with their authors (see `license-audit.md`).
