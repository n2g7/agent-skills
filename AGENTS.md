# Agent instructions for this skills library

Agent-neutral library of 2,600+ skills in the standard [Agent Skills](https://agentskills.io/specification) format (`<skill-id>/SKILL.md`). Works with Cursor, Antigravity (agy), Claude Code, Codex and any agent that reads `SKILL.md`.

## On-demand loading only

Do **not** read skill files in bulk.

1. **Recommend first:** use `skill-recommender` when the user asks which skill fits a task. It searches `_catalog/`, not skill folders.
2. **Load one skill at a time:** open `<skill-id>/SKILL.md` only when the user names it (`use the e2e-testing-patterns skill`, `/e2e-testing-patterns`, `@e2e-testing-patterns`).
3. **Never preload:** search `_catalog/skills-index.json` or `_catalog/keyword-index.json` instead. Nested skill IDs are paths, e.g. `design-it/bento-ui`.
4. **Respect `disable-model-invocation: true`:** every skill except `skill-recommender` (and `resume-ats-review`) sets it, so skills stay out of context until called.

## Skill library paths

Resolve skills from the first path that exists:

| Layout | Skills root |
|--------|-------------|
| This repo as workspace | `<repo>/` |
| Project submodule | `.agents/skills/` |
| Global clone | `~/.agents/skills/` |
| Antigravity manifest | folder listed in `~/.gemini/config/skills.json` |

The catalog is `_catalog/` inside that root. Per-agent wiring lives in `adapters/` and `.agents/skills.json` (agy).

## Maintenance

```bash
bash scripts/sync-from-antigravity.sh              # pull new upstream skills
python3 scripts/import-pm-skills.py                # vendor phuryn/pm-skills
python3 scripts/ensure-lazy-load.py                # enforce on-demand loading
python3 _catalog/regenerate.py                     # refresh catalog
python3 adapters/antigravity/gen-skills-manifest.py  # refresh agy manifest (nested skills)
```
