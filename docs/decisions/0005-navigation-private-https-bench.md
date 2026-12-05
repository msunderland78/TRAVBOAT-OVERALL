# ADR 0005 — private HTTPS access to the navigation bench

- Status: accepted scope; deployment and client evidence recorded in the handoff
- Date: 2026-12-05
- Basis: owner requested iPad/iPhone browser access without device SSH tunnels,
  permits routed private subnets and explicitly accepts a temporary self-signed
  certificate. Existing internal CA signing can follow later.

## Decision

Add a parent-owned NGINX HTTPS entry bound only to the inspected BOATPI5 private
IPv4 address. Permit RFC1918 source ranges for the owner's routed bench network;
deny other sources. No public forwarding, wildcard bind, IPv6 listener or VPN
deployment is part of this work. This refines ADR 0004's temporary SSH-only
browser boundary at the owner's explicit request; native VNC stays SSH-only.

Proxy to the existing private TLS web socket, verifying its pinned localhost
certificate. Preserve the backend's owner-only directories and mode-0600 sockets
by running the dedicated service as the inspected socket owner, with only the
low-port binding capability. Keep the distribution's default NGINX service
disabled/masked so it does not start a separate default HTTP listener.

The page and local noVNC assets are available to permitted private sources.
VNC password authentication still gates the desktop through the TLS WebSocket;
there is no anonymous desktop access. This is a single-operator bench model,
not the future portal's multi-user/observer authorization model. Do not put
credentials in URLs, frontend files or source control.

Use temporary private certificate trust, with private keys outside Git. Preserve
verification on both TLS legs. Prepare certificate signing for the owner's
internal CA later rather than making cloud authentication or WAN availability
a dependency. Mobile trials are connection and informal interaction checks at
the owner's request, not the workbook's full iPad/iPhone acceptance campaign.

## Validation and rollback

Validate NGINX configuration, the exact private listener, backend certificate
verification, permitted/denied sources, VNC authentication through WebSocket,
and real device access. Check backend/application health remains unchanged.
Stopping/disabling only `navigation-web.service` removes the private HTTPS
entry; the existing Mac SSH path and application desktop remain available.
Future CA migration, VPN/IPv6 access and production authorization remain open.
