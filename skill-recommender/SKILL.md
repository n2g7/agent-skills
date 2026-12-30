---
name: skill-recommender
description: >-
  Finds the right skill in this 6,600+ skill library by searching its
  _catalog index, and opens one skill by name when asked. Use when the user
  asks which skill to use, says "use skill X" / "/X" for a skill that isn't
  loaded, or wants skill suggestions for a task. Never bulk-read SKILL.md files.
---

# Skill Recommender

## Fast path (do this, then stop)

1. Run `python3 <root>/skill-recommender/search.py <2-4 keywords>` (root on the box: `/workspace/agent-skills`). Up to 2 more searches with other keywords if needed.
2. Pick from those result lines. **Do not open, grep or `head` any `SKILL.md`, and do not parse the catalog JSON yourself.**
3. Answer in the format below. Total budget: about 3 tool calls.

Help the user pick the right skill(s) from their library. **Never load or invoke recommended skills** unless the user explicitly asks you to use one afterward.

This is the only skill in the library that the model sees automatically (no `disable-model-invocation`). Every other skill is lazy: it shows up as a slash command / by-name skill but adds nothing to context until called.

## Skill library location

Resolve the skills root from the first path that exists (any agent):

1. **Project submodule:** `.agents/skills/<skill-id>/SKILL.md` (when embedded in a code repo)
2. **This repo as workspace:** `<skill-id>/SKILL.md` at repo root (standalone skills repo)
3. **Global install:** `~/.agents/skills/<skill-id>/SKILL.md`
4. **Antigravity (agy) via manifest:** the folder listed in `~/.gemini/config/skills.json` (on the box: `/workspace/agent-skills/`)

The catalog is always `_catalog/` inside that root.

Skill IDs in `_catalog/skills-index.json` are paths relative to the root, so nested skills look like `design-it/bento-ui` or `super-code/python`. The file to open is `<root>/<id>/SKILL.md`.

Catalog (generated index of all skills):

| File | Use for |
|------|---------|
| [_catalog/README.md](../_catalog/README.md) | Category overview + decision guide |
| [_catalog/top-skills.md](../_catalog/top-skills.md) | Best-documented skills per category |
| [_catalog/categories.md](../_catalog/categories.md) | Full list grouped by category |
| [_catalog/general-subcategories.md](../_catalog/general-subcategories.md) | 270+ uncategorized skills, sub-grouped |
| [_catalog/full-index.md](../_catalog/full-index.md) | Alphabetical lookup of every skill |
| [_catalog/skills-index.json](../_catalog/skills-index.json) | Machine search by keyword |
| [_catalog/keyword-index.json](../_catalog/keyword-index.json) | Keyword → skill ID mapping |

**Total:** 6,600+ skills (see `total` in `skills-index.json`) across 35 primary categories.

## On-demand loading policy

Every other skill in this library sets `disable-model-invocation: true`. When recommending:

1. Search with `search.py` / `_catalog/` only — do not open skill folders during recommendation.
2. Return skill IDs and rationale.
3. Tell the user how to invoke the chosen skill explicitly.
4. Read `<skill-id>/SKILL.md` **only after** the user confirms they want to use it.

## Open a skill by name

When the user names a skill ("use `bento-ui`", "/bento-ui") and your agent hasn't already loaded it:

1. Look the name up in `_catalog/skills-index.json` (match `id`, or `name` for nested skills).
2. Read exactly that one `<root>/<id>/SKILL.md` and follow it. Do not open neighbours.

## Recommendation workflow

When the user describes what they're working on:

### 1. Parse intent

Extract from their message:
- **Domain** (e.g. React, Azure, SEO, mobile, security)
- **Action** (build, debug, deploy, audit, automate, review, plan)
- **Tools/platforms** mentioned (Expo, n8n, Playwright, Odoo, etc.)
- **Language** if relevant (Python, TypeScript, Rust, etc.)

### 2. Search the catalog (lean)

Run the bundled search first. It ranks all skills by keyword and prints one line each:

```bash
python3 <root>/skill-recommender/search.py python cli        # e.g. /workspace/agent-skills
python3 <root>/skill-recommender/search.py -n 30 react testing
```

- Do **at most 3 searches** with different keywords, then recommend. Don't keep exploring.
- **Never read the big catalog files whole** (`skills-index.json`, `keyword-index.json`, `categories.md`, `full-index.md` are 350 KB–1.2 MB). Use `search.py` or `rg` on them.
- Small, readable on demand: `_catalog/README.md` (decision guide), sections of `_catalog/top-skills.md`.
- To confirm a candidate, read only its catalog line, not its `SKILL.md`.

### 3. Rank candidates

Prefer skills that:
1. Match the **specific tool/platform** mentioned (e.g. `azure-storage-blob-py` over generic `cloud-architect`)
2. Match the **action** (e.g. `e2e-testing-patterns` for tests, not `react-patterns`)
3. Have a **substantive description** (not placeholder "Describe what this skill does...")
4. Are **more specific** over more general when both fit

Return **1 primary skill** and **1–3 alternates** when useful.

### 4. Respond in this format

