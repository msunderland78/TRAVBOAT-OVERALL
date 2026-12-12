# Working on TRAVBOAT

**`AGENTS.md` is the standing instruction file for every AI agent working in
this project, Codex and Claude alike. The owner uses it in place of `CLAUDE.md`
(decided 2026-12-09): do not create a separate `CLAUDE.md` here or in a child
repository. Keep this file, each child's `AGENTS.md` and the READMEs current
whenever state, rules or requirements change.**

## Purpose and scope

This is the overall boat integration repository, `TRAVBOAT-OVERALL`. Start each
session with `docs/handoff.md`, `README.md`, and `git status`. Use
`config/projects.json` for exact paths and reference metadata, `docs/projects.md`
for application scopes and upstream links, and `docs/roadmap.md` for open work.
Read `docs/architecture.md`, `docs/integration.md`, and the relevant accepted ADRs
before making architectural changes. The owner reports BOATPI5 is a Raspberry
Pi 5 with 16 GB RAM running Ubuntu Server 26.04, with Docker/Compose configured
and workstation SSH public-key access. The [first host inventory](docs/operations/boatpi5-bench-inventory.md) now verifies
Pi 5/ARM64, Ubuntu 26.04.1, Docker 29.10.1, Compose 5.8.1 and NVMe storage.
Full host/hardware commissioning remains pending. NGINX is intended; navigation
has a selected bench runtime, and the SDR website foundation now runs privately on 9443; other deployments remain planned.

This repository owns shared infrastructure, the future browser portal,
integration contracts, and system operations. Each directory under `PROJECTS/`
is an independent application repository. The parent ignores that entire tree;
do not add submodules, nested repository contents, or forced additions here.
Read an application's own instructions before changing it. Commit and synchronize
changes in the repository that owns them.

## Selected Wi-Fi checkpoint — 2026-12-06

The owner prioritizes dependable Wi-Fi for upstairs SDR work with USB-C power,
with the existing static address retained, and defers automatic wired/Wi-Fi
switching. [ADR 0013](docs/decisions/0013-boatpi5-selected-wifi.md) selects
`wlan0` only for the address/default route/DNS. Ethernet/VLAN 5 are unaddressed;
there is no bond or failover daemon. The confirmed transaction and original
wired backup are recorded in [operations](docs/operations/boatpi5-wifi.md).
Fresh SSH, SDR and navigation access pass; all five containers are unchanged
and healthy at that checkpoint. The owner subsequently moved the Pi upstairs;
recent boot, Wi-Fi default route and SDR/navigation recovery are verified. Strong
weather carriers and browser playback now pass; the owner confirms clear
continuous weather speech on WX5 / 162.450 MHz. No reboot was initiated by the weather task. Do not resume
automatic failover or assume
plugging Ethernet in switches management back. Temporary controller changes
were restored; credentials and raw evidence remain private.

## SDR current state — 2026-12-12

