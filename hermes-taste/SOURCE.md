# Source

Authored for this library — no upstream import.

- Personalised companion to `code-taste`: that one mines a repo's git history; this one mines a Hermes profile's own session tree (root sessions + branches via `parent_session_id`).
- Reads only the profile's `state.db`, `memories/USER.md`, `memories/MEMORY.md`, and `SOUL.md`; writes one managed block in its own `SOUL.md`.
- Makes no claim of being a model or having reinforcement learning; it is a generated markdown block, refreshed on demand.
- Related skills: `code-taste`, `shared-taste`, `hermes-agent`.
- License: MIT (this library).
