# Initial application scopes

All six workspace directories are retained. Navigation has an independent
repository and running bench; radio has a website and receiver status bench, while the
other four remain planned. The first BOATPI5 inventory is recorded;
application/hardware acceptance remains open.

## Documents — `PROJECTS/DOCUMENT-REPO`

Catalog manuals, datasheets, notes, diagrams, equipment identifiers, document
versions, and page-level references. Evaluate full-text search/OCR, annotations,
maintenance history, and backup/export. Keep original source documents separate
from rebuildable indexes. Private documents and licensed manuals should not be
committed by default, especially given the GitHub mirror.

Possible later AI retrieval should cite the original document and page, preserve
access restrictions, and treat retrieved text as data. Select a repository/search
tool before adding an AI dependency. Initial proof: find an equipment manual and
open a relevant page through the portal while offline.

## Instruments — `PROJECTS/NMEA2000-ESP32`

The specified board is **Waveshare ESP32-S3-POE-ETH-8DI-8DO**. Waveshare documents
eight digital inputs, eight optocoupler-isolated Darlington transistor outputs,
isolated CAN and RS485, W5500 Ethernet, and IEEE 802.3af PoE. Use the supplied
[product page](https://www.waveshare.com/product/esp32-related/boards-kits/esp32-s3/esp32-s3-poe-eth-8di-8do.htm),
[board documentation](https://docs.waveshare.com/ESP32-S3-POE-ETH-8DI-8DO), and
[resources/documents page](https://docs.waveshare.com/ESP32-S3-POE-ETH-8DI-8DO/Resources-And-Documents)
for implementation. Check examples, pin mappings, and output drivers against
the actual board revision.

Record board revision, firmware/toolchain, CAN pin mapping and termination,
backbone connection, power/PoE arrangement, Ethernet configuration, digital-input
and digital-output assignments, available signals, and device identities.
Establish passive acquisition and timestamps first. The onboard CAN hardware still needs the
NMEA 2000 firmware/adapter path and Signal K integration to be implemented.

Waveshare lists a 7–36 V terminal supply. The digital outputs are current-sinking
transistor stages; any external relays/contactors need their own load ratings
and interface design. Verify power, output voltage/current, and circuit/load
requirements before assigning outputs, including interfaces to the boat's 48 V DC
system. Board specifications are planning inputs, not approval of a circuit design.

Signal K ingestion and data mapping are part of this project's scope. Start with
the [Signal K project](https://signalk.org/) and
[Signal K Server](https://github.com/SignalK/signalk-server). Establish the ESP32
transport/output format, supported NMEA 2000 decoding, and mappings to Signal K
paths, units, source identities, and timestamps. Preserve invalid/missing values
and test disconnect/reconnect behavior. Use the shared service coordinated by
the overall project; document the specific adapter/plugin configuration here.

Document conversion/forwarding behavior for navigation consumers and prevent
data loops. Autopilot observation and autopilot commands are different features.
Alarms, digital outputs, and any external relays require per-rule/circuit
definitions. Initial proof:
replay or observe a few signals through Signal K, show their source and freshness,
and verify that the same data reaches the radar integration without transmitting
control messages.

## Navigation — `PROJECTS/OpenCPN-qtVlm`

Repository:
[TRAVBOAT-NAVSOFT](https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT).
Initialized on 2026-12-04 with its own README, instructions, deployment/configuration
folders, operations notes, and checks. OpenCPN 5.14.2 now runs with V3D GPU
rendering and Traverse City charts. Focused display/recreation tests pass, and
the owner confirms both Mac clients are much better, with TigerVNC perhaps
slightly faster than Firefox. Route workflow is rated 5/5; focused offline startup
and adaptive viewer sizing pass. A private HTTPS entry supports informal mobile
trials without device tunnels. Direct native X509Plain TLS also works without
SSH, with full-password authentication and the owner-selected 192.168/16 source
restriction. The owner confirms full-window use; see
[native access operations](operations/navigation-native-vnc.md). qtVlm is postponed and not installed.
The owner paused OpenCPN work at a documented 2026-12-05 stopping point. Its
working native/browser/Finder setup remains available. Shared ENC downloads,
legacy RNC extraction and ENC/raster switching now have recorded evidence;
broader acceptance/recovery and navigation data remain deferred. Resume only
the next owner-selected task; see the
[child closeout](../PROJECTS/OpenCPN-qtVlm/docs/handoff.md#opencpn-stopping-point--2026-12-05).
The owner-supplied `Deploy OpenCPN on Ubuntu Webtop.txt` is preserved unchanged
and reviewed as a Gemini research input. The owner reports the primary host BOATPI5 is a Raspberry Pi 5 with
16 GB RAM running Ubuntu Server 26.04, with Docker/Compose configured and
workstation SSH public-key access. The [first inventory](operations/boatpi5-bench-inventory.md)
now directly verifies those facts and exact versions.

Navigation's [deployment and acceptance plan](../PROJECTS/OpenCPN-qtVlm/docs/deployment-plan.md)
is now available in the standard workspace, or in
[Gitea](https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT/src/branch/main/docs/deployment-plan.md).
It proposes two persistent desktop containers, VNC/noVNC sharing each app's
session, and an optional xrdp gateway to validate. It includes network/optional USB inputs,
local chart/state persistence, native qtVlm mobile workflows, future SMB/NFS,
and staged deployment/acceptance tests. The owner subsequently authorized implementation. The desktop prototype is
accepted for testing; application and production access decisions still need
workbook evidence.

The separate [implementation workbook](../PROJECTS/OpenCPN-qtVlm/docs/implementation-workbook.md)
([Gitea copy](https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT/src/branch/main/docs/implementation-workbook.md))
turns that design into ordered actions, test records, usability/performance targets,
diagnosis and acceptance gates. The owner requires software validation first,
with actual navigation data last. Steps 00–02 have a Mac-only bench baseline;
Step 03 has server/protocol evidence; Mac TigerVNC/Firefox session continuity
passes by owner report. OpenCPN route editing/export/import geometry, restarts
and focused isolated startup are tested. GPX speed omission has a tested helper
workaround. Broader G1, full-site offline/recovery and soak remain open; current
mobile scope is connection/informal use at the owner's request.

The owner already supplies Tailscale and Cisco DMVPN through dedicated hardware
outside BOATPI5. The parent owns route/firewall, web-entry and host-mount
coordination for the navigation design. Do not assume a Pi VPN interface.

The [Meltemus product](https://meltemus.com/index.php/en/) is spelled **qtVlm**,
with a lowercase `l` (ell) after the capital `V`. Use this official spelling for
the folder, project references, and software searches; preserve exact upstream
package and download names.

Deploy and compare both OpenCPN and qtVlm for the actual ARM64/Ubuntu host, chart sources and
licenses, data inputs, native graphics requirements, route exchange, and browser
presentation. Preserve the correctly spelled directory name. Do not assume a desktop
application is directly embeddable as HTML or that a server OS supplies a GUI.

OpenCPN identifies itself as open source. Meltemus describes its desktop and
Raspberry versions as free; that alone does not establish open-source licensing.
Record qtVlm's applicable license and redistribution terms before packaging.
See [OpenCPN's project](https://github.com/OpenCPN/OpenCPN) and
[Meltemus product terms](https://www.meltemus.com/index.php/en/meltemus-licences).

Initial proof: validate both applications with static charts, invented routes,
saved weather files, native/browser access, persistence, offline startup, recovery
and measured usability, with all navigation inputs disabled. After software
acceptance, test isolated recorded/synthetic position/AIS and failure behavior.
Actual feeds, optional USB and boat integration are the final stage. This
scaffold does not choose a winner or establish boat readiness.

## Radar — `PROJECTS/RAYMARINE-RADAR`

Identify the exact Quantum model, firmware, Ethernet topology, addressing,
multicast behavior, and any MFD dependency. The intended Pi attachment is a VLAN
subinterface; do not guess its ID or address. Evaluate decoding and rendering
separately from transport.

The selected starting point is
[sailingexodus/exodus-radar](https://github.com/sailingexodus/exodus-radar).
Its browser version uses mayara's spoke stream and radar controls, with Signal K
for boat data. The native display also has a direct Quantum decoder; upstream
reports testing that decoder on Quantum 2, with Quantum 1 untested. Verify the
boat's exact model and browser path separately. The upstream web service has no
login, so integrate it behind the project's authenticated access boundary.

Signal K work is also explicitly part of this project: configure the radar
application's connection to the shared service, map its required position,
heading, speed, wind, depth, and available AIS inputs, and test stale or missing
data. Coordinate source selection with `NMEA2000-ESP32` and the radio/AIS project.
Radar imagery and control remain on the radar/mayara path.

Adapt upstream network/service assumptions to Ubuntu Server and the Pi's 802.1Q
subinterface. Agree on Signal K endpoint/authentication settings, portal proxy
paths, and alarm/control ownership before importing flows or services. Review the
[upstream license](https://github.com/sailingexodus/exodus-radar/blob/master/LICENSE)
when selecting code to reuse. Keep boat-specific changes in the independent
radar repository; its Gitea URL remains to be supplied.

[radar_pi](https://github.com/opencpn-radar-pi/radar_pi) and its
[Raymarine installation guide](https://opencpn-manuals.github.io/main/radar/0.1/Hardware-installation-%28Raymarine%29.html)
remain supporting references.

Initial proof: validate the actual VLAN/multicast path, capture permitted sample
traffic into ignored local storage, and demonstrate the Exodus browser path.
Document bandwidth, heading/position dependencies, control ownership, and loss of
signal behavior before integrating the portal.

## Radio — `PROJECTS/SD-RADIO-AIS`

Initialized on 2026-12-06 as
[TRAVBOAT-SDR](https://gitea.sundesign.local:3500/sundema/TRAVBOAT-SDR), with
[README](../PROJECTS/SD-RADIO-AIS/README.md) and
[handoff](../PROJECTS/SD-RADIO-AIS/docs/handoff.md). The owner specifies an
**RTL-SDR Blog V3**, receive-only, directly USB-attached to BOATPI5. The required
application entry is HTTPS **9443**, with interactive tuning/scanning and audio
to the browser device's speakers. Supplied `Website-Pictures` define the visual
and interaction target; their V4/example-system labels do not identify this
hardware. Possible AIS and other decoded-data sharing remains future work.
The website foundation is now deployed: NGINX/Python Compose services, thirteen
responsive page shells, local login, presets/preferences and synthetic browser
audio. A third receiver container now supplies actual Home identity/readiness,
including tuner/gains/clocks/versions. Home also displays host health and marks
stale readings unavailable. The owner approved Home and selected Marine VHF.
Live NFM, U.S. channel choices, scan/seek/stop, control handover, current-passband
spectrum/activity and browser MP3 are deployed for testing. Refresh/page navigation
read cached state without reopening or retuning USB. Intelligible received voice,
surveys/full-band sweep and other modules remain open. The owner subsequently
selected Weather after moving upstairs: all seven NOAA carriers, browser audio,
scan/seek and bounded channel comparison now run in release 0.4.0. Strong
162.450/162.550 MHz carriers pass; the owner confirms clear continuous weather
speech on WX5 / 162.450 MHz. See [weather validation](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-weather.md).
The owner next selected Aircraft Voice using five DCA/Potomac frequencies. AM
reception, U.S. 25 kHz direct/step selection, presets, scan/seek/stop and shared
audio now run in release 0.5.0; see
[Aircraft evidence](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-aircraft.md).
At the 2026-12-06 closeout the owner confirms aviation reception is working.
On 2026-12-09 the owner reports a Flamingo+ FM v2 filter and ferrite chokes
fitted; a matched with/without comparison is owed. The same day Claude reviewed
the receiver design (child `CLAUDE REVIEW/`), the owner selected upgrade items
1–4, and release `voice-upgrade-20261209` (API/radio 0.9.0) was deployed with
items 1, 2 and 4: converter headroom readout and gain measurement, a replaced
squelch detector and an Off-by-default FM de-emphasis setting. They are tested
offline and checked idle on BOATPI5. The owner subsequently reported some
gain/squelch improvement and good weather de-emphasis; controlled measurements
remain owed. See the
[deployment record](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-09-deployment.md).
Aircraft Voice recording controls were deployed on 2026-12-12; no recordings
exist yet. AM audio work (item 3) waits for real recordings and offline comparison. Broader
coverage/browser gates, 8.33 kHz channel mapping and ADS-B remain open.
The [implementation plan](../PROJECTS/SD-RADIO-AIS/docs/implementation-plan.md)
allows independently selected sections; unfinished pages keep honest disabled
controls. Marine VHF/weather remain priorities.

The direct self-signed leaf/browser bypass expires 2029-01-02 UTC, with the
owner's existing CA later. The SDR app account matches BOATPI5's username/sudo
password at the owner's request and requires separate password rotation.
[ADR 0010](decisions/0010-sdr-private-foundation.md) records parent-owned private
bindings, TLS/startup and metadata timer; child code owns the application.
[ADR 0011](decisions/0011-sdr-receiver-device-ownership.md) adds exact-device
permissions and scoped DVB release/reconciliation. The pinned userspace library
opens the receiver and rejects a competing open; stale/recovery checks pass.
Navigation and the other Realtek CDC ACM device remain unchanged.
[ADR 0012](decisions/0012-sdr-local-acquisition-ipc.md) adds protected local IPC
without new ports or USB access in the API. Bounded acquisition, browser audio,
task arbitration and scoped idle recovery pass. Antenna/voice/coverage, physical
hotplug and sustained-load acceptance remain open; first upstairs Wi-Fi boot
recovered SDR and navigation services. No GPS/AIS feed is enabled.

The owner's detailed page clarification is captured in the child's
[website feature guide](../PROJECTS/SD-RADIO-AIS/docs/website-guide.md), based on
all 12 supplied images and covering all thirteen pages. AM/ADS-B have no
dedicated pictures; NAVTEX and HF Weather Fax were added without pictures on
2026-12-12. Marine VHF and marine weather are first priorities.
HAM is explicitly **HF**, despite the screenshot's VHF/UHF layout. Sensor Sniffer
must find/investigate unknown radios and support capture/replay/decoder
troubleshooting, not merely list known sensors. ADS-B mapping consumes the boat's
received GPS position, with source/transport/freshness still to be defined.
SDR AIS is receive-only backup to the dedicated marine AIS transceiver, with
possible delivery to displays/websites on BOATPI5; automatic failover is not
selected. Satellite work means RF capture, decoding and weather-image display.
NAVTEX adds a text inbox with station/subject/serial, raw text, age, duplicate and
partial-message handling. Weather Fax adds HF capture/decode, gallery/view/correction,
replay and source/chart-time provenance. Both use bounded storage and the same
exclusive receiver; their disabled placeholders are deployed in
`marine-pages-20261212`. Radio setup,
regional station packs, decoder choice and actual reception are deferred. See the
[format research](../PROJECTS/SD-RADIO-AIS/docs/research/navtex-and-weather-fax.md).
The child separates observed controls from proposed behavior and acceptance work;
this guide review performed no host changes, RF tests or feed enablement.

[RTL-SDR.com](https://www.rtl-sdr.com/) is a selected research source across the
SDR scope. Use its articles and tutorials to discover receivers, software,
decoders, antenna/filter approaches, satellite reception, and diagnostic tools.
Keep links to useful articles as each capability is developed, and verify
implementation details against the selected software's upstream documentation
and the actual hardware, Ubuntu release, and ARM64 support.

The owner specified **Digital Yacht AIS-6000** hardware. Digital Yacht's
[manufacturer listing is AIT6000](https://digitalyacht.eu/product/ait6000/), the
likely intended model; confirm the exact unit before selecting its configuration
and interfaces. The listed AIT6000 is an AIS transponder with NMEA 2000,
NMEA 0183, USB, and Wi-Fi interfaces. Its product page links manuals/downloads
for the hardware integration work.

Plan the dedicated AIS hardware feed into the shared boat-data integration,
coordinating with `NMEA2000-ESP32`, Signal K, navigation, and radar consumers.
Choose the actual connection path after confirming the unit and installation.
Define source priority, duplicate-target handling, own-vessel identification,
data freshness, and alarm ownership when the same data arrives through NMEA,
the transponder's other interfaces, or an SDR decoder.

Inventory receivers, frequency ranges, antennas, filters, gain control, USB
bandwidth, and decoder support. Requested modes include marine VHF, AIS, NOAA
weather, aviation voice, AM/FM broadcast, amateur radio, weather satellite
reception, NAVTEX text, HF Weather Fax and diagnostic scans. SDR receiver and
demodulator coverage are not yet established; do not promise every mode on one receiver at once.

Define SDR receiver scheduling and priority, particularly whether scanning can
interrupt an SDR-based AIS feed. Keep dedicated AIS hardware integration distinct
from SDR reception/scanning. Separate decoded messages, audio, spectrum displays,
and large IQ recordings. Initial SDR experiments are receive-only; document the
AIS transponder's installation and configuration as its own hardware task.
The website foundation, Home status and first Marine VHF implementation are deployed.
Remaining operational gates and owner-selected radio modules need measured
Pi load and bounded recordings. Dedicated AIS hardware and downstream consumer
integration are separate tasks and are not prerequisites for the SDR shell.

## Electrical — `PROJECTS/VICTRON-NODE-RED`

The boat's specified GX device and electrical Node-RED runtime host is a
**Victron Cerbo GX MK3**. The Pi owns the shared portal and cross-project
integration; the Cerbo-to-Pi interface remains to be selected. Record the GX
firmware, connected Victron equipment, existing Node-RED flows, communications,
sensors, DC buses, AC sources, relays/contactors, and interlocks. The electrical scope is
**12, 24, and 48 V DC**, plus **120/240 V AC**. Record circuit-specific
behavior for charging, source loss, undervoltage, overload, and manual override
only after the actual installation is documented.

The selected upstream starting points are the
[Victron Energy GitHub organization](https://github.com/victronenergy) and
[node-red-contrib-victron](https://github.com/victronenergy/node-red-contrib-victron).
The latter supplies Victron input/output and virtual-device nodes for Node-RED.
Use its [installation guide](https://github.com/victronenergy/node-red-contrib-victron/blob/master/docs/INSTALL.md),
[user guide](https://github.com/victronenergy/node-red-contrib-victron/blob/master/docs/USER_GUIDE.md),
and [example flows](https://github.com/victronenergy/node-red-contrib-victron/wiki/Example-Flows)
as the initial implementation references.

Use the Cerbo's Node-RED environment through Venus OS Large. Victron documents
Node-RED as a Large-image feature in its
[GX configuration guide](https://www.victronenergy.com/media/pg/Cerbo_GX/en/configuration.html).
Confirm firmware/image settings during commissioning and define telemetry,
command permissions, and connection-loss behavior at the Cerbo-to-Pi boundary.
The runtime decision is recorded in
[ADR 0002](decisions/0002-cerbo-node-red-runtime.md); deployment remains future work.

Keep boat-specific flows, configuration templates, and integration code in the
independent `VICTRON-NODE-RED` Gitea repository once its URL is supplied. The
registry's upstream URLs identify references/dependencies; `repository_url`
remains reserved for that boat-specific repository. Record tested GX firmware,
Node-RED and node-package versions, and retain upstream license notices when
reusing code. Review example flows against the actual equipment and circuit map.

Start with telemetry and simulated responses. Each control rule must identify
its sole controller, prerequisites, timeout behavior, and measured feedback.
Store flow source separately from credentials and runtime context. Initial
proof: display a small electrical overview and simulate an alarm/response without
energizing real outputs.

Upstream references are research starting points, not compatibility certification
for the boat's hardware. Recheck the relevant versions and documentation during
implementation.
