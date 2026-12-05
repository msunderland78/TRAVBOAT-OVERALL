# ADR 0006 — direct native navigation VNC with verified TLS

- Status: accepted and deployed on the bench
- Date: 2026-12-05
- Basis: owner requested TigerVNC without SSH and explicitly authorized access
  restricted only to `192.168.0.0/16`.

## Decision

Refine ADRs 0004/0005's native SSH-only boundary. Bind a parent-owned socket only
to the inspected private BOATPI5 IPv4 address on TCP 5901, allowing source
`192.168.0.0/16` and denying all others. Use installed systemd socket activation
and `systemd-socket-proxyd` to relay unchanged bytes to the child's mode-0600
native Unix socket. The proxy runs as its existing owner without capabilities.
The TLS connection terminates in TigerVNC, not in the proxy. No host wildcard,
IPv6 listener, Docker published port, external relay or Pi VPN is introduced.
The previously accepted HTTPS entry and its source policy remain as recorded.

Require TigerVNC X509Plain only: verified server certificate plus the full
owner-selected BOATPI5 username/password. The child owns a dedicated PAM
password-hash file and libpam-pwdfile module, without root/host-shadow access.
The authorization to reuse the BOATPI5 password for navigation logins remains
in force; SSH continues to use keys. Use existing temporary bench trust, with
verification enabled and later internal-CA signing. Client profiles store the
public CA location and settings, never the password.

Native access uses the primary Xtigervnc so arbitrary remote resizing continues
to work. The child's existing x0vncserver shares the same X display for noVNC on
the isolated Compose network and original SSH Unix socket, using VncAuth behind
the full HTTPS login/credential handoff. Do not publish that legacy endpoint.
Secondary browsers scale locally; only the native primary changes resolution.
This preserves the same application/chart/state session without custom crypto
or a second independent desktop. Both processes use the installed TigerVNC.

## Evidence and consequences

Native TLS/full-password success, wrong-tail/wrong-user rejection, wrong CA/name
rejection, arbitrary resizing, browser handoff/framebuffer, persistence, allowed
Mac/denied-loopback source tests and real Mac viewer access pass. The owner
confirms OpenCPN opens and fills the window. Parent systemd 259.5-0ubuntu3.4 BPF
filtering was exercised on the actual host; a support flag alone is insufficient.
Revalidate filtering before enabling these templates on another host/kernel.

The child adds only a pinned ARM64 PAM module and launcher/health changes to the
accepted display image. Application/GPU packages and permissions remain intact.
The secondary framebuffer path is a new browser implementation detail; focused
checks pass, while wider physical-device/performance/soak gates remain open.
The legacy SSH path is retained but no longer resizes the desktop.

Stop/disable the native socket and stop its proxy to remove direct access.
Restore the previous child service selection/image for full runtime rollback.
Temporary trust renewal and multi-user production authorization remain open.
See [operations and evidence](../operations/navigation-native-vnc.md).
