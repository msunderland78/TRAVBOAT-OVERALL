# Session handoff

## SDR website deployed: thirteen pages — 2026-12-12

At the owner's explicit request, child `marine-pages-20261212` is deployed from
source `90e7100`, API 0.10.1 with unchanged radio 0.10.0. NAVTEX and HF Weather Fax
are now visible as disabled inbox/gallery previews; RF/decoder setup remains
deferred. Only API was recreated. Radio, gateway and both navigation containers,
parent units/timers/bindings/certificates and saved account data remain unchanged.
Receiver stayed idle; no receiver command or recording was requested. The existing
failed navigation SMB unit was not touched.

Native ARM64 smoke, verified HTTPS and thirteen-route Chromium/Firefox/WebKit
checks passed, including phone/tablet layouts and zero receiver commands. Child
87 tests/lint/structure checks and parent `make check` (14 tests) pass. No actual
audio/RF, physical-browser, rollback or boot acceptance was performed.

Protected `.before-marine-pages` selectors and online SQLite backup retain the
`recording-20261212` rollback. This is API-only rollback under the resolver lock;
preserve radio/device signature and timers. See
[child evidence](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-12-marine-pages-deployment.md)
and [host record](operations/sdr-receiver-status.md#marine-pages--2026-12-12).
Current registry, scope and root documents now distinguish deployed previews
from deferred radio operation. Paused navigation work remains paused.

## SDR NAVTEX and Weather Fax scope extension — 2026-12-12

The owner added NAVTEX maritime text and Weather Fax (HF) chart reception as
separate SDR pages 12–13, requesting documentation and temporary pages now and
radio configuration later. Child source commit:
`e79507cc1e8e20bffa4c2bb35f51f805c3221c77`. The child source has disabled
inbox/gallery placeholders,
navigation/Home cards and start-page preferences; no decoder or RF configuration.
Its README/AGENTS, requirements, guides, research, plans and roadmap are aligned.
See the [child handoff](../PROJECTS/SD-RADIO-AIS/docs/handoff.md) and
[validation](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-12-marine-bulletins.md).

Parent README/AGENTS, `config/projects.json`, project scopes, roadmap and
architecture/integration notes now record the thirteen-page source scope. Shared
host/portal/service ownership is unchanged. Future bulletins/charts stay child-owned;
no new feeds, alarms or navigation exports are enabled by this work.

Child checks: 87 API/unit tests and thirteen-route Chromium/Firefox/WebKit checks
pass offline, including disabled commands, direct/keyboard/history navigation,
phone/tablet layouts and blocked external assets. Child `make check` and parent
`make check` (14 tests) pass; whitespace checks pass in both repositories.
**Not deployed:** BOATPI5 was not contacted and remains on the eleven-page
`recording-20261212` release, API/radio 0.10.0. No receiver, host, service/timer or
paused navigation change. Next: an owner-requested page deployment, then separately
selected MF/HF sampling/antenna, station/decoder and real reception work.


## SDR recording release deployed — 2026-12-12

**BOATPI5 now runs child release `recording-20261212`, API/radio 0.10.0**,
deployed with the owner's approval. Only the child's API and radio containers
were recreated; the gateway and both navigation containers kept their IDs, and
no parent-owned unit, rule, binding or certificate changed. The receiver was
idle before and after; nothing has been recorded. Rollback is through the
`.before-recording` selectors. See
[receiver host operations](operations/sdr-receiver-status.md#recording--2026-12-12).

Observed and not investigated: every container had been restarted at about
14:33 EST the same day without a host reboot. `navigation-smb.service` is still
failed (`start-limit-hit` since 2026-12-09) and was not touched.

The section below was written earlier the same day, before deployment.

## SDR item 3 started in child source — 2026-12-12

No host change; BOATPI5 was not contacted and still runs child release
`voice-upgrade-20261209`, API/radio 0.9.0. The owner reports having used it on
the air (gain measured at 28.0 then 29.7 dB on DCA ATIS; de-emphasis works well
on weather) and approved recordings for upgrade item 3. The child's source is
now 0.10.0 with an explicit, bounded Record control on Aircraft Voice, not
deployed. When deployed it writes under the existing radio state directory
(`recordings/`, at most 512 MB) and needs no parent unit, rule, mount or
certificate change. See the [child handoff](../PROJECTS/SD-RADIO-AIS/docs/handoff.md).
The `navigation-smb.service` failure noted below was not re-checked.

## SDR voice upgrade deployed — 2026-12-09

At the owner's request Claude reviewed the SDR project and receiver design,
wrote the review and a seven-item upgrade plan into the child's `CLAUDE REVIEW/`
folder, built the owner-selected items one at a time, and, when the owner
approved it, deployed them. The owner also asked that the whole project's
records capture this, and stated that **`AGENTS.md` is used in place of
`CLAUDE.md`**.

**BOATPI5 now runs child release `voice-upgrade-20261209`, API/radio 0.9.0**
(child commit `2051ba6`; records in child commit `e99f151`). It adds a converter
headroom readout with a bounded gain measurement, a replaced squelch detector
and FM de-emphasis as an Off-by-default setting. Upgrade item 3, AM audio, is
not started: it needs recordings of weak transmissions, which is the owner's
decision. Items 5–7 are to be discussed first.

- Only the child's API and radio containers were recreated. The gateway and both
  navigation containers kept their container IDs and start times. No
  parent-owned unit, udev rule, binding, certificate, network or access setting
  changed. No reboot.
- The receiver was idle before and was left idle. No receiver command was sent.
  **Nothing on this release has been measured on a real signal or heard.**
- Rollback: protected `.before-voice-upgrade` selectors, the retained
  `calibration-20261206` images and directory, and an online database backup.
  Written down, not exercised.
- Checked: container health and limits, receiver open and idle, the site through
  the gateway with TLS verified, the three voice pages and the child's
  eleven-page smoke runner in three browser engines against the deployed site.
- See [receiver host operations](operations/sdr-receiver-status.md#voice-upgrade--2026-12-09)
  and the [child deployment record](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-09-deployment.md).

**Owed, with the owner present:** a gain measurement on ATIS 132.650 and on a
weather channel; listening on DCA Tower at squelch 3 and 6; an A/B of
de-emphasis on a weather channel; the FM-filter with/without comparison. The
owner reports a **Flamingo+ FM v2** filter and ferrite chokes fitted; these are
reports, not measurements. Boot recovery with the new selection is unobserved.

Recorded this session as standing policy: `AGENTS.md` in place of `CLAUDE.md`;
the Claude commit attribution in [AI attribution](operations/ai-attribution.md);
and the owner-approved public-key pin Claude uses to reach Gitea from the Mac
Studio, which lacks the internal CA, in [Git notes](operations/git-and-secrets.md).

### Needs the owner's attention: navigation file share is down

Found while checking units, unrelated to the SDR work and **not touched**:
`navigation-smb.service` on BOATPI5 has been failed since **06:37 EST on
2026-12-09**. The journal shows the daily unattended upgrade replacing `dbus`
and `libc6` at 06:36–06:37 and the share being restarted several times within
seconds. One start aborted with a core dump while the C library was being
replaced, and systemd then stopped retrying (`start-limit-hit`; the unit allows
three starts a minute). The unit is still enabled, so a boot would start it. The
Finder share has presumably been unavailable since then; that was not tested.
`navigation.service`, the web entry, the native VNC socket and both navigation
containers are active and healthy.

Likely remedy, for the owner to authorize: `systemctl reset-failed
navigation-smb.service` and `systemctl start navigation-smb.service`, then
check the share from the Mac. Longer term, decide whether unattended upgrades
should restart this unit or whether its start limit should tolerate them. The
same upgrade replaced the host C library; long-running host services started
before it keep the old copy until they restart. No reboot was requested or made.

## SDR owner stopping point: aviation working — 2026-12-06

The owner confirms aviation radio is now working and requests stopping for today
after the documentation handoff. Clear WX5 weather speech was already confirmed.
Resume only the next owner-selected task; leave the working services, settings
and existing timers unchanged. No unattended tests, `rtl_test` benchmark, tuning,
scan, soak, redeployment or host reboot is requested. Natural RF timer expiry is
expected and must not trigger automatic listening restart.

The owner purchased an **FM filter**, expected this week. Its model, response,
connectors and reception effect are not yet recorded; it has not arrived or been
installed/tested. Today's aviation success precedes that filter. If selected
later, identify the actual device and record a matched before/after comparison.

Read-only closeout at **22:53:32 EST / 03:53:32 UTC December 7** found Aircraft
Voice on **119.100 MHz AM**, **8 kHz RF**, **32.8 dB manual gain**, **4 dB squelch**,
**0 ppm saved/applied**, both RTL/tuner AGC **off**, with **323 seconds** remaining.
Zero software queue drops were observed in that snapshot. All five SDR/navigation
containers were healthy, with zero automatic restart counts, and all seven checked
units active. Exact selectors still choose **`calibration-20261206`, API/radio 0.6.0**.
These session settings do not change new-page defaults or prove every frequency's
coverage. No RF/service/network/access/feed mutation occurred during closeout.

Child README/AGENTS/handoff, Aircraft operations/validation, roadmap/module status
and parent summaries now record the owner confirmation, filter purchase and pause.
CH 16 voice, broader coverage/physical-browser/operational gates and unimplemented
modules remain open. Child documentation checks and parent `make check` pass;
there was no new RF/browser/software-test campaign. Preserve navigation's own
paused state and the current Wi-Fi/USB/TLS/login boundaries. See
[child closeout](../PROJECTS/SD-RADIO-AIS/docs/handoff.md) and
[owner evidence](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-aircraft.md#owner-listening-confirmation-and-closeout).
Child commit: 6c4baf5155171e5d1b61b1062a77783d850542a4.
Earlier checkpoints below are historical where superseded.

## SDR automated clock research — 2026-12-06

The child investigated `rtl_test -p` and verified its installed ARM64 binary,
pinned library linkage/source and BOATPI5 clock synchronization using read-only
checks. It estimates sample rate against host time, needs exclusive USB for a
real benchmark, and is not an automatic RF calibration authority. Observed
chrony skew was 1.032 ppm; that is not a dongle measurement. See
[child research](../PROJECTS/SD-RADIO-AIS/docs/research/automated-clock-calibration.md).

No device-owning benchmark, RF command, runtime/package change, time-service
change or restart occurred. WX5 reception and saved 0 ppm continue under the
existing `calibration-20261206` release. A bounded ten-minute procedure is
documented, not started or scheduled. Parent ownership/network/navigation and
all service selectors are unchanged. Child documentation checks and parent
`make check` pass; code/runtime tests were not rerun for research prose.
Child commit: f0faa7d028938504a79cb60f8d44fb899322ac13.

## SDR fine spectrum and shared PPM — 2026-12-06

Selected child release: **`calibration-20261206`, API/radio 0.6.0**. The owner
provided two SDR# calibration photos. The child now has shared spectrum/waterfall
zoom to ±1 kHz, true 23.4375 Hz FFT spacing, a marker/explicit PPM draft workflow,
and serial-bound software correction persisted across voice pages and restarts.
Display controls never tune RF; saved correction does not write EEPROM.

WX5 measured about −141 Hz at 0 ppm and −23 Hz at +1. WX1 was near zero at 0,
about +211 Hz at +1. Final baseline remains **0 ppm**; station-dependent offsets
are unresolved and no exact absolute calibration or need for 27 ppm is claimed.
See [child evidence](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-calibration.md)
and [operations](../PROJECTS/SD-RADIO-AIS/docs/operations/calibration.md).

40 child tests, offline and actual-live three-engine browser checks, 39-file
source audit, Compose/NGINX and resource/health checks pass. Scoped receiver
restart proved nonzero saved correction recovery to idle and inheritance on
explicit Start; final zero was saved/read back/backed up. Parent checks pass 14
tests. API/radio were deployed and radio intentionally restarted once for this
check. Gateway/navigation IDs/start times/restarts and host network/TLS/login/USB
policy are unchanged. Protected `.before-calibration` selectors and SQLite backup
retain rollback. Preserve radio-owned mode-0600 `radio-state/calibration.json`
with app backups. No new parent service or integration is introduced.

Final task is WX5 162.450 MHz NFM, manual 28 dB, open squelch, PPM 0, bounded to
30 minutes. Diagnostic client logged out; owner can reload, Listen live and Take
control & apply settings, or Start WX5 if expired. Do not automatically retune
while they inspect. No unattended scan, soak or host reboot. Earlier checkpoints
below are historical where superseded.
Child commit: ba50bb4f9a204bd1a8a3668481b99d78d7495457.

## SDR voice waterfall — 2026-12-06

Selected child release is **`waterfall-20261206`, API 0.5.3 / radio 0.5.2**.
The owner requested a waterfall around the tuned frequency. Aircraft, Marine
VHF and Weather now show two minutes of browser-local FFT snapshot history,
with display span/color/Pause/Clear controls. These controls do not tune RF or
change audio. Existing ~1 Hz snapshots / 1.5 kHz spacing remain unchanged;
higher-resolution/continuous streaming is separate future work.

33 child software tests and offline Chromium/Firefox/WebKit waterfall behavior
checks pass. Actual HTTPS page/navigation/390-pixel layout checks pass with no
receiver commands; the receiver was idle, so actual live-row acceptance remains
pending. Source audit (38 files), Compose/NGINX and all container/unit health
checks pass. Parent `make check` passes (14 tests). Only API was recreated;
radio, gateway and navigation IDs/start times/restarts remain unchanged.

The existing API recovery rule stopped acquisition. Immediately before deployment
the owner was listening to WX1 / 162.550 MHz, automatic gain, open squelch, PPM 0.
They were asked to reload Weather and Start again; no diagnostic client claimed
the receiver. Do not automatically retune to validate the graph. Protected
`.before-waterfall` selectors and online database backup retain rollback;
shared host/network/TLS/login/USB policies and the receiver image are unchanged.
See [child evidence](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-waterfall.md).
Child commit: `ec23cbde1a8e6b5fabe4d28585c9e1823d319fba`.
Earlier checkpoints below are historical.

## SDR aircraft filter/calibration refinement — 2026-12-06

Selected child release is **`aircraft-filter-20261206`, API/radio 0.5.2**.
The owner requested 8 kHz AM bandwidth, PPM verification and manual RF gain.
The child now publishes applied bandwidth/calibration/AGC configuration, uses a
fixed 8 kHz AM filter and explicitly disables RTL digital AGC. Numeric gain
selects manual tuner mode; new Aircraft selections start at 28 dB when supported.
Separate audio leveling remains active; DNR/noise blanking are future work.

33 child tests, native ARM64 builds, deployed source/Compose/NGINX and three
browser-engine playback/layout checks pass. Live PPM 0/+1/0 at 119.100 MHz
preserves carrier/timer and resumes audio. Absolute RF calibration and improved
human intelligibility are not established. Zero software drops in the short
snapshot; receiver used about half of one core/70 MiB. Parent checks pass (14).

Only API/radio were recreated. Gateway/navigation identities/start times/restarts
and shared network/TLS/login/USB policies are unchanged. The resolver timer was
restored; all checked containers/units healthy. Protected `.before-filter`
selectors and online database backup retain the prior runtime for rollback.
The diagnostic task was stopped/unclaimed with PPM 0. Owner should reload/start
from their browser; do not run further automated tuning during listening.
See [child evidence](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-aircraft-filter.md)
and [operations](operations/sdr-receiver-status.md).
Child commit: `5cf4391a8bf95e406a4d51a19c36e6b1ca1d3e10`.
Earlier checkpoints below are historical.

## SDR squelch controls fix — 2026-12-06

Selected child release is `aircraft-controls-20261206`, API **0.5.1** / radio
**0.5.0**. The owner reported audible Aircraft output, then a nonworking squelch
Apply control. An earlier diagnostic session retained ownership; the child now
provides explicit **Take control & apply settings**, preserving carrier/timer,
and shows applied versus draft settings. Only API was recreated; radio,
gateway/navigation runtime IDs and host/network/access policies are preserved.
Before-controls selectors and an online SQLite backup retain rollback.

Thirty software tests pass; Chromium proves actual squelch 30/0 closes/opens the
gate on 119.850 MHz without changing carrier or extending the timer, with audio
reconnection. Firefox/WebKit check handoff UI without RF commands. Source/Compose/
NGINX and health checks pass. See [child operations](../PROJECTS/SD-RADIO-AIS/docs/operations/aircraft.md)
and [evidence](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-aircraft.md#squelch-control-handoff-fix).
The owner should reload once; final test state is 119.850 MHz AM, open squelch,
with a 30-minute duration. Do not run more automatic RF tests while they listen.
Clear aircraft speech remains an open acceptance question.
Child commit: `5e89b3dce67dc95032d4e95dd6d487ccc6250795`.

## SDR Aircraft Voice / DCA — 2026-12-06

The owner selected Aircraft Radio and supplied five DCA/Potomac examples, with
a reported listening location about three miles west of DCA. Child release
`aircraft-20261206`, API/radio 0.5.0, adds AM through the existing receiver/MP3
path. U.S. 25 kHz direct/step selection, presets and scanning are available;
Weather/VHF retain NFM. No new container, USB permission, driver, port or host
service is introduced. Protected before-aircraft selectors and an online database
backup retain the Weather rollback path. Navigation/gateway/network/TLS/login
remain unchanged; all marine data exports remain disabled.

Software tests pass (27), native ARM64 images build, and five RF carriers were
tuned in confirmed AM. Short observations showed activity on 119.850/124.700;
ATIS 132.650 was weaker than weather. Chromium live audio, AM↔NFM handover,
navigation, step-selection, Stop and mobile layout checks pass. Firefox/WebKit
listener-only checks pass; final source/Compose/NGINX audit and service health
pass, with gateway/navigation runtimes unchanged. See
[child operations](../PROJECTS/SD-RADIO-AIS/docs/operations/aircraft.md) and
[validation](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-aircraft.md).
Potomac Approach 119.850 MHz was left on a 30-minute timer with squelch open for
the owner's listening feedback; do not resume automated retuning while they
listen. Intelligible aircraft speech remains to confirm. 8.33 kHz labels,
adjustable filters and ADS-B are not implemented by this milestone.
Child Gitea main is verified at `256e32d370858239af3dab9fb530f253d526ac1e`,
with CODEX author/committer and the owner co-author trailer.
Earlier checkpoints below are historical; Aircraft work supersedes the earlier
instruction to leave the Weather task undisturbed.

## Upstairs boot and SDR Weather — 2026-12-06

The owner moved BOATPI5 upstairs and requested weather radio. A recent boot,
Wi-Fi default route, NTP synchronization and all five healthy app/navigation
containers with active parent units are verified. No network/controller changes
were needed. Automatic wired/Wi-Fi switching remains deferred.

Child release `weather-20261206` (API/radio 0.4.0) adds seven NOAA frequencies,
shared NFM audio, presets, scan/seek and a bounded comparison that tunes the
highest measured signal above noise. WX5 / 162.450 MHz measured 36.9 dB above
local noise; WX1 / 162.550 MHz measured 35.3 dB. After a brief burst during tests,
the owner confirmed **clear continuous weather speech** on steady WX5. Automated tuning
ended and WX5 was left on a 30-minute timer, squelch open. Do not interrupt their
listening for repeated tests.

Twenty-four child tests pass; Chromium control/audio and Firefox/WebKit
listener-only checks pass. Deployed source hashes, Compose/NGINX checks pass.
Only API/radio were replaced; gateway/navigation runtimes and host policies
remain unchanged. Protected pre-weather selectors and online SQLite backup
retain rollback. See [child handoff](../PROJECTS/SD-RADIO-AIS/docs/handoff.md),
[validation](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-weather.md) and
[network operations](operations/boatpi5-wifi.md). No marine feeds or SAME alerts
were enabled. Child Gitea main is verified at
`4ad4a7c43da8f594bb9016bb81f5e949f81af65b`, with CODEX author/committer and the
owner co-author trailer. Earlier checkpoints below are historical.

## Wi-Fi selected for upstairs SDR work — 2026-12-06

The owner clarified that dependable Wi-Fi for third-floor SDR work with USB-C
power is the immediate goal; automatic wired/Wi-Fi switching is deferred.
[ADR 0013](decisions/0013-boatpi5-selected-wifi.md) selects the existing static
IPv4 address, gateway and DNS on `wlan0` only. The replacement SSID uses 5 GHz
WPA2-Personal/CCMP. Ethernet/VLAN 5 are unaddressed; no bond or standby helper
remains. Read [operations/recovery](operations/boatpi5-wifi.md) before changing it.

The original wired files were checksum-verified through rollback before the
final migration. Root-only `/var/lib/travboat-network/wifi-20261206-c/` now holds
the selected candidate, original wired backups and confirmed state. Source
Netplan and generated supplicant credentials are 0600; generated networkd files
are readable. Wait-online now selects Wi-Fi. All trial/rollback timers are
inactive, and the association-helper unit was disabled and removed. Reverting
to Ethernet is an explicit protected operation; plugging in a cable alone does
not change management. Do not resume automatic failover as routine cleanup.

Fresh SSH, verified SDR login/Home/state, navigation HTTPS and native X509Plain
VNC login pass over Wi-Fi. SMB TCP reachability passes. All five app/navigation
containers retain IDs/start times/images, are healthy and have zero restarts;
all seven checked parent services/timers are active. Public DNS works with the
unchanged resolvers. An internal `.local` lookup failed, without a completed
wired comparison; direct-IP application URLs work. No app release, radio task,
certificate, login, feed or shared export changed.

Earlier bond trials reached Wi-Fi at the same IP but failed automatic Ethernet
return with a stale wireless path. Temporary controller policy/tag/ARP changes
were restored to their original state; no controller startup config was written.
The final setup does not need controller credentials. The operations record
also captures the corrected initial Netplan umask error and trial limits.
Raw evidence, packet captures, credentials and experiment sources remain ignored
in the SDR checkout. Final evidence uses `selected-wifi-*` and
`access-selected-wifi.json`. No reboot, physical move or RF retune occurred.

Fourteen parent tests and child scaffold/link/hash checks pass. Child Gitea main
is verified at `91053c49bb60ea8baaf2a4ad9ae7f2dcf9d71dcc`, with CODEX/Matthew
attribution. Parent source/docs synchronize separately. Next is owner-controlled
clean shutdown/move, first upstairs/Wi-Fi-only boot and bounded VHF reception
validation. Coverage, AP outage/roaming, stream continuity and sustained operation
remain open; no unattended work is scheduled. Earlier entries are historical.


## Replacement Wi-Fi SSID passes — 2026-12-06

The owner's new SSID advertises WPA2-Personal/CCMP and works on 5 GHz channel 36
at approximately −46 dBm. This does not establish WPA3/FT support. Standalone
association, an isolated DHCP lease in the expected VLAN 5 subnet and four of
four gateway pings pass. A second network-namespace probe with `wlan0` as the
only active/backup bond member also passes association, DHCP and gateway pings.
See [the updated assessment](operations/boatpi5-wifi.md) for exact limits.

DHCP releases were sent, namespaces/bond/probe configuration removed,
and Wi-Fi restored to the host. Production address/routes remain on Ethernet;
no persistent wireless configuration or production bond was installed. All five
container IDs/start times are unchanged, healthy and zero-restart; parent units
are active. No RF task, navigation release or host package changed.
Next: prepare the recoverable production bond/address migration, then prove
actual wired loss/failback and application access before moving upstairs.
The initial assessment below is historical where superseded by this result.
Both repositories' `make check` passes; parent includes eight passing tests.
The child handoff is verified on Gitea `main` at
`6b64c7b3c0a4807e358f6fc2002cd817018e892f`.

## BOATPI5 Wi-Fi assessment — 2026-12-06

The owner wants to move the basement SDR receiver upstairs using their VLAN 5,
5 GHz WPA3-Personal/802.11r SSID while retaining BOATPI5's current address.
Read [the assessment and migration gates](operations/boatpi5-wifi.md).
The onboard radio sees a strong channel-36 signal, but two isolated association
attempts reject FT-SAE during suite selection, before password verification.
The current driver exposes SAE but neither supplicant FT-enabling flag.
The owner has been asked whether ordinary WPA3-SAE can be offered alongside FT
or on a separate SSID; that comparison has not passed yet.

An active/backup bond with `eth0.5` preferred and `wlan0` backup could hold the
existing address once, preserving service URLs. Installed Netplan accepts the
candidate in an isolated root; no live bond/failover has been tested or applied.
Keep the distinction between this proposal and working networking. Ethernet,
its address/routes, application releases and navigation remain unchanged.
All five containers are healthy with zero restarts; parent services are active.
Temporary probe units/configuration were removed, and credentials/evidence stay
ignored. Next: resolve association, prove the actual wireless VLAN path, then
prepare a recoverable address migration. Do not move/disconnect the Pi yet.
Parent `make check` (eight tests) and child `make check` pass. The child handoff
is synchronized to Gitea `main` at `ad385ab9684394bf0000cf199543bb741c18b236`.

## SDR Marine VHF deployed — 2026-12-06

The owner approved Home and selected Marine VHF. The child now runs bounded NFM
acquisition, U.S. channels, scan/seek/stop, explicit control takeover, live spectrum/
activity and shared browser audio. Voice/coverage acceptance remains open. Home
continues to show live task and receiver/host status. See the
[child handoff](../PROJECTS/SD-RADIO-AIS/docs/handoff.md) and
[VHF validation](../PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-06-vhf.md).

Selected source is `/srv/travboat-sdr/releases/vhf-20261206`, API/radio 0.3.0.
Parent [ADR 0012](decisions/0012-sdr-local-acquisition-ipc.md) records the added
root:10001 mode-2770 local IPC directory/socket 0660. Radio remains networkless,
exact-device-only and non-root; limits are 1.5 CPUs/256 MiB/48 PIDs. Parent host
service/resolver source, gateway/TLS/login policy and SQLite schema are unchanged.
The pre-VHF selectors retain Home source/images. Recovery returns idle; no RF
autostart, unattended scan, soak, host reboot or navigation restart was requested.

Twenty-one child tests and eight parent tests pass. Actual IQ/MP3, retune/Stop,
control contention/takeover, scan progression, API restart and receiver kill with
scoped idle recovery pass. Four listeners share one encoder; a fifth is rejected.
Chromium/Firefox/WebKit playback works across Home/VHF navigation and retuning.
Thirty-six deployed runtime files match reviewed local sources; Compose/NGINX
validation passes. All five containers are healthy and navigation container
IDs/start times/restart counts remain unchanged; SDR/navigation units are active.

Owner-reported antenna is the supplied telescopic elements, about 3–4 feet each,
with the boat system presently about five miles from water. CH 16 was quiet in
a short test. A bounded weather-frequency comparison found stronger signals at
162.450/162.550 MHz; no intelligible weather speech is established and its page
remains unfinished. Next useful work is owner listening feedback, then VHF
refinement or the next selected module. Full-band sweep/Home survey, physical
Safari/iOS, USB hotplug, host boot/power loss, full rollback, sustained load and
hardware transport-loss measurement remain open. GPS/AIS/Signal K exports stay off.
The first owner Start attempt exposed an old open browser shell loading a new
VHF panel. A full Firefox reload restored controls and showed Playing live NFM
on CH 16 with squelch 0. The owner confirms hearing live hiss with squelch open; recognizable voice
remains unconfirmed. Leave their bounded listening task alone. Future upgrade procedures require a full browser reload.
Verified child Gitea `main`: `0aeb71a255cbc1aa38c46d12ca1789bd72887be1` (VHF implementation
and owner-confirmed live hiss).
Earlier checkpoints below are historical.

## SDR Home receiver status deployed — 2026-12-06

The owner selected Home status before Marine VHF. The child now displays actual
USB/tuner/gain/clock identity, access/owner state, versions and service health,
plus BOATPI5 uptime, memory, load/temperature and kernel. The selected receiver
opens once and holds exclusive access without acquiring samples. Refresh and
page navigation read cached state. Reception surveys, voice/decoders, GPS and
exports remain unimplemented; all eleven website routes remain usable.

Read [ADR 0011](decisions/0011-sdr-receiver-device-ownership.md),
[host operations](operations/sdr-receiver-status.md) and the
[child handoff](../PROJECTS/SD-RADIO-AIS/docs/handoff.md). Selected source is
`/srv/travboat-sdr/releases/home-status-20261206`. The parent now owns exact-serial
udev permissions and an enabled five-second USB resolver/timer. It releases only
the selected DVB interface and maps/recreates only the non-root receiver
container. Preserve `usbfs` userspace ownership. A separate Realtek CDC ACM device
remains unchanged; there is no global blacklist or broad USB mount. Stop the
timer before deliberately stopping the receiver. The child retains its pinned
driver and bias-tee-off patch; no EEPROM write or physical voltage test occurred.
The API/gateway have no USB; the receiver has no network or Docker socket.

Fourteen child tests, eight parent tests and Home checks in three browser engines
pass. Actual competing-open rejection, receiver pause/stale/recovery and browser
connection loss/recovery pass without reopening USB. All five SDR/navigation
containers are healthy, with navigation IDs/start times and zero restarts
preserved. Navigation/web/native socket/SMB remain active. No navigation service,
certificate, feed or networking changed. SDR TLS/login/database/synthetic tone
policy is also unchanged.

This completes live Home identity/readiness, not RF acceptance. Physical USB
reconnect, acquisition/loss, antenna suitability, receiver host boot/rollback,
surveys and live audio remain open. Next useful work is owner Home feedback,
then remaining acquisition work for the selected live module. Keep Home working
as acquisition and later Marine VHF are added. No scan, soak or reboot is scheduled.

Child commit **de84592c705cc046d67937001ad47a9b50dd01ac** is pushed and confirmed as Gitea
main with CODEX author/committer, AI disclosure and Matthew co-author. The child
worktree is clean. Parent host source/operations and registry changes synchronize
separately; compare its HEAD with Gitea for the current revision. All six paths
are preserved and the child tree remains ignored. Earlier checkpoints below are
historical.


## SDR website foundation deployed — 2026-12-06

The owner authorized starting the child's implementation plan. The eleven-page
website now runs on private HTTPS 9443 as dedicated `travboat-sdr` NGINX/API
containers. Login, saved presets/preferences, metadata-only USB status, WSS and
synthetic browser audio work; live tuning/scans/DSP/decoders, GPS and AIS exports
remain disabled. See [ADR 0010](decisions/0010-sdr-private-foundation.md),
[host operations](operations/sdr-private-foundation.md), and the
[child handoff](../PROJECTS/SD-RADIO-AIS/docs/handoff.md).

The parent owns enabled `sdr.service`, private binding/source policy, protected
settings/certificate files and the 30-second sysfs metadata timer. The child
owns application source/images/Compose/routes and SQLite state. Selected child
release is `/srv/travboat-sdr/releases/foundation-20261206`; startup does not
build/pull images. Gateway/API have no USB or Docker socket. The default DVB
claim remains unchanged; the owner already authorizes its later scoped release.
Navigation web/desktop remain healthy with original IDs/start times and zero
restarts; navigation, web, native socket and SMB units remain active. This
milestone did not reboot or redeploy navigation or enable any marine feed.

Owner decisions and feedback: the direct self-signed server leaf/browser bypass
expires **2029-01-02 00:00 UTC**; their existing internal CA follows later, with
no new CA/trust installation now. Automated HTTPS/Git/SSH verification remains.
The owner explicitly requires SDR login to match the BOATPI5 username/sudo
password. The initial generated account was renamed in place, preserving saved
state and revoking old sessions; this is a separate Argon2 app hash requiring
coordinated rotation. Do not put credentials in images, arguments or Compose env.
Actual access details stay in the child's ignored `local/access/` files.

The owner's Firefox exposed an expired-form raw JSON error; the child now
returns a styled retry form and verified login passes. The owner hears the
synthetic tone; its initially low gain was raised about 18.4 dB. They report it
is now pretty loud, with slightly more volume desirable as reference for later
live-radio audio work. No further gain change was requested.

Validation: child structure/reference checks, ten API tests, all eleven routes
at desktop/phone widths in Chromium/Firefox/WebKit, preset roundtrips, audio
continuity, isolated two-client controls, exact-leaf TLS, ARM64 builds, Compose/
NGINX syntax, scoped API replacement with preserved session/preset (7.5 seconds),
online SQLite backup/isolated restore, and observed navigation coexistence.
Parent `make check` passes for six projects and six tests, including the new
metadata probe tests. Physical Safari/iOS, maximum concurrent load, USB/RF,
full image/schema rollback and host boot/power-loss gates remain open. No soak
or unattended scan/reboot is scheduled.

Child commit **4831e4ec1f6da482910ee31630f1b1b3b9bc830c** is pushed and confirmed
as Gitea main with CODEX author/committer, AI disclosure and Matthew co-author.
The child worktree is clean. Parent host templates, ADR/operations, registry and
scopes are committed/synchronized separately; compare HEAD with Gitea for its
current revision. All six project paths are preserved; the child tree remains
ignored by this repository. Next work is remaining browser feedback, R0 shared
receiver validation and an owner-selected live module; Marine VHF/CH 16 and
Marine Weather retain their priorities. Earlier planning-only checkpoints below
are historical.

## SDR implementation plan — 2026-12-06

The owner requested research and a detailed implementation plan, superseding the
child's earlier research-only stop. The child now provides an
[implementation plan](../PROJECTS/SD-RADIO-AIS/docs/implementation-plan.md),
[eleven-module workbook](../PROJECTS/SD-RADIO-AIS/docs/planning/module-workbook.md),
[validation/operations workbook](../PROJECTS/SD-RADIO-AIS/docs/planning/validation-and-operations.md)
and proposed architecture ADR. Recommended Compose services are NGINX, Python
API, one receiver supervisor and an optional offline file worker. Build the
entire eleven-page responsive shell first, then selected modules independently;
VHF → AIS → Aircraft Voice → ADS-B is a supported example. This is planning,
not installed application software or an accepted runtime architecture.

The owner specifically chooses **a self-signed server certificate with browser
warning bypass initially**, through at least the end of December 2028 (proposed
expiry 2029-01-02 00:00 UTC). The owner already has an internal CA for a later
switch. Do not create a new CA or require client trust installation now. This
exception applies to the SDR browser entry, not Git/SSH or automated verification.
Real-device browser/audio tests are an early foundation gate.

A scoped [read-only SSH observation](../PROJECTS/SD-RADIO-AIS/docs/operations/2026-12-06-planning-observation.md)
found an RTL2838 USB descriptor bound to `dvb_usb_rtl28xxu`, limited current USB
permissions and no listener on 9443. The owner confirms the dongle is unused and
authorizes SDR setup/testing, including release of the default DVB claim. No
host driver/configuration, package, certificate, service, navigation input or
SDR export was changed. No RF/audio/browser tests occurred. Parent-owned host
bindings/certificate/USB startup and child-owned app containers remain separate;
do not alter navigation's paused bench as part of this plan.

The registry changes radio status from scaffold to planning; all six paths and
remotes are preserved. Parent README, instructions, scopes, integration and
roadmap now reflect the requirements. Parent `make check` passes for six entries
and four existing tests; child checks pass with 13 reference hashes and local
links. Focused coverage verifies eleven page sections in each child root document
and eleven module cards with validation/readiness gates. These are documentation
checks, not deployment acceptance.

Child commit `ba53f2b8d3f48ae8c790339945cde39d13393c98` is pushed and confirmed
as Gitea main, with a clean child worktree and verified CODEX author/committer,
AI disclosure and Matthew co-author. This parent update is synchronized separately;
compare HEAD with Gitea main for its current state. Next implementation work is
F0/F1, the complete website foundation with synthetic audio and requested browser
bypass. Live module work, real GPS and consumer exports retain their separate
gates; no unattended scan/soak or reboot is scheduled.


## SDR website feature guide — 2026-12-06

The owner requested a close review of every reference picture and clarified all
eleven pages. The child [website guide](../PROJECTS/SD-RADIO-AIS/docs/website-guide.md)
now describes observed layouts/controls/data plus proposed interactions for
incomplete or absent screenshots. All 12 images were inspected, including four
sensor views; AM and ADS-B have no dedicated image but remain required pages.

Preserve Marine VHF/weather as first priorities; HAM **HF** rather than the
picture's VHF/UHF-only content; unknown-device discovery and troubleshooting;
ADS-B mapping relative to received boat GPS; SDR AIS as receive-only backup to
the dedicated transceiver, with optional display/web exports; and RF satellite
capture/decoding/image display. The child records audio, shared-receiver
arbitration, capture/replay, GPS/target age, offline-map and scheduling questions.
GPS source/transport and all exports remain unconfigured. No runtime/architecture
selection, BOATPI5 access, RF testing or service change occurred in this review.

Parent scopes, integration notes, roadmap, README and instructions reflect these
requirements. The registry remains accurate with the same path, remote, V3,
planned port 9443 and scaffold status. Navigation remains at its existing
stopping point.

Both `make check` and whitespace checks pass; the child validates documentation
links and all 13 original reference hashes. A focused coverage check confirms
11 numbered page specifications and direct links to all 12 JPEGs. Child commit
`9e1dc6668c307538f1048dd7e7efeb47f7ecca29` was pushed and confirmed as Gitea
`main`, with required CODEX author/committer and Matthew co-author credit, and a
clean worktree. This parent scope update is committed/synchronized independently;
compare its local HEAD with Gitea `main` for current synchronization state.

## SDR initialization — 2026-12-06

At the owner's request, `PROJECTS/SD-RADIO-AIS` is initialized independently as
`TRAVBOAT-SDR` on `main`, targeting the supplied Gitea URL in the registry.
The [child handoff](../PROJECTS/SD-RADIO-AIS/docs/handoff.md) records its README,
AGENTS, source/deployment/config folders, requirements, roadmap, source catalog,
checks and shared CODEX/Matthew commit attribution. The parent still ignores all
of `PROJECTS/`; no submodule or nested application files were added here.

Owner requirements are RTL-SDR Blog **V3**, USB-attached directly to BOATPI5,
receive-only, and an interactive website on HTTPS **9443** following the supplied
12 design pictures. Tuning/scanning, audio to the browser device and potential
AIS/other decoded exports are the intended scope. Pictured V4/system data are
references, not this installation. The Digital Yacht AIS-6000/likely AIT6000
question remains separate. USB/reception, antenna, backend, permissions,
audio transport and SDR TLS/login/network design remain open.

This milestone made no BOATPI5 connection or service changes. Navigation remains
at its stopping point below, with feeds disabled. Next SDR work is a bounded
read-only host/receiver inventory and current ARM64 backend research. The registry,
README, scopes, roadmap and instructions now reflect SDR; four children still
await independent initialization.

Child `make check` passes, including all 13 original reference hashes, source
links, JSON, exclusions and shell syntax. Parent `make check` passes for six
registry entries and four existing tests; whitespace checks pass in both repos.
Child commit `5380b24a78bf3054921942c3a20c437494d9fab5` was pushed normally and
confirmed as Gitea `main`, with a clean worktree and required CODEX/Matthew
attribution. This parent metadata/closeout commit is synchronized separately;
compare local HEAD with Gitea `main` for the current parent synchronization state.

## Navigation stopping point — 2026-12-05

The owner requested a clean stopping point for OpenCPN. The working installation
is left available, with development/testing paused until the next selected task.
qtVlm remains on hold. No unattended burn-in, navigation integration or further
recovery exercise is scheduled. The child
[final handoff](../PROJECTS/OpenCPN-qtVlm/docs/handoff.md#opencpn-stopping-point--2026-12-05),
README, AGENTS, workbook, roadmap and operator/deployment records are reconciled.

Fresh read-only checks found desktop/web containers healthy with unchanged
identities/start times and zero restarts; navigation, HTTPS, credentials, native
socket and SMB are active/enabled. Selected runtime remains `online-20261205`
with the existing images and access policies. No service/runtime changes were
made at closeout, and all navigation inputs/replay/outputs remain off.

The child's final chart inventory is 12 catalogs sharing one ENC destination,
3,481 unique stored bases, 3,413 indexed ENCs and 2,106 indexed RNCs. Download
defaults are unchanged after chart-group creation. ENC only / Raster only groups
allow quick switching; ENC only is selected. Existing RNC archives/manifests,
private credentials/evidence and backups retain their documented paths.

Deferred work includes burn-in, broad acceptance, final-service recovery/WAN-loss
tests, full archive/upgrade rollback, known chart/object workflow issues and
eventual synthetic then live navigation data. The earlier full preboot backup
predates later web/SMB/network/chart changes; no new full archive was created.
This is a usable bench pause, not completed boat commissioning. Earlier progress
and next-step entries are historical where superseded by this stopping point.
Both repository checks and whitespace checks pass; the child records the scoped
test results and optional-dependency skips. Each repository is committed/synced
independently under the established Codex/Matthew attribution policy.

## Navigation RNC extraction follow-up

The owner's `NOAA_RNC.zip` is now extracted on BOATPI5 into the existing Finder
share at `Charts/NOAA-RNC/Charts/NOAA_RNC`. All 3,146 members passed CRC and disk-hash
verification; sample Mac SMB reads match. OpenCPN indexed 2,106 raster charts and
a representative raster display passed. Another 28 KAPs are non-georeferenced
cover/index/notes/profile pages. Four indexed charts log datum warnings, recorded
in the [child extraction evidence](../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-rnc-extraction.md).
The original ZIP/manifest remain in Archives. Whole-collection accuracy/coverage
acceptance is not implied.

This RNC library remains intentionally Finder-writable; original ENC libraries
and profiles stay private. No parent service, export, mount or access-policy
change occurred. The child's normal chart scan preserved all prior ENC entries
and navigation objects without an app/container restart. See the
[child file guide](../PROJECTS/OpenCPN-qtVlm/docs/opencpn-file-management.md#legacy-noaa-raster-chart-library).

## Current navigation internet checkpoint

The owner explicitly wants normal outbound internet behind the upstream firewall.
The child's former internal-only desktop bridge blocked DNS and the NOAA chart
catalog. Under [ADR 0009](decisions/0009-navigation-outbound-internet.md), the
desktop now also has a normal Docker bridge/default gateway; no download proxy,
allowlist or extra outbound blocking was added. Keep existing inbound access
policies and disabled marine feeds. Do not re-isolate the desktop as cleanup.

Parent `navigation.service` now selects child release `online-20261205`, profile
`navigation-online.yaml`, with the same `config/opencpn-fast-web.env` and images.
The attachment was live: no container/app restart or new published port. Actual
Chart Downloader update succeeds and displays 195 Lake Michigan charts; existing
objects and access services are retained. See the
[child record](../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-chart-download.md).
Saved selector/inspection is in host private `config/online-before-20261205/`.
New-profile boot/soak remains untested; offline usability is a WAN-loss test,
not a permanent download restriction. Earlier runtime-selection references below
are historical where superseded here.

## Current navigation file-sharing checkpoint

The owner selected a Finder share and approved the existing BOATPI5 login with
`192.168.0.0/16` access. Parent `navigation-smb.service` is active/enabled, exporting
only `OpenCPN-Exchange` on private IPv4 TCP 445. SMB3 encryption/signing are required;
guest, old protocols, symlinks, NetBIOS, printers and discovery are disabled. Ubuntu
ARM64 Samba/smbclient were installed at `2:4.23.6+dfsg-1ubuntu2.4`; distro services
are masked. Read [ADR 0008](decisions/0008-navigation-exchange-smb.md) and
[service operations](operations/navigation-smb.md) before changing this endpoint.

Actual Mac SMB 3.1.1/AES-128-GCM, visible Finder files, bidirectional hashes,
UID/modes, full-password/guest/protocol/source negatives and service stop/start
with Mac reconnect pass. OpenCPN remained healthy without SMB; live desktop
identity and saved objects/settings/charts were unchanged. The child verified
same-version object-database restoration in an isolated offline clone and tested
layer lifecycle. Visibility/list selections reset after layer reload. Full archive
and image/state upgrade rollback remain open, as does the duplicate-track issue.

The protected installed-SMB config/passdb backup was copied off the Pi and
hash-verified in the child's ignored `backups/opencpn/2026-12-05/`; the preboot
archive predates Samba. Exact access details and raw evidence remain child-private.
See the [child record](../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-files-transfer.md).
The owner clarified both native/browser are smooth again; no further performance
change was made. qtVlm stays on hold and all marine feeds/replay/outputs stay off.
New-service boot, broad clients/load and soak remain open. Earlier sections are
historical where superseded here.

## Current navigation browser checkpoint

The owner reports browser pan/zoom is **“Smooth again”** after the child replaced
secondary screen capture with a verified-TLS adapter to the primary framebuffer.
Only the web container changed; OpenCPN/native container/start time/PID stayed
unchanged. Selected child release is `fast-web-20261205`, profile
`navigation-fast-web.yaml`, private settings `config/opencpn-fast-web.env`.
The parent selector now names those files. The helper unit sets
`NAV_BROWSER_AUTH=plain`, handing the full authenticated username/password to
noVNC in memory with its existing destination pinning/no-store boundary.

No host listener, source policy, certificate or NGINX configuration changed.
Actual Chrome automatic login and full-password positive/negative checks pass;
web/native region delivery measured 30.45/31.85 updates/s (not rendered FPS).
Both containers and parent services are healthy. Read
[ADR 0007](decisions/0007-navigation-browser-primary-stream.md) and the
[child test/rollback record](../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-browser-performance.md).
Host `config/fast-web-before-20261205/` retains prior selectors/helper/unit;
restore helper mode and prior web image together. Private probes/tunnel are stopped.
The earlier clean host reboot predates this profile; revised web recovery/soak
remain open. qtVlm is still deferred and all marine feeds/replay/outputs remain off.
Earlier checkpoints below are historical where superseded here.

Updated: 2026-12-05. Navigation certificates extended through December 31, 2028;
controlled host reboot and saved-state recovery passed.

## Navigation renewal and recovery checkpoint

At the owner's request, the self-signed bench root and native/HTTPS server leaf
now expire **2028-12-31 18:11:27 UTC**, with internal backend TLS expiring 29
seconds later. Existing keys and names were retained; CA private key stays on the
Mac. Scoped native trust is updated, live served certificate/profile match, and
verified HTTPS authentication/handoff checks pass. Earlier iPad/iPhone profiles
still expire January 4, 2027 and need owner replacement/trust for the longer life.

The owner confirmed physical recovery access. After graceful app/stack shutdown
and a consistent off-Pi hash-verified backup, `systemctl reboot` recovered SSH
in **25.1 seconds** and verified HTTPS in **46.5 seconds**. Navigation, credential
helper, HTTPS, native socket and OpenCPN/V3D started automatically; both containers
were healthy. Saved routes/charts/indexes persisted. The runtime/images and source
policies are unchanged. The legacy Mac SSH tunnel ended; direct access needs none.
This proves clean restart only, not power interruption, full restore or soak.

The child also verified mark/static-track files and a complete final object
backup. Reimport of an existing track produced duplicate UI entries; deleting
one removed the stored track. It was restored from GPX and survived normal app
restart. Do not use duplicate deletion on owner data pending investigation. See
the [child record](../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-recovery-and-files.md)
and [file guide](../PROJECTS/OpenCPN-qtVlm/docs/opencpn-file-management.md).

Chart coverage and boat preferences are owner-handled, further access/VPN checks
are deferred to the owner, and qtVlm stays on hold. Next work is a disposable
restore/rollback drill and the duplicate-track issue. All inputs/replay/outputs
remain off. Private backups, certificate rollback artifacts and raw evidence are
indexed by the child handoff. Earlier checkpoints below remain historical.

## Direct native navigation access

The owner requested secure TigerVNC without SSH and restricted the native entry
to `192.168.0.0/16`. It is implemented under
[ADR 0006](decisions/0006-navigation-native-tls.md), with
[operations/evidence](operations/navigation-native-vnc.md). The owner confirms
OpenCPN opens and fills the window; actual Mac size is 2048×1182. Native TLS/full
password, negative authentication/certificate, actual CIDR filtering, resizing,
browser handoff/framebuffer and route/chart persistence checks pass.

`navigation-vnc.socket` is active/enabled on private IPv4 TCP 5901; installed
systemd 259.5-0ubuntu3.4 proxies to a mode-0600 Unix socket as its existing owner,
without capabilities. Only the native entry uses the newly requested 192.168/16
policy; the accepted HTTPS entry stays on 7843 with its earlier source policy.
The child primary X server offers X509Plain only; a separate internal TigerVNC
sharing server preserves the same browser session. No legacy VNC endpoint is
published. The native Mac default has scoped CA trust and no stored password.

The selected child image is now
`sha256:825b80e77ac07b49201417ddb9f2f44c0a4af879f71cbe7414d6421fb53d3e96`,
release `direct-vnc-20261205`, adding only a pinned PAM module and launcher/health
changes. V3D, application packages/settings and scoped device access remain.
The original user SSH tunnel is retained as fallback; temporary tests are stopped.
The legacy bridge no longer changes resolution. Read the current
[child handoff](../PROJECTS/OpenCPN-qtVlm/docs/handoff.md) before changing selection.
Temporary trust renewal, wider clients, reboot, recovery/restore and soak remain
open. qtVlm stays on hold and marine feeds/replay/outputs remain disabled.

Recheck Git status, remote state and child directories at the next session.

## Earlier OpenCPN browser and display checkpoint

The owner postponed qtVlm and requested continued OpenCPN work, monitor resizing,
and informal iPad/iPhone browser access without device SSH tunnels. The child
records a tested GPX speed workaround, focused startup with no container external
TCP/DNS, retained routes/indexes and a 5/5 Mac route workflow rating.

Its selected display source is now `d3c6cf1db30c4e8bcb6214e709130eb7668f90eb`, a
launcher-only layer on the prior V3D runtime. TigerVNC maximization changed
1600×900 to 2048×1182 with no gray margins on the current monitor. Existing app,
graphics packages, compositor/panning settings and scoped device access remain.
The original V3D image/selectors remain for rollback. Read the
[current child handoff](../PROJECTS/OpenCPN-qtVlm/docs/handoff.md) before host work.

Parent `navigation-web.service` is now active/enabled, using signed Ubuntu
NGINX/nginx-common 1.28.3-2ubuntu1.14. It binds only the inspected private IPv4
address on 7843 and permits RFC1918 sources for the owner's routed bench network.
The earlier 443 listener is closed. The unprivileged service has no capabilities.
The default NGINX service is masked; no port-80, wildcard web, IPv6 or raw VNC
listener was added. The existing TLS Unix backend certificate is verified;
HTTPS Basic authentication checks the full owner-selected BOATPI5 password,
then an authenticated in-memory handoff supplies its first eight characters to
legacy VNC automatically. `navigation-credentials.service` is active/enabled;
its owner-only Unix socket has no network listener or credential storage.
noVNC defaults to automatic connection and scaling. Mandatory destination
settings and CSP restrict its WebSocket to this entry. No app/container restart
or image change was needed; only NGINX reloaded and the new helper started.
The owner explicitly extended prior sudo-only use for HTTPS/VNC authentication; SSH
stays keyed. Native VNC was SSH-only at that checkpoint; ADR 0006 now supersedes
that restriction. See
[ADR 0005](decisions/0005-navigation-private-https-bench.md) and
[operations/evidence](operations/navigation-private-https.md).

The owner accepts temporary self-signed trust and can use their internal CA
later. The 30-day bench trust profile contains only a public root certificate;
its signing key remains on the Mac. URLs and secrets are in the child's ignored
access file; private server config/key/certificates remain outside Git. HTTPS,
WebSocket authentication, wrong-password rejection and denied-source checks pass.
The owner explicitly confirms iPad use works great, with successful scaling and
certificate trust on the original entry. The updated entry defaults to scaling
through authenticated noVNC defaults; its plain URL needs no query string.
Full-password success, same-first-eight/wrong-tail rejection, old VNC password
rejection, both desktop access paths and port-443 closure are verified. Current
URLs and credentials are updated in the child's private access file. The owner
confirms the new flow opens OpenCPN without a second prompt; the reply does not
distinguish iPad from Firefox. iPhone use remains unconfirmed.
The full mobile matrix is deferred at the owner's request.

Single-login protocol tests passed with verified TLS: missing/wrong-full-password
requests are denied, the dynamic handoff is `no-store`, and its credential reaches
the existing desktop. Tests against the installed noVNC initialization show no
persistent password write and reject destination/password URL overrides. Three
helper tests cover malformed/unverified requests, minimal secret disclosure and
silent errors. Browser automation stopped after repeated tab-focus interference;
the owner then confirmed one-login behavior. Private evidence is in the
child's `local/validation/2026-12-05-single-login/`.

No host reboot, full-site WAN outage, restore or soak is claimed. Continue
OpenCPN-only recovery/chart work and the requested informal client trials.
Earlier checkpoint descriptions below are historical where superseded.

## GitHub co-authorship checkpoint

The owner requested existing and future AI collaboration to count on their
GitHub profile while keeping CODEX attribution, explicitly covering this project
and all sub-projects. The audit found all 55 existing commits already mirrored
correctly (29 parent, 26 navigation). The issue was attribution, not transport.
The authorized repair adds Matthew Sunderland's GitHub-linked co-author trailer
to 54 commits while preserving all original trees, identities and dates; the
original parent human-only commit remains unchanged. Both helpers, instructions,
READMEs and future-child templates now specify the shared policy. Human Git
configuration is unchanged and unrelated upstream work retains its provenance.

Gitea and GitHub histories were verified at rewritten parent checkpoint
`41c913925adda62de866de1af2d185dd56278f83` and child checkpoint
`1d89b65f32a2b7fdb0e29e3688ba43fee34775f5`; GitHub recognizes `msunderland78`
as co-author alongside CODEX. This documentation/helper update follows those
checkpoints; subsequent work uses normal synchronization. The profile graph may take up
to 24 hours to refresh. [The attribution audit](operations/ai-attribution.md)
records the policy, backups, maps and clone recovery cautions.

Both repositories' `make check` passed. Temporary Git-repository tests verified
both helpers' `-m`/`-F` handling, duplicate-trailer prevention, preservation of
unstaged work and human configuration, and rejection of amend/in-progress merge
operations. All 55 historical commits passed exact tree/header/message checks.

The navigation child is the only initialized application repository. Four other
registered directories contain local reference material, and electrical is
empty; none has its own Git history yet. The policy applies when each is
initialized, using the updated project templates and commit helper.

No BOATPI5 access, deployment, service changes or navigation tests were part of
this repair. All historical deployed source IDs below remain accurate to the
running releases; map them to their new equivalent IDs when needed. Preserve
old-clone work before realigning and never merge superseded history into main.
The next navigation task remains workbook Step 05 as recorded below.

## End-of-day handoff

The owner requested all context saved and AGENTS.md/README updates, then ended
work until tomorrow. Both repositories' instructions and entry points now point
to the current OpenCPN V3D installation and positive owner feedback. This closeout
is documentation only; the running service was left unchanged and no unattended
test, overnight soak, shutdown or reboot was started.

Resume in `PROJECTS/OpenCPN-qtVlm` with its
[next-session checklist](../PROJECTS/OpenCPN-qtVlm/docs/handoff.md#next-session-checklist).
Check the existing state and reconnect the Mac tunnel if it ended during sleep;
do not redeploy just because documentation HEAD is newer than the pinned runtime.
Continue workbook Step 05 with `BENCH-OPENCPN-01`: five waypoints, editing,
save/reopen, export/import and route persistence across deliberate restarts.
Keep all inputs/outputs disabled and preserve the working GPU settings.

Exact service selectors, raw evidence, login details and backups are indexed in
the child handoff and remain in ignored storage on the Mac/Pi. Gitea stores the
reviewed source and sanitized context in the two independent repositories; no
private settings or credentials are added to Git. The software/proof rollback
stacks stay stopped. Full offline/recovery/soak, qtVlm and actual boat integration
remain later work.

## Current BOATPI5 / navigation implementation checkpoint

The owner authorized implementation, MacBook-first testing and then V3D GPU work.
[Direct inventory](operations/boatpi5-bench-inventory.md) verifies Pi 5 Model B
Rev 1.1, Ubuntu 26.04.1 ARM64, kernel 7.0.0-1024-raspi, Docker 29.10.1,
Compose 5.8.1 and 465.8 GiB NVMe storage. Existing key SSH works; the GLOBAL.env
password is authorized for sudo only. No host packages, Docker group, sudoers,
SSH trust, host device permissions, routing or VPN settings changed in GPU work.

Parent `navigation.service` is active/enabled, selecting the child's
`nav-gpu-bench` Compose project on the existing private access sockets. The unit
source remains `40789132e10e3efebfdb8c0701d3e09da9163730`; selected child runtime
source is `a2b1dde5540fb5d3a3cb7bf93edfafb6588c8da5`. Private mode-0600 selectors
record the exact settings/Compose paths. The prior software `nav-applications`
project is stopped with its separate HOME/image/selectors retained for rollback.
`navigation-probe.service` stays stopped/disabled. Never run two of these stacks
against the same sockets. Safe selector templates remain in `infra/ubuntu/`.

OpenCPN 5.14.2 runs in Ubuntu 24.04 ARM64 userspace with upstream TigerVNC 1.16.2
and Mesa 25.2.8. Actual OpenCPN reports `V3D 7.1.10.2`, OpenGL 3.1 / GLSL 1.40.
The application maps only the inspected `/dev/dri/renderD128` read/write and
numeric supplementary group 990; [ADR 0004](decisions/0004-navigation-bench-access.md)
records the boundary. UID/GID 1000, read-only root, dropped capabilities,
no-new-privileges, internal bridge and no host TCP publication remain. No card,
serial or USB/navigation device is mapped. The built-in peer REST listener is
internal only, not forwarded/published or paired. The host remains Ubuntu 26.04.1.

The child resolved intermittent graphics-probe failures by disabling Xfce
compositing, and persistent faded/ghosted soundings by disabling OpenCPN's
cached-pan optimization while retaining GPU drawing. Corrected chart display,
actual renderer, native/pinned-TLS/WebSocket access, profile defaults/preservation
and recreation passed. Clean stop took 3 seconds; recreation and service
selection each returned healthy in 17 seconds. Chart/index/view/settings
persisted, with zero restarts/no OOM. The
[child record](../PROJECTS/OpenCPN-qtVlm/deployment/opencpn/README.md) holds exact
image IDs, sources, measurements and failed variants; health is not a visual
correctness guarantee.

The owner's prior software-canvas rating was 7–8/10 with similar pan/zoom lag in
TigerVNC and Firefox. The corrected GPU benchmark shows quicker panning and
lower app CPU use, but final zoom redraw was not faster. The owner now reports
both clients are much better with V3D, with TigerVNC perhaps slightly faster than
Firefox. Retain this positive qualitative result and the selected graphics
settings; no new numeric score or full workflow acceptance was supplied.
Existing Mac URLs/password and key SSH tunnel are unchanged.
Ten-minute unsaved-session continuity previously passed by owner report. Mac-only
single-operator access supports Step 05; full G1, iPad/observer tests and optional
RDP remain open. An iPad Air M4 / 27.2.1 is reported for later work.

A stopped pre-GPU software-profile/config/source/secret backup was copied to the
Mac with matching hash; this is transfer evidence, not a restore test. Route
work, qtVlm packaging/installation, VPN paths, host reboot, full offline/restore/
rollback/soak and boat/data integration remain open. Onsite recovery must be
established before reboot. Parent NGINX/shared HTTPS is still future work.
Continue Step 05 in the child. All inputs, replay and physical outputs remain
disabled; radar transport/selection stays with RAYMARINE-RADAR. V3D rendering
does not prove moving-target/radar capacity or navigation readiness.

## Historical planning context

The following planning/initialization observations predate that implementation;
the checkpoint above supersedes their NOT RUN statements.

Navigation subsequently completed research and a
[deployment/acceptance plan](../PROJECTS/OpenCPN-qtVlm/docs/deployment-plan.md)
([Gitea copy](https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT/src/branch/main/docs/deployment-plan.md)).
The owner requested documentation only. Its proposed ADR recommends separate
persistent application desktops, native VNC/noVNC and an optional xrdp gateway
to validate, with network/USB input, local state/charts, native qtVlm mobile, and
later host-managed SMB/NFS. No host inspection, image build or deployment occurred.

The owner subsequently requested a separate
[step-by-step implementation/test workbook](../PROJECTS/OpenCPN-qtVlm/docs/implementation-workbook.md)
([Gitea copy](https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT/src/branch/main/docs/implementation-workbook.md)).
It now defines software usability, client/VPN, persistence/offline, recovery and
soak tests first, with all navigation inputs disabled. Isolated replay follows
software acceptance; actual navigation data and boat/USB integration are last.
The owner endorsed the high-level goals, not an already tested implementation.
All execution steps remain NOT RUN; this update is documentation only.
Both repository checks passed, including the child's local documentation links;
future command examples were syntax-checked without running them on BOATPI5.

The owner clarified that Tailscale and Cisco DMVPN already run on dedicated
hardware outside BOATPI5. This is established context; the exact routes, source
NAT, firewall rules and application endpoints still need inspection. The parent
coordinates these boundaries and shared services; no Pi VPN deployment is planned.

## Historical initialization state

The overall repository is initialized on `main` with Gitea `origin` at
`https://gitea.sundesign.local:3500/sundema/TRAVBOAT-OVERALL.git`. The owner manages
GitHub synchronization. The original remote test file was removed at the owner's
request, preserving its history. The initialization changes have been synced.

This is a planning and development scaffold. It contains the README, agent
instructions, application registry, architecture/integration notes, three ADRs,
operations outlines, project templates, and bootstrap/check/sync helpers.
There is no deployed portal, runnable Compose stack, installed host/network
configuration, firmware, Node-RED flow, or commissioned hardware from this work.

All six `PROJECTS/` directories were present and empty at the 2026-11-30 checkpoint.
On 2026-12-04, `PROJECTS/OpenCPN-qtVlm` was initialized independently as
`TRAVBOAT-NAVSOFT` at
`https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT.git`. It has its own
README/AGENTS, deployment/configuration folders, handoff/operations/integration
notes, exclusions, and checks. The owner-supplied Webtop deployment reference was
preserved unchanged and subsequently reviewed in the deployment plan. The registry records its URL and desktop-proof
status; the other five repository URLs remain unset. The parent still ignores
the entire tree, with no submodules or child contents tracked here.

`GLOBAL.env` remains local and ignored. It contains Gitea tooling credentials and
BOATPI5 connection keys. Its values were not copied into either repository. The
owner reports BOATPI5 is a Raspberry Pi 5 with 16 GB RAM running Ubuntu Server
26.04, with Docker/Compose configured and workstation SSH public-key access.
No host inspection or deployment was performed in this initialization.

The owner requires AI work to be visibly attributed to CODEX. New Codex work
must use `scripts/commit-ai.sh`, setting both author and committer to
`CODEX <noreply@openai.com>` and adding an AI trailer. Normal human Git settings
remain intact. With explicit owner approval, the ten earlier AI commits were
corrected to CODEX, and the next commit was recreated with its updated parent.
The [AI attribution audit](operations/ai-attribution.md) records the completed
repair and old/new commit mapping. All original file trees and dates, plus the
original human test commit, were preserved. Gitea and the GitHub mirror were
verified at correction checkpoint `3c98293229d14a46c6de3245d138f69308ec56ea`.
A verified pre-repair bundle remains in ignored `backups/`. Existing clones
with the old history need realignment; do not merge that history back into main.
Pushes still authenticate as the owner through Gitea.

## Decisions to carry forward

| Area | Established direction |
| --- | --- |
| Platform | Owner reports BOATPI5: Raspberry Pi 5, 16 GB RAM, Ubuntu Server 26.04, Docker/Compose configured, workstation SSH key access. Direct host/version verification pending; NGINX and application deployment models remain open. |
| Instruments | Waveshare **ESP32-S3-POE-ETH-8DI-8DO**, with digital transistor outputs. Firmware, CAN/NMEA integration, I/O assignments, and Signal K mapping are future work. |
| Shared marine data | Signal K ingestion in `NMEA2000-ESP32`, consumption in `RAYMARINE-RADAR`, deployment coordination in the overall repository. Host/versions/access still open. |
| Electrical | **Cerbo GX MK3 hosts Node-RED**, using Venus OS Large; Pi hosts shared portal/integration. Scope: **12/24/48 V DC and 120/240 V AC**. |
| Radar | Raymarine Quantum through a Pi 802.1Q interface; **Exodus Radar** is the starting point, including mayara and Signal K integration. Exact scanner and network details open. |
| SDR/AIS | RTL-SDR.com is a broad research source. Digital Yacht hardware was called **AIS-6000** by the owner; **AIT6000** is the likely manufacturer model, still to confirm. |
| Navigation | Deploy/evaluate both OpenCPN and qtVlm on BOATPI5. Independent `TRAVBOAT-NAVSOFT` at `OpenCPN-qtVlm`, using lowercase `l` after `V`. Follow its researched deployment plan when implementation is requested; desktop design is proposed, with packaging/licenses and host/client tests pending. |
| Documents | Searchable manuals/datasheets, boat notes and diagrams, possible maintenance records and later local AI retrieval. Tool not selected. |
| Portal | Modern live interface for PCs, tablets, phones, and Firestick/TV browsers; local/offline operation and authenticated WAN access. Framework and access model open. |

The [project registry](../config/projects.json) and [application scopes](projects.md)
preserve the supplied URLs, including both Waveshare product/resources pages,
Victron's organization and Node-RED repository, Exodus Radar, RTL-SDR.com, and
the Digital Yacht product reference. Refer there for exact links and caveats.

Accepted architecture records:

- [ADR 0001: repository boundaries](decisions/0001-repository-boundaries.md)
- [ADR 0002: Cerbo Node-RED runtime](decisions/0002-cerbo-node-red-runtime.md)
- [ADR 0003: shared Signal K work](decisions/0003-shared-signal-k-integration.md)

## Git execution checkpoint

Normal Git connectivity was verified on 2026-12-04 after resuming Codex CLI with
`codex --no-daemon resume` in VS Code. Authenticated `ls-remote`, fetch, and push
dry-runs succeeded for both repositories with TLS verification enabled. Tests
used the existing token through a temporary askpass helper; no secret values or
Git identity/configuration changes were introduced.

The prior failure was in the shared-daemon execution path. That daemon survived
CLI and VS Code restarts. A subsequent direct app-server `command/exec` probe
reproduced the failure and confirmed no loaded daemon sessions. Running
`codex app-server daemon restart` from the working VS Code terminal replaced
the serving process and restored TCP access. Authenticated ref checks, fetches,
and push dry-runs then passed for both repositories through the daemon itself,
with TLS verification enabled. CLI and daemon remained at version 0.174.0.

Normal daemon mode now works. Use `codex --yolo` / `codex --yolo resume` for the
owner's requested permissions; `--no-daemon` is no longer required for this
workstation or future children. No global configuration, OS security, trust,
or credential change was needed. The exact OS reason for the old process's
network failure remains unproven. The
[Git operations note](operations/git-and-secrets.md#known-workstation-connection-issue)
records the workflow and historical curl fallback. `make sync` uses standard Git
and still requires credentials to be supplied independently of `GLOBAL.env`.

## Checks and next work

On 2026-12-04, parent `make check` passed for all six registry entries and
exclusions, and the navigation scaffold's own checks passed. The deployment
guide checksum is unchanged. Navigation's initialization was pushed and its Gitea
`main` verified at `8bed8efd13349c524c185de4285fcc8bb8651325`; this parent's registry
and context update was separately pushed and verified at
`0c49336cbc77627a74b7ff2e2859a83dbaa790ca`. This handoff update follows those
checkpoints. The initial smart-HTTP fallback preserved history and TLS checks;
subsequent direct CLI and repaired-daemon tests established working standard Git access. Generated commits have
CODEX author/committer identity and AI trailers. GitHub sync remains with the owner.

Scaffold checks, JSON syntax, local documentation links, exact hardware metadata,
and Git exclusions were validated. The sync helper was previously exercised
against temporary repositories for initial push, fast-forward, dirty-tree
rejection, and divergence rejection. None of these are hardware acceptance tests.
The AI commit helper was tested in a temporary repository: author/committer and
trailer, preserved human configuration and unstaged files, multiline messages,
and rejection of amend arguments and an in-progress merge.

Suggested next session:

1. Start with `codex --yolo` (or `codex --yolo resume`) on this workstation,
   read the checkpoint, and inspect current Git/remote state with protected authentication.
2. Review the completed BOATPI5 inventory and navigation proof; physical
   power/recovery commissioning and external VPN routes remain unverified.
3. Continue navigation in its own repository at the OpenCPN chart/route test and
   workbook Step 05. OpenCPN runs; broader client acceptance remains open.
   Prove desktop access and both applications without navigation inputs;
   actual data is the final campaign after software acceptance. The original Webtop
   guide is an unchanged Gemini reference, not executable instructions.
   Register/initialize other children as needed.
4. Choose the shared Signal K placement and implement a small read-only
   Waveshare/NMEA → Signal K → portal/radar proof using replay where practical.

The complete unresolved inventory is in the [roadmap](roadmap.md). Continue from
the user's chosen priority; these steps are a starting point, not a new deployment
authorization or a requirement to re-confirm already settled choices.
