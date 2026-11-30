# Pi commissioning outline

Status: planning checklist, not an installer. No host changes are performed by
the current scaffold.

## Confirm the platform

Record the Pi model/RAM, boot device, data disk, cooling, power supply/protection,
Ubuntu image/release, kernel, and interface inventory. Use a 64-bit ARM image.
The brief specifies Ubuntu Server 26; choose the exact 26.x release explicitly.

Docker's Ubuntu installation documentation lists Ubuntu 26.04/26.10 and ARM64
support as of the initial research date. This does not validate a particular
device driver, container image, or Pi peripheral. Recheck support at installation
and use the official package instructions for the selected release:
[Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).

## Establish the host baseline

- Record hostname, local DNS, time zone, UTC time synchronization, and how time
  remains trustworthy when offline or after a cold boot.
- Configure administrator access, SSH keys, updates, and recovery access.
- Design disk mounts and ownership for persistent application data and backups.
- Install the required CA chain for Gitea and private HTTPS services.
- Install Docker Engine/Compose only after choosing host versus container duties.
  Verify every selected image has a tested ARM64 build.
- Document device mappings and least-required permissions; do not blanket-enable
  privileged containers to make a peripheral work.
- Define firewall rules and check actual reachability of container-published
  ports from each network segment.

## Add networking and services incrementally

Document the physical switch/NIC topology before creating Netplan or VLAN
configuration. Add the radar subnet with known VLAN/address/multicast settings
and a recoverable management path. Keep implementation in `infra/network/` and
host provisioning in `infra/ubuntu/` once values are confirmed.

Start with one read-only service and a protected web entry point. Validate boot
ordering, health checks, logging, storage limits, and operation with WAN removed.
Add navigation graphics, radar, and SDR only with their measured resource needs.

## Record acceptance evidence

Keep an inventory of versions, device identifiers, persistent paths, permissions,
and tested service commits/digests. Verify cold boot, service restart, unplugged
device, disk pressure, lost time synchronization, and recovery from backup.
Measure full-system memory/CPU, temperature, storage writes, and network load.
Commission physical outputs under separate, circuit-specific procedures.
