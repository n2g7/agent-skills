---
disable-model-invocation: true
name: shared-taste
description: Read, add, prune or sync the shared Hermes taste file that every agent uses: maintain ~/.hermes/shared/TASTE.md, dedupe entries and run sync_rules.py so all profiles pick them up. Use when the user asks for "/shared-taste", "add this to shared taste", "what is in shared taste", "update shared taste", or wants a preference shared by all agents.
category: productivity
risk: safe
source: self
date_added: "2026-12-31"
catalog_category: "Productivity & Workflow"
---

# Shared taste (all Hermes agents)

Maintain the shared taste pool at `~/.hermes/shared/TASTE.md`. Every Hermes profile reads it through the shared block that `~/.hermes/shared/sync_rules.py` writes into `SOUL.md` — the same block that carries `STANDING_RULES.md`. Taste is a separate layer from standing rules and skills: only behavioural preferences learned from the user's corrections go here.

## When to use

- `/shared-taste`, "add this to shared taste", "what is in shared taste", "update shared taste", "prune shared taste".
- A correction or preference clearly applies to all agents (tone, reply length, formatting, do/don't habits).
- Not for: one agent's private taste (`hermes-taste`), repo coding conventions (`code-taste`), hard rules (`STANDING_RULES.md`), or procedures (skills).

## Files

| Path | Role |
|---|---|
| `~/.hermes/shared/TASTE.md` | **Source of truth** — edit this file |
| `~/.hermes/shared/sync_rules.py` | Injects `STANDING_RULES.md` + `TASTE.md` + `extras/<profile>.md` into every profile's `SOUL.md` (managed block; do not edit `SOUL.md` by hand) |
| `~/.hermes/shared/STANDING_RULES.md` | Hard rules — do not touch from this skill |

## Entry format

One line per taste, under a heading that already exists (`### Communication`, `### Formatting`, `### Workflow`; add a heading only if none fits):

```markdown
- Use plain sentences instead of tables for one-line answers. — added by personal-projects-bot, 2026-12-31; evidence: "no tables for one-liners" (session 12ab34)
```

Rules: ≤ 140 characters for the preference, state the preference (not the event), keep the attribution + date + short evidence, no quotes longer than a few words. Never include names, emails, secrets or facts about the user.

## Modes

1. `list` — read and show `TASTE.md` entries grouped by heading with who added them. If empty, say so.
2. `add` — require an explicit user correction or request. Check `TASTE.md` for duplicates first: if the same preference exists, say so and add nothing; if it contradicts an existing entry, do not edit — show both and let the user decide. Otherwise append one entry, run the sync, verify.
3. `prune` — show stale, duplicate or contradictory entries and the proposed removals; only edit after the user confirms. Never prune entries added today.
4. `sync` — run the sync and report the drift check.

## Add flow (the common case)

```bash
python3 ~/.hermes/shared/sync_rules.py --check     # before: expect "0 file(s) out of date"
```

1. Edit `~/.hermes/shared/TASTE.md` (append the entry under its heading).
2. Run `python3 ~/.hermes/shared/sync_rules.py`. Expected: `updated <name>` lines ending `12 file(s) updated` (1 default + profile count).
3. Re-check: `python3 ~/.hermes/shared/sync_rules.py --check` → `0 file(s) out of date`.
4. Verify one profile: `grep -n "Shared taste" ~/.hermes/profiles/personal-projects-bot/SOUL.md` → shows the heading; `grep -c "<a few words of the entry>" ~/.hermes/profiles/personal-projects-bot/SOUL.md` → `1`.
5. Report the entry, the file path, and that every profile was synced.

## Never

- Never edit `SOUL.md` or `STANDING_RULES.md` directly from this skill.
- Never add without a real user correction; no invented preferences.
- Never put private facts, secrets, names or emails in `TASTE.md`.
- Never touch another agent's private taste block.
