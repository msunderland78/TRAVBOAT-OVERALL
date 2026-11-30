# Ubuntu host provisioning

Reserved for repeatable Pi provisioning, package/version selection, storage
mounts, system services, device permissions, timekeeping, and recovery notes.
See [Pi commissioning](../../docs/operations/pi-commissioning.md).

Select the exact Ubuntu Server 26.x ARM64 image before adding package commands.
Keep provisioning idempotent and separate from application deployment. Store
installation-specific addresses, users, and credentials in ignored local files.
Document how to recover management access after a network change.
