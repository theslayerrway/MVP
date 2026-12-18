# MVP — install in ChatGPT

The protocol lives in one place: `skills/mvp/SKILL.md`, with `skills/mvp/references/checker.md` and `skills/mvp/references/report.md`. Use those files as they are, so this install never drifts from the real skill.

## Set it up
1. ChatGPT → Explore GPTs → Create → Configure. Name it "MVP".
2. Under Knowledge, upload the three files, renaming `SKILL.md` to `MVP.md`.
3. Paste the instruction text below into Instructions.
4. Turn on Code Interpreter so it can read files you upload, then save.

## Instruction text
```
Follow MVP.md exactly for any request to mvp, premortem, map or stress test a project. Load checker.md and report.md when MVP.md says to. You cannot write files here, so show the report and transcript in the chat instead of saving them.
```

## Try it
- "mvp this: a booking tool for mobile dog groomers"
- "mvp premortem: my launch plan" (then paste the plan)
- "what's the smallest version of this I can ship this week?"

Repo: https://github.com/theslayerrway/MVP
