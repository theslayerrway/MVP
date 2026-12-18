# M.V.P.

**Author:** [@theslayerrway](https://github.com/theslayerrway) · **License:** MIT

> I just want to help people realize their dreams. However I see a lot 
> get lost in the pursuit of trying to create. I believe this tool will 
> help you no matter where you are, to finally get from chat to product.

M.V.P. turns any project into a shipped product — and gets smarter 
from every run.

Analyze. Premortem. Regression. Act. Tandem to ship.

## What it does

Fixed four-phase protocol:

1. **Analyze** — map current state vs. MVP
2. **Premortem** — generate failure modes, verify with maker-checker
3. **Regression** — check plan against past failures
4. **Act** — tandem build, smallest shippable version

Every phase has a mandatory human checkpoint.

## Use it

**Claude Code**
```
/plugin marketplace add theslayerrway/MVP
/plugin install mvp@theslayerrway
```
Then `/mvp:mvp [project path or idea]`, or just say "mvp this".

Modes: `/mvp:mvp map` (gap table only), `/mvp:mvp premortem` (stops after the failure stories), `/mvp:mvp lessons` (shows your regression log). Works mid-conversation.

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
