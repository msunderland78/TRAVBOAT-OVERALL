# Working on TRAVBOAT

## Purpose and scope

This is the overall boat integration repository, `TRAVBOAT-OVERALL`. Read
`README.md`, `docs/architecture.md`, and `docs/integration.md` before making
architectural changes. The target is a Raspberry Pi 5 with 16 GB RAM running
64-bit Ubuntu Server 26.x. Docker Compose and NGINX are intended components;
the exact release, versions, and deployment model still need selection.

This repository owns shared infrastructure, the future browser portal,
integration contracts, and system operations. Each directory under `PROJECTS/`
is an independent application repository. The parent ignores that entire tree;
do not add submodules, nested repository contents, or forced additions here.
Read an application's own instructions before changing it. Commit and synchronize
changes in the repository that owns them.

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
- Gitea is the authoritative remote; Gitea handles the GitHub mirror. Assume
  anything committed could be mirrored. Do not push directly to GitHub.
- Keep TLS certificate verification enabled. Configure the appropriate CA trust
  if required; never embed credentials in a remote URL or Git configuration.
- After an authorized unit of work, run the relevant checks, review the diff,
  and commit/push the completed changes to its Gitea repository. Preserve unrelated
  work. Never force-push or rewrite remote history to resolve divergence. If
  access fails, retain the local commit and report that synchronization is pending.
- `make sync` synchronizes this repository only and requires a clean worktree;
  it does not create commits or synchronize child repositories.

## Verification and reporting

Run `make check` for this scaffold. It checks registry structure, JSON syntax,
and Git exclusion rules; it is not a hardware test or comprehensive secret scan.
Once services exist, validate the affected Compose/NGINX configuration and run
focused software tests. Do not claim Pi, radio, CAN, radar, electrical, or browser
validation unless it was performed. State what changed, how it was checked,
and any remaining deployment or synchronization limitations.
