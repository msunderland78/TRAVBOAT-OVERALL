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
