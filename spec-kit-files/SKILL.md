---
disable-model-invocation: true
name: spec-kit-files
description: This skill should be used when the user asks to "write Spec Kit files", "spec-kit-files", "save a spec kit plan", "write spec.md, plan.md, and tasks.md", or to leave Spec Kit artifacts for another agent to implement. Runs specify, clarify, plan, checklist, tasks, and analyze, then writes constitution (if needed), spec, plan, tasks, checklist, and analysis in the project. Use spec-kit when the work should stay in plan mode and not write files.
category: planning
risk: safe
source: community
source_repo: github/spec-kit
license: MIT
date_added: "2026-11-28"
catalog_category: "Productivity & Workflow"
---

# Spec Kit files

Run GitHub Spec Kit's specify → clarify → plan → checklist → tasks → analyze loop and **write the artifacts to the project**. Stop when the files are on disk. Do not implement the feature. Another agent implements from the files.

This skill does **not** install `specify-cli`, does **not** run `specify init`, and does **not** replace `spec-kit` (plan mode, no files) or per-project `speckit-*` skills.

Write into the **target project** (the repo the user is changing). Do not write these artifacts into the skills library.

## When to Use

- User asks to write Spec Kit files, persist a spec kit plan, or save `spec.md` / `plan.md` / `tasks.md`
- User wants a spec, plan, task list, checklist, and analysis that a different agent can implement from
- Feature work that should leave a standard Spec Kit directory in the project

## When NOT to Use

- Plan mode only, with the plan kept in the agent's plan artifact and no project files — use `spec-kit`
- One-line or obvious fixes with no spec value
- Updating an existing Spec Kit install or templates — use `speckit-updater`
- User explicitly asked to run official `specify init` or project-local `/speckit-*` skills
- The files already exist and the task is to implement them — read the files and implement; do not regenerate them unless the user asked to revise the spec

## Files this skill writes

| Artifact | Path | When |
|----------|------|------|
| Constitution | `.specify/memory/constitution.md` | Only if needed (see below) |
| Spec | `specs/<NNN>-<short-name>/spec.md` | Always |
| Plan | `specs/<NNN>-<short-name>/plan.md` | Always |
| Tasks | `specs/<NNN>-<short-name>/tasks.md` | Always |
| Checklist | `specs/<NNN>-<short-name>/checklists/requirements.md` | Always |
| Analysis | `specs/<NNN>-<short-name>/analysis.md` | Always |

`<NNN>` is a three-digit prefix. `<short-name>` is 2–4 kebab-case words (`[a-z0-9-]+`).

Feature directory rules:

1. If the user names an existing `specs/<NNN>-<short-name>/`, update files in that directory.
2. Otherwise use one more than the highest `NNN` prefix already under `specs/`. Use `001` when `specs/` has none.
3. Do not create a git branch. Do not rename or delete other feature directories.

Optional companions, **only** when that phase produced real content (no empty placeholders):

- `specs/<NNN>-<short-name>/research.md`
- `specs/<NNN>-<short-name>/data-model.md`
- `specs/<NNN>-<short-name>/contracts/` (one file per interface)
- `specs/<NNN>-<short-name>/quickstart.md`

Outlines: [references/templates.md](references/templates.md).

## Loop

Copy and track:

```
- [ ] 0. Research (read-only)
- [ ] 1. Constitution (load, or write if needed)
- [ ] 2. Specify (what/why)
- [ ] 3. Clarify (at most 3–5 questions)
- [ ] 4. Plan (how) — write plan.md
- [ ] 5. Checklist — write checklists/requirements.md
- [ ] 6. Tasks — write tasks.md
- [ ] 7. Analyze — fix owners, then write analysis.md
- [ ] 8. Stop and report paths
```

Do not skip 2, 4, 6, 7, or 8. Skip 3 only when no high-impact gaps remain. Skip writing a constitution when none is needed.

### 0. Research

Read the repo, existing `specs/`, `AGENTS.md`, and constraints. Detect:

- `.specify/memory/constitution.md` — load it
- existing `specs/<NNN>-*` directories — pick the next number or the directory the user named
- the repo's real stack and directories — the plan must use them

### 1. Constitution

- If `.specify/memory/constitution.md` exists, load it. Do not rewrite it unless the user asked to change principles.
- If it does not exist and the user stated principles or asked for a constitution, write `.specify/memory/constitution.md` from the constitution outline. Create `.specify/memory/` only for that file. Do not scaffold templates, scripts, or CLI hooks.
- If it does not exist and the user stated no principles, skip the file. The plan's Constitution Check says `no constitution`.
- Do not invent principles.

Later phases treat constitution MUST statements as non-negotiable. A conflict is fixed in the spec, plan, or tasks. Change the constitution only when the user asked.

### 2. Specify

Write the what and why. Fill the spec outline. No languages, frameworks, APIs, endpoints, or file paths in `spec.md`.

Required: at least one P1 user story with an independent test and Given/When/Then scenarios; testable `FR-001`… requirements; measurable technology-agnostic `SC-001`… success criteria. Cap `[NEEDS CLARIFICATION]` markers at 3. Prefer a default and list it under Assumptions.

### 3. Clarify

