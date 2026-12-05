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

[navigation.service](navigation.service) is installed/enabled for the
owner-authorized isolated OpenCPN bench. Its root-owned mode-0600 selectors use
[the safe application example](navigation.env.example). It starts only reviewed
local images (`--no-build --pull never`) and waits for health. App source,
Compose, images and state belong to the independent navigation repository.

The earlier [navigation-probe.service](navigation-probe.service) is now
stopped/disabled, with its [selector example](navigation-probe.env.example),
images and profile retained for rollback. Do not start both services when their
settings share Unix access sockets. Switching back requires stopping the app
service first and selecting the inspected private proof settings.

See [the host inventory](../../docs/operations/boatpi5-bench-inventory.md) and
[ADR 0004](../../docs/decisions/0004-navigation-bench-access.md). Application
service stop and desktop recreation/start passed (3 seconds / 12 seconds to
healthy). Host reboot, complete restore and production acceptance remain open.

The later [navigation-web.service template](navigation-web.service.example)
provides private HTTPS without device SSH tunnels. It runs separately as the
inspected socket owner; the default distribution NGINX service stays masked.
The [credential helper unit](navigation-credentials.service.example) supplies
the verified login to noVNC through a mode-0600 Unix socket, removing the second
prompt. It signals readiness before the web service starts and has no TCP access.
See the [HTTPS operations record](../../docs/operations/navigation-private-https.md).
