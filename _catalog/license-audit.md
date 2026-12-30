# License audit — 6682 skills

Generated 2026-12-30 from every `SKILL.md` frontmatter `license:` field (and `source_repo:` where present).

## Counts by license

| License value | Count |
|---|---:|
| `MIT` | 2961 |
| `<missing>` | 1685 |
| `Apache-2.0` | 1281 |
| `CC-BY-4.0` | 567 |
| `AGPL-3.0` | 35 |
| `MIT-0` | 30 |
| `MIT license` | 27 |
| `BSD-3-Clause license` | 13 |
| `Apache-2.0 license` | 12 |
| `Complete terms in LICENSE.txt` | 9 |
| `LicenseRef-Treg` | 7 |
| `Unknown` | 6 |
| `BSD-3-Clause` | 6 |
| `MIT License` | 4 |
| `AGPL-3.0-only` | 4 |
| `CC0-1.0` | 3 |
| `FSL-1.1-ALv2` | 3 |
| `GPL-3.0-or-later` | 2 |
| `Proprietary. LICENSE.txt has complete terms` | 2 |
| `https://github.com/sympy/sympy/blob/master/LICENSE` | 1 |
| `Not declared` | 1 |
| `https://creativecommons.org/licenses/by/4.0/` | 1 |
| `CC-BY-3.0` | 1 |
| `BSD-2-Clause license` | 1 |
| `Apache License, Version 2.0` | 1 |
| `CC-BY-NC-4.0` | 1 |
| `CC BY-NC-SA 4.0` | 1 |
| `AGPL-3.0-or-later` | 1 |
| `https://github.com/matplotlib/matplotlib/tree/main/LICENSE` | 1 |
| `MIT OR Apache-2.0` | 1 |
| `3 clause BSD license` | 1 |
| `CC-BY-SA-4.0` | 1 |
| `Apache-2.0 OR MIT` | 1 |
| `GPL-3.0-only` | 1 |
| `GPLv3 license` | 1 |
| `SD-3-Clause license` | 1 |
| `Proprietary (API key required)` | 1 |
| `This skill is provided under the MIT License. IDC data itself has individual licensing (mostly CC-BY, some CC-NC) that must be respected when using the data.` | 1 |
| `3-clause BSD license` | 1 |
| `LICENSE` | 1 |
| `BSD license` | 1 |
| `GPL-2.0 license` | 1 |
| `PolyForm-Noncommercial-1.0.0` | 1 |
| `https://github.com/pola-rs/polars/blob/main/LICENSE` | 1 |

## Needs review (non-permissive, unclear or custom terms)

These are the licence values that are not an unambiguous permissive license (MIT/Apache/BSD/ISC/MIT-0/CC0/Unlicense). Attribution-only CC-BY-4.0/CC-BY-3.0 and NC/ND variants also need a decision.