Ask at most 3–5 high-impact questions before the plan (prefer 3). Priority: scope, then security/privacy, then user experience. Drop questions the repo already answers.

Use the agent's structured question tool when it has one. Otherwise ask in the conversation and wait. If the user already said to take defaults and not ask, record Assumptions and continue.

After answers, fold them into the spec. The written `spec.md` must not contain `[NEEDS CLARIFICATION]`. Unanswered low-impact items become Assumptions.

Write `spec.md` after clarify, before the plan.

### 4. Plan

This is Spec Kit `/speckit.plan`. Write `plan.md` from the design outline.

- Use the repo's stack. Do not propose a greenfield stack unless the user asked or the repo is empty.
- Name concrete files and directories that will change.
- Constitution Check: pass/fail against loaded principles, or `no constitution`. A failed gate is either redesigned or recorded under Complexity Tracking with a justification.
- Do not put stack or paths back into `spec.md`.
- Do not write `tasks.md` in this phase.

Write `research.md`, `data-model.md`, `contracts/`, or `quickstart.md` only when the design actually needs them.

### 5. Checklist

Write `checklists/requirements.md` from the checklist outline. This is a requirements-quality gate, not an implementation status.

Evaluate every item against `spec.md`:

- Failures that are not clarifications: patch `spec.md`, then rewrite the checklist. At most 3 iterations.
- Mark a built-in item `[x]` only when the written spec satisfies it. Leave real gaps `[ ]` and list them in the analysis.
- Do not mark implementation tasks complete. Custom checklist items, if the user asked for any, stay `[ ]` until a reviewer confirms them.

### 6. Tasks

Write `tasks.md`. Every task line:

```text
- [ ] T001 [P?] [USn?] Description with exact file path
```

- IDs run `T001`, `T002`, … in execution order
- `[P]` only when the task uses different files and does not depend on an unfinished task
- `[US1]`, `[US2]`, … on user-story tasks only. Setup, Foundational, and Polish have no story label

Phases, in order:

1. Setup
2. Foundational — blocks every user story
3. One phase per user story, priority order, each independently testable. P1 is the MVP
4. Polish

Include test tasks only when the spec or the user asked for tests. Every `FR-nnn` maps to at least one task. File paths match the plan. Leave every task `[ ]`.

### 7. Analyze

Read `spec.md`, `plan.md`, `tasks.md`, the checklist, `data-model.md` if it exists, and the constitution if it exists. Do not implement.

Checks:

- Every `FR-nnn` has at least one task
- Every task traces to a story or to Setup, Foundational, or Polish
- Plan stack and files do not contradict spec behavior
- Success criteria in the spec stay technology-agnostic
- Foundational work is not buried inside a story phase
- `[P]` tasks do not share a file
- Constitution MUST conflicts are critical
- No `[NEEDS CLARIFICATION]` left in `spec.md`
- When `data-model.md` exists, constrained fields are cited by implementing tasks

Severity: **Critical** (would build the wrong thing, or breaks a constitution MUST), **Major** (gap or contradiction), **Minor** (wording or optional coverage).

Fix critical and major findings in the owning file (spec, plan, or tasks), then re-check. Do not write `analysis.md` while a critical finding is still true. Minor findings may remain in the report.

`analysis.md` uses the analysis outline (the same report `/speckit.analyze` prints). Upstream analyze is read-only and does not save a file. This skill saves the report so a later agent can read it, and records fixes already applied under Resolutions.

### 8. Stop

Do not implement. Do not mark tasks `[x]`. Reply with the paths written and this handoff:

```text
Spec Kit files are ready. Implement from tasks.md in a later turn.
Read constitution (if present), spec.md, plan.md, checklists/requirements.md, and analysis.md first.
Unchecked checklist items are a requirements gate — ask before treating them as passed.
```

List each path that was written. Name optional companions only when they exist. Quote any Assumptions the implementer must not silently overturn.

## Common mistakes

| Mistake | Fix |
|---------|-----|
| Using this skill for plan mode | Use `spec-kit`. This skill writes files. |
| Putting the stack in `spec.md` | Move languages, APIs, and paths to `plan.md`. |
| Asking more than 5 clarifications | Cap at 3–5. Default the rest under Assumptions. |
| Leaving `[NEEDS CLARIFICATION]` in `spec.md` | Resolve or convert to an Assumption before writing the file. |
| Writing an empty `research.md` or `contracts/` | Skip optional files with nothing to say. |
| Overwriting a constitution the user did not ask to change | Load it. Write it only when needed or when asked. |
| Implementing after the files exist | Stop. Another agent implements from `tasks.md`. |
| Running `specify init` unasked | Not required. Write only the files in the table. |
| Checking off tasks while writing them | Tasks stay `[ ]`. Checklist `[x]` means the spec meets that quality item. |

## Limitations

- Does not install or wrap `specify-cli`, and does not create git branches.
- Does not implement the feature or update task checkboxes.
- `analysis.md` is the persisted `/speckit.analyze` report. Upstream prints that report and does not write this file.

## Additional resources

- [references/templates.md](references/templates.md) — outlines for each file
- [examples/written-feature.md](examples/written-feature.md) — directory tree from a small feature
- [SOURCE.md](SOURCE.md) — attribution to github/spec-kit
