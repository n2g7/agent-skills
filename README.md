# Agent Skills: an agent-neutral skills library

My curated, **agent-neutral**, **recommendation-enhanced** snapshot of the [Antigravity Awesome Skills](https://github.com/sickn33/antigravity-awesome-skills) library, plus my own additions. Every skill is a standard [Agent Skills](https://agentskills.io/specification) `SKILL.md` folder, so the same library works in Cursor, Antigravity CLI (agy), Claude Code, Codex and other agents.

**Huge thanks** to [sickn33](https://github.com/sickn33) and everyone behind Antigravity Awesome Skills — this repo would not exist without that project. I sync from upstream periodically and add my own catalog, recommender, and per-agent wiring on top.

| | |
|---|---|
| **Skills** | 4,100+ `SKILL.md` playbooks (4,000+ at the root, ~100 nested) |
| **Upstream** | [antigravity-awesome-skills](https://github.com/sickn33/antigravity-awesome-skills) (MIT) |
| **License** | [MIT](LICENSE) (includes upstream attribution) |
| **On-demand loading** | Every skill except `skill-recommender` uses `disable-model-invocation: true`: listed as a slash command, loaded only when you invoke it |

## Why this repo exists

- **Any agent:** plain `SKILL.md` folders. Agent-specific wiring lives in `adapters/` and `.agents/`.
- **Submodule-friendly:** drop into any project at `.agents/skills/`.
- **Find skills without loading 2,600 files:** `skill-recommender` + `_catalog/` index search by keyword/category.
- **Lazy by design:** skills show up as slash commands but stay out of context until you call one.

See [AGENTS.md](AGENTS.md) for agent behavior in this repo.

## Layout

| Path | What |
|------|------|
| `<skill-id>/SKILL.md` | The skills (canonical, agent-neutral) |
| `_catalog/` | Generated index used by `skill-recommender` |
| `.agents/skills.json` | Antigravity discovery manifest (root + nested skills) |
| `adapters/antigravity/` | agy manifest generator |
| `adapters/cursor/` | Cursor Cloud Agent prompts and setup scripts |
| `.cursor/environment.json` | Cursor Cloud Agent install step for this repo (must stay at the root) |

## Use it with your agent

### Cursor

```bash
# Global (local Cursor)
git clone https://github.com/n2g7/agent-skills.git ~/.agents/skills

# Project submodule (local + Cloud Agents)
cd /path/to/your-project
git submodule add https://github.com/n2g7/agent-skills.git .agents/skills
```

For Cloud Agents, add `git submodule update --init --recursive` to the project's `.cursor/environment.json` `install` step, or paste [adapters/cursor/auto.md](adapters/cursor/auto.md) into a Cloud Agent. More in [adapters/cursor/](adapters/cursor/).

### Antigravity CLI (agy)

agy scans skill folders one level deep and reads discovery manifests ([docs](https://antigravity.google/docs/customization-discovery/)).

- **Inside this repo:** nothing to do. `.agents/skills.json` loads the root and the nested skills.
- **Every project (global):** write a personal manifest with absolute paths. Project manifests can't point outside their own repo, so this has to be global.

```bash
git clone https://github.com/n2g7/agent-skills.git ~/agent-skills
python3 ~/agent-skills/adapters/antigravity/gen-skills-manifest.py --global > ~/.gemini/config/skills.json
# back up an existing ~/.gemini/config/skills.json first and merge by hand
```

- **As a project submodule** at `.agents/skills/`: agy picks up the root skills automatically; nested ones need the global manifest.
- Don't copy the library into `~/.gemini/antigravity-cli/skills/` or `~/.gemini/skills/`: those override everything and can't be excluded.
- Run `/skills` to see what loaded, `/skills reload` after changes. Re-run the generator when nested skills are added.

### Claude Code

```bash
git clone https://github.com/n2g7/agent-skills.git ~/agent-skills
ln -s ~/agent-skills/<skill-id> ~/.claude/skills/<skill-id>   # per skill you want as /command
```

Or point Claude Code at `AGENTS.md` and let `skill-recommender` open skills by path.

### Codex and other agents

Clone anywhere and reference `AGENTS.md` from your agent's instructions file (for Codex, `~/.codex/AGENTS.md`). The agent follows the on-demand rules and opens `<root>/<skill-id>/SKILL.md` by name.

## Start an agy project (Cursor-workspace equivalent)

A Cursor workspace gives you project rules, skills and a model picker. The agy equivalent in any project folder:

```
my-project/
├── AGENTS.md              # project instructions, always loaded (like Cursor project rules)
└── .agents/
    ├── rules/             # extra rules, one level deep
    │   └── testing.md     # needs trigger frontmatter (below)
    ├── skills/            # project-only skills (one level deep)
    └── skills.json        # optional: more skill folders inside this repo
```

```markdown
---
trigger: model_decision
description: "When writing or changing tests"
---
Use pytest. Keep tests next to the code.
```

- Rule `trigger` values: `always_on`, `model_decision`, `glob` (with `globs:`), `manual`. A rule with missing or invalid frontmatter is silently ignored.
- The global manifest above gives every project the full library on top.
- Models: `agy models` lists them; pick with `agy --model <name>` or `/model`. Use `--effort low|medium|high` to trade speed for depth, and `--mode plan` to plan before editing.

## Usage

### Find a skill (does not load skill content)

```
Use skill-recommender: which skill should I use for [your task]?
```

Or `/skill-recommender` / `@skill-recommender`.

### Use a specific skill (loads that skill only)

```
/e2e-testing-patterns ...        # agy, Claude Code slash command
Use the `e2e-testing-patterns` skill to ...   # any agent
```

## Catalog

| File | Purpose |
|------|---------|
| `_catalog/README.md` | Category overview |
| `_catalog/skills-index.json` | Machine-readable index |
| `_catalog/keyword-index.json` | Keyword → skill ID |
| `skill-recommender/SKILL.md` | Recommends skills without executing them |

Regenerate after adding skills:

```bash
python3 _catalog/regenerate.py
python3 adapters/antigravity/gen-skills-manifest.py
```

## Sync from upstream Antigravity

```bash
bash scripts/sync-from-antigravity.sh
python3 scripts/ensure-lazy-load.py
python3 _catalog/regenerate.py
```

## Security scan (SkillSpector)

Static security audit of every skill (NVIDIA [SkillSpector](https://github.com/NVIDIA/SkillSpector), `--no-llm`). SkillSpector's built-in `--recursive` caps out below this library's size, so we scan per-skill in parallel:

```bash
bash scripts/scan-skillspector.sh static
# optional: --workers 16  --offline  --limit 20
```

Reports land in `_security/skillspector/` (`static-summary.md`, `high-critical.txt`; bulky JSON is gitignored).

## Credits

- **[Antigravity Awesome Skills](https://github.com/sickn33/antigravity-awesome-skills)** — source library (MIT). Install upstream directly with `npx antigravity-awesome-skills` if you want their npm installer and plugin bundles.
- **[Apple coreai-models](https://github.com/apple/coreai-models)** — Core AI skills (`working-with-coreai`, `model-authoring`, `model-compression-exploration`), BSD-3-Clause.
- **[Anthropic plugin-dev](https://github.com/anthropics/claude-code/tree/main/plugins/plugin-dev)** — Claude Code plugin toolkit (`agent-development`, `command-development`, `hook-development`, `mcp-integration`, `plugin-settings`, `plugin-structure`, `skill-development`, `create-plugin`, `plugin-validator`, `skill-reviewer`, `plugin-dev-agent-creator`). Plugin README claims MIT; see `SOURCE.md` in each skill folder.
- **[PM Skills Marketplace](https://github.com/phuryn/pm-skills)** — Pawel Huryn's product-management workflows (MIT). Imported as on-demand skills with `source_repo: phuryn/pm-skills`. Folder clashes are prefixed `pm-` (`pm-competitor-analysis`, `pm-marketing-ideas`, `pm-pricing-strategy`, `pm-pricing`). See `SOURCE.md` in each imported folder.
- **[Startup Skill](https://github.com/ferdinandobons/startup-skill)** — Ferdinando Bons's startup workflows (MIT): `startup-design`, `startup-competitors`, `startup-positioning`, `startup-pitch`. Imported as on-demand skills with `source_repo: ferdinandobons/startup-skill`. See `SOURCE.md` in each imported folder.
- **This repo** — snapshot + `_catalog/`, `skill-recommender`, lazy-load enforcement, per-agent adapters (Cursor, Antigravity).

Thank you to the Antigravity community for building and maintaining an incredible open skill library.
