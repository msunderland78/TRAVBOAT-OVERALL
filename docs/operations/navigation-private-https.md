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
- Only the inspected private IPv4 address listens on TCP **7843**. The previous
  443 listener is closed. RFC1918 sources
  are permitted; other sources denied. No wildcard/IPv6 listener, router change
  or public forwarding was configured. Routed private access needs no Mac relay.
- UID/GID 1000 matches the inspected socket owner. The service has no Linux
  capabilities, a read-only system view and writable runtime directory.
  Owner-only directories and mode-0600 backend sockets remain unchanged.
- NGINX proxies HTTPS/WebSocket over the existing Unix socket and verifies its
  pinned localhost certificate. HTTPS Basic authentication gates the page,
  assets and WebSocket, then VNC password authentication gates the desktop.
  Authorization is stripped before proxying. Native VNC remains SSH-only.

Render the [NGINX template](../../infra/nginx/navigation-bench.conf.example) and
[unit template](../../infra/ubuntu/navigation-web.service.example) using inspected
addresses, UID/GID and paths. Private installed config/key/certificates are mode
0600 in the navigation host's private web directory. The child's ignored access
file records the actual URL. Never serve the repository as a web root.

The owner selected the BOATPI5 username and `BOATPI5_PASSWORD` from `GLOBAL.env`
for both prompts, explicitly extending its earlier sudo-only authorization.
The owner-only `passwords` file contains a SHA-512 crypt hash for NGINX's
[full-password check](https://nginx.org/en/docs/http/ngx_http_auth_basic_module.html).
Legacy [VNC checks only the first eight characters](https://tigervnc.org/doc/vncpasswd.html).
The native and localhost paths still require the existing SSH key tunnel.
Parse only required source keys as data; never source `GLOBAL.env` or pass the
whole file to a service. Password updates must update both stored credentials;
the live VNC secret was rewritten in place to preserve its bind-mounted inode.

Install [defaults.json](../../infra/nginx/navigation-defaults.json) and
[mandatory.json](../../infra/nginx/navigation-mandatory.json) alongside the private
configuration, mode 0600 and owned by the service user. Render their paths plus
`PASSWORD_FILE` in the template. The authenticated aliases supply noVNC's
[supported defaults](https://novnc.com/noVNC/docs/EMBEDDING.html): `resize=scale`
with no mandatory settings. `/` redirects to `/vnc.html`; bookmarks need no query
string. Saved preferences and explicit URL options can override the default.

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
confirms the original entry worked great on iPad, scaled correctly and accepted
the certificate. The full mobile matrix is deferred; iPhone use is unconfirmed.

After cleanup, verified TLS on 7843 accepted the full password and rejected a
different password with the same first eight characters. Unauthenticated page,
defaults, mandatory settings and WebSocket requests returned 401. The plain root
resolved to `/vnc.html`; authenticated defaults returned `{"resize":"scale"}`.
Both SSH/VNC and HTTPS/WebSocket reached the same 2048×1181 desktop; the previous
VNC password failed. Port 443 refused connections. NGINX syntax, empty service
capabilities, exact template hashes and both container health checks passed.
Only the web service restarted/reloaded; no application rebuild/restart occurred.
New-port/login testing on iPad is not yet recorded.

Initial startup rejected read-only default FastCGI temp paths; all temporary
paths now use the service runtime directory. Strict Python 3.14 TLS rejected
the first leaf's missing AKI; reissuing with AKI/SKI passed without disabling
verification. An overlapping navigation start canceled a planned display stop;
the child rollback restored the prior selection and a sequential retry passed.
Raw evidence is private in the child's `local/validation/2026-12-05-opencpn-followup/`.
Cleanup evidence is in `local/validation/2026-12-05-access-cleanup/`; the host's
private config backup retains the old web config/unit and VNC secret for rollback.
The existing certificate and its expiry are unchanged by the port change.

Validate configuration as the service user, then reload `navigation-web.service`.
Preserve explicit HTTP/1.1, WebSocket headers and timeouts per
[NGINX's documentation](https://nginx.org/en/docs/http/websocket.html), plus
backend certificate verification. Stop/disable only this unit to remove the
HTTPS entry; the existing Mac SSH paths and desktop remain available.
Do not unmask the default site or expose raw VNC as a workaround. Back up private
config/certificates outside Git. Host reboot, VPN/IPv6, full mobile acceptance,
production roles/rate policy, recovery and soak remain open.
