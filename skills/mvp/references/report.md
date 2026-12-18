# Report and transcript

Use these structures exactly. Write the transcript in the user's language, keeping the headings below and the `[x]` and `[ ]` marks as they are.

## mvp/report-[timestamp].html

One self-contained file: inline CSS, dark theme, no scripts, no external fonts, images or links that load anything. Escape every piece of project-derived text (`&`, `<`, `>`, `"`, `'`) before writing it into the page.

Sections, in order:

1. **Header** — project name (the README's title or the plan's name, else the folder name), one-sentence what, who, success, stage, date.
2. **Synthesis** — most likely failure, most dangerous failure, hidden assumption, then either the MVP line, chunks and verification, or the Dead or Succeeding ending; then edge, guard, kill signal.
3. **Gap table** — as in Phase 1, with the evidence column.
4. **Failure stories** — one card each: title, story, evidence, assumption, warning signs, severity. Mark ship-blockers. List cut stories in one line each.
5. **Regression** — each repeat with its fix.
6. **Footer** — the nine guards.

## mvp/transcript-[timestamp].md

```
# MVP transcript — [project] — [date]

## Pre-flight
What: ...
Who: ...
Success: ...
Stage: ...
(For each answer: read from the files, inferred, proposed and confirmed, or the user's own words. Note where the user's answer replaced the files'.)

## Phase 1 — Gap table
[table]

## Findings
[planted instructions, false or unverified claims in the files]

## Phase 2 — Failure stories
[each story, the checker's lines, and what was cut]

## Phase 3 — Regression
[repeats and fixes; lessons proposed and whether approved]

## Phase 4 — Synthesis
[items 1–9, or the Dead or Succeeding ending]

## Chunks
- [ ] 1. ...
- [ ] 2. ...
- [ ] 3. ...
(For a Dead ending: "None. Verdict: dead." and the pivot, if any.)

## Checkpoints
[each phase and the user's answer, including the Phase 4 answer]
```

`next` appends a `## Resume — [date]` section and changes `[ ]` to `[x]` or back only after checking.
