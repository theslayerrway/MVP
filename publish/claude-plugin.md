# MVP — install in Claude Code

How YOU get MVP in your Claude Code (real plugin marketplace):

## Install (one command)
/plugin marketplace add theslayerrway/MVP
/plugin install mvp@theslayerrway

That's it — the mvp skill is now available in your Claude Code sessions.
Run it with `/mvp:mvp [project path or idea]`, or say `mvp this: [your idea]`.

## What installs
- `mvp` skill — the analyze → premortem → regression → act protocol
- `checker` agent — read-only, tests each failure story against your files
- Runs model-agnostic; reads your project files, infers the rest

## Claude Desktop (one-click)
If you're on Claude Desktop, grab the .dxt from the repo releases and double-click it.
See `claude-dxt.md` for the manifest.

## Claude app
Zip the `skills/mvp` folder, rename it `mvp.skill` and upload it as a skill. It is the same folder the plugin uses.

Repo: https://github.com/theslayerrway/MVP
