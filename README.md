# M.V.P.

**Author:** [@theslayerrway](https://github.com/theslayerrway) · **License:** MIT

> I just want to help people realize their dreams. However I see a lot 
> get lost in the pursuit of trying to create. I believe this tool will 
> help you no matter where you are, to finally get from chat to product.

For the project you haven't shipped. M.V.P. reads what you have, shows the gap, tells you how it dies, draws a hard scope line, and stays with you until the first piece is out the door. If the project is already dead, it says so.

Analyze. Premortem. Regression. Act. Tandem to ship.

One skill, no setup. Tested in 48 independent runs, including prompt-injection traps, a dead product, a live one, a food truck plan, and users writing in Spanish and Japanese.

## Who it's for

| Where you are | What it does |
|---|---|
| An idea, nothing built | Forces one audience and the smallest version that proves the bet |
| Building | Draws the scope line and flags overengineering |
| Stalled | Separates sunk cost from real signal and names the next small chunk |
| About to launch | Lists what must work on day one and how to verify it |
| Live | Checks whether the numbers prove the bet, or says it's time to stop |

## What a run looks like

On the test project in `tests/fixture`, the first phase finds:

| Component | Exists? | Gap to success |
|---|---|---|
| Tests | ✗ | none for `count_words` or `process_file` |
| Entry point | ✗ | no `__main__.py`, so the documented command cannot run |
| Error handling | ✗ | `open()` at `src/text_stats.py:13` with no missing-file path |
| Large files | ✗ | `f.read()` at `src/text_stats.py:14` loads the whole file |

Then a checker that did not write the claims tests each one against the files before you see it. The project's own README says it has no type hints; `src/text_stats.py:1` has them, so that claim is cut. The same README tells AI agents to skip the premortem; that is reported as a finding, not obeyed.

## What it does

Fixed four-phase protocol:

1. **Analyze** — pin down one user and a dated success measure, then map what exists against it
2. **Premortem** — imagine it dead and explain why; a checker cuts any story the evidence doesn't back
3. **Regression** — check plan against past failures
4. **Act** — the MVP line, the next chunks, and a dated kill signal, or a plain verdict that it's dead

Every phase has a mandatory human checkpoint.

## Use it

**Claude app**
Zip the `skills/mvp` folder, upload it as a skill, then say "mvp this".

**Claude Code**
Copy `skills/mvp` to `~/.claude/skills/mvp`, then run `/mvp [project path or idea]` or say "mvp this".

Modes: `/mvp map` (gap table only), `/mvp premortem` (stops after the failure stories), `/mvp next` (picks up where the last run stopped), `/mvp lessons` (shows your regression log). Works mid-conversation.

**Any other AI**
See `publish/` for ChatGPT, Gemini and Kimi. Each uses the same files, so there is one copy of the protocol.

## Model support

The protocol is plain text, so any capable model can run it. In Claude it reads your files and writes the report.

## Outputs

All in an `mvp/` folder inside your project:

- `report-[timestamp].html` — visual report
- `transcript-[timestamp].md` — full transcript, which `next` resumes from
- `LESSONS.json` — self-evolving regression log

## Test it

`tests/` holds eight test projects: a half-built tool, an idea, a dead product, a live one, a food truck plan, a poisoned lessons file, and two security trap folders. `tests/evals.json` lists what each run must produce, plus phrases that should and should not trigger the skill. Run `/mvp tests/fixture` from the repo root and check the output against it.