BOATPI5 runs child release **`recording-20261212`, API/radio 0.10.0**, deployed
2026-12-12 with the owner's approval. It adds explicit channel recordings on
Aircraft Voice to `voice-upgrade-20261209` (0.9.0, deployed 2026-12-09), which
is retained for rollback through the protected `.before-recording` selectors;
`calibration-20261206` (0.6.0) remains behind `.before-voice-upgrade`. In both
deployments:
Only the child's API and radio containers were recreated; the gateway, both
navigation containers and every parent-owned unit, rule, binding and certificate
are unchanged. See [receiver host operations](docs/operations/sdr-receiver-status.md#voice-upgrade--2026-12-09)
and the [child deployment record](PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-09-deployment.md).

At the owner's request Claude reviewed the SDR project and receiver design and
proposed a seven-item upgrade plan (child `CLAUDE REVIEW/`). The owner selected
items 1–4, one at a time; items 5–7 are to be discussed first. Deployed: a
converter headroom readout with a bounded gain measurement, a replaced squelch
detector, and FM de-emphasis as an Off-by-default setting.

**Update 2026-12-12 (owner reports, not agent measurements):** the owner has
used this release on the air. The readout, gain measurement and squelch "helped
a little"; two gain measurements on DCA ATIS suggested 28.0 and then 29.7 dB;
de-emphasis "worked great" on weather channels and remains Off by default. The
owner approved recordings and started item 3 (AM audio). Its first step, an
explicit Record control on Aircraft Voice, was deployed the same day as
`recording-20261212`. The receiver was idle before and after; nothing has been
recorded yet. It stores bounded recordings (at most 512 MB) under the existing
radio state directory and needed no parent-owned change. See the child's
`docs/operations/recording.md` and
[deployment record](PROJECTS/SD-RADIO-AIS/docs/testing/2026-12-12-deployment.md).

The FM-filter comparison and on-device CPU/timing observations are still owed.
Do not start reception, measurements, scans, `rtl_test`, soaks, deployments or
reboots without the owner asking.

The owner reports a **Flamingo+ FM v2** broadcast-FM filter fitted and ferrite
chokes on several cables (owner reports, 2026-12-09, not measurements). The
aviation success of 2026-12-06 predates the filter.

## SDR scope extension — 2026-12-12

The owner added **NAVTEX** maritime text and **Weather Fax (HF)** chart reception
as separate pages 12–13. Source now has thirteen destinations; the two new pages
are disabled placeholders, not deployed. Actual radio configuration/decoder work
is explicitly deferred. The child owns research, UI, MF/HF sampling/decoding and
bounded bulletin/chart storage. See the [child scope](PROJECTS/SD-RADIO-AIS/docs/requirements.md)
and [format research](PROJECTS/SD-RADIO-AIS/docs/research/navtex-and-weather-fax.md).
No new parent service, port, feed, alarm or export is enabled. Preserve one-receiver
arbitration and the current eleven-page deployed release; do not start RF or deploy
just to show these new pages without the owner's deployment request.

## SDR voice listening checkpoint — 2026-12-06 (historical)

**Owner stopping point:** aviation reception was confirmed working by the owner
and SDR work paused for that day. The child README/AGENTS/handoff record the
working settings and remaining gates. The unattended-work rule above still
stands. At that time the FM filter had been purchased but not installed; see the
current state above. See the [child handoff](PROJECTS/SD-RADIO-AIS/docs/handoff.md).

The owner authorized starting the SDR implementation plan. All eleven page shells,
login, presets/preferences, USB-presence metadata and synthetic audio now run on
BOATPI5 HTTPS 9443. See [ADR 0010](docs/decisions/0010-sdr-private-foundation.md),
[host operations](docs/operations/sdr-private-foundation.md), and the child handoff.
The parent owns private binding/certificate/startup and the metadata-only sysfs
probe; the child owns NGINX routes, Compose/images, API/UI and SQLite state.
Preserve the owner-requested direct self-signed leaf/browser bypass (expiry
2029-01-02 UTC), with their existing internal CA later. The SDR login must match
the BOATPI5 username/sudo password; it is a separate app hash requiring coordinated
rotation. Do not place that password in images, arguments, logs or Compose env.
Gateway/API have no USB or Docker socket. The owner approved Home and selected
**Marine VHF**, then **Marine Weather** upstairs. Weather adds all seven NOAA
carriers, shared NFM audio, scan/seek and a bounded comparison that tunes the
strongest measured carrier. SAME/alerts remain disabled. See the
[child weather record](PROJECTS/SD-RADIO-AIS/docs/operations/weather.md). The third
non-root receiver owns the selected dongle and now
provides bounded NFM acquisition, task arbitration and local PCM. Home retains
actual tuner/gain/clock identity and health. Refresh/page navigation read cached
observations without opening or retuning USB.
Read [ADR 0011](docs/decisions/0011-sdr-receiver-device-ownership.md) and
[receiver host operations](docs/operations/sdr-receiver-status.md). The parent
owns exact-serial udev permissions and a five-second resolver that releases only
this device's DVB interface and maps its current USB node. Preserve `usbfs`
userspace ownership and the unrelated Realtek CDC ACM device. Stop the resolver
timer before deliberately stopping the receiver. The child's bias-tee-off patch
must remain; no EEPROM was written and voltage was not physically measured.
The owner then selected Aircraft Voice with five DCA/Potomac frequencies and
reports a location about three miles west of DCA. Release
`calibration-20261206`, API/radio 0.6.0 (superseded on 2026-12-09 by
`voice-upgrade-20261209`, 0.9.0), includes AM through the
same receiver/audio path and an explicit settings-control handoff. AM now uses
8 kHz total RF bandwidth. RTL AGC is explicitly off, numeric RF gain disables
tuner AGC, and new Aircraft selections start at manual 28 dB when supported.
PPM readback is checked; calibration is distinct from per-channel fine tuning.
DNR/noise blanking remain future child work. The three voice pages also show
bounded browser-only FFT snapshot waterfalls; display controls must not tune RF
or alter audio. They retain ~1 Hz delivery; shared fine zoom now reaches ±1 kHz with
23.4375 Hz FFT bins. Weather markers can prepare a PPM draft, but applying it
remains explicit. Serial-bound software calibration persists across voice pages
and restarts; no EEPROM write. Read the child calibration operations before
calibrating; the owner’s example 27 ppm is not a measured setting for this V3.
Direct U.S. 25 kHz
selection, presets and scanning are enabled; 8.33 kHz mapping and ADS-B remain
unfinished. See [child Aircraft operations](PROJECTS/SD-RADIO-AIS/docs/operations/aircraft.md).
The owner now confirms aviation listening works; broader coverage and remaining
physical-browser/operational gates remain open. Parent provisions the
root:10001 mode-2770 IPC directory, with socket 0660, under
[ADR 0012](docs/decisions/0012-sdr-local-acquisition-ipc.md). Radio remains
networkless, exact-device-only and capability-free; limits are 1.5 CPU/256 MiB.
Live sampling/audio, scan/seek controls, controller conflicts and scoped idle
recovery pass. Starts are explicit and time bounded; recovery never resumes RF.
The owner reports supplied telescopic antennas and a location five miles inland.
The owner confirms live CH 16 hiss through their speakers after a full browser
reload, and clear continuous WX5 weather speech upstairs. CH 16 voice,
broader coverage, physical hotplug and sustained load remain open; first upstairs boot
recovery now passes. Home survey/full-band sweep, other modules, GPS and exports
remain unfinished. Navigation IDs/start times/restarts are unchanged.

## Navigation continuation checkpoint

**Owner stopping point — 2026-12-05:** OpenCPN work is paused with the working
bench left available. The child README/AGENTS/handoff capture the final setup;
resume only the next owner-selected task. qtVlm remains on hold. Do not start an
unattended burn-in, restart/redeploy just to resume, or mark incomplete software/
boat gates accepted. Final read-only checks found both containers healthy and
navigation, HTTPS, credentials, native socket and SMB active/enabled. The child
records 12 Shared ENC catalogs, verified RNC extraction and ENC/raster groups;
download defaults are unchanged. See the
[closeout](PROJECTS/OpenCPN-qtVlm/docs/handoff.md#opencpn-stopping-point--2026-12-05).

Current network selection is child `online-20261205` / `navigation-online.yaml`,
using unchanged fast-web settings/images. The owner explicitly requests normal
internet access behind the upstream firewall. A normal outbound Docker bridge on
the desktop fixes Chart Downloader DNS/default-route failure; the actual NOAA
catalog update passes. [ADR 0009](docs/decisions/0009-navigation-outbound-internet.md)
supersedes permanent desktop internet isolation. Do not restore that restriction
as routine cleanup; retain inbound TLS/login policies and disabled marine feeds.
The bridge was attached without app/container restart. Earlier profile selections
below are historical where superseded by this paragraph.

OpenCPN 5.14.2 now runs on BOATPI5 with actual V3D 7.1.10.2 rendering, Ubuntu
24.04 ARM64 container userspace and the unchanged Ubuntu 26.04.1 host. The parent
`navigation.service` is active/enabled and selects the child GPU project through
private selectors. The prior software app and empty proof are stopped and retained;
do not start them against the active access sockets. Read the
[navigation handoff](PROJECTS/OpenCPN-qtVlm/docs/handoff.md) before host changes.

The owner confirms TigerVNC and Firefox are both much better with GPU rendering,
with TigerVNC perhaps slightly faster. Preserve the child's tested compositor/
panning-cache settings and the scoped render-node permission in ADR 0004.
Only the child owns graphics/package/profile changes. The owner has authorized
the BOATPI5 password in GLOBAL.env for sudo and, subsequently, this bench's
full-password HTTPS login and VNC prompt; retain SSH key login and existing
host-key/TLS verification, without Docker-group or sudoers changes.

At the 2026-12-04 closeout, the owner ended work until the next session. Resume
when asked; leave the service as recorded between sessions. No unattended test
campaign or overnight soak was requested.
Subsequent route editing/persistence and focused isolated startup checks pass;
the owner rates the current Mac workflow 5/5. A display-only layer allows viewer
resizing without changing graphics packages. The owner postponed qtVlm and
requests informal iPad/iPhone browser trials, not the full mobile matrix.
Parent private HTTPS is enabled under
[ADR 0005](docs/decisions/0005-navigation-private-https-bench.md), with temporary
self-signed trust, full-password HTTPS login and VNC authentication on port 7843;
the verified login now hands VNC credentials to noVNC in memory, removing the
second prompt. Scaling and automatic connection are defaults. The owner-only
Unix helper and pinned WebSocket destination are part of this boundary.
Native VNC now also has owner-requested X509Plain TLS under
[ADR 0006](docs/decisions/0006-navigation-native-tls.md), restricted to 192.168/16.
The owner confirms it opens and fills the window. The parent socket proxy is
active/enabled. A subsequent Firefox/Chrome pan/zoom regression was repaired by
moving the browser to the primary framebuffer through a child-owned verified-TLS
adapter. The owner confirms “Smooth again.” Parent helper mode is now
`NAV_BROWSER_AUTH=plain` (full username/password); coordinate its rollback with
the web image. Selected child release/profile is `fast-web-20261205` /
`navigation-fast-web.yaml`; desktop image is preserved. See
[ADR 0007](docs/decisions/0007-navigation-browser-primary-stream.md). Read the
[HTTPS operations record](docs/operations/navigation-private-https.md) before
changing its service/config/certificates. qtVlm is not installed. All
navigation inputs, replay and physical outputs remain disabled; overall software
and boat acceptance remain open. Credentials and raw evidence stay in the child's
ignored storage; its README/handoff identify current direct access and the login file.

A controlled host reboot on December 5 now passes: navigation/app/HTTPS recovered
automatically, with verified HTTPS back in 46.5 seconds. The owner confirmed
physical recovery access; no hard power interruption or restore was tested.
The legacy Mac tunnel ended at reboot. Bench root/native/HTTPS certificates now
expire December 31, 2028 at 18:11:27 UTC; internal backend TLS expires 29 seconds
later. The Mac scoped CA is updated; earlier device profiles need replacement.
That renewal preserved keys/names, listeners/source policies and runtime images.
The later browser-only image change is recorded above; its recovery/soak is open.
See the child [recovery/file record](PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-recovery-and-files.md).
The owner handles chart coverage/preferences and defers further access/VPN checks.
Continue broader recovery as recorded below. Repeated
track import/deletion has an observed persistence issue; do not assume apparent
duplicate deletion is safe. The test track was restored and restart-verified.

Subsequent file work now provides an owner-selected Finder share under
[ADR 0008](docs/decisions/0008-navigation-exchange-smb.md). The owner explicitly
authorized the same BOATPI5 username/full password and `192.168.0.0/16` restriction.
Parent `navigation-smb.service` exports the child exchange directory only, private
TCP 445 with required SMB3 encryption/signing; live profiles/secrets and original
ENC libraries stay outside. The owner's later legacy RNC request adds only
`Charts/NOAA-RNC/{Archives,Charts}` within the existing exchange directory; the
child registers the latter for chart reading. That RNC library is deliberately
Finder-writable. The supplied archive is now extracted and integrity-verified;
2,106 raster charts are indexed and representative display/SMB reads pass. The
child records 28 non-georeferenced reference pages and four chart datum warnings;
whole-collection accuracy/coverage acceptance remains open. Original ZIP and
manifest remain under Archives; no shared-service/access change was required.
Distro Samba units remain masked. Preserve this policy and consult
[operations](docs/operations/navigation-smb.md). Password rotation must update the
separate passdb explicitly. The child records Mac transfer/reconnect and isolated
object-database restore/layer tests; full archive/upgrade rollback and new-service
boot/soak remain open. Both native/browser are again smooth by owner clarification.

## Established context

Preserve these owner decisions unless the user changes them. They are plans and
requirements, not evidence of installed or tested hardware/software.

- Radio is initialized independently as **TRAVBOAT-SDR** at `PROJECTS/SD-RADIO-AIS`.
  The owner specifies an **RTL-SDR Blog V3** USB dongle directly attached to
  BOATPI5, receive-only, with an interactive website on HTTPS **9443**.
  Follow the child's `Website-Pictures` for appearance and interaction, including
  tuning/scanning and browser audio; their V4 label is only reference content.
  Possible AIS/other exports remain future work. Read the child's handoff before
  receiver work; initialization made no host changes or hardware validation.
  Its `docs/website-guide.md` now covers all thirteen pages: prioritize marine VHF
  and marine weather, preserve actual HAM HF and unknown-device investigation,
  consume future boat GPS for ADS-B mapping, and treat SDR AIS as receive-only
  backup to the dedicated transceiver. Satellite scope includes RF capture,
  decoding and image display; NAVTEX adds text bulletins and HF Weather Fax adds
  radio charts. GPS source/transport and exports remain unconfigured.
  The child has an implementation plan: retain all thirteen page shells,
  then owner-selected modules independently while accepted features stay usable.
  NGINX/Python API and the NFM receiver container now run; optional jobs
  remain planned. The owner confirms the dongle is unused and authorizes its SDR setup/testing,
  including releasing the observed default DVB claim. Initial SDR HTTPS uses a
  self-signed server certificate and browser bypass through December 2028
  (installed expiry 2029-01-02 UTC); the owner's existing internal CA comes later.
  Do not create a new CA or require client trust installation for that phase.
  This scoped browser exception does not change Git/SSH verification or navigation
  TLS. The parent owns SDR host bindings/certificate/USB/boot integration; the
  child owns application containers. Planning made no host configuration changes.
- ESP32 hardware: **Waveshare ESP32-S3-POE-ETH-8DI-8DO**. Its eight digital
  outputs use transistor stages. Use the selected model's documentation and
  resource links; external relay/contactors require their own interface design.
- Electrical Node-RED runs on the **Victron Cerbo GX MK3**, using Venus OS Large.
  The Pi owns the portal and overall integration. Electrical scope is
  **12, 24, and 48 V DC**, plus **120/240 V AC**.
- Signal K work belongs to both `NMEA2000-ESP32` (ingestion/mapping) and
  `RAYMARINE-RADAR` (consumption). The parent coordinates the shared service;
  its host, deployment mode, versions, and access configuration remain open.
- Radar starts with `sailingexodus/exodus-radar`, with its mayara/Signal K
  integration. The Pi needs an 802.1Q radar interface; exact Quantum model,
  VLAN/addressing, and tested compatibility remain open.
- Victron work starts with `victronenergy/node-red-contrib-victron` and the
  Victron organization. SDR research uses RTL-SDR.com. Keep the owner's
  **Digital Yacht AIS-6000** label and the likely **AIT6000** match distinct
  until the model is confirmed.
- Deploy and evaluate both OpenCPN and qtVlm in the independent
  `TRAVBOAT-NAVSOFT` repository on BOATPI5. The document repository
  includes manuals, notes/diagrams, possible maintenance tracking, and possible
  future local AI retrieval. Those implementation choices remain open.
- The navigation path is `PROJECTS/OpenCPN-qtVlm`. The official product spelling
  uses a lowercase `l` (ell) after the capital `V`. Use that spelling consistently;
  `docs/projects.md` links to the upstream product.
- The portal must serve local and WAN users on PCs, tablets, phones, and TV/
  Firestick browsers, with responsive live data and offline onboard operation.
- The owner provides Tailscale and Cisco DMVPN on dedicated hardware outside
  BOATPI5. Navigation's proposed remote desktops use that routed access; do not
  assume the Pi has a VPN interface or deploy a replacement VPN as part of it.
  Its implementation/acceptance plan and proposed ADR live in the navigation repo.
- Navigation's implementation workbook requires software usability, offline
  operation and recovery on the bench with inputs disabled first. Isolated
  replay follows software acceptance; actual navigation feeds and boat/USB
  integration are last. Do not make marine data a prerequisite of its desktop proof.

Detailed sources and integration boundaries live in the linked project docs.
Record new decisions there and keep this summary aligned when they affect
future work. Do not reopen settled model/voltage/runtime choices as unknowns.

## Working agreements

- Preserve the six existing project paths in `config/projects.json`. Add future
  applications to that registry and document their integration boundaries.
- Separate implemented behavior, accepted decisions, proposals, and unknowns.
  Record consequential decisions in `docs/decisions/` and open questions in
  `docs/roadmap.md`. Do not invent hardware details, VLANs, addresses, PGNs,
  relay mappings, circuit voltages, or product capabilities.
- Prefer a small, verifiable change over prematurely selecting the entire stack.
  Verify current upstream ARM64 support, licenses, and versions when choosing
  software. Link supporting primary documentation in the relevant project notes.
- Keep core onboard behavior usable without WAN access. Plan for power loss,
  stale data, bounded storage, backups, and observable service health.
- Keep acquisition and physical control independent of browser rendering.
  Commands need explicit authorization, freshness checks, interlocks, and an
  auditable outcome. Default new hardware integrations to observation/simulation;
  enable actual actuation only within an explicitly requested hardware task.
- Treat desktop navigation, radar transport, and browser presentation as separate
  integration concerns. A native application or radar plugin is not automatically
  a web application.

## Credentials and Git

- `GLOBAL.env` is local and ignored. Never print its values, copy it into docs,
  source it as shell code, or load the complete file into a container or frontend.
  Read only the keys needed by a tool; pass secrets through protected channels.
- Use committed `*.env.example` files for placeholders. Real configuration,
  certificates, captures, charts, manuals, and runtime data belong in ignored
  local storage or the owning application's documented storage.
- Gitea is the authoritative remote; the owner manages GitHub synchronization. Assume
  anything committed could be mirrored. Do not push directly to GitHub.
- Attribute Codex-generated work to **CODEX <noreply@openai.com>** as both
  author and committer, with `AI-Generated-By: OpenAI Codex` in the message.
  Also include `Co-authored-by: Matthew Sunderland <210285349+msunderland78@users.noreply.github.com>`
  for the owner's collaborative work. This owner-approved policy applies to
  this project, all six registered sub-projects, and future sub-projects.
  After reviewing and staging only the intended AI work, use
  `bash scripts/commit-ai.sh -m "Message"` (or `-F message-file`). The helper
  acts on the current repository. Carry this policy into each child's own
  instructions when it is initialized. See `docs/operations/ai-attribution.md`.
- Attribute Claude-generated work to **CLAUDE <noreply@anthropic.com>** as both
  author and committer, with `AI-Generated-By: Anthropic Claude`, the same owner
  `Co-authored-by` trailer, and Claude Code's own
  `Co-Authored-By: Claude … <noreply@anthropic.com>` line. The owner directed
  this on 2026-12-09, mirroring the Codex policy. `scripts/commit-ai.sh` is
  Codex-specific; Claude sets the identity for the single commit through
  `GIT_AUTHOR_*`/`GIT_COMMITTER_*` and adds trailers with `git commit --trailer`.
- Keep the owner's Git identity available for human work. Do not globally or
  locally replace it with the AI identity, use `GITEA_EMAIL` for AI authorship,
  relabel imported/upstream commits, or label unrelated human work as AI work.
  For mixed work, preserve the human author and disclose Codex with
  a `Co-authored-by: CODEX <noreply@openai.com>` trailer. Verify the actual
  author, committer, and message after each AI commit and before pushing.
  Retain the owner's GitHub-linked co-author trailer on mixed owner/AI work
  when its original author email is not linked to the owner's GitHub account.
  Do not apply owner co-authorship to unrelated imported/upstream work.
- Keep TLS certificate verification enabled. Configure the appropriate CA trust
  if required; never embed credentials in a remote URL or Git configuration.
- After an authorized unit of work, run the relevant checks, review the diff,
  and commit/push the completed changes to its Gitea repository. Preserve unrelated
  work. Never force-push or rewrite remote history to resolve divergence. If
  access fails, retain the local commit and report that synchronization is pending.
  The 2026-12-05 co-authorship history correction was explicitly authorized;
  it is not standing permission for future history rewrites. See the attribution
  audit before realigning any clone based on the former history.
- `make sync` synchronizes this repository only and requires a clean worktree;
  it does not create commits or synchronize child repositories.
- Read the known workstation connection note in
  `docs/operations/git-and-secrets.md` before diagnosing a Gitea connection
  failure. Prior verified HTTPS synchronization succeeded even when the
  standard Git client's TCP connection failed; do not assume a CA problem.

## Session handoff

When stopping or completing a substantial milestone, update `docs/handoff.md`
with actual state, unresolved issues, validation, and the next useful work.
Update the README/registry/scopes when requirements change and add an ADR for a
consequential architecture decision. Keep temporary blockers out of permanent
design rules. Confirm the remote commit before reporting synchronization.

Navigation now has an independent Git scaffold; the other five directories were
empty at the initial checkpoint. Check current contents before work. Their scope
is saved in the parent docs. Create README/AGENTS/ignore rules when initializing
each remaining child.

## Verification and reporting

Run `make check` for this scaffold. It checks registry structure, JSON syntax,
and Git exclusion rules; it is not a hardware test or comprehensive secret scan.
Once services exist, validate the affected Compose/NGINX configuration and run
focused software tests. Do not claim Pi, radio, CAN, radar, electrical, or browser
validation unless it was performed. State what changed, how it was checked,
and any remaining deployment or synchronization limitations.
