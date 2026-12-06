# SDR receiver status host operations

Installed 2026-12-06 under [ADR 0011](../decisions/0011-sdr-receiver-device-ownership.md).
The website's private HTTPS/login/storage policy remains in the
[foundation record](sdr-private-foundation.md). The child owns the
[current runtime and validation record](../../PROJECTS/SD-RADIO-AIS/docs/operations/home-status.md).

## Current files and services

- `infra/ubuntu/sdr-receiver-reconcile.py` installs as
  `/usr/local/libexec/travboat-sdr-receiver-reconcile.py`.
- The matching `.service.example` and `.timer.example` install as
  `sdr-receiver-reconcile.service` and the enabled five-second timer.
- `99-travboat-sdr.rules.example` becomes `/etc/udev/rules.d/99-travboat-sdr.rules`
  with only the inventoried serial substituted in protected host configuration.
- `/etc/travboat/sdr/receiver-selector.json` contains `idVendor`, `idProduct`
  and `serial`; all three must match exactly. It is root-owned mode 0600.
- Generated `receiver-device.json` and `receiver-device.signature` in that
  directory are also mode 0600. They record the node/group mapping and its
  node/inode/device-number signature; do not commit them.
- The root `travboat-sdr` device group controls only the selected node, mode
  0660. Neither the SSH user's groups nor sudo policy was changed.
- `/var/lib/travboat-sdr/host-info/receiver-access.json` reports resolver state.
  The expanded thirty-second host observer writes `status.json` beside it.
- `/var/lib/travboat-sdr/radio-state/status.json` is written by container UID
  10002 and mounted read-only by the API. The directory is 0755, file 0644.

Selected source is `/srv/travboat-sdr/releases/home-status-20261206`, selected
through private `service.env`; `runtime.env` selects the versioned API/radio
images and state paths. The receiver uses child `compose.receiver.yaml` plus
the generated exact-device override. API/gateway still have no USB access.
The receiver has no network, read-only root, no capabilities, 0.5 CPU/128 MiB/
32-PID limits and bounded logs. No host-wide SDR package or module blacklist
was installed. `usbfs` is expected while the receiver owns the USB interface.

Home reports the live identity and readiness of the opened receiver. A current
heartbeat is not evidence of acquisition. API observations expire after twelve
seconds; host metadata expires after ninety. Actual RF, reception surveys and
all marine exports remain disabled. Browser refresh reads cached files only.

## Deliberate stop, upgrade and rollback

With authorized sudo, stop `sdr-receiver-reconcile.timer` before stopping
`travboat-sdr-radio-1`; otherwise reconciliation restores the container.
The website can remain available to show its stopped state. Starting the timer
restores the selected receiver. Stopping `sdr.service` alone stops the web
services, not the separately managed receiver.

For an upgrade, build a new versioned image, update the protected runtime
selection, then deliberately recreate only `radio` with the four-file Compose
configuration described in the resolver. Alternatively remove only
`receiver-device.signature` and run the resolver service. Do not depend on
changing a tag or runtime setting alone to trigger recreation.

To restore DVB, first stop timer/receiver, remove only the SDR udev rule and
reload rules. Restore the selected node's recorded original root:root 0664
permissions and bind only its inventoried, currently unowned interface to
`/sys/bus/usb/drivers/dvb_usb_rtl28xxu/bind`. Verify the current sysfs path against
the protected inventory before acting; USB node numbers may change. No broad
udev trigger, global driver operation or other Realtek device change is needed.

The previous foundation source/image and private
`runtime.env.before-home-status` / `service.env.before-home-status` are retained.
For web rollback, stop receiver/timer, restore those selectors and recreate only
API/gateway with the original configuration. The SQLite schema, credentials,
certificate and inbound policy were unchanged. The child has a pre-change online
database backup. Full rollback/physical hotplug/host boot are procedures still
awaiting acceptance, not completed tests.

## Evidence and remaining work

Parent `make check` passes eight tests including exact selector, absence,
ambiguity and host-unit conversion fixtures. Child checks pass fourteen tests
and three browser engines. Actual USB busy rejection, pause/stale/recovery and
browser connection loss pass without acquiring samples. Both navigation
containers retain their IDs/start times and zero restarts; navigation/web/native
socket/SMB remain active. No navigation deployment or feed was changed.

Raw evidence, actual serial/node details and screenshots remain in the child's
ignored `local/validation/home-status/`. Identity/readiness is the current Home
milestone. Acquisition, physical reconnection, antenna/coverage, receiver boot,
RF surveys, voice and downstream AIS/GPS integration remain separate work.
