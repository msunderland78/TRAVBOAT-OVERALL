# Shared Compose integration

Reserved for the overall deployment composition. No runnable Compose file is
included yet because runtime placement, images, ports, storage, and networks
are not finalized.

Signal K is selected as a shared integration for the instruments and radar
projects; coordinate its deployment here once its host/mode is chosen.
Electrical Node-RED runs on the Cerbo GX MK3. The Pi deployment integrates with
that runtime through an interface still to be specified. See the
[integration responsibilities](../../docs/integration.md).

Applications will own their build definitions and application-specific service
configuration. This directory will coordinate tested versions, shared networks,
health checks, startup dependencies, persistent storage, and optional profiles.
Determine how application Compose definitions are combined before implementing
cross-file references; record tested Compose versions and path-resolution rules.

Pin release images/versions after ARM64 validation. Keep credentials out of
images and pass only required service settings. Never pass the whole global
credential file to a service. Keep host-device/multicast requirements explicit,
and document restart behavior without replaying physical commands.

Future validation includes Compose parsing, image architecture, health/startup
behavior, persistent paths, network reachability, and upgrade/rollback on the Pi.
