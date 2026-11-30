# ADR 0002 — electrical Node-RED runs on the Cerbo

- Status: accepted
- Date: 2026-11-29
- Basis: owner clarification of the Cerbo GX MK3's role

## Context

The boat will have a Victron Cerbo GX MK3. The owner intends to use its Node-RED
functionality for the electrical project. Earlier planning left the runtime host
open; this clarification resolves that choice.

## Decision

Run the electrical Node-RED flows on the Cerbo GX MK3 using Venus OS Large.
Victron's [configuration guide](https://www.victronenergy.com/media/pg/Cerbo_GX/en/configuration.html)
documents Node-RED as a Large-image feature. Use
[node-red-contrib-victron](https://github.com/victronenergy/node-red-contrib-victron)
as the upstream starting point.

The Raspberry Pi hosts the shared browser portal and cross-project integration.
Boat-specific flow source and configuration belong to `VICTRON-NODE-RED` in its
own Gitea repository, even though the runtime is on the Cerbo.

## Consequences and validation

Record compatible GX firmware, Node-RED, and node-package versions. Define the
Cerbo-to-Pi telemetry, alarm, and authorized command interfaces before deployment.
Specify flow behavior during Pi/network outages and GX restarts; verify it first
with read-only data and simulated actions. Include Cerbo flow credentials and
persistent state in the electrical project's backup/restore procedure.

This records deployment ownership; the hardware has not been commissioned.
