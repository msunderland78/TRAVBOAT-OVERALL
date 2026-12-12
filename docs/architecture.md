# System architecture

Status: proposed architecture, except for the repository boundaries accepted in
[ADR 0001](decisions/0001-repository-boundaries.md) and Cerbo Node-RED runtime
placement accepted in [ADR 0002](decisions/0002-cerbo-node-red-runtime.md), plus
shared Signal K integration in [ADR 0003](decisions/0003-shared-signal-k-integration.md). The isolated navigation
bench access boundary is accepted in [ADR 0004](decisions/0004-navigation-bench-access.md),
with owner-requested private HTTPS added by
[ADR 0005](decisions/0005-navigation-private-https-bench.md), and direct native
TLS under [ADR 0006](decisions/0006-navigation-native-tls.md). The dedicated SDR
website foundation is accepted under
[ADR 0010](decisions/0010-sdr-private-foundation.md), with exact-device receiver
status under [ADR 0011](decisions/0011-sdr-receiver-device-ownership.md). Bounded
NFM acquisition uses local IPC under [ADR 0012](decisions/0012-sdr-local-acquisition-ipc.md).
Received-voice acceptance and marine-data integration remain open.

## Target and ownership

The owner reports the onboard host BOATPI5 is a Raspberry Pi 5 with 16 GB RAM
running Ubuntu Server 26.04, with Docker and Compose configured and workstation
SSH public-key access. The [2026-12-04 inventory](operations/boatpi5-bench-inventory.md) directly verified
Pi 5/ARM64, Ubuntu 26.04.1, Docker 29.10.1, Compose 5.8.1 and NVMe storage.
Full host commissioning remains pending. Docker/Compose is available for suitable
workloads; host services may be needed for devices, multicast, or native graphics.
NGINX is the intended HTTP entry point. A private HTTPS navigation bench entry
is installed, alongside the independent SDR entry on private HTTPS 9443. SDR runs
child-owned NGINX/API and an isolated receiver/DSP container, with parent-owned
binding, self-signed leaf, startup, host metadata, protected IPC directory and
exact-device USB permissions/reconciliation. The receiver holds one dongle and
acquires only on explicit, bounded tasks. The general portal and full host
commissioning remain open.

The overall repository owns integration, shared infrastructure, the portal
shell, and system operations. Applications own their acquisition/decoding,
domain logic, storage migrations, and application-specific tests. A shared
service must have one named owner even when several applications consume it.

Electrical Node-RED flows will execute on the Cerbo GX MK3 using Venus OS Large.
The Pi hosts the shared portal and integration services. Their communication
interface and failure behavior still need specification.

The 2026-12-12 scope extension adds NAVTEX text and HF Weather Fax charts to the
SDR application. It reuses the existing website and exclusive receiver boundary;
no architecture/service change is selected. Disabled placeholders bring the deployed
shell to thirteen pages in `marine-pages-20261212`; only API was replaced. Future
MF/HF decoder and storage work belongs to the child, with cross-project consumers
separately agreed in [integration](integration.md).

## Proposed flow

```mermaid
flowchart LR
  browsers[PC / tablet / phone / TV browser] --> entry[Authenticated web entry / NGINX]
  entry --> portal[Portal and browser APIs]
  portal --> docs[Documents and maintenance]
  nmea[NMEA 2000 / ESP32 adapter] --> signalk[Shared Signal K service]
  signalk --> exchange[Shared telemetry interfaces]
  victron[Node-RED on Cerbo GX MK3] --> exchange
  sdr[SDR / AIS decoders] --> exchange
  exchange --> portal
  exchange --> nav[Navigation integration]
  exchange --> alarms[Alarm evaluation]
  alarms --> portal
  radar[Quantum radar VLAN] --> decoder[Radar adapter / renderer]
  signalk -->|Boat data| decoder
  decoder --> portal
  portal --> commands[Authorized command service]
  alarms -. explicit configured policy .-> commands
  commands --> controls[Domain controller and hardware interlocks]
```

