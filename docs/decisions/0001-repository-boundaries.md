# ADR 0001 — independent applications and overall integration

- Status: accepted
- Date: 2026-11-29
- Basis: initial project requirements

## Context

The boat consists of six initial applications with independent development and
additional applications expected. Shared host and portal integration need a
single coordinating repository. Gitea mirrors repositories to GitHub.

## Decision

`TRAVBOAT-OVERALL` owns shared infrastructure, portal integration, contracts, and
operations. Each application has its own Git/Gitea repository under `PROJECTS/`.
The overall repository ignores that entire tree; it does not use submodules.
`config/projects.json` records paths and, when known, repository URLs.

`GLOBAL.env` holds local shared tooling variables and credentials. It is ignored.
Only placeholder environment examples are committed. Applications receive only
the settings they need; the global file is not a universal container environment.

Gitea is the authoritative push destination. Per the owner's 2026-12-04
clarification, the owner manages GitHub synchronization, including any configured
Gitea mirror. Agents push only to Gitea; they do not manage the GitHub copy.

## Consequences

Cloning the parent does not fetch applications. Each child requires its own
ignore rules, commits, remote, backups, and synchronization. The parent ignore
does not protect files committed inside a child repository. Integration releases
will need an explicit record of tested child revisions.
