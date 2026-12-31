---
disable-model-invocation: true
name: code-taste
description: Learn a repository's coding taste from its own git history and write it as a block in the project's agent instructions (AGENTS.md, .hermes.md or CLAUDE.md). Mines corrections, refactors and style changes into concrete, evidence-backed coding conventions with confidence scores. Use when the user asks to "learn the taste of this repo", "code-taste", "/code-taste", "derive coding conventions from git history", "update the taste block", or wants coding style rules that come from real commits instead of generic best practices.
category: productivity
risk: safe
source: self
date_added: "2026-12-30"
catalog_category: "Productivity & Workflow"
---

# Code Taste

Derive this repository's own coding conventions from its commit history and write them into the project context file the agent reads on every task.

It is a prompt-fed analysis of your git history — not a model, no training, no continuous learning. "Taste" is one markdown block, regenerated on demand.

## When to use

- The user says `/code-taste`, "learn the taste of this repo", "update the taste block", "derive coding conventions from our git history", "what are this repo's coding conventions", or starts work on a long-lived codebase.
- The repo has enough real history to learn from (roughly 20+ non-merge commits).

**When NOT to use:** visual/design taste (use a design skill); generic standards (`coding-standards`, `coding-guidelines`); a repo with too little history — say so instead of inventing signals.

## Output target (first match wins)

| Repo has | Write the block in |
|---|---|
| `.hermes.md` | `.hermes.md` — Hermes, walks parents up to the git root |
| `AGENTS.md` | `AGENTS.md` — portable: Claude Code, Codex, Cursor, Hermes (cwd only) |
| `CLAUDE.md` | `CLAUDE.md` |
| none of the above | create `.hermes.md` at the git root |

Notes:
- Hermes loads only one project context file (first match wins). Other agents read `AGENTS.md` / `CLAUDE.md`; a `.hermes.md` is invisible to them.
- Project context files are read from the current working directory (`.hermes.md` and it parents up to the git root); context files are capped at 20,000 characters — keep the taste block ≤ 8,000 chars and do not bloat the rest of the file.
- If the target already has a hand-written `## Code taste` section with no markers, don't overwrite it: show the proposed block and ask where it should go.

## Hard rules

- Touch only the text between `<!-- code-taste:begin -->` and `<!-- code-taste:end -->`. On rerun, replace that block; leave every other byte of the file unchanged.
- Never commit or push. Write the file, show `git diff -- <file>`, and stop.
- Never put code excerpts into the block — rules are prose plus short identifiers only.
- Never write secrets, emails, or author names into the block.
- Everything runs locally with the agent's own tools and model; don't upload history anywhere.

## Step 1 — Secret gate (before reading any diff)

Exclude any file whose basename matches:

```
.env  .env.*  *.pem  *.key  *.crt  *.npmrc  *.pypirc  .netrc
id_rsa*  id_ed25519*  id_ecdsa*  credentials*  secrets*  *.kdbx  .htpasswd  *.ppk
```

and directories `secrets/`, `.ssh/`, `.aws/`. Drop any hunk whose added/removed lines match a private-key header (`-----BEGIN ... PRIVATE KEY-----`), token prefixes (`sk-`, `ghp_`, `gho_`, `AKIA`, `xox[baprs]-`, `AIza`), `password=`/`secret=`/`api_key=` assignments, or a high-entropy string of 32+ characters.

History is why this gate matters: `git show` reads old commits, so a `.env` or key committed once and deleted later still sits in the range; `.gitignore` does not protect history. Apply the gate to the whole range, not just `HEAD`.

Typical filter: list names first, then pass the allowed pathspec (or a `:(exclude)` set) to `git show`:

```bash
git show --format= --name-only "$sha" | grep -Ev '^(\.env|.*\.pem|.*\.key|.*credentials)'
git show --format= -U3 --diff-algorithm=histogram -b --ignore-blank-lines -M "$sha" -- . ':(exclude).env*' ':(exclude)*.pem'
```

## Step 2 — Collect signals

