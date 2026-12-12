# Cross-project integration conventions

Status: initial design conventions. Signal K is selected for shared marine
telemetry between the NMEA 2000 and radar projects. Adapter transports,
implementation versions, other domain contracts, and endpoints remain to be chosen.

## Ownership map

| Information | Publishing owner | Expected consumers |
| --- | --- | --- |
| Manuals, diagrams, equipment IDs, maintenance references | Documents | Portal, electrical/instrument detail views, future local retrieval tool |
| Position, heading, speed, instrument and autopilot state | NMEA 2000 adapter through Signal K | Navigation, instruments, alarms, radar alignment where supported |
| Decoded AIS targets | Radio/AIS hardware or a configured NMEA/SDR source | Navigation, radar overlays, portal, alarm policies |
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

`NMEA2000-ESP32` owns firmware and CAN/RS485/digital-input/digital-output interfaces
for the specified Waveshare ESP32-S3-POE-ETH-8DI-8DO. If Cerbo Node-RED uses these
outputs, define one command owner per circuit and the interface between the two
projects. Record startup, watchdog, communications-loss, and feedback behavior
before enabling physical outputs; circuit assignments remain open.

## NAVTEX and HF Weather Fax ownership

The SDR child now includes NAVTEX text and HF radiofacsimile charts in its scope.
It owns future acquisition/decoding, raw evidence, bulletin/image provenance and
bounded storage. The two new pages are disabled placeholders in source, not deployed;
radio configuration is deferred. Local viewing and future offline replay remain
within the child; no parent endpoint or service is required for these pages.
NAVTEX messages do not automatically become shared alarms, and fax charts are not
sent to navigation by default. Any future consumer must agree transport, source,
issue/valid/reception time, freshness and duplicate policy in a separate task.
One V3 remains shared with VHF/AIS; opening either page must not retune it.

## Signal K responsibilities

Signal K integration is shared work across `NMEA2000-ESP32` and
`RAYMARINE-RADAR`, as recorded in
[ADR 0003](decisions/0003-shared-signal-k-integration.md).

| Owner | Work |
| --- | --- |
| NMEA2000-ESP32 | ESP32/gateway ingestion, decoding and data mapping, source identities, units, timestamps, and replay fixtures. |
| RAYMARINE-RADAR | Connect Exodus Radar to Signal K, consume boat/target data, validate display references, and handle missing/stale inputs. |
| SD-RADIO-AIS | Integrate the specified Digital Yacht AIS hardware feed and coordinate source priority against NMEA/SDR duplicates. |
| Overall repository | Coordinate the shared service deployment, endpoint/access configuration, health, persistence/backups, and cross-project acceptance checks. |

Use one agreed Signal K service for the initial integration. Its runtime host,
deployment mode, versions/plugins, and client access settings remain open.
Coordinate any existing GX Signal K service with this plan before deploying an
additional instance. Node-RED's accepted Cerbo placement is unchanged.

Acceptance covers a known NMEA/ESP32 input reaching Signal K and then the radar
view with correct units, source, and age, followed by source loss and reconnection.
AIS may come from the configured NMEA or radio source; define source priority and
avoid duplicates. Raw radar spokes and radar control stay on their own interfaces.

The specified Digital Yacht AIS hardware adds a dedicated data source to this
plan. Confirm its exact model and connection path before configuring adapters;
retain source identity when that hardware's data also appears on NMEA 2000.
Coordinate its alarms with application alarms to avoid duplicate notifications.

The SDR website additionally needs a designated boat GPS/position input for its
ADS-B aircraft map. Source hardware, producer, transport and endpoints remain
open; coordinate with the shared marine-data owners rather than adding an
unplanned competing GPS source. Preserve fix validity, observation time and
freshness; mark relative aircraft range/bearing unavailable when boat position
is stale. Heading-based orientation needs a separately valid heading reference.
The child can validate map behavior using synthetic/replay data before any live
feed is enabled. Optional AIS maps and satellite pass planning may reuse the
agreed position input.

The owner defines SDR AIS as **receive-only backup** to the dedicated AIS
transceiver, with possible outputs to displays/websites on BOATPI5. Define source
priority, duplicates and receiver availability before export; no automatic
failover or downstream feed is configured. Sensor-sniffer discoveries are
diagnostic data until a device's fields/units are verified and explicitly mapped.
See the child's [website guide](../PROJECTS/SD-RADIO-AIS/docs/website-guide.md).

## SDR container boundary

The [child foundation](../PROJECTS/SD-RADIO-AIS/docs/operations/foundation.md)
runs a dedicated NGINX gateway on private HTTPS 9443 and an unpublished Python
API. Parent [ADR 0010](decisions/0010-sdr-private-foundation.md) owns binding,
source policy, certificate/settings files, boot service and metadata-only USB
observation. The child owns application images/Compose and proxy routes. Its
single-owner receiver supplies Home identity/readiness and bounded NFM
acquisition. Parent [ADR 0011](decisions/0011-sdr-receiver-device-ownership.md)
adds exact-serial permissions, scoped DVB release and USB-node reconciliation.
The API reads receiver observations through a read-only state mount and uses a
protected Unix socket for commands/PCM under
[ADR 0012](decisions/0012-sdr-local-acquisition-ipc.md). Browser control is
operator-authenticated with explicit task takeover; one MP3 encoder serves up to
four listeners. API/receiver recovery returns idle. Optional offline workers,
other radio modes and decoder integration remain planned. Navigation's
NGINX/backend TLS and normal outbound network remain unchanged.

The initial direct self-signed certificate/browser bypass covers all December
2028 (expiry 2029-01-02 UTC); the owner's internal CA will follow. No new CA or
client trust installation is required; automated/Git/SSH verification remains.
The independent SDR app login matches the owner's BOATPI5 username/sudo password;
rotation requires updating both. Only the selected dongle's default DVB binding
was released; another Realtek CDC ACM device remains unchanged. The receiver
has no network or shared marine-data endpoint. GPS, AIS exports and shared
marine consumers remain a separate disabled integration boundary.

## Interface expectations

Navigation's owner-selected Finder workflow uses the parent
[encrypted exchange share](operations/navigation-smb.md). The child owns GPX/object
import/export and its local exchange bind; the parent owns Samba credentials,
listeners, filtering, permissions and host backup. Live profiles/databases/charts
are not exported. This adds no marine feed or remote-storage startup dependency.

Each application will document its supported ARM64 build or host installation,
startup requirements, device permissions, persistent storage, health checks,
ports, browser embedding strategy, and shutdown/recovery behavior. Register its
stable ID and workspace path in `config/projects.json`.

Prefer a documented API or event interface over direct access to another
application's database or private files. Use a shared equipment identifier to
link measurements, manual pages, diagrams, maintenance records, and alarms.

Use Signal K's model for the selected NMEA/radar telemetry interface. Document
adapters at other domain boundaries as needed. The example in `contracts/`
illustrates metadata requirements; it is not a Signal K wire-format example.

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
