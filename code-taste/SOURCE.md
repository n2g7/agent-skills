# Source

Authored for this library — no upstream import.

- Based on the "taste" pipeline described in the Command Code `taste-1` teardown (npm `command-code@1.58.0`): `git show` over up to 200 commits → diff hunks + 8 style guidelines → an ordinary model call → `taste.md` → spliced back into the system prompt.
- This version writes an agent-neutral project context file (`.hermes.md` / `AGENTS.md` / `CLAUDE.md`) instead of `.commandcode/taste/taste.md`, and adds a secret gate on the history path that the original didn't apply.
- It makes no claim of being a model or having reinforcement learning; it is a generated markdown block.
- Related skills: `inherit-legacy-style`, `agents-generator`, `agent-instructions`.
- License: MIT (this library).
