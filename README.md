# TRAVBOAT — overall boat systems project

The integration and operations home for a connected boat built around a
**BOATPI5: Raspberry Pi 5 with 16 GB RAM**, **Ubuntu Server 26.04**, and a shared
browser interface. The owner reports Docker and Compose are configured and
workstation SSH public-key access is available. The [first host inventory](docs/operations/boatpi5-bench-inventory.md) has directly
verified the platform and tools; full commissioning remains pending. NGINX is
the intended shared web entry point; a private navigation HTTPS entry now runs.

**Status: navigation and SDR website benches implemented; shared integration still in progress.**
The parent boot service coordinates OpenCPN 5.14.2 with actual BOATPI5 V3D GPU
rendering and Traverse City charts. The owner confirms both Mac TigerVNC and
Firefox are much better, with TigerVNC perhaps slightly faster. Route work is
rated 5/5, focused offline startup passes, and the desktop resizes to its viewer.
Private HTTPS enables informal iPad/iPhone trials without device SSH tunnels.
qtVlm is on hold at the owner's request. The portal, live boat data and hardware control remain
unimplemented; all navigation feeds and outputs stay disabled.

Gitea repository:
<https://gitea.sundesign.local:3500/sundema/TRAVBOAT-OVERALL.git>

Gitea is authoritative; the owner manages GitHub synchronization. The local workspace
name `TRAVCTY-BOAT` can differ from the repository name.

## Resuming work

BOATPI5 now uses the replacement 5 GHz WPA2 Wi-Fi connection at its existing
static management address for upstairs SDR work. The address/default route live
on `wlan0` only; Ethernet is unaddressed. The owner deferred automatic switching.
Fresh SSH/SDR/navigation access passes. After the owner moved the Pi upstairs,
boot recovery and the Wi-Fi route are verified. All services remain healthy;
Weather Radio now receives strong carriers and streams to the browser.
See [ADR 0013](docs/decisions/0013-boatpi5-selected-wifi.md) and
[network operations/recovery](docs/operations/boatpi5-wifi.md).

