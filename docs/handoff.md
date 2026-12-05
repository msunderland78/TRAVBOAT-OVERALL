# Session handoff

Updated: 2026-12-04. OpenCPN now runs with isolated Traverse City charts on BOATPI5.
Recheck `git status`, remote state, and child directories at the next session.

## Current BOATPI5 / navigation implementation checkpoint

The owner authorized implementation and MacBook-first testing. The first
[direct inventory](operations/boatpi5-bench-inventory.md) verified Pi 5 Model B
Rev 1.1, Ubuntu 26.04.1 ARM64, kernel 7.0.0-1024-raspi, Docker 29.10.1,
Compose 5.8.1 and 465.8 GiB NVMe storage. Existing key SSH works. Docker requires
sudo; the owner explicitly authorized its GLOBAL.env password for sudo only.
No Docker group, sudoers, SSH trust, routing or VPN configuration was changed.

The parent now owns active/enabled `navigation.service`, using its private
mode-0600 selectors for the child's `nav-applications` Compose project.
`navigation-probe.service` is stopped/disabled and retained for rollback; never
run both against the shared sockets. Parent unit source is
`40789132e10e3efebfdb8c0701d3e09da9163730`; application source is
`3d954bd41bf695784d5166f9433c6bdc5109673d`. Images/Compose and app settings remain
child-owned. Exact paths stay in private host settings and child validation
metadata; safe selector examples are under `infra/ubuntu/`.

OpenCPN 5.14.2 runs in a pinned Ubuntu 24.04 ARM64 application container after
the 26.04 application startup stalled. The host remains 26.04.1. Four NOAA
Traverse City ENC sets render, with empty navigation connections. App About
version, chart/index/view persistence and a clean 3-second stop / 12-second
healthy restart after desktop recreation passed. The private Unix-socket SSH
boundary, internal Docker bridge, no published host TCP ports and no mapped
devices remain in place. OpenCPN's peer REST listener is container-internal only,
not forwarded/published or paired. See
[ADR 0004](decisions/0004-navigation-bench-access.md) and the
[child application record](../PROJECTS/OpenCPN-qtVlm/deployment/opencpn/README.md).

The owner confirms reliable TigerVNC and Firefox access and the same windows/
unsaved text after a ten-minute absence. Mac-only single-operator access supports
Step 05, while full G1/client acceptance remains open. iPad Air M4 / 27.2.1 is
reported for later work. Route editing/export/import, operator app comfort,
qtVlm installation/packaging terms, VPN paths, host reboot, full offline/restore/
soak and boat/data integration remain open. A complete stopped proof backup was
copied to the Mac with matching hash before switching to OpenCPN; this is not a
restore proof for the new app. Parent shared HTTPS/NGINX remains future work.

OpenCPN operator feedback is now 7–8/10, with similar scrolling/zooming delays
in TigerVNC and Firefox. The child records interaction as DEGRADED and retains
the original CPU-rendered configuration after smoothing/software-OpenGL tests.
The Pi exposes V3D, but the current desktop container has no GPU access and its
TigerVNC 1.13.1 lacks the newer acceleration interface. Next compare actual
GPU-backed chart rendering; no host packages, device permissions/mappings or
network settings changed. Radar/AIS remain future workloads after software
acceptance, with radar transport owned by RAYMARINE-RADAR.

Continue Step 05 in the child using the existing Mac URLs/password and tunnel.
Hardware recovery access must be confirmed before a later reboot. Credentials
and raw host settings remain ignored; no navigation input or output is enabled.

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
