# Report and transcript

Use these structures exactly.

## mvp-report-[timestamp].html

One self-contained file: inline CSS, dark theme, no scripts, no external fonts, images or links that load anything. Escape every piece of project-derived text (`&`, `<`, `>`, `"`, `'`) before writing it into the page.

Sections, in order:

1. **Header** — project name (the project folder's name), one-sentence what, who, success, stage, date.
2. **Synthesis** — most likely failure, most dangerous failure, hidden assumption, MVP line, chunks, verification, edge, guard, kill signal.
3. **Gap table** — as in Phase 1, with the evidence column.
4. **Failure stories** — one card each: title, story, assumption, warning signs, severity. Mark ship-blockers.
5. **Regression** — each repeat with its fix.
6. **Footer** — the nine guards.

## mvp-transcript-[timestamp].md

```
# MVP transcript — [project] — [date]

## Pre-flight
What: ...
Who: ...
Success: ...
Stage: ...

## Phase 1 — Gap table
[table]

## Phase 2 — Failure stories
[each story, then the checker's lines]

## Phase 3 — Regression
[repeats and fixes; lessons proposed and whether approved]

## Phase 4 — Synthesis
[items 1–9]

## Chunks
- [ ] 1. ...
- [ ] 2. ...
- [ ] 3. ...

## Checkpoints
[each phase and the user's answer]
```

`next` ticks a chunk only after checking it against the files.

## LESSONS.json

A JSON array. Each entry has exactly four strings:

```json
[{"date": "2026-12-18", "mode": "scope-creep", "cause": "Added payments before one paying user", "fix": "Payments are post-MVP until three users ask"}]
```
