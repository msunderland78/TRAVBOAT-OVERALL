# ADR 0004 — isolated navigation bench access

The desktop's internal-only internet isolation was subsequently refined by
[ADR 0009](0009-navigation-outbound-internet.md) at the owner's explicit request
for normal outbound internet/chart downloads. Keep the internal display bridge
and current inbound access protections; do not restore the old download block.

The native SSH-only restriction in this checkpoint was subsequently refined by
[ADR 0006](0006-navigation-native-tls.md) for owner-authorized direct X509Plain
access restricted to 192.168/16. Other decisions below retain their scope.

- Status: accepted for the disposable desktop proof; production access pending
- Date: 2026-12-04
- Basis: owner authorized implementation and MacBook testing; subsequently
  authorized the existing BOATPI5 password for sudo while retaining SSH key login.

## Decision

Start the navigation workbook with one isolated Xfce/TigerVNC desktop and a
separate TLS noVNC helper. Expose mode-0600 Unix sockets beneath owner-only host
directories; publish no Pi TCP ports. Reach both through the existing verified
SSH connection with local Mac TCP-to-remote-socket forwarding, including over
the owner's external routed VPN infrastructure. Keep an internal Docker bridge,
no navigation feeds, no mapped USB/DRI, and no new Pi VPN or LAN listener.

The parent owns the dedicated boot-start unit and host storage/access record.
The navigation repository owns the images, Compose, profiles, session credential,
Mac guide and tests. Use sudo for Docker through the existing account, without
adding Docker group membership or changing sudoers. SSH host-key and TLS
verification remain enabled.

The bench TLS certificate has localhost/loopback names and is saved privately.
Its pinned trust can be checked by tools; Mac/browser trust and usability still
require real-client validation. SSH authenticates access to both page and
WebSocket, and VNC has a separate session password. This is a temporary access
boundary, not the shared NGINX portal or production LAN access contract.

## Consequences and validation

Containers use bounded `on-failure:3` restart policies. The dedicated systemd
unit starts retained images at host boot without downloading or rebuilding;
host reboot and recovery must still be tested in the workbook's later step.
Stopping/disabling this unit and stopping only its Compose project rolls back
the service without deleting profile data or changing unrelated workloads.

Do not expose these backend ports to the LAN to work around a client issue.
Parent HTTPS/NGINX, authenticated shared access, denied-source testing, IPv6,
Tailscale and DMVPN route proofs remain separate acceptance work. The MacBook
is first; the owner reports an iPad Air M4 on iPadOS 27.2.1 for later tests.
Neither chart usability nor navigation-data acceptance follows from this proof.

## Runtime refinement

The initial Docker 29.10.1 experiment accepted requested loopback port bindings
but created no host listeners for containers attached only to the internal
bridge. Rather than adding an externally connected network, use the supported
TigerVNC and websockify Unix sockets with OpenSSH forwarding. Record this failed
experiment and validate native/TLS/WebSocket access through the replacement.

## Authorized GPU comparison

The owner explicitly requested V3D rendering after the CPU-rendered OpenCPN
bench showed degraded pan/zoom comfort. Permit the application comparison to
receive only the directly inspected V3D render node with read/write access and
its numeric supplementary group. Keep non-root execution, dropped capabilities,
read-only root, isolated network and private SSH-forwarded access. Do not change
host group membership or device permissions, map all of `/dev/dri`, or expose
USB/navigation devices. A separate comparison HOME/access directory protects
the running baseline. Verify the actual application renderer and focused
behavior before selecting the comparison for the parent service.

The focused comparison subsequently passed with actual OpenCPN V3D rendering,
corrected chart display, authentication and recreation. The parent application
service now selects that project on the existing sockets; the software baseline
is stopped with separate state and saved selectors. This selects a bench runtime,
not full software acceptance. The owner subsequently confirms both Mac clients
are much better, with TigerVNC perhaps slightly faster than Firefox. Formal
workflow ratings and the broader workbook remain open. See the child's current
handoff for the immutable runtime revision and its application record for GPU
settings, failures and rollback.
