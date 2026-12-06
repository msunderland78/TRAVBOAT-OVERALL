# BOATPI5 Wi-Fi and static-address continuity

Date: 2026-12-06. **Status: Wi-Fi selected, deployed and confirmed.**
The owner clarified that dependable Wi-Fi for third-floor SDR work with USB-C
power is the immediate need; fast automatic switching is unnecessary.
[ADR 0013](../decisions/0013-boatpi5-selected-wifi.md) and the
[recovery runbook](../../infra/network/README.md) record the final choice.
The parent owns networking; SDR owns reception work.

## Current runtime

The existing static IPv4 address/prefix, gateway and three DNS servers are on
**`wlan0` only**. Ethernet `eth0` and VLAN 5 `eth0.5` have no IP/DHCP/RA/link-local
configuration and are optional. Wi-Fi is restricted to 5 GHz and uses the owner's
replacement WPA2-Personal/CCMP SSID. The AP maps the ordinary station to VLAN 5;
there is no wireless VLAN subinterface. The final runtime has no bond and no
association/failover helper. Plugging Ethernet in does not select wired management.

Netplan/networkd starts the generated supplicant service; wait-online selects
`wlan0`, including routable/DNS readiness. `/etc/netplan/90-travboat-network.yaml`
and generated `/run/netplan/wpa-wlan0.conf` are 0600. Generated networkd files
are 0640 with the appropriate ownership. Exact address/SSID/password remain in
private configuration. All website URLs, ports, TLS/login policies and container
releases retain their existing values.

The root-only transaction `/var/lib/travboat-network/wifi-20261206-c/` holds the
original wired Netplan files, checksums, reviewed candidate and action logs.
Its state is **confirmed** and the timed rollback is inactive. The earlier bond
trial was rolled back with exact original-file checksum verification before
preparing this Wi-Fi migration. The trial association service was disabled and
removed. No Ethernet-restore timer or unattended test remains active.

For an explicit return to Ethernet, attach the known VLAN 5 wired trunk, arrange
console access, and use the documented rollback helper against this transaction.
It removes the Wi-Fi configuration and restores the original wired files. A
stale controller binding may need Pi-specific cleanup; do not assume a cable
change alone restores management. Retain the backups. Do not resume automatic
failover work unless the owner selects it.

## Validation and limits

- Fresh SSH reaches the same production address over Wi-Fi. Address/default-route
  inspection proves that Ethernet cannot silently carry the management session.
- Verified-TLS SDR login, Home and API state pass. Navigation HTTPS and native
  X509Plain VNC login pass. SMB TCP connectivity passes; this is not a repeated
  file-transfer acceptance.
- All five SDR/navigation containers retain IDs, start times, images and zero
  restart counts; all are healthy. The seven checked parent services/timers are
  active. No app release, RF task, navigation feed or shared export changed.
- Completed WPA2 association and Netplan validation pass. Existing DNS values
  are preserved and public-name resolution works. The Pi's internal `.local`
  query failed during testing; direct-IP URLs work. Its wired comparison was
  not completed, so this is not established as a Wi-Fi regression.
- Original-file rollback was actually exercised before the final migration.
  Fourteen parent tests cover the scaffold and migration guards. The child
  scaffold/link/hash checks pass; no new radio or browser implementation changed.

The owner subsequently moved the Pi upstairs and reported it online. The SDR
weather task verified recent boot (542 seconds uptime at first observation),
default route on `wlan0`, NTP synchronized, all five app/navigation containers
healthy and all seven relevant parent units/timers active. Wi-Fi signal was
approximately −71 dBm in one observation. Weather live browser playback passes;
see [child evidence](../../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-weather.md).
No network configuration or controller change accompanied this check. Some
container start times precede clock correction; do not infer recovery time from
those timestamps. Physical cabling/power were handled by the owner, not inspected
by the agent. AP loss/roaming, sustained continuity and intelligible CH 16
reception remain open. Automatic failover remains deferred.

## Trial findings retained for future work

The controller is Catalyst 9800-CL IOS XE 17.15.6 (SMU patched). The boat SSID's
shared policy already has DHCP Required disabled. A retained DHCP test binding
initially blocked static-IP traffic; clearing only that Pi record restored it.
An active/backup bond subsequently passed Wi-Fi application access at the same
IP, but repeated Ethernet failback stalled with a stale wireless MAC path.
Controller-side Pi-specific record clearing/deauthentication restored access.
The precise controller/firmware interaction is not isolated.

