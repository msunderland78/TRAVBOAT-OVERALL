# Roadmap and open decisions

**SDR scope extension, 2026-12-12:** NAVTEX and Weather Fax (HF) are child pages
12–13, with temporary inbox/gallery pages built in source and radio configuration
deferred. Not deployed; BOATPI5 still runs `recording-20261212` with eleven pages.
Later work: verify MF/HF sampling/antennas and stations, choose decoders, test text
and chart replay, then perform owner-selected RF acceptance. Parent integration
is unchanged; no alarms, navigation feeds or chart exports are enabled. See the
[child roadmap](../PROJECTS/SD-RADIO-AIS/docs/roadmap.md).

Navigation reached an owner-requested stopping point on 2026-12-05. OpenCPN's
working bench remains available, development/testing is paused, and qtVlm stays
on hold until the owner selects the next task. The
[child closeout](../PROJECTS/OpenCPN-qtVlm/docs/handoff.md#opencpn-stopping-point--2026-12-05)
records shared ENC defaults, verified RNC extraction, optional raster groups and
the deferred acceptance/recovery/data work. No unattended soak is running.

Encrypted Finder exchange is implemented under
[ADR 0008](decisions/0008-navigation-exchange-smb.md), with actual Mac transfers,
permission/authentication/source checks and independent service restart/reconnect.
The child also proved same-version object restore and layer lifecycle in a
disposable clone. Full host archive/upgrade rollback and boot/soak with the newly
added service remain open; see [operations](operations/navigation-smb.md).

Direct native navigation TLS is now owner-confirmed, with the requested
192.168/16 restriction and preserved browser access. See
[native access](operations/navigation-native-vnc.md). Bench certificates have
been renewed through December 31, 2028; earlier device profiles need replacement.
A clean host reboot now verifies automatic navigation/app/HTTPS recovery. Hard
power recovery, full archive restoration and soak remain open. Further access/VPN
checks are owner-deferred; the child records file/object tests and an unresolved
duplicate-track import/deletion issue. See its
[recovery record](../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-recovery-and-files.md).

## Phase 0 — workspace foundation

- [x] Define parent/application repository boundaries and credential exclusions.
- [x] Preserve the six existing application directories and create a registry.
- [x] Add project instructions, architecture, integration, and operations outlines.
- [x] Add local bootstrap, validation, and explicit synchronization helpers.
- [x] Capture selected hardware, upstream sources, accepted decisions, and a session handoff.
- [x] Verify standard Git access for parent/navigation using direct Codex CLI (`--no-daemon`).
- [x] Restore shared Codex daemon LAN access with its supported restart; verify authenticated standard Git for parent/navigation through that daemon. No routine `--no-daemon` flag is needed.
- [ ] Register the six independent Gitea repository URLs as they are supplied.
- [ ] Initialize each application's own repository and baseline when its work begins.

Navigation was initialized on 2026-12-04 as `TRAVBOAT-NAVSOFT`; its supplied Gitea
URL is registered. Radio was initialized on 2026-12-06 as `TRAVBOAT-SDR`, with
its Gitea URL, V3 USB receiver and planned HTTPS 9443 entry registered. Four
repositories remain to be initialized/registered. Radio now has research, an
implementation plan and deployed eleven-page website with synthetic audio and
owner-requested self-signed certificate bypass. Live Home identity/readiness now
uses a dedicated receiver container and parent-owned exact-device permissions/
reconciliation. The owner approved Home and selected Marine VHF; bounded NFM
acquisition/audio, task control and scanning are deployed. Voice/coverage,
physical reconnect/boot and other selected modules remain open. See its
[roadmap](../PROJECTS/SD-RADIO-AIS/docs/roadmap.md).

## Phase 1 — inventory and host baseline

The selected 5 GHz WPA2 Wi-Fi runtime retains the existing static management
address on `wlan0` only. Fresh SSH/SDR/navigation checks pass and original wired
configuration is backed up. The owner defers automatic switching after bond
failback problems; do not make it a prerequisite of upstairs SDR work.
[Operations](operations/boatpi5-wifi.md) records recovery and test limits.
Next: owner-controlled clean shutdown/move, first upstairs/Wi-Fi-only boot and
bounded reception validation. AP loss/roaming, sustained operation and internal
`.local` resolution remain open; no unattended tests are scheduled.

The owner reports BOATPI5 runs Ubuntu Server 26.04 with Docker/Compose configured
and workstation SSH key access. Verify that baseline, Pi storage/cooling/power,
network topology, and attached hardware. Establish reproducible host setup, working CA trust, remote management,
timekeeping, storage layout, backup and restore, and an ARM64-compatible service
baseline. Exit with a documented, repeatable Pi installation and restore exercise.

## Phase 2 — one complete read-only path

Bring up the specified Waveshare ESP32-S3-POE-ETH-8DI-8DO and select its
NMEA firmware/adapter path, then configure Signal K ingestion.
Define the shared Signal K service deployment and access settings. Build a small
portal view with snapshot/stream updates, source timestamps, and disconnected/stale
states. Add authentication and verify offline use plus PC, phone/tablet, and TV
navigation. Exit with measured resource use and no live output controls.

## Phase 3 — independent application proofs

Build document search, navigation comparison, radar presentation, SDR/AIS, and
electrical monitoring as independently testable integrations. Use recorded or
simulated inputs where practical. Record tested versions, load, permissions,
storage ownership, and supported browser paths. Choose implementation order
according to available hardware and user priorities.

For the electrical proof, start with
[Victron's Node-RED nodes](https://github.com/victronenergy/node-red-contrib-victron)
and their documentation/examples. Configure Node-RED on the Cerbo GX MK3 with
Venus OS Large, establish the Pi integration boundary, and record compatible
versions before adapting boat-specific flows.

For radar, start with
[Exodus Radar](https://github.com/sailingexodus/exodus-radar) and prove its browser
path on the Pi with the boat's VLAN, equipment, and authenticated portal access.

Complete the shared Signal K work across `NMEA2000-ESP32` and `RAYMARINE-RADAR`:
prove ingestion, data mapping, radar consumption, and source loss/reconnection
using the same service. Resolve AIS source priority with the radio project.

For radio/AIS, use [RTL-SDR.com](https://www.rtl-sdr.com/) for research and confirm
the specified Digital Yacht AIS-6000 against the manufacturer's AIT6000 model.
The eleven-page HTTPS 9443 foundation is now deployed, with presets, local login,
synthetic audio and live Home USB/tuner/gain/clock/version status. Exact-device
ownership and stale/browser recovery pass. Home was approved; Marine VHF now
has bounded acquisition/audio, channel scanning and task handover. Validate
received voice and refine VHF before the next owner-selected module; weather
remains a priority. Physical hotplug/boot, antenna/coverage, sustained load and
other RF modes remain open. The child's
[website guide](../PROJECTS/SD-RADIO-AIS/docs/website-guide.md) records all thirteen
pages, including HAM HF, unknown-signal investigation, ADS-B with boat GPS,
receive-only AIS backup, satellite image capture/decoding, NAVTEX text and HF fax
charts. Boat-position source/transport, offline maps and stale-data behavior need integration work.
Digital Yacht interfaces and a data path to shared consumers are
separate later work, including duplicate-source and freshness handling.

## Phase 4 — alarms and controlled responses

Specify alarm ownership, thresholds, hysteresis, acknowledgement, and event
history. Simulate commands and failures, then introduce individually specified
physical responses with interlocks, manual override, and recovery behavior.
Validate one circuit or device at a time against the actual installation.

## Phase 5 — whole-boat operation

Exercise concurrent workloads, bounded storage, cold boot, power interruption,
network partitions, stale data, rollback, backup restoration, and WAN access.
Freeze a tested release manifest spanning all repositories. Evaluate local AI
only after the core system's capacity and document retrieval are established.

## Questions to resolve as details arrive

| Topic | Needed detail |
| --- | --- |
| Ubuntu | Owner reports BOATPI5 runs Server 26.04; verify actual image/architecture/kernel, Docker/Compose versions, and update policy. |
| Pi | Boot/data storage, cooling, power protection, attached interfaces, and physical recovery access. |
| Git | Four remaining child URLs/initializations, branch preferences, and project licensing; navigation and SDR have independent Gitea repositories on main. |
| Network | Physical NIC names, switch trunk, VLAN IDs, subnets, DNS, multicast behavior, and WAN access method. |
| Certificates | Issuing CA and trust distribution for the Pi, containers, and client browsers. |
| Documents | Initial source set, privacy, storage volume, OCR/search needs, maintenance workflow. |
| NMEA 2000 | Waveshare ESP32-S3-POE-ETH-8DI-8DO board revision, firmware/toolchain, CAN/backbone connection, power/PoE, digital I/O assignments and external switching interfaces, source inventory, Signal K mappings, and permitted transmission. |
| Navigation | Deploy/evaluate both OpenCPN and qtVlm; review the supplied Webtop guide, ARM64 packaging, graphics/session behavior, chart licenses, input adapters, and browser presentation. |
| Radar | Exact Quantum model/firmware, MFD relationship, Exodus Radar/mayara compatibility, Signal K integration, VLAN adaptation, and portal access. |
| SDR/AIS | V3 USB receiver and HTTPS 9443 are selected; website/Home, Marine VHF, Weather and Aircraft voice deployed, with a gain measurement, new squelch and FM de-emphasis added 2026-12-09 and awaiting owner-present on-air checks; finish intelligible voice/coverage, physical reconnect/boot, sustained load and capture retention. Separately confirm Digital Yacht AIS-6000/AIT6000 model/path and AIS source/alarm priority. |
| Electrical | Cerbo GX MK3 firmware/image settings, connected Victron equipment, Pi integration interface, circuit map, existing flows, and control rules for 12, 24, and 48 V DC and 120/240 V AC. |
| Portal | Users/roles, preferred visual style, TV browser/device, units, themes, and WAN control permissions. |
| Integration | Shared Signal K host/deployment, adapter transports/plugins, endpoints/access, source priority, historical storage, alarm ownership, and retention. |
| Availability | Which functions must survive a Pi, browser, network, or power failure and for how long. |

Unresolved entries are deliberate placeholders, not implicit configuration.
