# Pi commissioning outline

Status: commissioning checklist. The first [bench inventory](boatpi5-bench-inventory.md)
is complete; navigation has a dedicated isolated proof and boot-service workflow.
Full host/hardware commissioning is not complete.

## Confirm the platform

Record the Pi model/RAM, boot device, data disk, cooling, power supply/protection,
Ubuntu image/release, kernel, and interface inventory. Use a 64-bit ARM image.
On 2026-12-04 the owner reported BOATPI5 is a Raspberry Pi 5 with 16 GB RAM
running Ubuntu Server 26.04, with Docker/Compose configured and workstation SSH
public-key access. This resolves the requested release; direct verification of
the installed image, versions, and operation remains pending. Connection details
are in the local `GLOBAL.env`; read only needed keys and prefer SSH keys.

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
- Inspect the reported Docker Engine/Compose installation and record versions;
  choose host versus container duties per application. Verify every selected
  image has a tested ARM64 build.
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
