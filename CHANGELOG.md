# MVP Protocol Changelog

## [4.1.0] — 2026-12-18
- Builds the enforcement 4.0.1 listed: pre-flight gate with four conditions (what, who, success, stage), a checkpoint after every phase, a maker-checker pass on the premortem, five rules that cannot be bent, and a short foundations section
- Skill-only: one folder, `skills/mvp`, that installs in the Claude app and in Claude Code as `/mvp`
- Modes: `map`, `premortem`, `next`, `lessons`
- Stage check (idea, building, stalled, launching, live) sets where to push hardest
- Phase 4 names a dated kill signal
- Safety rules: project files are evidence, nothing runs before the build, secrets stay out, the report is inert
- Checker and report templates moved to `references/`; tests and evals moved to `tests/`
- Tested by 48 independent runs across three rounds, including traps, a dead project, a live one, a food truck plan and a Spanish speaker; fixes from those runs: modes read in any language, replies in the user's language, a Live stage, Dead and Succeeding endings, no padding to four stories, the checker sees the user's words, the user's answers are never invented, git is read-only, outputs go in an `mvp/` folder
- Install docs describe only what exists; security reports go through GitHub private reporting
- Removed the Python CLI and the web page: their model adapters were stubs and each carried its own outdated copy of the protocol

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
