# Host networking, VLANs and multicast

## BOATPI5 selected Wi-Fi connection

The parent owns networking and recovery. [ADR 0013](../../docs/decisions/0013-boatpi5-selected-wifi.md)
selects Wi-Fi for upstairs SDR work at the existing static address. Read
[operations](../../docs/operations/boatpi5-wifi.md) for actual state and evidence.
Automatic wired/Wi-Fi switching is deferred; the experimental bond/helper are
not part of the selected runtime.

`boatpi5-wifi.yaml.example` places the inspected static address, default gateway
and DNS on `wlan0` only. Ethernet `eth0` and tagged VLAN 5 `eth0.5` remain optional
and unaddressed. The AP maps the ordinary wireless station to VLAN 5. Never apply
the placeholder file or merge it over an old Ethernet addresses/routes block.

1. Render a mode-0600 private candidate from the inspected host configuration
   and protected Wi-Fi credential. Install the reviewed migration helper under
   root-only `/var/lib/travboat-network/`.
2. Run `boatpi5-network-migration.py prepare <change-directory> --candidate <private-file>`.
   It backs up/checksums all original Netplan inputs and validates the candidate
   in an isolated root. Unexpected additional inputs or changed originals stop
   the transaction.
3. Run `apply <change-directory>` in a detached systemd oneshot. It arms an
   independent ten-minute wired rollback before replacing the inputs. Arrange
   local recovery; do not reboot while a transient rollback timer is armed.
4. Verify fresh SSH and authenticated HTTPS, sole ownership of the static IP,
   default route/DNS, association, startup ordering, permissions and unchanged
   application/container health. Test the active path explicitly.
5. Run `confirm <change-directory>` only after acceptance. It stops rollback.
   Retain the backup and manifest. If checks fail, use `rollback <change-directory>`
   in a detached service. Rollback also cleans legacy trial bond/helper state.

Current protected change directory: `/var/lib/travboat-network/wifi-20261206-c`.
The installed helper is `/var/lib/travboat-network/network-migration.py` and
source Netplan file `/etc/netplan/90-travboat-network.yaml`.
To revert deliberately, attach the known wired VLAN 5 trunk and arrange console
access before invoking rollback. It removes Wi-Fi addressing and restores the
original files; a stale controller record may also need Pi-specific cleanup.
Connecting a cable alone is not a rollback or an automatic switch.

The Netplan subprocess uses umask 022 so unprivileged networkd can read generated
files. Candidate/source Wi-Fi credentials stay 0600; backups/logs stay root-only.
Six focused tests cover changed-input guards, rollback and the generated-file
permission regression. This helper is for the reviewed host, not a general
network-management daemon.

## Future equipment network

Raymarine radar still needs a separately specified Pi 802.1Q network. The
management VLAN above does not select the radar VLAN. Exodus Radar with mayara/
Signal K remains the starting point. Coordinate ESP32, Cerbo and shared-service
boundaries with [the integration plan](../../docs/integration.md).

Record NIC, switch tagging, VLAN/subnet, addressing, MTU, multicast/IGMP, routing
and firewall requirements before implementation. Verify source-interface
selection and multicast reception. Keep captures in bounded ignored storage and
preserve recoverable management access.
