---
description: Example of the files spec-kit-files writes for a small feature. Not a full spec.
metadata:
  tags: [spec-kit, example]
  source: community
---

# Example: files on disk

User: "Use spec-kit-files. Add saved dashboard views so a signed-in user can save the current filter set and reopen it later. Views are private to that user."

The project already uses its own stack. There is no `.specify/` directory and no `specs/` yet. The user stated no extra principles.

## What gets written

```text
specs/001-saved-dashboard-views/
├── spec.md
├── plan.md
├── tasks.md
├── checklists/
│   └── requirements.md
└── analysis.md
```

No constitution file: the user stated no principles. No `research.md` or `contracts/` unless the plan phase actually needs them.

`spec.md` states the P1 story (save a private named view and restore it), `FR-001` / `FR-002`, and a technology-agnostic `SC-001` (save and restore in under 30 seconds). It does not name the language, database, or paths.

`plan.md` names the repo's real stack and the files to change. `tasks.md` uses `T001`… with `[US1]` on story tasks and leaves every box unchecked. `checklists/requirements.md` checks the spec quality items the spec satisfies. `analysis.md` records coverage and `Critical issues count: 0`.

## Handoff

```text
Spec Kit files are ready. Implement from tasks.md in a later turn.
- specs/001-saved-dashboard-views/spec.md
- specs/001-saved-dashboard-views/plan.md
- specs/001-saved-dashboard-views/tasks.md
- specs/001-saved-dashboard-views/checklists/requirements.md
- specs/001-saved-dashboard-views/analysis.md
Assumption: views are private to the signed-in user.
```

The skill stops there. It does not add the feature.