```markdown
## Recommended skills for: [user's task summary]

### Primary
- **`skill-id`** — One sentence on what it does and why it fits.

### Also consider
- **`other-skill-id`** — When/why you'd pick this instead.

### Category context
Brief note on which category these come from and related categories to explore.

### How to use
Tell the agent: "Use the `skill-id` skill" or "@skill-id" — do not auto-load unless asked.
```

## Category quick-reference

| User says... | Category | Start here |
|--------------|----------|------------|
| React, Next.js, Tailwind, UI, CSS, Three.js | Frontend & UI | `react-patterns`, `tailwind-design-system` |
| Azure, blob storage, Key Vault, Cosmos | Azure | `azure-identity-ts`, `azure-storage-blob-py` |
| AWS, Lambda, S3, cost optimization | AWS | `aws-cost-optimizer` |
| Tests, E2E, TDD, Playwright | Testing & QA | `e2e-testing-patterns`, `playwright-skill` |
| CI/CD, Docker, K8s, deploy | DevOps & CI/CD | `devops-troubleshooter` |
| AI agent, LLM, RAG, LangChain, MCP | AI & LLM | `langchain-architecture`, `mcp-builder-ms` |
| Automate Slack/Notion/Linear/n8n | Automation & Integrations | `n8n-mcp-tools-expert`, `*-automation` skills |
| Security, pentest, OWASP, Burp | Security & Pentesting | `burp-suite-testing`, `pci-compliance` |
| SEO, marketing, content | SEO & Marketing | `seo-fundamentals`, `seo-content-auditor` |
| Expo, Flutter, iOS, SwiftUI, mobile | Mobile | `expo-tailwind-setup`, `flutter-expert` |
| Postgres, migrations, SQL, Supabase | Database | `database-migrations-sql-migrations`, `neon-postgres` |
| API, backend, GraphQL, gRPC | Backend & API | `api-design-principles`, `nodejs-backend-patterns` |
| Git, PR, commit, worktree | Git & Version Control | `iterate-pr`, `git-advanced-workflows` |
| Monitoring, SLO, OpenTelemetry | Observability & Monitoring | `observability-monitoring-slo-implement` |
| Startup, MVP, SaaS, pricing, validation, pitch, competitors, positioning | Business & Startup | `startup-design`, `startup-competitors`, `startup-positioning`, `startup-pitch` |
| Write a new skill | Productivity & Workflow | `skill-writer`, `10-andruia-skill-smith` |
| Learn this repo's coding taste / conventions from git history | Productivity & Workflow | `code-taste` |
| Apple HIG, SwiftUI, macOS | Apple HIG & Design | `hig-foundations`, `swiftui-view-refactor` |
| Odoo, ERP | Odoo & ERP | `odoo-module-developer` |
| Cloudflare Workers, Wrangler | Cloudflare | `cloudflare-workers-expert`, `hono` |
| Python / TypeScript / Go / Rust patterns | Languages: * | `python-patterns`, `rust-pro`, `golang-pro` |
| Architecture, CQRS, DDD | Architecture & Design Patterns | `cqrs-implementation`, `ddd-strategic-design` |
| Reverse engineer an app, binary, Electron/asar, APK, firmware; REA | General & Miscellaneous | `reverse-engineer-anything`, `leanrea` |
| Code review, refactor, simplify | Code Quality (see general-subcategories) | `code-simplifier`, `vibers-code-review` |
| Debug errors, trace failures | Debugging (see general-subcategories) | `error-diagnostics-error-trace`, `devops-troubleshooter` |

## Special cases

### Agent built-in skills
Each agent ships its own skills outside this library. Mention them when the task is about that agent itself:
- **Cursor:** `~/.cursor/skills-cursor/` (create-skill, create-rule, babysit, canvas, ...) and plugin skills under `~/.cursor/plugins/cache/`.
- **Antigravity (agy):** built-ins such as `agy-customizations`, `antigravity-guide`, `run-workflow`; run `/skills` to list them.
- **Claude Code / Codex:** their own `~/.claude/skills/`, `~/.codex/` setups.

### Placeholder skills
Many skills still have template descriptions ("Describe what this skill does..."). Warn the user and suggest better-documented alternatives from `top-skills.md`.

### Multiple skills in sequence
Some tasks need a chain, e.g.:
- New feature: `concise-planning` → implement → `e2e-testing-patterns` → `iterate-pr`
- New Azure service: `cloud-architect` → `azure-identity-ts` → `observability-monitoring-slo-implement`

## Examples

**User:** "I'm building an Expo app with Tailwind and need CI"
→ Primary: `expo-tailwind-setup`, Also: `expo-cicd-workflows`, `upgrading-expo`

**User:** "Security audit on our Laravel API"
→ Primary: `laravel-security-audit`, Also: `api-design-principles`, `pci-compliance`

**User:** "Which skill for SEO content?"
→ Primary: `seo-content-auditor`, Also: `seo-fundamentals`, `seo-dataforseo`

**User:** "I don't know what skills I even have"
→ Summarize categories from README.md, point to `top-skills.md`, offer to drill into any area.

## Maintenance

The catalog in `_catalog/` was auto-generated from all SKILL.md frontmatter. To refresh after adding skills:

```bash
python3 _catalog/regenerate.py
# agy users: also re-run python3 adapters/antigravity/gen-skills-manifest.py
# Count: ls */SKILL.md */*/SKILL.md | wc -l
```