**OpenCPN is at the owner's stopping point.** Its working bench remains
available; further work waits for the next selected task, and qtVlm stays on
hold. The [child closeout](PROJECTS/OpenCPN-qtVlm/docs/handoff.md#opencpn-stopping-point--2026-12-05)
captures access, runtime, files/charts, verified behavior and deferred issues.
No unattended burn-in has started; full software/boat acceptance remains open.

OpenCPN now has normal outbound internet as requested. The `online-20261205`
profile fixes Chart Downloader's former DNS/default-route failure, retaining the
existing images and inbound access protections. See
[ADR 0009](docs/decisions/0009-navigation-outbound-internet.md).

Navigation file transfers now use the encrypted **OpenCPN-Exchange** Finder share:
Command-K → `smb://<BOATPI5_IP>/OpenCPN-Exchange`, Registered User and the usual
BOATPI5 login. No tunnel is needed; sources are limited to `192.168.0.0/16`.
See [file-sharing operations](docs/operations/navigation-smb.md) and the child
[file/object guide](PROJECTS/OpenCPN-qtVlm/docs/opencpn-file-management.md).

Start with the [session handoff](docs/handoff.md) for the current checkpoint,
remaining decisions, and next steps. [AGENTS.md](AGENTS.md) contains development
instructions and the established hardware/integration choices. Detailed scopes
and source links live in [project notes](docs/projects.md); the
[roadmap](docs/roadmap.md) tracks implementation work.

When the owner resumes OpenCPN, work in
`PROJECTS/OpenCPN-qtVlm` using its
[saved checklist](PROJECTS/OpenCPN-qtVlm/docs/handoff.md#next-session-checklist):
the checkpoint now covers route editing/restarts, a GPX speed workaround,
isolated chart startup, display resizing and the private HTTPS browser path.
The child has login/trust references, mobile results and retained rollback setup.
Clean host reboot now passes; bench certificates run through December 31, 2028.
Files/objects and the disposable restore drill now have evidence, with an observed
duplicate-track import/deletion issue recorded in the child. Chart Downloader
uses one Shared ENC library across 12 catalogs; the legacy RNC collection is
extracted/indexed and optional raster display uses saved chart groups. The final
download-default recheck passes. The owner handles
chart preferences/coverage and defers further access/VPN checks.
Do not repeat completed route tests or start qtVlm while it is on hold.

## What we are building

A modern, responsive onboard portal for PCs, tablets, phones, and TV browsers,
including a Fire TV/Firestick browser. It should support rapidly changing data,
touch and remote-control navigation, local operation without internet, and
authenticated access across the WAN when available. Telemetry, alarms, and
commands will have separate responsibilities and access controls.

The owner already has Tailscale and Cisco DMVPN on dedicated hardware outside
BOATPI5. Navigation has a researched container-desktop design and acceptance
plan in its independent repository; its OpenCPN V3D bench is running and tested
within the recorded scope, with all navigation inputs disabled.
The parent coordinates the existing VPN routes, shared web entry, storage mounts,
and marine-data services needed by that plan.

| Application | Existing directory under `PROJECTS/` | Responsibility |
| --- | --- | --- |
| Documents and knowledge | `DOCUMENT-REPO` | Searchable manuals, datasheets, boat notes and diagrams; evaluate maintenance records and later local AI retrieval. |
| NMEA 2000 and ESP32 | `NMEA2000-ESP32` | Acquire CAN/NMEA 2000 data through ESP32/adapters, integrate ingestion and data mapping with Signal K, and supply alarms and separately governed relay actions. |
| Navigation | `OpenCPN-qtVlm` | Deploy and evaluate OpenCPN and qtVlm on BOATPI5, chart availability, incoming boat data, and navigation presentation in the portal. |
| Raymarine radar | `RAYMARINE-RADAR` | Integrate Quantum Ethernet multicast through an 802.1Q VLAN interface, starting with Exodus Radar's browser interface and Signal K boat-data integration. |
| Software-defined radio | `SD-RADIO-AIS` | VHF, AIS, NOAA weather, aviation voice, FM/AM, amateur radio, weather satellites, NAVTEX text, HF weather fax charts, diagnostic spectrum scanning, and Digital Yacht AIS hardware integration. |
| Victron and Node-RED | `VICTRON-NODE-RED` | Node-RED running on the Victron Cerbo GX MK3, electrical telemetry, and explicit control policies for 12, 24, and 48 V DC circuits and 120/240 V AC circuits. |

The navigation software is spelled **qtVlm**, with a lowercase `l` (ell) after
the capital `V`. The folder is `PROJECTS/OpenCPN-qtVlm`; see the
[navigation scope](docs/projects.md#navigation--projectsopencpn-qtvlm) for the
official product reference and evaluation plan.

The Victron/Node-RED project will start with the
[Victron Energy GitHub organization](https://github.com/victronenergy), especially
[node-red-contrib-victron](https://github.com/victronenergy/node-red-contrib-victron).
See the [electrical project scope](docs/projects.md#electrical--projectsvictron-node-red)
for upstream documentation and the initial evaluation approach.

Electrical Node-RED flows will run on the Cerbo GX MK3 using Venus OS Large;
the Pi will provide the shared portal and cross-project integration. The radar
project will start with
[sailingexodus/exodus-radar](https://github.com/sailingexodus/exodus-radar).

[Signal K](https://signalk.org/) work spans both `NMEA2000-ESP32` and
`RAYMARINE-RADAR`: the first supplies mapped boat data, and the second consumes
it for radar context and overlays. This overall project coordinates the shared
service, deployment, and access configuration; see the
[integration responsibilities](docs/integration.md#signal-k-responsibilities).

The selected ESP32 board is the **Waveshare ESP32-S3-POE-ETH-8DI-8DO**.
Its product documentation and the supplied Waveshare resource pages are
recorded in the [instruments scope](docs/projects.md#instruments--projectsnmea2000-esp32).

The radio/AIS project will use [RTL-SDR.com](https://www.rtl-sdr.com/) as a broad
research source and include the specified Digital Yacht AIS hardware. See the
[radio project scope](docs/projects.md#radio--projectssd-radio-ais) for references,
the model-name clarification, and integration work.

The SDR child is initialized as **TRAVBOAT-SDR**. Its owner-reported RTL-SDR
Blog **V3** is USB-attached directly to BOATPI5. The target is a receive-only,
interactive website on HTTPS **9443** with tuning/scanning, browser audio and
possible decoded-data exports, following its supplied `Website-Pictures`.
The [website foundation](PROJECTS/SD-RADIO-AIS/README.md) now runs as NGINX and
Python API containers with all thirteen pages, local login, presets/preferences
and synthetic audio. A third receiver container now supplies Home with actual
USB/tuner/gain/clock status, driver versions and service health. Host health is
also displayed. After approving Home, the owner selected Marine VHF. Live NFM
tuning, U.S. channels, scan/seek/stop, task handover, spectrum/activity and shared
browser audio are now deployed for testing. The owner then selected Weather:
seven NOAA carriers, scan/seek and bounded channel comparison are deployed as
0.4.0; see [weather evidence](PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-weather.md).
Aircraft Voice now adds AM, five DCA/Potomac examples, direct U.S. 25 kHz tuning,
presets and scanning. API/radio 0.6.0 added the owner-selected 8 kHz AM
filter, explicit RTL AGC off/manual-gain starting settings and checked PPM
calibration feedback. Voice pages now show a two-minute local snapshot waterfall
with shared fine zoom down to ±1 kHz, 23.44 Hz FFT spacing and a weather
calibration marker. Applied PPM persists for the dongle across voice pages/restarts.
Display controls include zoom/color/Pause/Clear. DNR/noise blanking are not
implemented. See
[Aircraft evidence](PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-aircraft.md).
The owner confirms clear continuous WX5 weather speech and working aviation
reception (2026-12-06). **Current SDR release: `marine-pages-20261212`,
API 0.10.1/radio 0.10.0, deployed 2026-12-12. It adds NAVTEX/fax page previews
and retains Aircraft Voice recording controls from `recording-20261212`.**
After a Claude review of the receiver
design, the owner selected four upgrade items; three are deployed: a converter
headroom readout with a bounded gain measurement, a replaced squelch detector
and an FM de-emphasis setting that is off by default. The owner reports that
gain/squelch helped a little and de-emphasis worked well on weather; controlled
signal/resource measurements remain owed. AM audio work waits for real recordings
and the owner's choice after offline comparison. The
owner reports a Flamingo+ FM v2 filter and ferrite chokes fitted; their effect
is not yet measured. See the
[child deployment record](PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-09-deployment.md).
CH 16 voice and broader coverage/physical-browser acceptance remain open.
Refresh/page navigation never reopen or retune USB. Parent
[ADR 0011](docs/decisions/0011-sdr-receiver-device-ownership.md) owns exact-device
USB permissions; [ADR 0012](docs/decisions/0012-sdr-local-acquisition-ipc.md) adds
protected local control/PCM IPC. Home survey, full-band sweep, other modules,
GPS and exports remain unfinished. Follow the child
[implementation plan](PROJECTS/SD-RADIO-AIS/docs/implementation-plan.md). Initial HTTPS uses a
direct self-signed leaf/browser bypass, expiring 2029-01-02 UTC; the owner's
existing internal CA follows later. The owner requests the BOATPI5 username/sudo
password for the independent SDR app login. Parent [ADR 0010](docs/decisions/0010-sdr-private-foundation.md)
records private binding, host startup and credential/TLS boundaries.
The [thirteen-page website guide](PROJECTS/SD-RADIO-AIS/docs/website-guide.md)
prioritizes marine VHF/weather and details HF, unknown-device investigation,
ADS-B mapping relative to boat GPS, receive-only backup AIS, satellite imagery,
NAVTEX text and HF Weather Fax charts.

**Added to scope on 2026-12-12:** NAVTEX (`/navtex`) and Weather Fax (HF)
(`/weather-fax`) bring the deployed website to thirteen pages. Temporary
inbox/chart-gallery pages are deployed with reception and decoding disabled.
Radio configuration, MF/HF antenna/sampling validation and decoder
selection follow later. NAVTEX carries maritime text; HF fax carries charts and
is separate from weather voice and direct satellite reception. The existing
radio, gateway, parent services and navigation remain unchanged; only API was
replaced. See the [deployment record](PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-12-marine-pages-deployment.md).
See [research](PROJECTS/SD-RADIO-AIS/docs/research/navtex-and-weather-fax.md) and
[validation](PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-12-marine-bulletins.md).

## Repository boundaries

This repository owns the Pi/Ubuntu setup, network design, shared Compose and
NGINX integration, portal shell, common contracts, and operating procedures.
Application code and application-specific configuration belong to independent
Gitea repositories inside `PROJECTS/`.

**The entire `PROJECTS/` tree and `GLOBAL.env` are ignored by the parent Git
repository.** Child repositories are not submodules. Navigation is initialized
independently at
[TRAVBOAT-NAVSOFT](https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT),
and radio independently at
[TRAVBOAT-SDR](https://gitea.sundesign.local:3500/sundema/TRAVBOAT-SDR),
with both URLs recorded in the registry; the other four URLs remain unset. Cloning
this parent does not clone applications; `make bootstrap` creates missing workspace
directories without populating or synchronizing them.

## Layout

```text
AGENTS.md                     Instructions for future work in this repository
GLOBAL.env.example            Safe template; GLOBAL.env stays local
config/projects.json          Application registry and proposed portal routes
contracts/                    Draft shared data conventions and examples
docs/
  architecture.md             System boundaries and proposed data flow
  integration.md              Cross-project communication and ownership
  projects.md                 Initial scope for all six applications
  roadmap.md                  Work sequence and unresolved decisions
  handoff.md                  Current checkpoint and next-session starting point
  decisions/                  Accepted architecture decisions and a template
  operations/                 Git/secrets, Pi commissioning, backup/restore
infra/
  compose/                    Future shared service orchestration
  nginx/                      Future web entry point and proxy configuration
  ubuntu/                     Navigation boot units and host integration templates
  network/                    Future VLAN, multicast, and access configuration
web/                          Future shared browser portal
scripts/                      Local bootstrap, validation, and Git sync helpers
templates/project/            Starting files for new independent applications
PROJECTS/                     Independent repositories; ignored by this repo
local/ secrets/ certs/         Local configuration and credentials; ignored
data/ logs/ backups/ tmp/      Local runtime storage; ignored
```

## Getting started

Git and Python 3.9+ are sufficient for the repository checks. `make` is a
convenience; the scripts can also be invoked directly. Running the deployed
navigation services requires the recorded Docker/Compose setup on BOATPI5.

```sh
make bootstrap
make check
```

Bootstrap creates only missing directories. It does not overwrite `GLOBAL.env`,
initialize child Git repositories, clone software, install packages, or contact
hardware. On a fresh checkout, create `GLOBAL.env` from `GLOBAL.env.example`
only if it does not already exist, and fill in the local values privately.

Read [architecture](docs/architecture.md),
[integration conventions](docs/integration.md), and the
[roadmap](docs/roadmap.md) before selecting services. The
[project registry](config/projects.json) is the source of truth for workspace
paths; proposed routes do not mean those pages are implemented.

Codex-generated commits use **CODEX** as author and committer, carry an explicit
AI trailer, and credit **Matthew Sunderland (`msunderland78`)** as co-author.
The owner approved this for existing and future collaborative work in the parent
and all sub-projects. The [AI attribution policy](docs/operations/ai-attribution.md)
documents the helper, GitHub contribution credit, backups and commit-ID maps.
Older clones must be realigned deliberately after the authorized history correction;
the running navigation deployment retains its recorded source IDs and settings.

After reviewing and committing work, use `make sync` to fetch, fast-forward
where possible, and push the current parent branch to Gitea. See
[Git and secrets](docs/operations/git-and-secrets.md) for credentials, TLS trust,
child-repository handling, and divergence. The helper never force-pushes or
automatically commits files. Normal shared-daemon Git access on this workstation
was restored with `codex app-server daemon restart` and verified for the parent
and navigation repositories. Use `codex --yolo` or `codex --yolo resume` for the
owner's requested permissions; `--no-daemon` is no longer required. The operations
guide records protected authentication, the verified recovery, and historical
fallbacks for future sub-projects.

## Initial direction

- Keep acquisition, alarms, and control running independently of an open browser.
- Use explicit data contracts so applications can evolve independently.
- Evaluate existing marine data standards and tools before introducing a custom
  bus or duplicating navigation and electrical logic.
- Keep raw CAN, multicast radar, and hardware protocols behind server-side
  adapters; the portal consumes authenticated browser-compatible interfaces.
- Establish a read-only data path first, then add tested alarm and control rules.
- Measure CPU, RAM, storage, and network load on the Pi before combining expensive
  radar rendering, SDR processing, indexing, or a possible local AI workload.

Upstream research and compatibility questions are tracked in
[application scopes](docs/projects.md) and
[Pi commissioning](docs/operations/pi-commissioning.md). No project license has
been selected yet; upstream software and chart/document licenses remain distinct.
