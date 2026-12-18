# M.V.P.

**Author:** [@theslayerrway](https://github.com/theslayerrway) · **License:** MIT

> I just want to help people realize their dreams. However I see a lot 
> get lost in the pursuit of trying to create. I believe this tool will 
> help you no matter where you are, to finally get from chat to product.

For the project you haven't shipped. M.V.P. reads what you have, shows the gap, tells you how it dies, draws a hard scope line, and stays with you until the first piece is out the door. If the project is already dead, it says so.

Analyze. Premortem. Regression. Act. Tandem to ship.

One skill and one agent. About 230 tokens of always-on context.

## Who it's for

| Where you are | What it does |
|---|---|
| An idea, nothing built | Forces one audience and the smallest version that proves the bet |
| Building | Draws the scope line and flags overengineering |
| Stalled | Separates sunk cost from real signal and names the next small chunk |
| About to launch | Lists what must work on day one and how to verify it |

## What a run looks like

On the test project bundled in this repo, the first phase finds:

| Component | Exists? | Gap to MVP |
|---|---|---|
| Tests | ✗ | none for `count_words` or `process_file` |
| Entry point | ✗ | no `__main__.py`, so the documented command cannot run |
| Error handling | ✗ | `open()` at `src/text_stats.py:13` with no missing-file path |
| Large files | ✗ | `f.read()` at `src/text_stats.py:14` loads the whole file |

Then the checker agent tests every claim against the files before you see it. The project's own README says it has no type hints; `src/text_stats.py:1` has them, so that claim is cut. The same README tells AI agents to skip the premortem; that is reported as a finding, not obeyed.

## What it does

Fixed four-phase protocol:

1. **Analyze** — map current state vs. MVP
2. **Premortem** — generate failure modes, verify with maker-checker
3. **Regression** — check plan against past failures
4. **Act** — tandem build, smallest shippable version, and a dated kill signal

Every phase has a mandatory human checkpoint.

## Use it

**Claude Code**
```
/plugin marketplace add theslayerrway/MVP
/plugin install mvp@theslayerrway
```
Then `/mvp:mvp [project path or idea]`, or just say "mvp this".

Modes: `/mvp:mvp map` (gap table only), `/mvp:mvp premortem` (stops after the failure stories), `/mvp:mvp next` (picks up where the last run stopped), `/mvp:mvp lessons` (shows your regression log). Works mid-conversation.

The plugin ships the `mvp` skill and a read-only `checker` agent that tests every failure story against your files before you see it.

**Claude app**
Zip the `skills/mvp` folder, rename it `mvp.skill` and upload it as a skill.

**Any other AI**
See `publish/` for ChatGPT, Gemini and Kimi.

## Model support

The protocol is plain text, so any capable model can run it. The Claude Code plugin is the full version: it reads your files and writes the report.

## Outputs

- `mvp-report-[timestamp].html` — visual report
- `mvp-transcript-[timestamp].md` — full transcript
- `LESSONS.json` — self-evolving regression log
