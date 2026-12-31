# Module: teardown-binary

**Default:** off · **Writes:** `docs/research/<slug>/teardown-binary.md`

## Purpose
Teardown of shipped artifacts (desktop / mobile / Electron / binary) with REA tooling. Off by default because it is slow and needs extra tooling.

## Skills to load
- `leanrea` first (fast plain CLI tools, no MCP); `reverse-engineer-anything` when deeper work is justified.
- `gh api` or a temp clone for open-source repos when a repo is the target instead.

## Procedure
1. Follow `leanrea`'s rules: work on a copy, route by `file` and magic bytes, batch probes into one shell call, search extracted trees with `rg -uu`, mark claims `seen` vs `inferred`.
2. Pick 1–2 public artifacts (quick: 1; full: 2–3). None obtainable → record `unknown` and why; do not guess.
3. Record: stack, architecture, data model, auth/payments, third-party services, copy/avoid, with file:offset or URL evidence.
4. Ledger rows + `[S#]`.
5. Write `teardown-binary.md` with the same per-example layout as `teardown-docs.md`.
6. Done when each artifact is filled or `unknown` with reason, or the module reports the tooling is missing.

## Limits
Public artifacts only; respect licences and terms; no DRM bypass, no account creation, no purchases; no execution of untrusted binaries beyond standard static inspection.
