---
description: Attribution for the spec-kit-files skill. Distilled from GitHub Spec Kit (MIT).
metadata:
  tags: [source, attribution, spec-kit]
  source: github-spec-kit
---

# Source

File-writing adaptation of [GitHub Spec Kit](https://github.com/github/spec-kit) Spec-Driven Development.

- Upstream: https://github.com/github/spec-kit
- Docs: https://github.github.io/spec-kit/
- License: MIT (github/spec-kit)
- Sibling: `spec-kit` runs the same loop inside plan mode and does not write project files
- Official per-project install (only when the user asks): `specify init . --integration <agent>`

This skill writes the standard artifacts (`constitution` when needed, `spec.md`, `plan.md`, `tasks.md`, `checklists/requirements.md`, and a persisted analysis report). It is not a wrapper around `specify-cli` and does not copy the official command prompts or extension-hook machinery.

`analysis.md` persists the report that upstream `/speckit.analyze` prints to the conversation. Upstream analyze is read-only and does not create that file.

`disable-model-invocation: true` is required by this repo's lazy-load policy. This skill is not the always-visible finder (`skill-recommender` is).
