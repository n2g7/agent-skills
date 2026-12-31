---
disable-model-invocation: true
name: prior-art-research
description: Research an app or product idea before building: commercial competitors, open-source prior art, how the top examples are built, and a rebuild blueprint for the user's stack. One front door over toggleable modules (landscape, oss-prior-art, teardown-docs, teardown-binary, blueprint, brief); each module is self-contained and can be run alone. Use when the user asks for "prior-art-research", "prior art on this idea", "what competitors exist", "is there an open-source version", "open-source alternatives", "how is X built", "copy this app", or wants an idea researched before building.
category: research
risk: safe
source: self
date_added: "2026-12-30"
catalog_category: "Productivity & Workflow"
---

# Prior-art research

Process skill. It does not research by itself and writes no code: it runs a modular research workflow through existing library skills, stops at a plan for approval, and ends with a sourced brief.

## How it is called

- Full run: `/prior-art-research <idea>` or "use the prior-art-research skill for <idea>" (add `stack: SvelteKit + Supabase` if known).
- Single module: `/prior-art-research module:landscape <idea>`, or list several: `module:landscape, brief`. A single-module run executes only that module's file and writes its artifact; `brief` runs too only if it is listed.
- Toggles: change `Run?` in the plan, or say `modules: landscape, oss-prior-art, brief`, `no teardown`, or `docs-only`.
- Manual slash command only (`disable-model-invocation: true`): never auto-load or start from a casual mention.
- Every run (full or single module) shows a plan and stops until explicit approval. A new idea restarts at Step 0.

## Modules

| Module | Default | Artifact (`docs/research/<slug>/`) | Skills it loads | File |
|--------|---------|------------------------------------|-----------------|------|
| `landscape` | on | `landscape.md` | competitive-platform-analysis, startup-competitors, deep-research-framework, multi-source-search | `references/modules/landscape.md` |
| `oss-prior-art` | on | `oss-prior-art.md` | search-first, github (gh CLI), npm / PyPI / Homebrew | `references/modules/oss-prior-art.md` |
| `teardown-docs` | on | `teardown-docs.md` | docs/pages/repo files; leanrea website row only | `references/modules/teardown-docs.md` |
| `teardown-binary` | off | `teardown-binary.md` | leanrea, reverse-engineer-anything | `references/modules/teardown-binary.md` |
| `blueprint` | on | `blueprint.md` | saas-mvp-launcher (validate-idea / idea-autopsy only if asked) | `references/modules/blueprint.md` |
| `brief` | always | `prior-art.md` | references/brief-template.md | `references/modules/brief.md` |

Adding a module = new file in `references/modules/` plus a row in this table. Removing one = delete its row and file. `brief` cannot be disabled.

## Intake

Ask in one message, at most three questions, only for what is missing: idea; what copy means (feature vs product); stack; depth (`quick` default or `full`). Defaults when unanswered: quick, feature-level, language-agnostic, default modules.

| Depth | Lookups | OSS repos | Teardowns | Brief |
|-------|--------:|----------:|----------:|------:|
| quick | ≤ ~12 | 2–4 | 1 | ≤ ~800 words |
| full | ≤ ~40 | 5–8 | 2–3 | ≤ ~2,500 words |

## Step 0 — Frame

1. Restate the idea as a one-line hypothesis.
2. List 4–6 sub-questions: who competes commercially, what open source exists, how the top examples are built, what an MVP rebuild looks like, what is unknown.
3. Pick the output directory: `docs/research/<slug>/` inside a git repo; otherwise `./prior-art-research/<slug>/`, or chat-only if the user asked. slug = kebab-case of the idea.
4. Create `evidence-ledger.md` in that directory from `references/evidence-ledger-template.md` (row = source URL, exact quote or CLI output, access date, used in). Every fact used needs a ledger row `[S#]`; memory is not a ledger row.
5. Copy `references/plan-template.md`, set modules per the request, fill it, print it, stop at Step 1.

## Step 1 — Plan gate (hard stop)

Post the plan. Do not fetch, search or read anything for the research until the user gives an explicit go. Edits → apply, re-print, stop again. Single-module runs show a one-module plan and still wait for a go.

## Step 2 — Run the enabled modules

In table order: `landscape` → `oss-prior-art` → `teardown-docs` → `teardown-binary` → `blueprint` → `brief`. For each enabled module: read `references/modules/<name>.md` and follow it exactly. Disabled or omitted modules are skipped and named as skipped in the brief. A single-module run reads only its own module file after the gate.

## Step 3 — Brief synthesis and verification

`brief` is always last: it writes `prior-art.md` from the enabled module artifacts and the evidence ledger, runs the clean-room check, appends the self-audit line, and stops. If the run is single-module without `brief`, that module's artifact is the deliverable.

## Evidence rules (every module)

- Every factual claim cites a ledger row `[S#]`: URL + exact quote/command output + access date.
- `seen` means fetched this run through a web/browser/CLI call — never model memory. `inferred` only in the blueprint and unknown/risks sections, with its basis. `unknown` is valid; a failed search is not proof of "absent".
- Prices, counts, licences and dates are copied exactly as the live page/API shows them; never rounded, never from memory.
- No invented repositories, stars, prices or numbers. Claims without a source do not ship.
- Respect licences and terms; no DRM bypass, no account creation, no purchases.

## Out of scope

No application code, scaffolds, installs, sign-ups, purchases, commits, or edits outside the output directory.
