# SDR private foundation operations

Installed 2026-12-06 under [ADR 0010](../decisions/0010-sdr-private-foundation.md).
This records the original foundation. The selected source has since moved on
(currently `/srv/travboat-sdr/releases/voice-upgrade-20261209`; see receiver
operations); the later
[receiver operations](sdr-receiver-status.md) supersede the no-receiver/default-DVB
statements below. HTTPS, login, database and inbound policy are unchanged.
The application is independently owned by `PROJECTS/SD-RADIO-AIS`; its
[runbook](../../PROJECTS/SD-RADIO-AIS/docs/operations/foundation.md) covers Compose,
accounts, persistent state, backup/restore and TLS replacement. Its
[handoff](../../PROJECTS/SD-RADIO-AIS/docs/handoff.md) is the implementation checkpoint.

Parent-owned installed files derive from:

- `infra/compose/sdr-private.yaml.example` → `/etc/travboat/sdr/private.yaml`.
- `infra/nginx/sdr-private-access.conf.example` → private source policy.
- `infra/ubuntu/sdr.service.example` → enabled `sdr.service`.
- `infra/ubuntu/sdr-host-status.{service,timer}.example` → metadata observation units.
- `infra/ubuntu/sdr-host-status.py` → `/usr/local/libexec/travboat-sdr-host-status.py`.

Private `/etc/travboat/sdr/service.env` selects
`/srv/travboat-sdr/releases/foundation-20261206`. Root-only runtime settings select
the exact private origin, image and storage/TLS paths; the API is unpublished.
Compose binds only the inspected private IPv4 at 9443. NGINX allows RFC1918 and
loopback sources and denies others. Normal outbound bridge networking remains.
The direct self-signed leaf expires January 2, 2029 UTC; gateway UID 101 can read
the key. No CA or trust-store change was installed.

The owner's SDR login matches BOATPI5's username/sudo password but is a separate
Argon2 app hash. Coordinate rotation; do not assume a host password change updates
the app. Account administration and actual credentials are documented privately
by the child. Neither container receives the host password, host auth files or
Docker socket as a runtime mount/environment.

The metadata timer reads sysfs without opening USB, writes only
`/var/lib/travboat-sdr/host-info/status.json`, and publishes no device serial.
Both timer and Compose startup are enabled. The default DVB driver remains
bound. No radio package/USB rule, marine input, consumer export, navigation
service or VPN was changed. This is observation plus browser software only.

Actual checks cover Compose/NGINX syntax, container health, verified HTTPS,
browser engines, local settings persistence after API replacement, online SQLite
backup/isolated restore, two-client synthetic playback and observed navigation
coexistence. Startup enablement is not a tested host reboot. No soak, hard power
test or actual RF reception was performed. Source templates contain no private
addresses, credentials or keys. Run parent `make check` and child runtime checks
after changes; commit in the owning repositories separately.
