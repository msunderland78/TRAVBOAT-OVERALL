# Shared browser portal

This directory will own the overall portal shell, shared navigation, connection
state, alarm view, and integration with the six application pages. Application
implementations remain in their independent repositories.

Current integration choices include Signal K for instrument/radar boat data,
Exodus Radar's browser interface, and electrical Node-RED running on the Cerbo
GX MK3. The portal's connection to those services is future work; see the
[project scopes](../docs/projects.md) and [integration plan](../docs/integration.md).

No frontend framework or build system has been selected. Initial requirements:

- Responsive PC, tablet, phone, and TV browser views with touch, keyboard, and
  directional remote navigation; visible focus and readable day/night themes.
- Initial snapshots and frequent incremental updates, bounded rendering work,
  reconnect behavior, and clear source freshness/disconnection indicators.
- Offline onboard assets and local authentication behavior; bandwidth-aware WAN
  access with explicit viewer/operator/admin permissions.
- Reusable equipment/document links, alarm state, and service health components.
- Server-mediated hardware commands with permission and state checks.

Proposed routes are recorded in `config/projects.json`. A native chart program,
radar renderer, audio stream, and document interface may each need a different
integration approach. Do not promise iframe embedding without testing it.