Default range: the last 200 non-merge commits.

```bash
git log --no-merges -n 200 --format='%h %s'
```

For each commit, pull the diff for allowed files only:

```bash
git show "$sha" --format='%h %s' --no-color -U3 --diff-algorithm=histogram -b --ignore-blank-lines -M -- <allowed files>
```

Skip noise: lockfiles (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`), `CHANGELOG.*`, `.versionbot/`, `*.min.js`, `*.min.css`, `dist/`, `*.map`, vendored/generated directories, binary diffs. Drop hunks that fail the secret gate.

Budget: at most ~200 signals / ~25k characters of material. Recent first, but sample across the range (for example every Nth commit) so one burst of commits doesn't drown older taste. Truncate long hunks.

Prefer correction-style commits (`fix`, `refactor`, `clean`, `rename`, `simplify`, `move`, `avoid`, `should`, review follow-ups) and keep the subject line as the WHY. Extract before→after line pairs per file.

If fewer than ~10 usable pairs survive, stop and report "no reliable taste signals" instead of guessing.

## Step 3 — Extract taste

Write a rule only from recurring evidence — a single one-off hunk is not a convention. Use these guidelines (adapted from the Command Code taste pipeline):

1. **Be specific, not generic.** Bad: "Use TypeScript". Good: "Use branded types for IDs and explicit return types on every exported function. Prefer `readonly` arrays and objects by default."
2. **Extract the WHY from patterns.** "Prefer concise variable names that derive meaning from context rather than encoding type information."
3. **Recurring themes count.** Two or more commits showing the same move is a signal.
4. **Make it actionable.** Another developer could follow it and produce code that belongs in this repo.
5. **Quality corrections first** — wrong→right pairs with a clear reason are the purest signals.
6. **Capture anti-patterns too.** "Never nest deeper than 2 levels — flatten with early returns."
7. **Skip generic tool preferences** like "use pnpm" unless the diffs show exactly how this repo uses them.
8. **Opinionated beats best practice.** Capture what makes this codebase distinctly its own, not industry defaults.

Output 5–25 entries, highest confidence first, each with a confidence 0.0–1.0 and brief evidence (commit count + one short sha). Group under only the headings that have content: `### Formatting`, `### Naming`, `### Structure`, `### Error handling`, `### Comments & docs`, `### Tests`.

If a taste block already exists, keep stable entries unless the evidence changed, and update or drop stale ones.

## Step 4 — Write the block

Exact markers:

```markdown
<!-- code-taste:begin -->
<!-- code-taste: generated from 200 commits, 2026-12-30 (latest abc1234). Re-run /code-taste to refresh. -->
## Code taste

Conventions mined from this repo's own history. Confidence in brackets.

### Structure
- [0.9] Flat early returns over nested ifs — 5 commits (e.g. 1a2b3c4)

### Naming
- [0.8] Contextual short names rather than type-encoded ones — 3 commits (e.g. 5e6f7a8)
<!-- code-taste:end -->
```

Rules: exactly one begin marker and one end marker; block ≤ 8,000 chars; append at end of file with a blank line before it, or replace the existing block; no code fences, no snippets, no names or emails.

## Step 5 — Verify and report

- `git diff -- <file>` shows only the block changed (the file is new if created).
- Exactly one begin and one end marker: `grep -c '<!-- code-taste:begin -->' <file>` → 1.
- Secret sweep returns nothing from the block: `grep -Ein 'sk-|ghp_|AKIA|-----BEGIN|password|secret' <file>`.
- Report back: target file, commits analysed, signals used, entries written (count + highest-confidence example), diff stat. Do not commit.

## Options

- `--dry-run`: print the block and stop; don't write.
- `--since <date or ref>`: limit `git log --since=...`; default is the last 200 commits.
- Repo with < 20 commits: run anyway, state limited confidence, and don't pad the block.

## Honest framing

This is a markdown conventions file generated by analysing your own diffs; it does not train anything and does not learn in the background. Re-run it when the codebase's conventions drift.
