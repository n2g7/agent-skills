# Agent Skills: an agent-neutral skills library

My curated, **agent-neutral**, **recommendation-enhanced** snapshot of the [Antigravity Awesome Skills](https://github.com/sickn33/antigravity-awesome-skills) library plus direct imports from other community skill collections, plus my own additions. Every skill is a standard [Agent Skills](https://agentskills.io/specification) `SKILL.md` folder, so the same library works with any agent that reads `SKILL.md`.

**Huge thanks** to [sickn33](https://github.com/sickn33) and everyone behind Antigravity Awesome Skills — this repo would not exist without that project. I sync from upstream periodically and add my own catalog and recommender on top.

| | |
|---|---|
| **Skills** | 7,100+ `SKILL.md` playbooks in `skills/<category>/<skill-id>/` (35 categories) |
| **Upstream** | [antigravity-awesome-skills](https://github.com/sickn33/antigravity-awesome-skills) snapshot + [direct collections](docs/ATTRIBUTION.md), incl. [NVIDIA/skills](https://github.com/NVIDIA/skills) |
| **License** | [MIT](LICENSE) (includes upstream attribution) |
| **On-demand loading** | Every skill except `skill-recommender` uses `disable-model-invocation: true`: listed as a slash command, loaded only when you invoke it |

## Why this repo exists

- **Any agent:** plain `SKILL.md` folders; no agent-specific wiring is checked in.
- **Submodule-friendly:** drop into any project as a submodule.
- **Find skills without loading 7,100 files:** `skill-recommender` + `_catalog/` index search by keyword/category.
- **Lazy by design:** skills show up as slash commands but stay out of context until you call one.

See [AGENTS.md](AGENTS.md) for agent behavior in this repo.

## Layout

| Path | What |
|------|------|
| `skills/<category>/<skill-id>/SKILL.md` | The skills (canonical, agent-neutral) |
| `_catalog/` | Generated index used by `skill-recommender` |
| `docs/` | Attribution, credits, change ledger, licence audit, sources |
| `_security/` | SkillSpector reports |
| `scripts/` | Maintenance scripts |
| `skill-recommender/` | Skill finder (the one model-invocable skill) |

## Use it with your agent

This library is plain `SKILL.md` folders and ships no agent-specific wiring. Point your agent at the repo using whatever its own docs say for adding a skill library (a project context file, a skills directory, a submodule, a manifest, a clone path), and have it read `AGENTS.md`.

Ask the agent to look up its own best practices for wiring a skills repo, then confirm on-demand loading still holds:

- **On-demand only.** Every skill except `skill-recommender` sets `disable-model-invocation: true`. Skills must only appear as manual slash commands / by-name skills — never preload or bulk-read `SKILL.md` files.
- **Recommend, then open one.** Run `python3 <root>/skill-recommender/search.py <keywords>` or search `_catalog/`; then open only that skill's `path` entry from `_catalog/skills-index.json` (`<root>/skills/<category>/<skill-id>/SKILL.md`).
- **No native skills support?** Paste `AGENTS.md` into the agent's instructions file — it is plain text.

## Usage

### Find a skill (does not load skill content)

```
Use skill-recommender: which skill should I use for [your task]?
```

Or `/skill-recommender` / `@skill-recommender`.

### Use a specific skill (loads that skill only)

```
/e2e-testing-patterns ...        # by name (slash command or @-mention)
Use the `e2e-testing-patterns` skill to ...   # any agent
```

## Catalog

| File | Purpose |
|------|---------|
| `_catalog/README.md` | Category overview |
| `_catalog/skills-index.json` | Machine-readable index |
| `_catalog/keyword-index.json` | Keyword → skill ID |
| `skill-recommender/SKILL.md` | Recommends skills without executing them |

## Docs

| File | Purpose |
|------|---------|
| `docs/README.md` | Docs index |
| `docs/ATTRIBUTION.md` | Attribution and provenance policy |
| `docs/CREDITS.md` | Credits for every upstream source collection |
| `docs/CHANGES.md` | Change ledger — every import, merge, edit and deletion after import |
| `docs/license-audit.md` | Licence counts + non-standard/missing licences to review |
| `docs/sources.json` | Source collections (repo, commit, licence, count) |

Regenerate after adding skills:

```bash
python3 _catalog/regenerate.py
```

## Sync from upstream Antigravity

```bash
bash scripts/sync-from-antigravity.sh
python3 scripts/ensure-lazy-load.py
python3 _catalog/regenerate.py
```

## Security skills and authorized use

This library includes security and offensive-testing skills (the `Security & Pentesting` category, and files marked `risk: offensive`). They are here on purpose, and they are opt-in like everything else: `disable-model-invocation: true` keeps them out of an agent's context until someone calls one by name. Some files carry an "AUTHORIZED USE ONLY" warning at the top. Use them only on systems you own or have written permission to test.

## Security scan (SkillSpector)

Static security audit of every skill (NVIDIA [SkillSpector](https://github.com/NVIDIA/SkillSpector), `--no-llm`). SkillSpector's built-in `--recursive` caps out below this library's size, so we scan per-skill in parallel:

```bash
bash scripts/scan-skillspector.sh static
# optional: --workers 16  --offline  --limit 20
```

Reports land in `_security/skillspector/` (`static-summary.md`, `high-critical.txt`; bulky JSON is gitignored).

## Credits

See [docs/CREDITS.md](docs/CREDITS.md).
