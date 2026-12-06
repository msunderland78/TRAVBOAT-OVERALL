# BOATPI5 Wi-Fi assessment and address continuity

Date: 2026-12-06. Status: hardware/scan and isolated configuration checks pass;
the owner's WPA3 fast-transition SSID does **not** associate with the current
Pi software/driver combination. No persistent network change has been applied.
The overall repository owns host networking; SDR owns the motivating radio work.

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

## Observed hardware and authentication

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

The next useful comparison is an AP offering ordinary WPA3-SAE on VLAN 5,
either alongside FT-SAE or on a separate SSID without mandatory FT. That keeps
WPA3 and required management-frame protection. The owner has been asked which
AP option is available; no AP configuration change has been made. If the AP
must remain unchanged, investigate a supported Pi-side FT fix before proposing
a package/driver replacement. Do not assume plain SAE has passed yet.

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
This proves configuration generation only. No bond exists on the live host,
and actual association while enslaved, failover, failback and boot are untested.
Carrier monitoring alone also does not prove gateway reachability.

If this specific Wi-Fi driver cannot operate reliably as a bond member, a
controlled one-at-a-time move of the address/default route between interfaces
is a fallback. Route metrics alone with duplicate static addresses are not the
selected design. Stable addressing does not promise uninterrupted audio/TCP
during association or failover; measure interruption and browser recovery.

## Implementation and validation gates

1. Resolve authentication and prove `wpa_state=COMPLETED`, selected 5 GHz
   frequency, SAE/FT-SAE and PMF on the actual Pi. Confirm the installation's
   regulatory country before setting one; the current global domain is `00`.
   An association test does not prove fast roaming between access points.
2. Verify AP VLAN mapping, client isolation and reachability. Use a separate
   temporary, non-conflicting address or an isolated test path, with explicit
   source/interface checks so replies cannot silently use Ethernet. Do not
   assign the production address simultaneously to wired and wireless links.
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

## Cleanup and evidence

Transient capability/association services were stopped. Temporary host
credentials, control sockets and isolated Netplan output were removed. No
Netplan file, permanent service, host package or application release changed.
`iw` was downloaded from the configured Ubuntu APT repository and extracted
temporarily for capability queries; it was not installed. Live RF tasks were
not retuned or stopped by these network checks.

After the probes, all five SDR/navigation containers are healthy with zero
restart counts, and their parent units/timers/socket are active. Private raw
evidence and probe helpers are in the SDR checkout's ignored
`local/validation/wifi/` and `local/dev/wifi-*.py`. The Wi-Fi credential is in
ignored mode-0600 `local/access/wifi.json`; never add it or debug logs to Git.
Connection to the owner's SSID, Wi-Fi application reachability, failover and
third-floor reception remain open.
