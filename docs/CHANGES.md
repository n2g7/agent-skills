# Change ledger

Every change made after import is recorded here (newest first). Format: date — action — ids — source(s) — reason.

## 2027-01-02 — NVIDIA/skills import
- New direct source: [NVIDIA/skills](https://github.com/NVIDIA/skills) @ `c158da35d32f80adeccbc98b571706b53fb4e66c` (Apache-2.0 AND CC-BY-4.0); 554 skills imported into `skills/<category>/<id>/` (ai-llm 366, devops-cicd 79, languages-python 52, media-creative 23, data-analytics 20, general 5, game-development 5, security-pentesting 4).
- Every imported skill got `SOURCE.md`, `source_repo: NVIDIA/skills`, `license_source`, and the `disable-model-invocation: true` stamp.
- Category mapping follows NVIDIA's `skills.sh.json` groupings mapped to our 35 categories (ungrouped defaults to ai-llm).
- Dedupe check before import: no id, name, body-hash or description overlap with the existing 6,638 skills (max description Jaccard 0.25); no existing skill removed.
- Catalog: 6,638 → 7,192 skills (35 categories).

## 2026-12-31 — category reorg (PR reorg-by-category)
- Moved all 6,637 skills from the repo root to `skills/<category>/<skill-id>/SKILL.md` (35 category folders; `skill-recommender/` stays at root).
- Reclassified 1,494 of 2,335 General & Miscellaneous skills into the 34 primary categories using upstream `skills_index.json` tags (`TAG_MAP` in `scripts/reorg_by_category.py`); General now 841. Left in General: 750 with no upstream id + `programming-languages` 23, `health` 19, `development` 18, `lifestyle` 11, `science` 7, `education` 7, `embedded-systems` 6.
- Flattened 114 nested skills to leaf ids (no collisions), e.g. `design-it/bento-ui` → `bento-ui`.
- Catalog: `id` = leaf id, `path` = `skills/<slug>/<id>`, `category` from `_catalog/categories.json`; scripts and docs updated for the new layout.
- Moved docs to `docs/` (ATTRIBUTION.md, CHANGES.md, license-audit.md, sources.json, CREDITS.md); README is agent-agnostic; removed `.agents/`, `.cursor/`, `adapters/`, `.hermes/`, `_catalog/general-subcategories.md`.

## 2026-12-30 — provenance layer added
- Added `ATTRIBUTION.md`, `CHANGES.md`, `license-audit.md`; extended `sources.json` with legacy sources; README links.

## 2026-12-30 — fuzzy dedupe B6, practices / analysis updates (PR #11)
- kept `web-accessibility` (tech-leads-club, MIT) ← `accessibility` (davila7, MIT; formatting-only diff)
- kept `code-review-ai-ai-review` (GPT-5 wording) ← `performance-testing-review-ai-review` (GPT-4.5)
- kept `postgresql` (superset with usage/instructions/safety sections) ← `postgres-schema-design` (davila7, MIT)
- kept `web-best-practices` (tech-leads-club) ← `best-practices` (davila7; formatting-only)
- kept `error-diagnostics-smart-debug` ← `debugging-toolkit-smart-debug` (name only)
- kept `codebase-cleanup-deps-audit` (superset, has Output Format) ← `dependency-management-deps-audit`
- kept `pdf-anthropic` ← `pdf-official` (both Anthropic LICENSE.txt terms)
- Both sides credited in each kept skill's `SOURCE.md`. B fuzzy dedupe now complete.

## 2026-12-30 — fuzzy dedupe B5, ECC / community updates (PR #11)
- kept `frontend-patterns`, `backend-patterns`, `clickhouse-io`, `remotion-video-creation` (affaan-m/ECC, MIT) ← their `cc-skill-*` / `remotion-best-practices` older snapshots
- kept `artifacts-builder` (davila7 copy, Anthropic LICENSE terms) ← `web-artifacts-builder`
- kept `product-marketing`, `signup` (coreyhaines31/marketingskills, MIT) ← `product-marketing-context`, `signup-flow-cro`
- kept `react-composition-patterns` (vercel-authored, via tech-leads-club, MIT) ← `composition-patterns` (older vercel-labs snapshot)
- kept root `x402-express-wrapper` ← `skills/x402-express-wrapper`
- Both sides credited in each kept skill's `SOURCE.md`; `skills/` wrapper dir empty and gone.

## 2026-12-30 — fuzzy dedupe B4, claude-code-showcase family (PR #11)
- `react-ui-patterns` → kept `code-showcase-react-ui-patterns`
- `testing-patterns` → kept `code-showcase-testing-patterns`
- `core-components` → kept `code-showcase-core-components`
- All three: direct ChrisWiles/claude-code-showcase copies (MIT) kept over the older 2026-02-27 aggregator snapshots; both ids credited in each kept skill's `SOURCE.md`.

## 2026-12-30 — fuzzy dedupe B3, Expo family (PR #11)
- `use-dom` → kept `expo-dom` (current expo/skills name; older renamed path dropped); both credited
- `animate-expo` → kept `expo-animation` (official expo/skills copy with newer Reanimated fixes; description restored from current upstream); credits expo/skills + emilkowalski/skills
- `add-app-clip` → kept `expo-app-clip` (current expo/skills copy with newer CLI commands); both credited

## 2026-12-30 — fuzzy dedupe B2, Hugging Face family (PR #11)
- `hugging-face-papers` → kept `huggingface-papers` (direct huggingface/skills import, Apache-2.0); both credited
- `hugging-face-vision-trainer` → kept `huggingface-vision-trainer` (newer: `hf jobs uv run` CLI, updated scripts); both credited
- `hugging-face-trackio` → kept `huggingface-trackio` (newer Space-privacy notes/reference); both credited
- `hugging-face-community-evals` → kept `huggingface-community-evals`; restored meaningful description + specific When-to-Use from the removed copy, added `license: Apache-2.0`; both credited

## 2026-12-30 — fuzzy dedupe B1, fp-ts family (PR #11)
- `fp-react` → kept `fp-ts-react` (ported `version 2.0.0`, `author: fp-ts-skills`, tags)
- `fp-errors` → kept `fp-ts-errors` (ported `version 1.0.0`, `author: kadu`, tags)
- `fp-pragmatic` → kept `fp-ts-pragmatic` (ported `version 1.0.0`, `author: kadu`, tags)
- All three: same upstream `whatiskadudoing/fp-ts-skills` (no licence declared upstream); kept copy carries the added "When to Use This Skill" section + trigger description. Both ids credited in each kept skill's `SOURCE.md`.

## 2026-12-30 — fuzzy dedupe A (PR #11)
**A1 — kept nested bundle skills, removed 8 top-level duplicates (identical SKILL.md):**
- `preset`, `capacity`, `customize` → kept `microsoft-foundry/models/deploy-model/{preset,capacity,customize}`
- `finetuning` → kept `microsoft-foundry/finetuning`
- `slack-to-teams` → kept `teams-app-developer/slack-to-teams`
- `azure-kubernetes-app-deploy`, `azure-kubernetes-automatic-readiness` → kept `azure-kubernetes/...`
- `sample-skill` → kept `skill-tester/assets/sample-skill` (its `SOURCE.md` moved into the nested fixture)

**A2 — removed identical-body duplicates, kept ids (both sides credited in each kept skill's `SOURCE.md`):**
- `internal-comms-anthropic` ← `internal-comms`, `internal-comms-community`
- `brand-guidelines-anthropic` ← `brand-guidelines-community`
- `pdf-anthropic` ← `pdf-processing`
- `documentation-generation-doc-generate` ← `code-documentation-doc-generate`
- `codebase-cleanup-tech-debt` ← `code-refactoring-tech-debt`
- `context-management-context-restore` ← `code-refactoring-context-restore`
- `error-debugging-error-analysis` ← `error-diagnostics-error-analysis`
- `error-debugging-multi-agent-review` ← `performance-testing-review-multi-agent-review`
- `hosted-agents-v2-py` ← `agents-v2-py`

## 2026-12-30 — fuzzy dedupe D (PR #11, expanded branch)
- **D1 merge:** `torch_geometric` (davila7/claude-code-templates) → `torch-geometric` (K-Dense-AI/scientific-agent-skills kept as body; added davila7's layers/transforms/datasets references + 3 scripts; provenance note added to `torch-geometric/SOURCE.md`).
- **D2 merge:** `deploy` (davila7/claude-code-templates) → `railway-deploy` (TerminalSkills/skills kept; 2 notes — rootDirectory linking, `--ci` log gotcha — merged; provenance note added to `railway-deploy/SOURCE.md`).
- **D3 delete:** `postgres-best-practices` (older v1.0 snapshot) removed in favour of `supabase-postgres-best-practices` (official supabase/agent-skills v1.3.0, MIT).

## 2026-12-30 — exact dedupe (PR #11)
Removed 8 duplicate skill folders whose `SKILL.md` was byte-identical (kept copy in brackets):
- `docx-official` → `docx`; `pptx-official` → `pptx` (same SKILL.md; the kept copies carry hardened ooxml scripts)
- `pdf` → `pdf-official`; `xlsx` → `xlsx-official` (folder identical)
- root `deploy-model/` (SKILL.md + preset + capacity + customize) → `microsoft-foundry/models/deploy-model/…` (identical trees; Foundry bundle links to nested paths)

## 2026-12-30 — expand import (PR #11)
- Imported 2,532 new skills from 16 community collections (`sources.json`). Every imported skill got a `SOURCE.md`; collisions skipped (164 cross-source + 57 within-source); skipped `vercel-labs/agent-skills` (no licence), `nexu-io/open-design` (design templates/huge repo), cloudflare bench variant.
- Fixed `_catalog/regenerate.py` YAML block-scalar description parsing (961 skills previously had empty descriptions).

## 2026-12-29 — upstream sync + imports (PR #10)
- Synced 1,523 root + 5 nested skills from `sickn33/agentic-awesome-skills` (`main` @ `fced7db`).
- Imported `leanrea` from `aicodeking/leanrea` @ `09ba4aa` (MIT); description extended with REA trigger wording.
- Wired `reverse-engineer-anything` (REA, morluto/rea; came in via sync) and `leanrea` into `skill-recommender` (quick-reference row, counts).

## 2026-12-30 — code-taste (PR #12, other branch)
- Added `code-taste` skill (own work, no third-party source); `skill-recommender` row + `search.py` term splitting tweak.
