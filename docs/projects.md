# Initial application scopes

All six applications are planned. Existing workspace directories are retained;
their individual repository URLs, implementation stacks, and hardware inventory
are not yet specified.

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

Inventory the NMEA 2000 backbone, ESP32 board(s), CAN transceiver/isolation,
firmware, connectivity, available signals, and device identities. Establish
passive acquisition and timestamps first. Compare compatible existing adapters
and marine data models before inventing a bridge.

Document conversion/forwarding behavior for navigation consumers and prevent
data loops. Autopilot observation and autopilot commands are different features.
Alarms and relay outputs require per-rule/circuit definitions. Initial proof:
replay or observe a few signals, show freshness, and detect a disconnected source
without transmitting control messages.

## Navigation — `PROJECTS/OpenCPN-qtVLm`

Compare OpenCPN and qtVlm for the actual ARM64/Ubuntu host, chart sources and
licenses, data inputs, native graphics requirements, route exchange, and browser
presentation. Preserve the existing directory name. Do not assume a desktop
application is directly embeddable as HTML or that a server OS supplies a GUI.

OpenCPN identifies itself as open source. Meltemus describes qtVlm desktop and
Raspberry versions as free; that alone does not establish open-source licensing.
Record qtVlm's applicable license and redistribution terms before packaging.
See [OpenCPN's project](https://github.com/OpenCPN/OpenCPN) and
[Meltemus product terms](https://www.meltemus.com/index.php/en/meltemus-licences).

Initial proof: feed the same recorded position/AIS data to each candidate and
document chart/display behavior, supported inputs, CPU/RAM cost, and an achievable
browser access method. This scaffold does not choose a winner.

## Radar — `PROJECTS/RAYMARINE-RADAR`

Identify the exact Quantum model, firmware, Ethernet topology, addressing,
multicast behavior, and any MFD dependency. The intended Pi attachment is a VLAN
subinterface; do not guess its ID or address. Evaluate decoding and rendering
separately from transport.

The upstream OpenCPN radar project and its Raymarine installation guide provide
starting points, including Quantum-specific information. A native plugin does
not establish that a browser implementation exists for this installation. See
[radar_pi](https://github.com/opencpn-radar-pi/radar_pi) and the
[Raymarine installation guide](https://opencpn-manuals.github.io/main/radar/0.1/Hardware-installation-%28Raymarine%29.html).

Initial proof: validate the actual VLAN/multicast path, capture permitted sample
traffic into ignored local storage, and demonstrate a candidate rendering path.
Document bandwidth, heading/position dependencies, control ownership, and loss of
signal behavior before integrating the portal.

## Radio — `PROJECTS/SD-RADIO-AIS`

Inventory receivers, frequency ranges, antennas, filters, gain control, USB
bandwidth, and decoder support. Requested modes include marine VHF, AIS, NOAA
weather, aviation voice, AM/FM broadcast, amateur radio, weather satellite
reception, and diagnostic scans. Hardware and demodulator coverage are not yet
established; do not promise every mode on one receiver at once.

Define receiver scheduling and priority, particularly whether scanning can
interrupt AIS reception. Separate decoded messages, audio, spectrum displays,
and large IQ recordings. Default scope is reception; transmission is not part of
the initial plan. Initial proof: one receiver/decoder feeding a browser-visible
status or AIS stream, with measured Pi load and bounded recordings.

## Electrical — `PROJECTS/VICTRON-NODE-RED`

The boat's specified GX device is a **Victron Cerbo GX MK3**. Record its firmware,
connected Victron equipment, existing Node-RED flows, communications, sensors,
DC buses, AC sources, relays/contactors, and interlocks. Node-RED's runtime host
and the Cerbo-to-Pi integration interface remain to be selected after verifying
the device's supported deployment options. The electrical scope is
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

Upstream recommends Venus OS Large, which includes Node-RED and these nodes.
Evaluate that deployment on the specified Cerbo and its firmware first. The
manual installation path requires GX D-Bus access; a Pi-hosted runtime would
therefore need an explicit connection and access design. This is an evaluation
direction, not a completed installation or a final host/interface decision.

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

Upstream references were checked on 2026-11-29; they are research starting points,
not compatibility certification for the boat's hardware.
