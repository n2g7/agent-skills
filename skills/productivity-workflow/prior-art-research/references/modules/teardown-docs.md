# Module: teardown-docs

**Default:** on · **Writes:** `docs/research/<slug>/teardown-docs.md`

## Purpose
Teardown using only public docs and pages. No binary inspection, no REA binary rows.

## Skills to load
- Web fetch / browser for sites, pricing pages, API docs, changelogs.
- `gh api repos/<owner>/<repo>/contents/<path>?ref=<branch>` (or raw URLs) for public repo files.
- `leanrea` only for its website/public-JS-bundle guidance if needed — never binary targets.

## Procedure
1. Pick 1–2 public examples from the enabled modules (quick: 1; full: 2–3).
2. For each record: stack (from docs / README / package.json), architecture, data model, auth/payments, third-party services, copy/avoid.
3. Every claim gets ledger row `[S#]`, tagged `seen` (fetched doc/page) or `inferred` (with basis). `unknown` allowed.
4. Write `teardown-docs.md`:
   `### <name>` then lines for Stack / Architecture / Data model / Auth / payments / Third-party services / Copy / avoid.
5. Done when each chosen example has an entry or `unknown` with a reason (and the URL attempted).

## Rules
- Public docs/pages only; respect terms; no sign-ups or purchases. Do not claim observed runtime behaviour from reading docs — mark it `inferred`.
