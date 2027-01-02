# Agent instructions for this skills library

Agent-neutral library of 7,100+ skills in the standard [Agent Skills](https://agentskills.io/specification) format (`skills/<category>/<skill-id>/SKILL.md`). Works with any agent that reads `SKILL.md`.

## On-demand loading only

Do **not** read skill files in bulk.

1. **Recommend first:** use `skill-recommender` when the user asks which skill fits a task. It searches `_catalog/`, not skill folders.
2. **Load one skill at a time:** open `skills/<category>/<skill-id>/SKILL.md` only when the user names it (`use the e2e-testing-patterns skill`, `/e2e-testing-patterns`, `@e2e-testing-patterns`).
3. **Never preload:** search `_catalog/skills-index.json` or `_catalog/keyword-index.json` instead. Skill IDs are folder names; the catalog entry's `path` field is the folder (`skills/<category>/<skill-id>`).
4. **Respect `disable-model-invocation: true`:** every skill except `skill-recommender` (and `resume-ats-review`) sets it, so skills stay out of context until called.

## Skill library paths

Resolve skills from the first path that exists:

| Layout | Skills root |
|--------|-------------|
| This repo as workspace | `<repo>/` |
| Project submodule | `.agents/skills/` |
| Global clone | `~/.agents/skills/` |

The catalog is `_catalog/` inside that root. Skills live at `<root>/skills/<category>/<skill-id>/SKILL.md`. No agent-specific wiring is checked in; any agent that reads `SKILL.md` can use this library.

## Maintenance

```bash
bash scripts/sync-from-antigravity.sh              # pull new upstream skills
python3 scripts/import-pm-skills.py                # vendor phuryn/pm-skills
python3 scripts/ensure-lazy-load.py                # enforce on-demand loading
python3 _catalog/regenerate.py                     # refresh catalog
```
