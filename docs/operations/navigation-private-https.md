# Private navigation HTTPS bench

The owner requested iPad/iPhone browser access without device SSH tunnels,
permits routed private subnets, and accepts temporary self-signed trust. See
[ADR 0005](../decisions/0005-navigation-private-https-bench.md). The child owns
OpenCPN/display behavior; this repository owns the HTTPS entry.

## Installed entry

- Signed Ubuntu `resolute-security` packages: ARM64 `nginx` and `nginx-common`
  **1.28.3-2ubuntu1.14**. These were the only added packages; none was upgraded.
  Installed copyright records identify upstream NGINX as BSD-2-clause, with
  component-specific notices retained under `/usr/share/doc/nginx/`.
- Dedicated `navigation-web.service` is enabled with bounded restart attempts.
  The distribution `nginx.service` is masked; no default port-80 site started.
- Only the inspected private IPv4 address listens on TCP 443. RFC1918 sources
  are permitted; other sources denied. No wildcard/IPv6 listener, router change
  or public forwarding was configured. Routed private access needs no Mac relay.
- UID/GID 1000 matches the inspected socket owner. The service has only
  `CAP_NET_BIND_SERVICE`, a read-only system view and writable runtime directory.
  Owner-only directories and mode-0600 backend sockets remain unchanged.
- NGINX proxies HTTPS/WebSocket over the existing Unix socket and verifies its
  pinned localhost certificate. VNC password authentication gates the desktop;
  static viewer assets contain no secrets. Native VNC remains SSH-only.

Render the [NGINX template](../../infra/nginx/navigation-bench.conf.example) and
[unit template](../../infra/ubuntu/navigation-web.service.example) using inspected
addresses, UID/GID and paths. Private installed config/key/certificates are mode
0600 in the navigation host's private web directory. The child's ignored access
file records the actual URL. Never serve the repository as a web root.

Temporary trust uses a self-signed root and a server certificate with the
inspected IP SAN, serverAuth, SKI and AKI, valid for 30 days. The root signing key
stays on the Mac. The private CSR/server key are retained for the owner's later
internal-CA process; confirm SANs before signing. The downloadable Apple profile
contains only the public root certificate, no management payload/private key.
The owner handles installation and [Apple's explicit trust step](https://support.apple.com/en-us/102390).
Replace temporary trust through the internal CA before expiry.

## Validation and operations

NGINX syntax, exact private binding, verified HTTPS, fresh noVNC HTML/JS/CSS,
authenticated WebSocket/RFB and wrong-password rejection passed. A loopback-bound
source received 403; private Mac access succeeded. The public profile matched
the local artifact. OpenCPN and its two containers remain healthy. The owner
reports the supplied website works great, scales perfectly and the certificate
worked fine. The informal browser trial is accepted; device-specific results
were not supplied, and the full mobile matrix is deferred.

Initial startup rejected read-only default FastCGI temp paths; all temporary
paths now use the service runtime directory. Strict Python 3.14 TLS rejected
the first leaf's missing AKI; reissuing with AKI/SKI passed without disabling
verification. An overlapping navigation start canceled a planned display stop;
the child rollback restored the prior selection and a sequential retry passed.
Raw evidence is private in the child's `local/validation/2026-12-05-opencpn-followup/`.

Validate configuration as the service user, then reload `navigation-web.service`.
Preserve explicit HTTP/1.1, WebSocket headers and timeouts per
[NGINX's documentation](https://nginx.org/en/docs/http/websocket.html), plus
backend certificate verification. Stop/disable only this unit to remove the
HTTPS entry; the existing Mac SSH paths and desktop remain available.
Do not unmask the default site or expose raw VNC as a workaround. Back up private
config/certificates outside Git. Host reboot, VPN/IPv6, full mobile acceptance,
production roles/rate policy, recovery and soak remain open.
