# ADR 0013: Select Wi-Fi for the upstairs SDR bench

Date: 2026-12-06. Status: accepted and deployed; Wi-Fi-only boot/move untested.

## Context

The owner wants BOATPI5 upstairs for SDR reception, powered by a USB-C adapter,
while keeping its existing static IP and website URLs. After failover trials,
they clarified that fast automatic switching is unnecessary: dependable Wi-Fi
for the third-floor SDR work is the immediate requirement.

The replacement 5 GHz WPA2-Personal SSID authenticates and carries static-IP
application traffic. The original FT-SAE-only SSID failed on the observed driver
path; this does not establish ordinary WPA3 compatibility. A wired/Wi-Fi bond
could use the same IP on either link, but automatic Ethernet failback repeatedly
stalled with a stale wireless address path. Controller policy experiments and
a host association helper did not establish reliable automatic recovery.

## Decision

Select ordinary `wlan0` as the sole management interface. Move the existing
static IPv4 address/prefix, default gateway and three DNS servers from `eth0.5`
to `wlan0`. Keep Ethernet and its VLAN 5 interface without addresses, DHCP, RA
or link-local configuration. Do not configure two copies of the address.
The AP maps the untagged Wi-Fi station to VLAN 5; no `wlan0.5` is needed.

Use Netplan/networkd and its generated supplicant service, with the protected
SSID/password configuration restricted to 5 GHz. Ethernet interfaces are optional;
network-online waits on `wlan0`. There is no bond or failover daemon in the final
runtime. Existing application bindings, ports, TLS, login, Docker images and
marine-data policies remain unchanged. No controller credentials are needed by
the Pi. Temporary controller policy/tag/ARP changes have been restored; the
original boat SSID and its policy remain selected.

The parent owns the network source, root-only backup and recovery procedure.
Render [the example](../../infra/network/boatpi5-wifi.yaml.example) privately;
never commit credentials, real addressing or raw controller configuration.
Apply through a reviewed checksummed transaction with independent timed rollback,
then confirm only after fresh SSH/HTTPS and service checks.

## Evidence and consequences

The production address and default route occur on `wlan0` only, with completed
5 GHz WPA2 association. Fresh SSH, verified SDR login/Home/state, navigation
HTTPS/native VNC login and SMB TCP connectivity pass. All five app containers
retain their IDs/start times/images, healthy state and zero restarts. Netplan
validation and generated permissions pass; the migration is confirmed and its
rollback timer stopped. See [operations](../operations/boatpi5-wifi.md).

Plugging Ethernet in does not switch management back to wired. Reverting is an
explicit operation using the preserved original files, with local recovery
available; earlier controller tracking behavior may require clearing the Pi's
stale record. Do not reintroduce automatic failover as routine cleanup.

The first upstairs/Wi-Fi-only boot, reception/coverage, AP loss/roaming and
sustained operation remain untested. Use a clean shutdown before removing power.
No host reboot, physical move or RF retune occurred during this network change.