| License value | Count | Skill ids (first few) |
|---|---:|---|
| `AGPL-3.0` | 35 | `ldraw-snot-construction`, `ldraw-find-constructions-and-parts`, `ldraw-connectors-and-snapping`, `ldraw-transmissions`, `ldraw-buildings`, `ldraw-flexible-parts`… |
| `Complete terms in LICENSE.txt` | 9 | `hugging-face-jobs`, `claude-api`, `academy-guide`, `internal-comms`, `discernment-nudge`, `hugging-face-model-trainer`… |
| `LicenseRef-Treg` | 7 | `lead-signals`, `jev-memory`, `make-ugc`, `treg`, `recruit`, `rea-growth`… |
| `Unknown` | 6 | `glycoengineering`, `phylogenetics`, `uniprot-database`, `pubmed-database`, `biopython`, `primekg` |
| `AGPL-3.0-only` | 4 | `dependency-analysis`, `ax-extract-workflow`, `codebase-onboarding`, `architecture-review` |
| `FSL-1.1-ALv2` | 3 | `agent-qa-debug-fix`, `agent-qa-authoring`, `agent-qa-result-triage` |
| `GPL-3.0-or-later` | 2 | `etetoolkit`, `sculta` |
| `Proprietary. LICENSE.txt has complete terms` | 2 | `pdf-processing`, `pdf-anthropic` |
| `https://github.com/sympy/sympy/blob/master/LICENSE` | 1 | `sympy` |
| `Not declared` | 1 | `buywhere-product-catalog` |
| `https://creativecommons.org/licenses/by/4.0/` | 1 | `bids` |
| `CC-BY-NC-4.0` | 1 | `experimental-thesis-supreme` |
| `CC BY-NC-SA 4.0` | 1 | `what-if-oracle` |
| `AGPL-3.0-or-later` | 1 | `codex-fable5` |
| `https://github.com/matplotlib/matplotlib/tree/main/LICENSE` | 1 | `matplotlib` |
| `3 clause BSD license` | 1 | `pyopenms` |
| `CC-BY-SA-4.0` | 1 | `osint-investigation` |
| `Apache-2.0 OR MIT` | 1 | `ultrafast` |
| `GPL-3.0-only` | 1 | `darkmoon-pentest` |
| `GPLv3 license` | 1 | `bioservices` |
| `SD-3-Clause license` | 1 | `scanpy` |
| `Proprietary (API key required)` | 1 | `rowan` |
| `This skill is provided under the MIT License. IDC data itself has individual licensing (mostly CC-BY, some CC-NC) that must be respected when using the data.` | 1 | `imaging-data-commons` |
| `3-clause BSD license` | 1 | `networkx` |
| `LICENSE` | 1 | `django-perf-review` |
| `BSD license` | 1 | `deeptools` |
| `GPL-2.0 license` | 1 | `cobrapy` |
| `PolyForm-Noncommercial-1.0.0` | 1 | `deepspot-m` |
| `https://github.com/pola-rs/polars/blob/main/LICENSE` | 1 | `polars` |

## Missing license field (`<missing>`) — backfill candidates

1685 skills have no `license:` in frontmatter. Most came through the upstream snapshot; `source_repo` breakdown:

| source repo | unlicensed |
|---|---:|
| `<not recorded>` | 1610 |
| `bitjaru/styleseed` | 11 |
| `demo112/yunqu-ai-skills` | 8 |
| `Leonxlnx/taste-skill` | 8 |
| `monte-carlo-data/mc-agent-toolkit` | 6 |
| `amElnagdy/guard-skills` | 5 |
| `remotion-dev/skills` | 5 |
| `zhanghandong/makepad-skills` | 5 |
| `huggingface/skills` | 3 |
| `apify/agent-skills` | 2 |
| `Wolfe-Jam/faf-skills` | 2 |
| `Kench001/antigravity-awesome-skills` | 1 |
| `274326424/video-content-extractor` | 1 |
| `voidborne-d/lambda-lang` | 1 |
| `vercel-labs/agent-skills` | 1 |
| `cloudflare/security-audit-skill` | 1 |
| `scopeblind/scopeblind-gateway` | 1 |
| `whoisabhishekadhikari/lovable-cleanup` | 1 |
| `JDDavenport/context-kit` | 1 |
| `milkomida77/guardian-agent-prompts` | 1 |

## Rules going forward
- A skill is only imported if its source collection's licence is known; record `license` + `license_source` in frontmatter and a `SOURCE.md` next to it.
- Permissive (MIT/Apache/BSD/ISC) — keep as normal. CC-BY — keep with attribution. AGPL/GPL and NC/ND/source-available/proprietary — flag before keeping; do not relicense them under the repo's MIT LICENSE.
- Backfill missing `license:` from the source repo's licence where clear (the upstream Antigravity repo is MIT).
- Record every later change in `_catalog/CHANGES.md`; record merges in the surviving skill's `SOURCE.md`.
