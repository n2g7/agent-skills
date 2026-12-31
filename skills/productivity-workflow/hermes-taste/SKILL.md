---
disable-model-invocation: true
name: hermes-taste
description: Learn this Hermes agent's own behaviour taste from its whole session tree: walk every thread and branch in state.db, read the user's corrections and preferences in them, and write a confidence-scored taste block into the profile's SOUL.md. Use when the user asks for "/hermes-taste", "learn your taste", "update your taste block", "what is your taste", or wants the agent to learn its personal style and working preferences.
category: productivity
risk: safe
source: self
date_added: "2026-12-31"
catalog_category: "Productivity & Workflow"
---

# Hermes taste (this agent only)

Mine this Hermes agent's own session history for the user's corrections and preferences, and write them as a small taste block into **this profile's** `SOUL.md`. Profile-private: never read another profile's `state.db`.

Taste is a separate layer from rules (standing rules / brief) and skills (procedures). Write taste here; do not duplicate rules.

## When to use

- The user says `/hermes-taste`, "learn your taste", "update your taste block", "what is your taste", "remember how I like you to reply", or reviews how this agent talks to them.
- Not for repo coding conventions (use `code-taste`), or preferences that should apply to every agent (use `shared-taste`).

## Inputs

Resolve the profile dir from `$HERMES_HOME` (every profile session sets it; fall back to `~/.hermes` for the default profile).

| Source | What |
|---|---|
| `$HERMES_HOME/state.db` | Every session in this profile: `sessions` (`id`, `parent_session_id`, `title`, `started_at`, `archived`, `hidden`, `message_count`) and `messages` (`id`, `session_id`, `role`, `content`, `timestamp`) |
| `$HERMES_HOME/memories/USER.md` and `MEMORY.md` | What the user has already stated about preferences |
| `$HERMES_HOME/SOUL.md` | Current identity, brief, rules and any existing taste block |

Walk the **whole session tree**, not just the current chat: root sessions plus every child via `parent_session_id`, branch/sub-thread descendants, archived and hidden sessions.

## Step 1 — Scan the session tree

Run the bundled scanner (read-only; writes the candidate list to the profile):

```bash
python3 <skill-dir>/scripts/scan_history.py --db "$HERMES_HOME/state.db" --out "$HERMES_HOME/taste/candidates.md"
```

It prints/writes every session in the tree, then user messages that look like corrections or preference statements (truncated excerpts with session/message ids). If it cannot find `state.db`, stop and report instead of guessing.

You may also read `memories/USER.md` and `MEMORY.md` for explicit preference statements; treat those as high confidence.

## Step 2 — Extract taste rules

From the candidate excerpts (and the memories), write only rules with recurring evidence or an explicit user statement:

- Format: one line per rule — the rule, then `[confidence 0.0–1.0]` and a short evidence suffix ("3 corrections, 2 sessions"; use short session ids or message ids).
- ≤ 12 rules, ≤ 1,200 characters for the whole block. Prefer specifics: "Reply with the result first, then one line of detail — [0.85] 3 corrections".
- Group under only the headings that have content: `### Communication`, `### Formatting`, `### Workflow`.
- A single one-off comment is not a rule. If fewer than 3 usable signals survive, say "too little evidence" and write nothing.
- Never include facts about the user, names, emails, secrets, or long content quotes. Rules only: "Do not ask before read-only checks — [0.8] 2 corrections".
- If a block already exists, keep stable entries unless evidence changed; update or drop stale ones.

## Step 3 — Write the block (only after showing it)

Target: `$HERMES_HOME/SOUL.md` (this profile's own file). Insert or replace exactly one block:

```markdown
<!-- BEGIN agent taste (managed by hermes-taste; edit via /hermes-taste) -->
### Communication
- <rule> — [0.8] <evidence>
<!-- END agent taste -->
```

Rules:

- Exactly one begin and one end marker; never touch text outside them (including the `BEGIN shared rules` block and the brief).
- Append at end of the file with a blank line before it if no block exists; replace the block if one exists.
- Show the proposed block (the exact text) to the user first and wait for "apply" or "go" before editing `SOUL.md`.

## Step 4 — Report and share option

- Print the `SOUL.md` path and the applied block.
- Verify one begin and one end marker: `grep -c '<!-- BEGIN agent taste' "$HERMES_HOME/SOUL.md"` → `1`.
- If a rule looks like it applies to every agent (not just this one), ask whether to add it via `shared-taste`. Do not edit `~/.hermes/shared/TASTE.md` yourself.

## Never

- Never read another profile's `state.db` or memories.
- Never touch `STANDING_RULES.md`, `TASTE.md`, or another profile's `SOUL.md`.
- Never store secrets, emails, names, account numbers, or user facts.
