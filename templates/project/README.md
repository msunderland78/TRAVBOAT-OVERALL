# Application name

Status: planned. Replace this outline when initializing an independent
application repository under `PROJECTS/`.

## Purpose and boundaries

Describe the boat capability, owning hardware, and what the overall integration
repository provides. Name this application's registry ID and actual Gitea URL.

## Hardware and dependencies

Record hardware models, firmware, interfaces, ARM64/Ubuntu compatibility, upstream
software and licenses, chart/document restrictions, and measured resource needs.

## Development and deployment

Document prerequisites, install/build/run commands, configuration templates,
device permissions, ports, persistence, health checks, and version pinning.
Keep real credentials in ignored files. Do not import the entire `GLOBAL.env`
into the application or a frontend build.

## Integration

Describe produced/consumed data, API/stream contracts, timestamps/units/freshness,
source ownership, browser integration, and links to the overall contracts.
Separate telemetry, alarms, and commands. Specify physical control behavior only
when the hardware and interlocks have been established.

## Verification and operations

Include a replay/simulation path, focused tests, hardware acceptance evidence,
startup/failure behavior, backup/restore, and upgrade/rollback instructions.

## Git and private data

This directory is a separate repository. The parent's `PROJECTS/` ignore does
not protect commits made here. Review this repository's own ignore rules before
adding secrets, captures, source manuals, chart data, or runtime volumes.

Copy and customize the accompanying `AGENTS.md`. Codex-generated commits use
`CODEX <noreply@openai.com>` as author and committer, plus the
`AI-Generated-By: OpenAI Codex` trailer and
`Co-authored-by: Matthew Sunderland <210285349+msunderland78@users.noreply.github.com>`.
This shared attribution applies to all TRAVBOAT sub-projects. From this child
repository, invoke the parent helper as `bash ../../scripts/commit-ai.sh -m "Message"`.
Provide an equivalent helper if this repository is used outside that workspace.
