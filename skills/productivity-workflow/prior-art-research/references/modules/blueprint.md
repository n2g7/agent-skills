# Module: blueprint

**Default:** on · **Writes:** `docs/research/<slug>/blueprint.md`

## Purpose
Turn the enabled module outputs into a rebuild blueprint for the user's stack.

## Inputs
`landscape.md`, `oss-prior-art.md`, `teardown-docs.md`, `teardown-binary.md` when present; `evidence-ledger.md`; the stack and copy scope from the approved plan.

## Skills to load
- `saas-mvp-launcher` — MVP-cut and stack-plan headings; use its SaaS defaults only when the idea is a SaaS.
- `validate-idea` or `idea-autopsy` — only when the user explicitly asks whether the idea is worth doing.

## Procedure
1. Build a feature matrix from the module tables: competitors × features, note gaps.
2. Write `blueprint.md`: Feature matrix & gaps | MVP cut (now) | Later | Skip | Stack mapping | Data model | Services | Effort (days/weeks, tagged `inferred`).
3. Each fact gets `[S#]`; name which modules were enabled and which were skipped.
4. No source modules enabled: say so in the artifact and base the blueprint only on the idea + stated assumptions, all tagged `inferred`.

## Prohibited
No code, scaffolding, installs, sign-ups, purchases.
