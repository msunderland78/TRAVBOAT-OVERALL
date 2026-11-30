# Session handoff

Updated: 2026-11-30. This is the initialization-session checkpoint; update it as
work progresses. Recheck `git status`, remote state, and child directories at the
start of the next session.

## Current state

The overall repository is initialized on `main` with Gitea `origin` at
`https://gitea.sundesign.local:3500/sundema/TRAVBOAT-OVERALL.git`. Gitea handles
the GitHub mirror. The original remote test file was removed at the owner's
request, preserving its history. The initialization changes have been synced.

This is a planning and development scaffold. It contains the README, agent
instructions, application registry, architecture/integration notes, three ADRs,
operations outlines, project templates, and bootstrap/check/sync helpers.
There is no deployed portal, runnable Compose stack, installed host/network
configuration, firmware, Node-RED flow, or commissioned hardware from this work.

All six `PROJECTS/` directories were present and empty at this checkpoint; none
has its own Git repository yet. Their Gitea URLs remain unset in the registry.
The parent ignores the entire tree. `GLOBAL.env` exists locally, is ignored,
and contains the Gitea tooling credentials; its contents were preserved and
permissions restricted to the owner. Ignored local storage directories exist.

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
| Platform | Raspberry Pi 5, 16 GB RAM, Ubuntu Server 26.x ARM64; Docker Compose and NGINX intended. Exact release/deployment details open. |
| Instruments | Waveshare **ESP32-S3-POE-ETH-8DI-8DO**, with digital transistor outputs. Firmware, CAN/NMEA integration, I/O assignments, and Signal K mapping are future work. |
| Shared marine data | Signal K ingestion in `NMEA2000-ESP32`, consumption in `RAYMARINE-RADAR`, deployment coordination in the overall repository. Host/versions/access still open. |
| Electrical | **Cerbo GX MK3 hosts Node-RED**, using Venus OS Large; Pi hosts shared portal/integration. Scope: **12/24/48 V DC and 120/240 V AC**. |
| Radar | Raymarine Quantum through a Pi 802.1Q interface; **Exodus Radar** is the starting point, including mayara and Signal K integration. Exact scanner and network details open. |
| SDR/AIS | RTL-SDR.com is a broad research source. Digital Yacht hardware was called **AIS-6000** by the owner; **AIT6000** is the likely manufacturer model, still to confirm. |
| Navigation | Evaluate OpenCPN and qtVlm. The folder is `OpenCPN-qtVlm`, using the official lowercase `l` (ell) after `V`. The folder, registry, and documentation now agree. Chart licenses and browser presentation remain open. |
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

The standard Git client's connection to Gitea still failed before TLS during
this checkpoint. macOS `/usr/bin/curl` has reached the same HTTPS service with
certificate verification enabled. Previous commits were pushed using Git's
smart HTTP endpoints through that working transport and verified against Gitea's
reported `main` commit. No root certificate or disabled TLS verification was
needed for that path. See the [Git operations note](operations/git-and-secrets.md#known-workstation-connection-issue).

`make sync` uses normal Git and does not implement the temporary transport used
in this session. Resolve or re-evaluate that workstation issue before relying
on it for routine synchronization. Keep secrets out of troubleshooting output.

## Checks and next work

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
2. Establish the Pi/Ubuntu and network inventory: exact release, storage/power,
   management access, VLANs, addresses, and available equipment.
3. Obtain the relevant child Gitea URL(s), then initialize the chosen application's
   repository with its own instructions and secret/data exclusions.
4. Choose the shared Signal K placement and implement a small read-only
   Waveshare/NMEA → Signal K → portal/radar proof using replay where practical.

The complete unresolved inventory is in the [roadmap](roadmap.md). Continue from
the user's chosen priority; these steps are a starting point, not a new deployment
authorization or a requirement to re-confirm already settled choices.