Boxes describe responsibilities, not a committed list of containers. Signal K
is selected for the NMEA-to-radar boat-data path. Its runtime host, deployment
mode, and endpoint configuration remain to be selected. Other domain interfaces
may use adapters or APIs; avoid duplicating the selected marine data model.

## Data, control, and presentation

Adapters translate device protocols into documented data interfaces. Producers
identify the sensor or source, units, observation time, and quality. Consumers
must distinguish current readings from stale, missing, simulated, and invalid
data. Raw CAN addresses are not stable application identities.

The portal gets initial state through an API and updates through a streaming
interface where appropriate. Browser refresh rate is independent of acquisition
rate: coalesce high-rate telemetry, preserve alarm transitions, and bound queues.
Clients reconnect using a new snapshot or an explicit replay mechanism.

Radar imagery, audio, and SDR IQ data need separate bandwidth and storage plans;
they should not be wrapped into high-rate JSON telemetry messages. Browsers
consume a server-produced stream, image, or renderable data format. Desktop
navigation requires an explicit display/integration strategy.

Physical commands have their own authenticated path. A reading or alarm event
alone must not energize a relay. The owning controller validates state, command
age, authorization, interlocks, and acknowledgement. Specify behavior for lost
communications, restarts, and power loss before enabling an output. Equipment
and manual controls must remain usable when the portal is unavailable.

## Network and access

For the upstairs SDR bench, BOATPI5 uses selected Wi-Fi at its original static
management address under [ADR 0013](decisions/0013-boatpi5-selected-wifi.md).
The address/default route/DNS are on `wlan0` only; Ethernet is unaddressed and
an explicit backed-up rollback is required to return to wired. Automatic
switching is deferred. Application bindings and access policies are unchanged.


The navigation desktop now has normal outbound internet under owner-requested
[ADR 0009](decisions/0009-navigation-outbound-internet.md). The upstream firewall
is owner-managed. Its internal display bridge and authenticated inbound services
remain; no proxy/allowlist or extra outbound filtering layer was introduced.
Offline behavior is tested under WAN loss rather than enforced permanently.

The owner-selected navigation exchange share is implemented under
[ADR 0008](decisions/0008-navigation-exchange-smb.md): parent-owned standalone
SMB3 on private TCP 445, required encryption/signing and `192.168.0.0/16` sources.
It exports only the child's existing local exchange directory. Application
profiles/charts remain local and unshared; an SMB outage does not prevent desktop
startup. This is explicit file transfer, not a shared live navigation database.

Plan separate administration, browser-client, and equipment access boundaries.
The Pi will need an 802.1Q subinterface on the radar subnet; the physical NIC,
VLAN ID, addressing, switch configuration, multicast groups, and routing are
still unknown. Keep multicast scoped to the required equipment network.

The owner reports existing Tailscale and Cisco DMVPN access on dedicated hardware
outside BOATPI5. Use those gateways for the proposed navigation remote-access
path; no Pi VPN service is selected. Verify routes, source NAT, return paths,
private bindings, and actual firewall behavior during inventory. Application
authentication and HTTPS/RDP transport protection remain part of the access
design. Routine onboard operation must not require cloud authentication, external
CDNs, or a working internet link. Decide viewer/operator/admin permissions before
exposing write endpoints.

## Resource and failure budgets

Measure CPU, memory, storage writes, and bandwidth for each integration on the
actual Pi. Account for the OS, graphics, SDR DSP, radar decoding/rendering,
document indexing, and any future AI process; 16 GB is a constraint, not proof
that everything can run concurrently. Make experimental workloads optional.

Use persistent storage with defined retention and backup ownership. Containers
should recover from failure without repeatedly issuing commands. Record service
health, device freshness, disk pressure, temperature, and power-related events.
Keep UI availability distinct from equipment health.
