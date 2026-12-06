# ADR 0010 — Private SDR website foundation on BOATPI5

- Date: 2026-12-06
- Status: Accepted for the website foundation; RF and marine feeds remain disabled
- Owners: Overall repository for host integration; TRAVBOAT-SDR for the application

Later [ADR 0011](0011-sdr-receiver-device-ownership.md) adds the dedicated receiver
and exact-device host permissions for live Home identity/readiness. It supersedes
the two-container/no-driver-change scope below; HTTPS/login policy is unchanged.

## Context

The owner authorized starting the child's implementation plan: all eleven page
shells first, followed by selected live modules in any supported order. They
require private HTTPS 9443, Compose, modern Python/HTML and an initial directly
self-signed certificate with browser bypass. Their existing internal CA will
replace that leaf later. They explicitly require the BOATPI5 username/sudo
password for the SDR login. The unused dongle is authorized for future setup;
that permission does not require using it in this website-only milestone.

## Decision

Run a dedicated `travboat-sdr` Compose project with child-owned NGINX gateway and
Python API images/configuration. The parent supplies a private IPv4 binding on
9443, source policy, protected origin/path settings, certificate files and
`sdr.service`. The source allowlist is RFC1918 plus loopback; other sources are
denied. There is no wildcard/IPv6 host publication, published API port, public
proxy route, or Pi VPN. Use the existing ordinary outbound Docker bridge model.
Navigation's gateway, credentials, ports, images and network remain unchanged.

Use a directly self-signed RSA3072 server leaf with serverAuth and private
IP/host SANs, expiring **2029-01-02 00:00:00 UTC**. The owner uses browser warning
bypass; no new CA or mandatory trust installation. Automated HTTPS checks trust
that exact leaf and verify its SAN. Keep Git/SSH verification enabled. HSTS is
absent during this temporary access policy. Later CA/origin changes require
coordinated client and streaming checks.

The app uses a local Argon2-hashed credential matching the owner-selected host
username/password. It neither invokes sudo on sign-in nor mounts host password
files. Host and app password rotations must be coordinated explicitly. Sessions
are server-side, expire after eight hours and are revoked on password changes;
cookies are Secure/HttpOnly/SameSite Strict with origin and CSRF checks for writes.
Real credentials remain in protected settings/operator files, never Git or image
layers. No credentials are passed wholesale from GLOBAL.env.

API/gateway have fixed non-root users, read-only roots, no capabilities, resource
and log limits, and no USB or Docker socket. A separate constrained systemd
oneshot/timer publishes atomic, non-secret sysfs USB-presence/driver metadata
every 30 seconds. It does not open or claim the dongle. The API treats an
observation older than 90 seconds as stale and reports reception unavailable.

## Consequences and acceptance boundary

The website runs independently of the radio/decoder milestones and retains
presets/settings in child-owned SQLite storage. It presents all eleven routes,
honest unavailable states, and synthetic audio diagnostics. Only gateway/API
are deployed. Receiver permissions/driver changes, exclusive ownership, real RF,
GPS, AIS exports, portal integration and decoder workers remain future work.

The enabled unit reuses locally built/pinned images with no startup build/pull.
Host reboot/power-loss acceptance is still open. Existing navigation containers
remained healthy with unchanged IDs/start times and zero restarts through the
scoped SDR API replacement. This observation is not a full navigation regression
or simultaneous RF-load acceptance test.

See [host operations](../operations/sdr-private-foundation.md) and the
[child validation record](../../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-foundation.md).
