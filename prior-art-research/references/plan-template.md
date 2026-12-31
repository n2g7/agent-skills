# Plan — prior-art research: <idea>

Run: <YYYY-MM-DD>-<slug> · Mode: quick | full

## Objective
<one sentence: the question this run answers>

## Assumptions & scope
- Idea: <one or two lines>
- Copy means: <feature-level | whole product rebuild>
- Stack: <user stack, or "language-agnostic">
- Out of scope: <anything the user ruled out>

## Modules
| Module | Run? | Skills | Output (`docs/research/<slug>/`) | Gate |
|--------|------|--------|----------------------------------|------|
| landscape | on | competitive-platform-analysis, startup-competitors, deep-research-framework, multi-source-search | landscape.md | — |
| oss-prior-art | on | search-first, github (gh CLI), npm / PyPI / Homebrew | oss-prior-art.md | — |
| teardown-docs | on | web/docs reading, gh api repo reads | teardown-docs.md | — |
| teardown-binary | off | leanrea or reverse-engineer-anything | teardown-binary.md | — |
| blueprint | on | saas-mvp-launcher | blueprint.md | — |
| brief | always | references/brief-template.md | prior-art.md | — |

Turn a module on/off by changing Run?; `brief` cannot be turned off.

## Deliverables
- docs/research/<slug>/prior-art.md
- docs/research/<slug>/evidence-ledger.md
- the artifact of every enabled module

## Evidence bar
- Every factual claim cites a ledger row: URL + exact quote/command output + access date.
- Every claim is tagged seen / inferred / unknown; "unknown" is a valid result, "absent" is not.
- No invented repos, stars, prices or numbers; no numbers from memory.
- Claims without a source do not ship.

## Out of scope
- No code, no scaffolding, no installs, no sign-ups, no purchases, no commits.

## Estimate
- quick: <~number> lookups, <~number> min · full: <~number> lookups, <~number> min

## Open questions for you
- <decisions or data the user should supply>
