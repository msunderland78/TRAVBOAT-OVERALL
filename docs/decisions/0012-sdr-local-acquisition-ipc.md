# ADR 0012 — Local SDR acquisition control and audio IPC

- Date: 2026-12-06
- Status: Accepted for the first Marine VHF bench implementation; voice acceptance open
- Extends: [ADR 0011](0011-sdr-receiver-device-ownership.md)

The owner approved Home and authorized Marine VHF. The child now needs to send
validated tuning/scan commands to its existing single receiver and receive PCM
without giving the website USB, Docker or privileged host access.

Provision `/var/lib/travboat-sdr/ipc` as root:10001 mode 2770. The child's radio
creates `receiver.sock` mode 0660 with inherited group 10001. Its Compose adds
supplementary group 10001 alongside the generated exact-USB group. API/radio
mount only this added local directory. No new host/network port is opened; radio
retains network mode none, UID 10002, read-only root and no capabilities. API
retains UID 10001 and no USB/Docker socket. Parent resolver/udev policy is unchanged.

The child owns bounded JSON command/PCM protocols, operator/session validation,
revision/boot/age checks, explicit control takeover, bounded command audit and
stream fan-out. Radio starts idle and ends acquisition on API heartbeat loss,
restart or selected duration. Scoped recovery never automatically resumes RF.
The first NFM adapter uses Python 3.14 with native NumPy/SciPy and the existing
pinned bias-tee-off Blog library. Radio limits increase to 1.5 CPU/256 MiB/48 PIDs;
API retains 0.5 CPU/512 MiB. No EEPROM or antenna DC operation is introduced.
See [child ADR 0004](../../PROJECTS/SD-RADIO-AIS/docs/decisions/0004-vhf-acquisition-and-audio.md).

Selected release is `vhf-20261206`, API/radio 0.3.0. The private source/image
selectors and previous Home selection are retained for rollback. Website TLS,
login, SQLite schema, inbound rules and gateway image remain unchanged. Parent
systemd/observer/resolver source is unchanged. Navigation and the other USB
interfaces remain outside this deployment.

Actual bounded IQ/audio, retune/Stop, controller conflict/takeover, channel scan,
API restart and receiver kill/recovery to idle pass. Four listeners share one
encoder; browser-engine playback passes. These are not intelligible-voice,
continuous-watch, physical hotplug, host-boot or sustained-load acceptance.
All AIS/Signal K/GPS/navigation exports remain disabled. See
[host operations](../operations/sdr-receiver-status.md) and the
[child validation](../../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-vhf.md).
