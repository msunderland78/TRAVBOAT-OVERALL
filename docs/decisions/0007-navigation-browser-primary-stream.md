# ADR 0007: hand the full browser login to the primary navigation stream

- Date: 2026-12-05
- Status: Accepted for the private bench
- Refines: [ADR 0005](0005-navigation-private-https-bench.md) and
  [ADR 0006](0006-navigation-native-tls.md)

## Context and decision

The owner reported slow Firefox/Chrome chart pan/zoom while native VNC was smooth.
The navigation child measured the secondary screen-capture path as the bottleneck
and replaced only its web container with a verified TLS adapter to primary
Xtigervnc. Desktop/native access remain intact. Child
[ADR 0002](../../PROJECTS/OpenCPN-qtVlm/docs/decisions/0002-browser-primary-framebuffer.md)
owns packaging/protocol implementation and its limits.

The parent credential helper now supports `NAV_BROWSER_AUTH=plain`, returning the
authenticated full username/password as mandatory noVNC settings. Set template
`BROWSER_AUTH_MODE` to `plain` for the new profile. Default/rollback `vnc` mode
retains the previous first-eight-character handoff. Configure the helper mode and
child web profile together; the helper does not detect profiles automatically.

NGINX still verifies the full Basic login before forwarding Authorization through
the owner-only Unix socket, replacing the user header with its authenticated
identity. Mandatory same-origin WebSocket settings, CSP, `no-store`, no CORS,
suppressed request logging and memory-only noVNC initialization are retained.
No password store or key is added to the helper. The full credential is already
authorized for this bench; it now reaches primary PAM over the child's verified
TLS connection. Public native access remains X509Plain-only on 5901/192.168/16;
HTTPS remains 7843/RFC1918. No host listener/filter/certificate change was needed.

## Validation and consequences

The owner confirms pan/zoom is “Smooth again.” Deployed browser/native region
delivery measured 30.45/31.85 updates per second (not rendered FPS). Chrome
automatically opened the chart after refresh. Four helper unit tests pass;
live full-password positive/negative tests, independent VNC wrong-tail rejection,
destination pinning, cache/header checks and unrelated-user socket denial pass.
The child also tests TLS rejection and served noVNC memory-only initialization.

`navigation.service` now selects child `fast-web-20261205` and its fast-web profile;
desktop image/container/app process did not change. Only web was recreated.
Read [HTTPS operations](../operations/navigation-private-https.md) and the
child [test/rollback record](../../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-browser-performance.md).
Restore the prior helper mode and web image together for rollback. The earlier
clean host reboot predates this new profile; recovery/soak of the revised browser
helper remains open. All navigation inputs/replay/physical outputs remain disabled.
