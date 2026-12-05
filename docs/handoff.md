# Session handoff

Updated: 2026-12-04. Navigation now has an independent repository scaffold.
Recheck `git status`, remote state, and child directories at the next session.

## Current state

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
preserved unchanged for later review. The registry records its URL and scaffold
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
| Navigation | Deploy/evaluate both OpenCPN and qtVlm on BOATPI5. Independent `TRAVBOAT-NAVSOFT` scaffold at `OpenCPN-qtVlm`, using lowercase `l` after `V`. Review the supplied Webtop guide next; runtime, chart licenses, and browser presentation remain open. |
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

## Known operational issue

The standard Git client's connection to Gitea still failed before TLS when
checking the navigation remote on 2026-12-04. macOS `/usr/bin/curl` reached the
Gitea API with certificate verification enabled. Previous commits were pushed using Git's
smart HTTP endpoints through that working transport and verified against Gitea's
reported `main` commit. No root certificate or disabled TLS verification was
needed for that path. See the [Git operations note](operations/git-and-secrets.md#known-workstation-connection-issue).

`make sync` uses normal Git and does not implement the temporary transport used
in this session. Resolve or re-evaluate that workstation issue before relying
on it for routine synchronization. Keep secrets out of troubleshooting output.

## Checks and next work

On 2026-12-04, parent `make check` passed for all six registry entries and
exclusions, and the navigation scaffold's own checks passed. The deployment
guide checksum is unchanged. Navigation's initialization was pushed and its Gitea
`main` verified at `8bed8efd13349c524c185de4285fcc8bb8651325`; this parent's registry
and context update was separately pushed and verified at
`0c49336cbc77627a74b7ff2e2859a83dbaa790ca`. This handoff update follows those
checkpoints. The verified smart-HTTP fallback preserved history and TLS checks;
routine standard Git connectivity remains unresolved. Generated commits have
CODEX author/committer identity and AI trailers. GitHub sync remains with the owner.

Scaffold checks, JSON syntax, local documentation links, exact hardware metadata,
and Git exclusions were validated. The sync helper was previously exercised
against temporary repositories for initial push, fast-forward, dirty-tree
rejection, and divergence rejection. None of these are hardware acceptance tests.
The AI commit helper was tested in a temporary repository: author/committer and
trailer, preserved human configuration and unstaged files, multiline messages,
and rejection of amend arguments and an in-progress merge.

Suggested next session:

1. Read this checkpoint and inspect current Git/remote state. Confirm routine
   Git connectivity or use the documented verified transport process.
2. Verify the reported BOATPI5 Ubuntu 26.04/Docker/Compose baseline and SSH key
   access, then inventory storage/power, networking, and available equipment.
3. Continue navigation in its own repository: review the supplied Webtop guide,
   verify current ARM64/Ubuntu and licensing requirements for both applications,
   then choose a small deployment step. Register/initialize other children as needed.
4. Choose the shared Signal K placement and implement a small read-only
   Waveshare/NMEA → Signal K → portal/radar proof using replay where practical.

The complete unresolved inventory is in the [roadmap](roadmap.md). Continue from
the user's chosen priority; these steps are a starting point, not a new deployment
authorization or a requirement to re-confirm already settled choices.
