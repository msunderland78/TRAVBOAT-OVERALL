# BOATPI5 first bench inventory — 2026-12-04

Inspected over existing SSH keys, with strict host-key verification. The owner
explicitly authorized the existing BOATPI5 password for sudo after the initial
Docker socket permission failure. No Docker group, sudoers, SSH trust, network
configuration, or VPN service was changed. Connection values and raw evidence
remain in the navigation repository's ignored `local/validation/` storage.

| Item | Direct observation |
| --- | --- |
| Board | Raspberry Pi 5 Model B Rev 1.1 |
| OS/kernel | Ubuntu 26.04.1 LTS (resolute), `7.0.0-1024-raspi`, ARM64 |
| Memory | 16,739,336,192 bytes reported to Docker; about 15 GiB usable; no swap |
| Storage | 465.8 GiB Sandisk Optimus GX 7100 NVMe; ext4 root; 436 GiB available before build |
| Engine/Compose | Docker Engine 29.10.1, Compose 5.8.1, local Unix socket; sudo required |
| Existing containers | None at inventory |
| Host baseline | Docker enabled; no failed systemd units; clock synchronized |
| Idle observation | 60 seconds, 93–100% idle (mostly 100%); temperature 55.1°C initially, 51.25°C at end |
| Firewall | Docker iptables backend using nftables compatibility; UFW inactive |
| Public services | SSH listener observed; no NGINX/shared HTTPS entry at inventory |
| Devices | DRM nodes and a serial adapter observed; no device opened or mapped |

Kernel boot warnings were preserved in the private log, including NVMe buffer
and firmware/regulator messages. This short inspection does not establish power,
cooling under load, storage endurance, or full physical commissioning. Existing
VLAN/routes remain unchanged and private. Tailscale and DMVPN paths have not been
tested. Onsite console/power recovery must be established before a later reboot.

## Navigation bench ownership

The [bench access decision](../decisions/0004-navigation-bench-access.md) keeps
the desktop on an internal Docker bridge. SSH forwards permission-restricted
Unix sockets; there are no additional Pi TCP listeners. TLS protects the browser
helper, with pinned tool trust and operator browser trust tested separately.

The parent supplies [the application boot service](../../infra/ubuntu/navigation.service).
Its mode-0600 environment file selects the reviewed navigation source release,
Compose file, and private settings. The source was transferred as a Git archive
with commit and SHA-256 evidence; no Gitea token or workstation private key was
transferred. Per-service profile/chart/exchange directories are separate.
OpenCPN 5.14.2 now runs in its own Ubuntu 24.04 ARM64 container, with four NOAA Traverse City chart
sets read-only and a writable export mount. The host stays on 26.04.1. The empty
desktop proof service is stopped/disabled and retained; its private sockets are
now used by the application, so never run both stacks together. The app service
is enabled/active; clean stop and chart/view persistence after container
recreation passed. OpenCPN also has an internal peer REST listener on 8443; it
is not host-published, SSH-forwarded or paired. No navigation input/output is
enabled. The owner confirms Mac TigerVNC/Firefox ten-minute session continuity,
while app operator work and the full client matrix remain open.

The independent backup destination is ignored storage on the MacBook; a second
directory on the Pi NVMe is not an independent backup. Host reboot, full restore,
offline acceptance, both apps, and the 24-hour soak remain later workbook work.
Current execution results and exact tested child revision are maintained in the
[navigation handoff](../../PROJECTS/OpenCPN-qtVlm/docs/handoff.md).
