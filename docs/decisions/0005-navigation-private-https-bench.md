# ADR 0005 — private HTTPS access to the navigation bench

The native SSH-only restriction in this checkpoint was subsequently refined by
[ADR 0006](0006-navigation-native-tls.md) for owner-authorized direct X509Plain
access restricted to 192.168/16. Other decisions below retain their scope.

- Status: accepted scope; deployment and client evidence recorded in the handoff
- Date: 2026-12-05
- Basis: owner requested iPad/iPhone browser access without device SSH tunnels,
  permits routed private subnets and explicitly accepts a temporary self-signed
  certificate. Existing internal CA signing can follow later.

## Decision

Add a parent-owned NGINX HTTPS entry bound only to the inspected BOATPI5 private
IPv4 address on TCP **7843**, the owner's corrected port selection. Permit
RFC1918 source ranges for the owner's routed bench network;
deny other sources. No public forwarding, wildcard bind, IPv6 listener or VPN
deployment is part of this work. This refines ADR 0004's temporary SSH-only
browser boundary at the owner's explicit request; native VNC stays SSH-only.

Proxy to the existing private TLS web socket, verifying its pinned localhost
certificate. Preserve the backend's owner-only directories and mode-0600 sockets
by running the dedicated service as the inspected socket owner, without Linux
capabilities. Keep the distribution's default NGINX service
disabled/masked so it does not start a separate default HTTP listener.

Require HTTPS Basic authentication for the page, assets and WebSocket before
VNC authentication. The owner explicitly selected their BOATPI5 username and
`GLOBAL.env` BOATPI5 password for this login and the VNC prompt. NGINX stores a
mode-0600 SHA-512 crypt hash and checks the full password; legacy VNC only checks
the first eight characters. This scoped authorization extends the previous
sudo-only password use; SSH remains keyed. Strip Authorization before proxying
to the existing web/VNC backend.
This is a single-operator bench model,
not the future portal's multi-user/observer authorization model. Do not put
credentials in URLs, frontend files or source control.

At the owner's subsequent request, use one visible sign-in. Forward the verified
Basic request and an overwritten `$remote_user` header only to an owner-only Unix
credential helper. It constructs noVNC's supported `mandatory.json` response in
memory, returning only the eight ASCII characters needed by this bench's VNC
mechanism. It neither stores credentials nor reads `GLOBAL.env`. Mark every
handoff response `no-store`, disable proxy caching/buffering and request logging,
and provide no cross-origin access. noVNC's existing initialization keeps these
mandatory settings in memory; no credential-bearing frontend file is installed.

Pin mandatory host/port/encryption/path/repeater settings to the existing entry
and constrain connections with CSP, including an explicit same-host WSS source
for Safari. This prevents a URL or saved destination from redirecting the
automatically supplied credential. The private Python standard-library helper
adds no package, TCP listener or anonymous VNC path. Native VNC still uses its
existing SSH tunnel/password. Helper failure falls back to noVNC's manual VNC
prompt behind the full HTTPS login; it does not permit anonymous access.

Serve `defaults.json` with `resize=scale` and `autoconnect=true`. The plain root
redirects to `/vnc.html` without query parameters. Saved client preferences or
explicit URL settings can override these display/connection defaults; the
credential and destination settings are mandatory.

Use temporary private certificate trust, with private keys outside Git. Preserve
verification on both TLS legs. Prepare certificate signing for the owner's
internal CA later rather than making cloud authentication or WAN availability
a dependency. Mobile trials are connection and informal interaction checks at
the owner's request, not the workbook's full iPad/iPhone acceptance campaign.

## Validation and rollback

Validate NGINX configuration, the exact private listener, backend certificate
verification, permitted/denied sources, full-password HTTPS login, VNC
authentication through WebSocket, scaling defaults and removal of port 443,
non-cacheable handoff, destination pinning and real device access. Check
backend/application health remains unchanged. Restore the previous private web
config/unit/defaults/empty mandatory file and reload before disabling the helper
to return to two prompts; leave the desktop running.
Stopping/disabling only `navigation-web.service` removes the private HTTPS
entry; the existing Mac SSH path and application desktop remain available.
Future CA migration, VPN/IPv6 access and production authorization remain open.