A dedicated-policy trial used `no ip mac-binding`, `passive-client` and VLAN 5
ARP broadcasts per Cisco's [IP binding](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/17-15/config-guide/b_wl_17_15_cg/m_ip-mac-binding.html)
and [local-mode ARP](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/17-15/config-guide/b_wl_17_15_cg/m_disable-ip-learn-in-local-mode.html)
guidance. It did not establish reliable failback. Both original WLAN mappings
were restored, the temporary policy removed and the ARP-broadcast VLAN list
restored to empty. No controller startup configuration was written. The selected
Wi-Fi runtime uses the original shared policy and needs no controller credentials.

A host helper that disconnected Wi-Fi on Ethernet return also failed automatic
recovery: the Pi reported disconnected while the controller retained a station.
An ordered-release trial did not establish a remedy. The experimental sources
and evidence remain private and are not installed as the final design.
No claim of reliable automatic failover or a proven Cisco software defect is made.

The initial migration wrapper propagated umask 077 into Netplan, producing
networkd permission failures and loss of IPv4 access. Verified-host-key IPv6
access enabled restoration of the original files/routes. The corrected helper
uses umask 022 for Netplan while protecting source secrets; a regression test
covers it. A later helper trial's administrative-carrier EINVAL issue was also
corrected, but that helper was ultimately removed. These are implementation
errors observed during trials, not radio hardware limitations.

Credentials, raw host/controller output, captures and private experiment sources
stay under ignored SDR `local/access/`, `local/validation/wifi/` and `local/dev/`.
Selected final evidence uses `selected-wifi-*` and `access-selected-wifi.json`.
The earlier probe notes below are historical, superseded by this current state.

## Historical replacement SSID validation

The owner supplied a new SSID/password after the FT-SAE failure. Its observed
security is **WPA2-Personal/CCMP**, not WPA3; the probe used `WPA-PSK` with PMF
optional. Do not describe this successful connection as WPA3 or FT validation.
Exact credentials and SSID remain in private storage.

Three bounded checks pass on the actual onboard radio:

1. Standalone association completes on **5180 MHz/channel 36**, reporting
   `key_mgmt=WPA2-PSK`, CCMP, approximately **−46 dBm**, 80 MHz width and a
   reported 390 Mbit/s link rate. The link rate is not measured throughput.
2. With only the Wi-Fi radio temporarily moved into a separate Linux network
   namespace, DHCP supplies an address in the expected VLAN 5 subnet. All four
   gateway pings return through `wlan0`, with no Ethernet interface available
   inside that namespace. The gateway's MAC also matches the one observed on
   wired VLAN 5. RTT is approximately 7.6–155.8 ms in this short probe.
3. A second isolated namespace uses `wlan0` as the sole member of an
   active/backup `bond0`, with active MAC policy and 100 ms carrier monitoring.
   The normal supplicant command associates without an extra bridge argument;
   DHCP on `bond0` and four of four gateway pings pass. RTT is approximately
   9.0–117.6 ms. This proves Wi-Fi membership/traffic in the bond, not wired
   failover, failback, roaming, throughput or application-session continuity.

DHCP release packets were sent after both namespace probes. Temporary units,
bond, namespaces, credentials and extracted `iw` files were removed; `wlan0`
was restored to the host. The production IPv4 address and Ethernet routes did
not change. Standalone association briefly created an automatic IPv6 link-local
address; no production IPv6 address/default route was configured by the probe.
All five app/navigation container IDs/start times are unchanged, health is
healthy, restart counts are zero and parent units remain active.

No persistent Wi-Fi connection is enabled yet. The next step is the reviewed
production bond/address migration and actual wired-to-wireless testing below.
The original FT-SAE incompatibility no longer blocks testing this replacement
network, but ordinary WPA3-SAE remains untested.

## Purpose and existing network

The owner reports the SDR receiver is in the basement, about five miles from
water. They want to move BOATPI5 and its receiver upstairs for a better VHF
location, where wired VLAN 5 is unavailable. They provide a VLAN 5 SSID using
5 GHz WPA3-Personal with 802.11r, and want to retain the existing BOATPI5 address.
Improved placement is a reception experiment, not a guarantee of CH 16 voice.

The observed management connection is a static private IPv4 address on
`eth0.5`, VLAN ID 5 over `eth0`, with the default route on that interface.
`systemd-networkd` manages Netplan configuration; NetworkManager is absent.
There is no configured Wi-Fi network or address on `wlan0`. Preserve both the
cloud-init Netplan file and its later local VLAN override when designing the
eventual replacement; editing just one file may leave merged settings behind.
Exact addresses, filenames, SSID, BSSIDs and credentials remain private.

