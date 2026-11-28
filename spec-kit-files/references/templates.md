---
description: File outlines for constitution, spec, plan, tasks, requirements checklist, and analysis.
metadata:
  tags: [spec-kit, templates, outlines]
  source: github-spec-kit
---

# Templates

Write one file per outline. Replace `[brackets]`. Keep heading order. Delete optional sections that do not apply; do not leave "N/A" or empty placeholders.

## Constitution — `.specify/memory/constitution.md`

Write only when the user stated principles or asked for a constitution, and the file is missing or the user asked to update it.

```markdown
# [Project] Constitution

## Core Principles

### [Principle name]

[What the principle protects. Normative lines use MUST or SHOULD.]

## Constraints

- [Constraint the user actually stated]

## Governance

Later spec, plan, and tasks are checked against this file. A conflict is fixed in those artifacts. Amend this file only when the user asks to change principles.
```

## Spec — `specs/<NNN>-<short-name>/spec.md`

Technology-agnostic. No stack, APIs, or file paths.

```markdown
# Feature Specification: [FEATURE NAME]

**Status**: Draft
**Input**: [user description]

## User Scenarios & Testing *(mandatory)*

### User Story 1 - [Title] (Priority: P1)

[Plain-language journey]

**Why this priority**: [value]
**Independent Test**: [how to test this story alone]

**Acceptance Scenarios**:

1. **Given** [state], **When** [action], **Then** [outcome]

### Edge Cases

- [boundary]

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST [capability]

### Key Entities *(if data is involved)*

- **[Entity]**: [meaning and attributes, no schema]

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: [user-facing, measurable, technology-agnostic]

## Assumptions

- [default taken]
```

## Plan — `specs/<NNN>-<short-name>/plan.md`

```markdown
# Implementation Plan: [FEATURE]

**Spec**: specs/<NNN>-<short-name>/spec.md

## Summary

[Primary requirement + technical approach]

## Technical Context

- **Language/Version**:
- **Primary Dependencies**:
- **Storage**:
- **Testing**:
- **Target Platform**:
- **Project Type**:
- **Performance Goals**:
- **Constraints**:
- **Scale/Scope**:

## Constitution Check

[Pass/fail against loaded principles, or "no constitution"]

## Project Structure

[Real directories from the repo]

**Structure Decision**: [why this layout]

## Files to change

- [path] — [why]

## Complexity Tracking

[Only if a principle is violated and justified. Otherwise omit this section.]
```

## Tasks — `specs/<NNN>-<short-name>/tasks.md`

```markdown
# Tasks: [FEATURE NAME]

**Spec**: specs/<NNN>-<short-name>/spec.md
**Plan**: specs/<NNN>-<short-name>/plan.md

## Phase 1: Setup

- [ ] T001 [description + exact path]

## Phase 2: Foundational (blocks all stories)

- [ ] T002 [description + exact path]

**Checkpoint**: foundation ready

## Phase 3: User Story 1 - [Title] (P1 / MVP)

**Independent Test**: [from spec]

- [ ] T003 [US1] [description + exact path]
- [ ] T004 [P] [US1] [description + exact path]

**Checkpoint**: US1 independently testable

## Phase 4: User Story 2 - [Title] (P2)

- [ ] T005 [US2] [description + exact path]

## Phase N: Polish

- [ ] T006 [P] [docs/cleanup/hardening + path]
```

Task line shape: `- [ ] Tnnn [P?] [USn?] Description with exact file path`. Leave every box unchecked.

## Checklist — `specs/<NNN>-<short-name>/checklists/requirements.md`

`[x]` means the spec meets that quality bar. It does not mean code is written.

```markdown
# Requirements checklist: [FEATURE NAME]

**Spec**: specs/<NNN>-<short-name>/spec.md
**Purpose**: Requirements quality before implementation. Not a task list.

## Content quality

- [ ] No implementation details (languages, frameworks, APIs)
- [ ] Focused on user value and business needs
- [ ] Written for non-technical stakeholders
- [ ] All mandatory sections completed

## Requirement completeness

- [ ] No `[NEEDS CLARIFICATION]` markers remain
- [ ] Requirements are testable and unambiguous
- [ ] Success criteria are measurable
- [ ] Success criteria are technology-agnostic
- [ ] All acceptance scenarios are defined
- [ ] Edge cases are identified
- [ ] Scope is clearly bounded
- [ ] Dependencies and assumptions identified

## Feature readiness

- [ ] All functional requirements have clear acceptance criteria
- [ ] User scenarios cover primary flows
- [ ] Feature meets measurable outcomes in Success Criteria
- [ ] No implementation details leak into the specification

## Notes

- [Residual non-blocking gaps, or "none"]
```

## Analysis — `specs/<NNN>-<short-name>/analysis.md`

Same report `/speckit.analyze` prints. Write it only after critical findings are fixed in the owning file.

```markdown
# Specification Analysis Report

**Feature**: specs/<NNN>-<short-name>/
**Constitution**: [path or "none"]

| ID | Category | Severity | Location(s) | Summary | Recommendation |
|----|----------|----------|-------------|---------|----------------|
| — | — | — | — | No remaining findings | — |

## Coverage

| Requirement Key | Has Task? | Task IDs | Notes |
|-----------------|-----------|----------|-------|
| FR-001 | Yes | T003 | |

## Constitution alignment

[Issues, or "none"]

## Unmapped tasks

[Task IDs, or "none"]

## Metrics

- Total requirements:
- Total tasks:
- Coverage % (requirements with at least one task):
- Ambiguity count:
- Duplication count:
- Critical issues count: 0

## Resolutions

[What was fixed in spec.md, plan.md, or tasks.md before this report was written. "None" if the first pass was clean.]

## Next actions

Implement from `tasks.md` in a later turn. Read `spec.md`, `plan.md`, `checklists/requirements.md`, and this report first. Do not start while critical issues count is above 0.
```
