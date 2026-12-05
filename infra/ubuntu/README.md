# Ubuntu host provisioning

Reserved for repeatable Pi provisioning, package/version selection, storage
mounts, system services, device permissions, timekeeping, and recovery notes.
See [Pi commissioning](../../docs/operations/pi-commissioning.md).

Ubuntu Server 26.04.1 ARM64 is directly verified in the first host inventory.
Recheck relevant package versions before adding host package commands.
Keep provisioning idempotent and separate from application deployment. Store
installation-specific addresses, users, and credentials in ignored local files.
Document how to recover management access after a network change.

## Navigation bench service

[navigation-probe.service](navigation-probe.service) is installed/enabled for the
owner-authorized isolated desktop proof. Its root-owned private environment file
uses the fields in [the safe example](navigation-probe.env.example). Source,
Compose and application state belong to the independent navigation repository.
See [the host inventory](../../docs/operations/boatpi5-bench-inventory.md) and
[ADR 0004](../../docs/decisions/0004-navigation-bench-access.md). Service start/stop
was tested; host reboot and production acceptance were not.
