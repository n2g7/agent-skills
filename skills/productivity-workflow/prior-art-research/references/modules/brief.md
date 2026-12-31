# Module: brief

**Default:** always on (cannot be disabled) · **Writes:** `docs/research/<slug>/prior-art.md`

## Purpose
Synthesise all enabled module artifacts + the ledger into the final brief.

## Procedure
1. Copy `references/brief-template.md`; fill the 8 sections from the enabled module artifacts. For a module that was disabled or not run, write "module <name> not run" — do not invent content.
2. Every claim in §2–§6 carries a `[S#]` that exists in `evidence-ledger.md`. `seen` means fetched this run; `inferred` only in §6–§7 with its basis.
3. Clean-room check: hand the draft brief + ledger to a fresh reviewer with no other context (`delegate_task` if available, else a fresh re-read); list claims whose `[S#]` does not prove them; fix (add row / downgrade / cut).
4. Append `Self-audit: claims without a source: 0 · seen <n> · inferred <n> · unknown <n>`; if not 0, fix first.
5. Save `prior-art.md`; reply with path + 5-line summary; stop. No commit unless asked.
