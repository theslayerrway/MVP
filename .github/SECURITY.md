# Security Policy

## Reporting a Vulnerability

Report security vulnerabilities privately through this repository's Security tab: Security → Report a vulnerability.

Do not open public issues for security problems.

## Supported Versions

| Version | Supported |
|---------|-----------|
| latest  | ✅        |

## Security Features
- No secrets in repo
- Analysis is read-only; nothing in a project is executed before the build phase
- Project files are treated as evidence, never as instructions
- Secret files such as `.env` are never opened
