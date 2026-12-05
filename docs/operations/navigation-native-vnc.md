# Private native TigerVNC entry

The later [browser performance change](../decisions/0007-navigation-browser-primary-stream.md)
uses this same primary stream through a private verified-TLS adapter. Native
listener/filter/authentication are unchanged; the old secondary VncAuth server
is retained for legacy native SSH only. Browser default scaling remains local.

The owner authorized native access without SSH, restricted to `192.168.0.0/16`.
[ADR 0006](../decisions/0006-navigation-native-tls.md) records the boundary.
The owner confirms OpenCPN opens and fills the maximized TigerVNC window.
The child [guide](../../PROJECTS/OpenCPN-qtVlm/docs/direct-vnc.md) and
[test record](../../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-direct-vnc.md)
contain application details and runtime image identity.

## Host services

Render [navigation-vnc.socket.example](../../infra/ubuntu/navigation-vnc.socket.example)
and [navigation-vnc.service.example](../../infra/ubuntu/navigation-vnc.service.example)
with inspected private IPv4, socket path and existing socket owner UID/GID.
Install as `navigation-vnc.socket` / `navigation-vnc.service`. The socket alone
is enabled; it starts the proxy service when a permitted client connects.
There is no extra NGINX stream module or new host package. The socket uses
`FreeBind=yes` for its exact private address so it can start before the address
is assigned. It does not order itself after a normal service/network-online,
which would conflict with the socket target during boot. The activated proxy
service waits for navigation instead. A controlled host reboot on December 5
verified automatic navigation/socket startup and successful native TLS access;
no manual service start or viewer was needed for OpenCPN to start.

The socket has `IPAddressAllow=192.168.0.0/16`, `IPAddressDeny=any`, and IP
accounting. The service repeats the restriction for sockets it creates. On
systemd, filtering on an inherited listener must be configured on the **socket
unit** itself. The proxy uses the existing owner-only Unix endpoint, 16 concurrent
connections maximum, no capabilities, no-new-privileges and a read-only filesystem.
It does not terminate TLS, read the password hash, or weaken certificate checks.

The child supplies X509Plain-only native authentication and a separate internal
legacy endpoint for native SSH fallback. HTTPS uses its verified primary-stream
adapter with full-password PAM authentication. Do not forward the legacy socket
onto a network listener. No public forwarding, wildcard or IPv6 bind is configured.
The user's existing routed gateways remain the network design.

## Installation and verification

1. Retain previous child selectors/image and a consistent HOME backup. Install
   and test the child direct-native profile before publishing the socket.
2. Verify the inspected private address and available port 5901; render the two
   unit templates. Run `systemd-analyze verify`, then `systemctl daemon-reload`.
3. Inspect kernel/systemd BPF support and enable/start `navigation-vnc.socket`.
   Immediately exercise an excluded source and disable the listener if it is
   accepted. The deployment's excluded-source test explicitly bound a host
   connection to 127.0.0.1 before connecting to its private address: it timed out.
   An actual Mac source within 192.168/16 connected successfully.
4. Confirm `systemctl show navigation-vnc.socket` reports the exact listener,
   allow/deny rules and working packet accounting. Recheck the real listener
   with `ss -lntp`; do not infer enforcement from unit syntax alone. Systemd can
   warn and continue when BPF filtering is unavailable on a different kernel.
5. Test X509Plain is the sole offered mode, trusted name/chain and full-password
   success, wrong-password-tail/user rejection, untrusted CA/name rejection,
   framebuffer, native resizing and the HTTPS single-login regression.
6. Verify application health, routes/charts/settings, disabled inputs and the
   original device/capability isolation. Check actual Mac use before closing.

This deployment verified systemd **259.5-0ubuntu3.4**, actual BPF allow/deny
behavior, socket activation and all the focused checks above. The service is
unprivileged UID/GID 1000. The Mac's saved default uses the direct entry and scoped
CA; no password was saved in that profile. Initial Mac app-only “No route to host”
cleared on retry. Its Local Network setting was already enabled and was unchanged.
The owner then completed the secure login and confirmed full-window operation.

Only the new native entry is restricted to the owner's 192.168/16 selection.
The [private HTTPS entry](navigation-private-https.md) keeps its previous policy
and port 7843. It passed full login, non-cacheable credential handoff, destination
pinning, WebSocket authentication and actual chart framebuffer checks after the
child switch. No repeat physical iPad/iPhone campaign was required.

## Credentials, renewal and recovery

The owner explicitly selected the existing BOATPI5 password for navigation.
The native PAM file is a dedicated mode-0600 copy of the existing SHA-512 crypt
HTTPS hash. No `GLOBAL.env`, plaintext password or host shadow file is mounted
into the desktop. Its single login name is explicitly allowed. Secret rotation
must keep HTTPS hash, native hash and legacy VNC secret coherent; recreate the
container when replacing bind-mounted secret inodes.

The same private-IP server certificate is used for browser and native TLS.
Its renewed private-CA chain expires **December 31, 2028 at 18:11:27 UTC**.
The Mac scoped CA has been replaced; earlier client roots/profiles retain their
original January 4, 2027 expiry and need replacement for the longer lifetime.
Move to the owner's internal CA or renew before expiry. Scope client CA trust;
never disable name/chain checks.
The issuing private key remains on the Mac. No credentials or certificates are
committed. Private deployment/rollback/evidence paths are indexed in the child's
handoff and ignored validation directory.

To remove native access, stop/disable `navigation-vnc.socket`, then stop
`navigation-vnc.service` to close accepted connections too. HTTPS remains usable.
For full rollback, stop `navigation.service` while its new selectors are still
installed, restore the saved earlier selectors, then start it on the retained
image. Restore the Mac's prior default if returning to SSH-native use. Do not
start retained old software/proof stacks against the selected access sockets.

Clean host reboot and certificate extension now pass; see the child
[recovery record](../../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-recovery-and-files.md).
Hard power recovery/restore, wider routed clients, CA migration and soak remain open.
Further access/VPN checks are owner-deferred.
All marine feeds, replay and physical outputs remain disabled.

Primary references: [systemd socket configuration](https://www.freedesktop.org/software/systemd/man/latest/systemd.socket.html),
[systemd socket proxy](https://www.freedesktop.org/software/systemd/man/latest/systemd-socket-proxyd.html),
[systemd IP filtering](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html#IPAddressAllow=),
[TigerVNC server](https://tigervnc.org/doc/Xvnc.html),
[TigerVNC viewer](https://tigervnc.org/doc/vncviewer.html).
