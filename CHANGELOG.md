# MVP Protocol Changelog

## [4.1.0] — 2026-11-28
- Installs as a Claude Code plugin: `/plugin install mvp@theslayerrway`
- Runs as `/mvp:run`, with `map`, `premortem` and `lessons` modes
- Stage check (idea, building, stalled, launching) sets where to push hardest
- Stops after every phase for the user's answer
- Checker pass on premortem stories; lessons saved only after approval
- One protocol source: `skill/SKILL.md`
- Docs match what ships

## [4.0.1] — 2026-07-25
- Add pre-flight gate with four mandatory conditions
- Add phase verify gates after every phase with mandatory human sign-off
- Add maker-checker rule to Phase 2 premortem
- Add anti-circumvention rules (5 non-negotiable)
- Add conceptual foundations section
- Upgrade all enforcement language to MUST / STOP / WAIT / RE-RUN

## [4.0.0] — 2026-07-20
- Initial public release
- Four-phase protocol: Analyze → Premortem → Regression → Act
- Self-evolving regression log (LESSONS.json)
- Model-agnostic HTML fallback
