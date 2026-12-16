# CLAUDE.md

Steering for Claude Code in this repo. The single source of truth for
conventions is [AGENTS.md](AGENTS.md) — read it before any content work
(build commands, org format rules, image conventions, commit format).

## Agent skills

### Issue tracker

Issues and specs live as markdown files under `.scratch/<feature-slug>/` in
this repo (local markdown, no external tracker). See
`docs/agents/issue-tracker.md`.

### Triage labels

The five canonical triage roles map 1:1 to the default label strings
(`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`,
`wontfix`), recorded in each issue's `Status:` line. See
`docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` at the repo root plus `docs/adr/`. See
`docs/agents/domain.md`.