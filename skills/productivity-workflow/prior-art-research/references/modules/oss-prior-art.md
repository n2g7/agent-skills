# Module: oss-prior-art

**Default:** on · **Writes:** `docs/research/<slug>/oss-prior-art.md`

## Purpose
Open-source prior art: existing repos and packages that do this or the closest part, and what is worth lifting.

## Skills to load
- `search-first` — its search shortcuts and adopt / extend / build matrix.
- `github` — `gh` CLI repo search and `gh api` reads.

## Procedure
1. Turn the idea into 2–4 query sets with synonyms (category word, feature term, "open source", "self-hosted", known tool names) and try `<X> alternative`.
2. Search GitHub (skip only if `command -v gh` fails or `gh auth status` fails; say which):
   `gh search repos "<query>" --limit 20 --json fullName,description,stargazersCount,license,updatedAt,language`
   Also try `self-hosted <X>` and `topic:` qualifiers.
3. Registries when relevant: `npm search <query> --json`, PyPI, `brew search <query>`.
4. Filter: drop repos with no commits in 6 months (unless one-of-a-kind), no license, or toy size. Keep 2–4 in quick, 5–8 in full.
5. For each kept repo: URL, stars, license, last commit, language/stack, what it does, what is worth lifting. Ledger row + `[S#]`.
6. Write `oss-prior-art.md`:
   - `Queries run: <q1>, <q2>`
   - table: `Repo | License | Stars | Last commit | Stack | What to lift | Evidence`
7. Done when table rows are filled with `[S#]`, or the artifact records the queries run and "no matching repository found — unknown, not absent".

## Rules
- Exact star counts / dates / licences from the live CLI/API output only.
