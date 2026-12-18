# MVP

MVP is a methodology that takes a project from idea to a shipped minimum viable product. It runs a fixed protocol — analyze, premortem, regression, act — and checks every plan against a log of known failures before acting.

Install it where you already work.

## Install

| Platform | Command / action |
|----------|------------------|
| Claude Code | `/plugin marketplace add theslayerrway/MVP` then `/plugin install mvp@theslayerrway` |
| Claude Desktop | build `mvp.dxt` with `claude-dxt.md`, double-click |
| Claude app | zip `skills/mvp`, rename it `mvp.skill`, upload as a skill |
| ChatGPT | paste `chatgpt-gpt.md` into a new GPT |
| Gemini | paste `gemini-gem.md` into a new Gem |
| Kimi | paste `kimi-assistant.md` into a new assistant |

Each file in this folder is a ready-to-use install for one platform. Pick yours, follow the steps.

## Why model-agnostic

The protocol is plain text. The same instructions drop into any frontend AI. No lock-in.

## Files

- `chatgpt-gpt.md` — custom GPT
- `claude-plugin.md` — Claude Code marketplace
- `claude-dxt.md` — Claude Desktop extension
- `gemini-gem.md` — Gemini Gem
- `kimi-assistant.md` — Kimi assistant

Author: theslayerrway
License: MIT. Name "MVP" and "Tier0" are trademarks — see NOTICE.
Repo: https://github.com/theslayerrway/MVP
