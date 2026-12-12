# SDR receiver status host operations

Installed 2026-12-06 under [ADR 0011](../decisions/0011-sdr-receiver-device-ownership.md).
The website's private HTTPS/login/storage policy remains in the
[foundation record](sdr-private-foundation.md). The child owns the
[current release and rollback record](../../PROJECTS/SD-RADIO-AIS/docs/operations/README.md#current-release-and-rollback).
The selected release is `marine-pages-20261212` (API 0.10.1/radio 0.10.0); see the
[latest section](#marine-pages--2026-12-12).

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

Selected source is `/srv/travboat-sdr/releases/calibration-20261206`, selected
through private `service.env`; `runtime.env` selects the versioned API/radio
images and state paths. The receiver uses child `compose.receiver.yaml` plus
the generated exact-device override. API/gateway still have no USB access.
The receiver has no network, read-only root, no capabilities, 1.5 CPU/256 MiB/
48-PID limits and bounded logs. No host-wide SDR package or module blacklist
was installed. `usbfs` is expected while the receiver owns the USB interface.

Home reports the live identity and readiness of the opened receiver. A current
heartbeat is not evidence of acquisition. API observations expire after twelve
seconds; host metadata expires after ninety. Actual VHF and Weather NFM acquisition is now
available through explicit, time-bounded commands. Home reception surveys, other
modules and all marine exports remain disabled. Refresh reads cached files only.

The parent provisioned `/var/lib/travboat-sdr/ipc` root:10001 mode 2770 for the
child's `receiver.sock` mode 0660. API/radio mount this directory; radio has group
10001 plus its exact USB group. There is no new network endpoint. API still has
no USB/Docker socket; radio still has no network or host credentials. The child
owns the protocol/validation/PCM encoding. See [ADR 0012](../decisions/0012-sdr-local-acquisition-ipc.md).
Command audit is bounded at 256 KiB plus two backups in radio-state. API heartbeat
loss or restart returns RF to idle; recovery never automatically resumes listening.
Website Stop ends acquisition, without stopping the container or host resolver.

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

The immediate pre-VHF selectors `runtime.env.before-vhf` and
`service.env.before-vhf` retain the Home release/images. Child
[VHF operations](../../PROJECTS/SD-RADIO-AIS/docs/operations/vhf.md) describe that
rollback; no schema/credential/certificate change accompanies VHF.

## Evidence and remaining work

Parent `make check` passes eight tests including exact selector, absence,
ambiguity and host-unit conversion fixtures. Child checks pass fourteen tests
and three browser engines at the Home checkpoint; current VHF adds seven child
tests (21 total), actual sampling/MP3, retune/Stop, four listeners/one encoder,
controller conflict/takeover, scan progression, API restart and radio kill/recovery
to idle. The earlier USB busy rejection, pause/stale/recovery and browser
connection-loss checks remain recorded in the child's Home validation. Both navigation
containers retain their IDs/start times and zero restarts; navigation/web/native
socket/SMB remain active. No navigation deployment or feed was changed.

Raw evidence, actual serial/node details and screenshots remain in the child's
ignored `local/validation/home-status/` and `local/validation/vhf/`. The first VHF
implementation is deployed, with voice/coverage acceptance open. Physical
reconnection, receiver boot/power loss, full rollback, sustained load, RF surveys
and downstream AIS/GPS integration remain separate work. Read-only closeout found
all five containers healthy, navigation identities/start times/restarts unchanged,
and SDR/navigation units active.

## Weather / upstairs update — 2026-12-06

The selected child release is `weather-20261206`, API/radio 0.4.0. Only API/radio
were recreated; gateway/navigation retain their upstairs-baseline runtime IDs,
start times/images and restart counts. No parent unit, USB permission, driver,
IPC, network, certificate or account policy changed. The pre-weather selectors
and online database backup retain the VHF rollback path; see
[child operations](../../PROJECTS/SD-RADIO-AIS/docs/operations/weather.md).
The owner's move is followed by a verified recent boot, Wi-Fi default route,
all five healthy containers and active parent units. Weather comparison and
browser playback pass, and the owner confirms clear continuous WX5 weather
speech. Other operational gates remain qualified in the child validation.

## Aircraft AM update — 2026-12-06

Selected child release is `aircraft-20261206`, API/radio 0.5.0. AM adds no
container, host unit, USB permission, network port or driver. API/radio images
were replaced; protected `runtime.env.before-aircraft` and
`service.env.before-aircraft` retain Weather selectors, with an online SQLite
backup. The same local IPC/receiver arbitration and idle recovery apply.
See [child operations](../../PROJECTS/SD-RADIO-AIS/docs/operations/aircraft.md)
and [AM decision](../../PROJECTS/SD-RADIO-AIS/docs/decisions/0005-aircraft-am.md).
Gateway, Wi-Fi, TLS/login, navigation and all marine feeds are preserved.


The subsequent controls fix selects `aircraft-controls-20261206`, API 0.5.1 /
unchanged radio 0.5.0. Only the API container was recreated; source selection
changed via protected `service.env`, with its API image in `runtime.env`.
Both previous selectors are retained with `.before-controls`, plus an online
SQLite backup. The API recovery heartbeat idled acquisition as designed; the
119.850 MHz test carrier was explicitly restored afterward. Radio, gateway and
navigation runtime IDs/start times/images/restart counts are unchanged; all
containers are healthy and parent units active. Squelch Apply now allows explicit
control takeover without changing the carrier/timer. No shared policy changed.


## Aircraft 8 kHz / manual gain refinement — 2026-12-06

Current selected child release is `aircraft-filter-20261206`, API/radio 0.5.2.
Both images and the protected source selector changed. AM uses 8 kHz total RF
bandwidth, checked PPM readback and explicit RTL digital AGC off. Numeric gain
selects manual tuner mode; new Aircraft selections default to 28 dB when supported.
Audio leveling remains separate and DNR/noise blanking are not implemented.

Protected `/etc/travboat/sdr/{runtime.env,service.env}.before-filter` and an
online SQLite backup retain rollback to API 0.5.1 / radio 0.5.0. The resolver timer
was paused during the scoped API/radio replacement and restarted afterward.
All five containers are healthy and all seven checked services/timers active;
gateway/navigation identities, start times and restart counts remain unchanged.
No shared network, TLS/login, USB permissions, driver or marine-feed changes.

The child verified live PPM 0/+1/0, 8 kHz status and browser playback at 119.100 MHz
AM, manual 28 dB and open squelch, then returned its task idle/unclaimed with 0 ppm.
The owner can reload and Start from their browser. Do not perform further retunes
while they compare reception. See [child evidence](../../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-aircraft-filter.md).


## Voice waterfall update — 2026-12-06

Selected child release is `waterfall-20261206`, API 0.5.3 / unchanged radio 0.5.2.
The waterfall is a browser display of existing FFT snapshots. No additional USB,
IPC, radio image, network listener or host service was added. Only API was
recreated; the API heartbeat recovery rule stops reception until an explicit
Start command. The owner was told to reload and restart their listening task.

Protected `/etc/travboat/sdr/{runtime.env,service.env}.before-waterfall` and an
online SQLite backup retain the prior source/API image selection. The resolver
timer was paused during the API update and restored afterward. Rollback restores
those selectors and recreates API only; it has not been exercised. Retain the
radio image `travboat/sdr-radio:aircraft-filter-20261206` and its current USB map.
See [child waterfall operations](../../PROJECTS/SD-RADIO-AIS/docs/operations/aircraft.md#waterfall).

## Fine spectrum and saved calibration — 2026-12-06

Child API/radio 0.6.0 now supplies fine FFT data and serial-bound persisted PPM.
The radio-owned `radio-state/calibration.json` is mode 0600; preserve it with
application backups. It does not change EEPROM or host driver configuration.
Source/image selectors `.before-calibration` and an online database backup retain
the previous API 0.5.3/radio 0.5.2 runtime. Only API/radio were recreated; gateway,
navigation, USB policy, network and access configuration remain unchanged. See
[child operations](../../PROJECTS/SD-RADIO-AIS/docs/operations/calibration.md)
for measurement limitations, persistence behavior and scoped rollback.

## Voice upgrade — 2026-12-09

Child release `voice-upgrade-20261209`, API/radio 0.9.0, was deployed by Claude
with the owner's approval. It adds a converter headroom readout and bounded gain
measurement, a replaced squelch detector and an Off-by-default FM de-emphasis
setting. No parent-owned file changed: the resolver, its units, the udev rule,
bindings, certificate, IPC directory and access policy are as before.

Procedure used, following the upgrade rule above: release directory created
from the pushed child commit and verified; both images built natively;
online database backup; resolver timer stopped; live selectors copied to
`runtime.env.before-voice-upgrade` and `service.env.before-voice-upgrade`; new
selection validated with `docker compose config` and installed mode 0600; API
recreated alone through Compose; radio recreated by removing only
`receiver-device.signature` and running the resolver service; timer started.

Result: API and radio healthy on the new images; receiver open and idle with
the saved calibration and the bias tee locked off; resolver ready; the gateway
and both navigation containers kept their container IDs and start times. The
receiver was idle before and after, and no receiver command was sent. Rollback
restores the two `.before-voice-upgrade` selectors and repeats the same two
recreations; it is written down in the child and not exercised.

Not yet observed: boot with the new selection. At the next boot `sdr.service`
runs Compose from the new release directory and is expected to recreate the
gateway once, as earlier release changes did. See the
[child deployment record](../../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-09-deployment.md)
for the checks, the DSP cost measured on the device and the limits.

## Recording — 2026-12-12

Child release `recording-20261212`, API/radio 0.10.0, was deployed by Claude
with the owner's approval. It adds explicit, bounded channel recordings on
Aircraft Voice. No parent-owned file changed: the resolver, its units, the udev
rule, bindings, certificate, IPC directory and access policy are as before.

The procedure was the same as for the voice upgrade: release directory from the
pushed child commit, native image builds, online database backup, resolver timer
stopped, live selectors copied to `runtime.env.before-recording` and
`service.env.before-recording`, new selection validated and installed mode 0600,
API recreated alone, radio recreated by removing only
`receiver-device.signature` and running the resolver service, timer started.

Result: API and radio healthy on the new images; receiver open and idle; resolver
ready; the gateway and both navigation containers kept their container IDs. No
receiver command was sent.

New in the parent's view: when the owner first records, the radio container
creates `/var/lib/travboat-sdr/radio-state/recordings/` (UID 10002) and may fill
it to 512 MB. It refuses to record if that would leave under 1 GB free. These
files are private signal data; do not publish or back them up off the host
without the owner asking.

Observed before the switch and not investigated: all containers had been
restarted about two hours earlier (14:33 EST) without a host reboot, and
`sdr.service` had recreated the gateway then. `navigation-smb.service` remains
failed. See the
[child deployment record](../../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-12-deployment.md).

## Marine pages — 2026-12-12

Owner-requested child release `marine-pages-20261212` deploys API 0.10.1 from
`90e7100`, with the existing radio 0.10.0 image/container. Thirteen pages now include
NAVTEX and HF Weather Fax previews; RF/decoder setup is deferred. No new service,
port, feed, alarm, device rule or certificate was added.

The API image was built natively on ARM64 and tested without network/USB. An online
SQLite backup and `.before-marine-pages` copies of both protected selectors were
retained. Candidate Compose configuration passed. Under the existing
`/run/lock/travboat-sdr-receiver.lock`, the release/API selectors changed and only
API was recreated. The radio selector and `receiver-device.signature` were kept;
the resolver timer remained active. The lock temporarily excludes resolver runs.

All five containers are healthy. Radio, gateway and both navigation container IDs,
start times, image IDs and restart counts are unchanged. Parent bindings/access,
device selector and certificate/key hashes are unchanged. Receiver stayed idle with
the same boot ID/revision; no receiver command was sent. Saved users, presets and
preferences survived unchanged. Verified HTTPS reports API 0.10.1. All thirteen
routes passed Chromium/Firefox/WebKit checks with zero receiver commands. The
pre-existing failed `navigation-smb.service` was left untouched.

Immediate rollback, not exercised: with receiver idle and the resolver lock held,
restore both `.before-marine-pages` selectors (0600) and recreate only API using
`recording-20261212` Compose files. Keep radio, signature and timers intact. The
child [deployment record](../../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-12-marine-pages-deployment.md)
records exact images, backup, Compose inputs, checks and limitations. No reboot,
RF/audio or physical-browser acceptance was attempted.
