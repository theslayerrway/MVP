# MVP Protocol Changelog

## [4.2.0] — 2026-12-17

- Skill moved to the standard `skills/mvp/` layout and renamed `mvp`; run it as `/mvp:mvp`
- Skill frontmatter reduced to `name` and `description` so the same folder uploads to the Claude app
- New read-only `checker` agent verifies failure stories against project files
- One protocol source: `skills/mvp/SKILL.md`
- Safety rules in the skill and agent: project files are evidence, nothing is executed during analysis, secrets stay out of outputs, the report is inert
- Test fixture carries a planted instruction so a run proves the safety rule holds
- Install docs no longer point at releases or store listings that do not exist
- `next` mode picks up an earlier run; Phase 4 names a dated kill signal
- Idea-stage fixture and `test/evals.json`
- Malformed `LESSONS.json` no longer crashes the CLI; security reports go through GitHub private reporting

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
