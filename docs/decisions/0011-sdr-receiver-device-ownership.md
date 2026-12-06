# ADR 0011 — Exact-device SDR ownership for live Home status

- Date: 2026-12-06
- Status: Accepted for receiver identity/readiness; acquisition and RF acceptance open
- Extends: [ADR 0010](0010-sdr-private-foundation.md)

The owner selected a working Home status page before Marine VHF and already
authorized setup of the unused dongle, including release of its default DVB
claim. USB presence alone did not establish whether the userspace driver could
open the receiver. The website must remain usable when the device is absent,
busy or stale, and Refresh must not reinitialize it.

The child adds a dedicated non-root `radio` Compose service with no network,
capabilities or Docker socket. It opens one selected USB device and publishes
atomic identity/health observations for the API to read. No samples, tuning,
RF surveys, live audio or decoder feeds are enabled. Its pinned driver, explicit
bias-tee-off patch and runtime limits belong to the child; see
[child ADR 0003](../../PROJECTS/SD-RADIO-AIS/docs/decisions/0003-receiver-status-service.md).
No EEPROM write or physical antenna-voltage verification occurred.

The parent owns a protected VID/PID/serial selector and an exact-serial udev
permission rule. A five-second host timer resolves the current USB node, checks
that it is a USB character device, sets root:`travboat-sdr` mode 0660 and releases
only `dvb_usb_rtl28xxu` on that selected device. `usbfs` is an expected userspace
claim; other kernel owners are left in place and reported. There is no global
blacklist, module unload or directory-wide USB mount. The separate Realtek CDC
ACM device and navigation remain untouched. The SSH user is not added to this
device group or the Docker group.

The resolver generates a private Compose override containing only the resolved
device node, supplementary group and selected serial. It combines the child
base/receiver Compose files with the existing private host override, and uses
`up --no-deps --no-build --pull never --force-recreate radio` when the mapping
changes, the container is missing/stopped/unhealthy, or DVB was detached. Missing
or ambiguous identity stops only this receiver; it never chooses an arbitrary
matching dongle. Fixed root-owned configuration, a host lock and the absence of
any browser command endpoint keep host reconciliation separate from the UI.

The timer and receiver restart policy are independent of the website service.
Stop the timer before deliberately stopping the receiver. An intentional image
upgrade requires a versioned image and explicit recreation or removal of only
the private mapping signature. Startup does not build or pull. The thirty-second
metadata observer now includes host uptime, memory, CPU load/temperature and
kernel, while still publishing no serial and never opening USB.

Verified on BOATPI5: exact-node non-root access, actual tuner/gain/clock identity,
single-open refresh, rejection of a competing open, stale observations after
process suspension, recovery without reopening, browser connection-loss handling,
and navigation coexistence. Physical hotplug/re-enumeration, acquisition/loss,
antenna suitability, full rollback and host boot remain open. The UI explicitly
distinguishes software readiness from received RF. See
[host operations](../operations/sdr-receiver-status.md) for paths and recovery.
