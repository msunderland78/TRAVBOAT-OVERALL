# ADR 0003 — Signal K integration spans instruments and radar

- Status: accepted scope; deployment details open
- Date: 2026-11-30
- Basis: owner request to include Signal K work in both projects

## Decision

Include Signal K ingestion and data mapping in `NMEA2000-ESP32`, and Signal K
data consumption in `RAYMARINE-RADAR`. Coordinate a shared service through the
overall repository. Use the [Signal K project](https://signalk.org/),
[server repository](https://github.com/SignalK/signalk-server), and
[Exodus Radar](https://github.com/sailingexodus/exodus-radar) as starting references.

## Boundaries and validation

The instruments project owns the ESP32/gateway data path and source mappings.
The radar project owns its consumer integration and display behavior. The
overall project owns deployment coordination and shared service configuration.
Runtime placement, adapter/plugin versions, transport, and access settings remain
open. This decision does not move electrical Node-RED off the Cerbo GX MK3.

Prove an input reaching Signal K and the radar view with consistent units,
timestamps, and source identity. Exercise missing/stale inputs and reconnection.
Coordinate AIS source priority with the radio project. Keep radar imagery and
control on their existing radar interfaces. No service is installed by this ADR.