The access point normally maps this SSID's client traffic onto wired VLAN 5.
The Pi joins as an ordinary wireless client; a `wlan0.5` tagged interface is
not implied. Verify the AP actually bridges to the same broadcast domain and
allows the required local/routed access; SSID visibility does not prove that.
See the [SSID/VLAN mapping explanation](https://documentation.meraki.com/Wireless/Design_and_Configure/Configuration_Guides/Client_Addressing_and_Bridging/VLAN_Tagging_on_MR_Access_Points).

## Initial hardware and FT-SAE authentication findings

| Item | Observed result |
| --- | --- |
| Host | Pi 5 ARM64, Ubuntu 26.04.1, kernel `7.0.0-1024-raspi` |
| Radio | Onboard BCM43455 family SDIO, `brcmfmac` |
| Firmware | `7.45.265`, firmware ID `01-b677b91b` |
| Userspace | `wpasupplicant 2:2.11-0ubuntu5`, Netplan `1.2-1ubuntu5` |
| RF state | Unblocked; 2.4/5 GHz and VHT capabilities reported |
| Selected SSID observation | 5180 MHz/channel 36, approximately −43 dBm at the current location |
| Advertised authentication | FT-SAE with CCMP and SAE H2E indication; selected BSS offers FT-SAE only |
| Association | Both bounded attempts fail during authentication-suite selection; no completed association |
| Address/routing | Wi-Fi remains without an address; Ethernet routes unchanged |

The [Pi 5 specification](https://www.raspberrypi.com/products/raspberry-pi-5/)
confirms dual-band 802.11ac. The actual kernel reports SAE support, but the
supplicant's key-management capability list omits SAE/FT-SAE. That list alone
does not establish whether ordinary WPA3 can work: there is a known distinction
between SAE feature flags and the key-management bitmap.

Two temporary, root-only supplicant configurations requested SAE/FT-SAE with
required protected management frames, restricted to channel 36. The second
also enabled both SAE password-element methods with `sae_pwe=2`. Neither
assigned an IP, ran DHCP, changed the Ethernet route, or restarted networkd.
Both reported `WPA: Failed to select authenticated key management type` before
password authentication. This is not evidence of an incorrect password.

Debug evidence shows AP key management `0x800` (FT-SAE), configured `0xc00`
(SAE/FT-SAE), and available `0x0`. The driver flags expose SAE but neither
`WPA_DRIVER_FLAGS_SME` nor `WPA_DRIVER_FLAGS_UPDATE_FT_IES`. Upstream
[hostap 2.11 selection logic](https://chromium.googlesource.com/external/w1.fi/cgit/hostap/+/refs/tags/hostap_2_11/wpa_supplicant/wpa_supplicant.c)
masks FT choices in that condition. This explains the observed rejection;
it does not prove that all Pi firmware or all WPA3 networks fail.

A [historical brcmfmac FT-SAE change](https://android.googlesource.com/kernel/common/+/4b51de063d5310f1fb297388b7955926e63e45c9)
and the [SAE capability-reporting issue](https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1147955)
are relevant background, not validated fixes for this Ubuntu installation.
The latter's upstream patch changes D-Bus reporting, not this standalone
FT-selection gate. No kernel, firmware or supplicant package was replaced.

The initial proposed comparison was an AP offering ordinary WPA3-SAE on VLAN 5,
either alongside FT-SAE or on a separate SSID without mandatory FT. That keeps
WPA3 and required management-frame protection. The owner instead supplied the
replacement WPA2 network tested above. No AP setting was changed by the agent.
If FT remains a requirement, investigate a supported Pi-side fix before
proposing a package/driver replacement. Do not assume plain SAE has passed yet.

## Keeping the existing address

The same IPv4 address can be retained across wired and wireless access to the
same subnet. A candidate is an **active/backup bond**:

```text
eth0 trunk -> eth0.5 ----------- preferred member --+
                                                 +-> bond0 -> existing BOATPI5 IP
wlan0 -> VLAN 5 Wi-Fi SSID ---- backup member -----+
```

The address/default route would belong only to `bond0`; neither member would
have an independent copy. This preserves application URLs, certificate IP
names and private host bindings, subject to actual connectivity validation.
Do not bond the raw Ethernet trunk to the untagged Wi-Fi connection: the wired
member is its VLAN 5 subinterface. Other future equipment VLANs remain separate.

Use active/backup mode with Ethernet preferred. The candidate uses
`fail-over-mac-policy: active`, preserving each member's hardware address;
the bond adopts the active member's MAC. Gratuitous ARP updates neighbors
after a switch. This avoids assuming the Wi-Fi driver accepts MAC changes.
MAC-based switch/AP controls and ARP refresh still need validation. The
[kernel bonding guide](https://www.kernel.org/doc/html/latest/networking/bonding.html)
describes these behaviors and the risk of lost ARP notifications.

An ordinary bridge is not the default solution. Transparent forwarding of
other devices' MAC addresses through a Wi-Fi station needs matching client/AP
four-address support; see [Linux wireless documentation](https://wireless.docs.kernel.org/en/latest/en/users/documentation/iw.html#using-4-address-for-ap-and-client-mode).
The current Docker applications use host bindings and routed/NAT bridges;
they do not need their container MAC addresses exposed to the access point.

On the actual Pi, `netplan generate --root-dir <temporary-directory>` accepts
a placeholder candidate containing `eth0.5` and `wlan0` as bond members,
Ethernet primary, active MAC policy, five gratuitous ARPs and 100 ms link
monitoring. Generated configuration contains `Bond=bond0` on both members,
`PrimarySlave=true` on Ethernet and SAE/required PMF for Wi-Fi. See
[Netplan's reference](https://netplan.readthedocs.io/en/stable/netplan-yaml/).
This proves configuration generation only. The subsequent isolated Wi-Fi-only
bond probe above establishes association/DHCP/gateway traffic while enslaved.
No production bond exists on the host; wired failover, failback and boot remain
untested.
Carrier monitoring alone also does not prove gateway reachability.

If this specific Wi-Fi driver cannot operate reliably as a bond member, a
controlled one-at-a-time move of the address/default route between interfaces
is a fallback. Route metrics alone with duplicate static addresses are not the
selected design. Stable addressing does not promise uninterrupted audio/TCP
during association or failover; measure interruption and browser recovery.

## Implementation and validation gates

1. Authentication on the replacement WPA2 SSID now passes. Preserve its actual
   security settings; a future WPA3 change needs separate SAE/PMF validation.
   Confirm the installation's regulatory country before setting one; the
   current global domain is `00`.
   An association test does not prove fast roaming between access points.
2. Isolated DHCP and gateway reachability now pass on the expected VLAN 5
   subnet. Still verify client isolation and inbound/routed application access.
   Retain explicit source/interface checks so replies cannot silently use
   Ethernet. Do not assign the production address simultaneously to wired
   and wireless links.
3. Review all Netplan inputs, service address/interface dependencies, DNS,
   firewall rules, Docker bindings and startup ordering. Prepare a parent-owned
   configuration and backup/restore procedure. Keep credentials in root-only
   host configuration and ignored workstation storage. Finalize an ADR when
   selecting the persistent topology.
4. Arrange physical/local recovery and arm a timed restoration before moving
   the management address. Apply only the reviewed network change, retaining
   the existing address on the selected logical interface. Confirm new SSH and
   verified HTTPS sessions before cancelling rollback. Do not rely solely on
   Netplan's rollback for a virtual-interface topology change.
5. Check SDR HTTPS/login/Home/live audio, navigation HTTPS/native access and
   SMB at unchanged URLs/ports. Verify container IDs and service health remain
   stable, then test controlled Ethernet loss/failback and Wi-Fi reassociation.
   Measure interruptions and ensure there is exactly one production address
   and a working route. Broadening inbound access is not required.
6. Once those pass, move upstairs with the owner. Recheck Wi-Fi signal/loss and
   bounded VHF reception there. Schedule boot/offline-AP recovery separately;
   no unattended reboot, soak or physical move is implied by this assessment.

## Historical probe cleanup and evidence

Transient capability/association services were stopped. Temporary host
credentials, control sockets and isolated Netplan output were removed. No
Netplan file, permanent service, host package or application release changed.
`iw` was downloaded from the configured Ubuntu APT repository and extracted
temporarily for capability queries; it was not installed. Live RF tasks were
not retuned or stopped by these network checks.

After the probes, all five SDR/navigation containers are healthy with zero
restart counts, and their parent units/timers/socket are active. Private raw
evidence and probe helpers are in the SDR checkout's ignored
`local/validation/wifi/` and `local/dev/wifi-*.py`. Replacement results use the
`boatpi-*` names, including association, path, bond and service snapshots.
Wi-Fi credentials are in ignored mode-0600 `local/access/wifi*.json`; never add
them or debug logs to Git. Permanent connection, Wi-Fi application reachability,
failover and third-floor reception remain open.
