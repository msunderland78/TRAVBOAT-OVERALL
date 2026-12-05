# Private navigation HTTPS bench

Current browser transport follows [ADR 0007](../decisions/0007-navigation-browser-primary-stream.md):
primary framebuffer through the child's private verified-TLS adapter. The owner
confirms pan/zoom is “Smooth again.” URLs, single login, local scaling, TLS and
source policies are preserved. The child
[test/rollback record](../../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-browser-performance.md)
identifies the selected image and retained rollback files. Earlier deployment
measurements below remain historical.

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
  Authorization is stripped before proxying to that backend. The separate
  credential helper receives it only after NGINX verifies the full password.
  Direct native TLS was subsequently added under
  [ADR 0006](../decisions/0006-navigation-native-tls.md); the legacy endpoint
  remains private behind SSH. The current browser path authenticates against
  primary PAM over the child's certificate-verified TLS adapter.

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
The localhost fallback paths still require the existing SSH key tunnel. The
[new direct native TLS entry](navigation-native-vnc.md) does not.
Parse only required source keys as data; never source `GLOBAL.env` or pass the
whole file to a service. Rotate HTTPS hash, native PAM hash and legacy VNC secret
together. During the original cleanup,
the live VNC secret was rewritten in place to preserve its bind-mounted inode.

