# Cross-project integration conventions

Status: initial design conventions. Transport, implementation libraries, final
schemas, and service endpoints remain to be chosen.

## Ownership map

| Information | Publishing owner | Expected consumers |
| --- | --- | --- |
| Manuals, diagrams, equipment IDs, maintenance references | Documents | Portal, electrical/instrument detail views, future local retrieval tool |
| Position, heading, speed, instrument and autopilot state | NMEA 2000 adapter | Navigation, instruments, alarms, radar alignment where supported |
| Decoded AIS targets | Radio/AIS or a configured NMEA source | Navigation, portal, alarm policies |
| Radar state and visualization | Radar | Radar page and possible chart overlay |
| Electrical measurements and circuit state | Victron / Node-RED on Cerbo GX MK3 | Portal, history, electrical policy engine |
| Alarm transitions | The configured domain alarm owner | Shared alarm view, audit log, explicitly configured response policy |
| Authorized command and outcome | Owning domain controller | Requesting client, audit log, state updates |

Choose one authoritative source or an explicit priority policy when the same
measurement arrives from several sources. Preserve provenance. Avoid forwarding
loops, duplicated AIS targets, conflicting alarm rules, and two controllers
issuing commands to the same circuit.

Electrical automation runs on the Cerbo GX MK3. The Pi integrates its telemetry,
alarms, and authorized command interface into the portal. Define communication
loss behavior and local control ownership as part of that boundary. See
[ADR 0002](decisions/0002-cerbo-node-red-runtime.md).

## Interface expectations

Each application will document its supported ARM64 build or host installation,
startup requirements, device permissions, persistent storage, health checks,
ports, browser embedding strategy, and shutdown/recovery behavior. Register its
stable ID and workspace path in `config/projects.json`.

Prefer a documented API or event interface over direct access to another
application's database or private files. Use a shared equipment identifier to
link measurements, manual pages, diagrams, maintenance records, and alarms.

Evaluate existing marine data models and adapters before standardizing a
custom telemetry format. The example in `contracts/` illustrates the metadata
we need; it is not a selected replacement for an existing standard.

## Telemetry

Every interface needs a version and definitions for identity, timestamps, units,
quality, and missing values. Use UTC timestamps on the wire and convert only for
display. Preserve observation time separately from receipt time. If a device
has no reliable clock, state how the adapter timestamps it and how uncertainty
is represented. Use a monotonic local clock for timeout decisions where possible.

Use canonical units at the integration boundary, with UI conversions for knots,
nautical miles, degrees, and temperature preference. Explicitly distinguish true
and magnetic heading, reference frames, and sensor instances. Never substitute
zero for unavailable data. Define stale thresholds per signal class.

Specify stream subscription filters, maximum rate, ordering, loss/replay behavior,
reconnect snapshots, and backpressure. Continuous telemetry may be coalesced;
alarm transitions and command outcomes must not silently disappear under load.

## Alarms and commands

An alarm definition needs an owner, source, severity, threshold, hysteresis,
debounce time, stale-data behavior, and acknowledgement/clear rules. Acknowledged
does not necessarily mean cleared. Link the alarm to relevant equipment docs.

A command interface needs an operation ID, target, requested action, requesting
identity, issue/expiry time, preconditions, and a result. Define idempotency and
what happens after lost acknowledgement; blindly retrying a physical operation
is not an acceptable default. Desired state and measured state are distinct.

An automatic alarm-to-relay response is an explicit rule owned by the relevant
controller. Define interlocks, a manual override, startup behavior, and the safe
state for that specific circuit. Do not assume that switching every relay off
is safe for every piece of equipment.

## Browser integration

Proposed routes live in the registry; `/api/` and a streaming namespace remain
design choices. Check whether each upstream application supports a URL prefix.
Some may require a separate hostname or a dedicated portal component.

Plan HTTP APIs plus WebSocket or server-sent updates according to need. NGINX
configuration must match the chosen protocol, authentication model, buffering,
and timeouts. Credentials and authorization checks belong on the server; the
frontend must never contain Gitea tokens or device passwords.

Use responsive views, legible night/day themes, visible focus, touch targets,
and keyboard/TV remote navigation. Always display stale/disconnected states.
WAN users may need reduced update rates or disabled high-bandwidth streams.

## Releases and new applications

Version breaking interface changes explicitly and document migration order.
The overall deployment will record tested application commits/image digests;
independent repositories should not automatically deploy their newest commit.

To add an application, create its independent repository, add a registry entry,
define its producers/consumers and storage owner, document ports and permissions,
and add its portal/deployment integration here. Use `templates/project/` as a
starting outline. A new repository must ship its own ignore rules.