Install [defaults.json](../../infra/nginx/navigation-defaults.json) alongside the
private configuration, mode 0600 and owned by the service user. Its noVNC
[supported defaults](https://novnc.com/noVNC/docs/EMBEDDING.html) are `resize=scale`
and `autoconnect=true`. `/` redirects to `/vnc.html`; bookmarks need no query.
Saved display preferences and explicit URL options can override these defaults.

## Single browser login

The owner requested automatic handoff after the HTTPS login. The parent-owned
[helper](../../infra/nginx/navigation-credentials.py) runs under
[navigation-credentials.service](../../infra/ubuntu/navigation-credentials.service.example),
using the existing host Python **3.14.4** standard library; no new package was
installed. Render `HANDOFF_SCRIPT` to its file in the private web directory and
`HANDOFF_SOCKET` to `handoff.sock` in the unit's new private runtime directory.
Use the inspected socket UID/GID. Render `BROWSER_AUTH_MODE` to `plain` for the
selected fast-web child profile; `vnc` is the legacy-image rollback mode.
The script is mode 0600, runtime directory
0700 and socket 0600. The service has no Linux capabilities, uses a private
network namespace, permits only AF_UNIX and disables core dumps. It signals
readiness after binding; the web unit orders startup after it.

NGINX authenticates `/mandatory.json` before forwarding the request through that
socket. It discards incoming headers except Authorization and overwrites
`X-Navigation-User` with its authenticated `$remote_user`. The helper requires a
matching Basic username and, in selected `plain` mode, constructs JSON with the
full username/password plus mandatory same-entry VNC destination settings.
Legacy `vnc` mode retains the previous first-eight-character handoff for rollback. It has
no credential store and does not read `GLOBAL.env`. The current credential is
ASCII; malformed, empty, control-character or non-ASCII input fails closed.

Responses are `no-store`, unbuffered, never written to proxy temporary files,
and have no CORS permission. The installed noVNC initialization uses its
in-memory settings cache for these values, not browser local storage. The child
initializes noVNC's existing username support and supplies both fields to RFB. Request
logging is disabled and error responses do not echo input. Do not capture this
endpoint's response body or enable debug/request tracing with real credentials.
The full HTTPS password remains in the browser's ordinary HTTP-auth session;
the helper does not create a new persistent browser login or save a password.

Mandatory host/port/encryption/path/repeater settings prevent URL or stored
destination overrides. CSP also restricts connections to this entry, explicitly
including its WSS address for [Safari compatibility](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/connect-src).
Scaling remains adjustable. A helper outage leaves HTTPS authentication in place
and noVNC falls back to its manual VNC prompt. Existing desktop connections and
the native SSH/VNC path do not depend on the helper.

For the current performance-layer rollback, restore the prior helper/unit from
host `config/fast-web-before-20261205/` and recreate only the prior web container;
restore the parent selector. Restore mode and image together. Refresh clients.
Native OpenCPN need not restart. When rotating the native certificate, also
recreate fast-web so its mounted public trust anchor follows the new certificate.

The following describes the original single-login installation/rollback:
back up the current config/unit/defaults and old empty mandatory file before
installing. Start/enable the helper, validate NGINX as its service user, then
reload only the web service. The app containers need no rebuild or restart.
For rollback, restore those private files and the old web unit, daemon-reload
and reload NGINX, then disable/stop the helper. This restores the prior two-prompt
flow without changing either password or disturbing the desktop.

Temporary trust uses a self-signed root and a server certificate with the
inspected IP SAN, serverAuth, SKI and AKI. At the owner's request both were renewed
through **December 31, 2028 at 18:11:27 UTC**, retaining existing keys and names.
The internal localhost backend and its verification copy were also renewed, through
18:11:56 UTC that day. The root signing key stays on the Mac. The private CSR/server key are retained for the owner's later
internal-CA process; confirm SANs before signing. The downloadable Apple profile
contains only the public root certificate, no management payload/private key.
The owner handles installation and [Apple's explicit trust step](https://support.apple.com/en-us/102390).
The served profile matches the renewed root. Earlier device profiles still expire
January 4, 2027; install/trust the replacement to obtain the extended lifetime.
The Mac scoped native CA is already updated. Internal-CA replacement remains
available later; do not disable verification to bypass a stale trust profile.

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
The subsequent single-login handoff also passed verified HTTPS and RFB tests.
Missing credentials, a wrong password tail and a forged authenticated-user
header did not bypass NGINX. Handoff responses were non-cacheable; their returned
credential authenticated the desktop. Executing the installed noVNC setting
initializers with synthetic credentials proved mandatory destination/password
overrides and no persistent storage writes. Three helper tests cover malformed
requests, minimal disclosure and silent errors; `make check` now includes them.
The owner then confirmed **OpenCPN opens without a second prompt**. The response
did not distinguish iPad from Firefox; do not claim separate device passes.

Initial startup rejected read-only default FastCGI temp paths; all temporary
paths now use the service runtime directory. Strict Python 3.14 TLS rejected
the first leaf's missing AKI; reissuing with AKI/SKI passed without disabling
verification. An overlapping navigation start canceled a planned display stop;
the child rollback restored the prior selection and a sequential retry passed.
Raw evidence is private in the child's `local/validation/2026-12-05-opencpn-followup/`.
Cleanup evidence is in `local/validation/2026-12-05-access-cleanup/`; the host's
private config backup retains the old web config/unit and VNC secret for rollback.
The existing certificate and its expiry are unchanged by the port change.
Single-login evidence and rendered file hashes are in the child's ignored
`local/validation/2026-12-05-single-login/`. The host's private config directory
contains the separate pre-handoff rollback copy.

Validate configuration as the service user, then reload `navigation-web.service`.
Preserve explicit HTTP/1.1, WebSocket headers and timeouts per
[NGINX's documentation](https://nginx.org/en/docs/http/websocket.html), plus
backend certificate verification. Stop/disable only this unit to remove the
HTTPS entry; the existing Mac SSH paths and desktop remain available.
Do not unmask the default site or expose raw VNC as a workaround. Back up private
config/certificates outside Git. A clean host reboot now passes: verified HTTPS
returned in 46.5 seconds, services/app started automatically and saved state was
retained. Renewed live TLS and authenticated handoff were rechecked; the
[child record](../../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-recovery-and-files.md)
indexes the consistent archive and private evidence. No power interruption or
archive restore was tested. Further access/VPN checks are owner-deferred; IPv6,
full mobile acceptance, production roles/rate policy, restore and soak remain open.
