# Git, credentials, and synchronization

## Parent and application repositories

The parent remote is
`https://gitea.sundesign.local:3500/sundema/TRAVBOAT-OVERALL.git`.
The initial local branch is `main`. The owner manages GitHub synchronization;
agents push only to Gitea and do not change mirror settings in routine work.

The parent ignores all of `PROJECTS/`. Navigation is initialized independently at
`https://gitea.sundesign.local:3500/sundema/TRAVBOAT-NAVSOFT.git`; its local path is
`PROJECTS/OpenCPN-qtVlm`. Other applications get their own remotes when supplied.
Do not infer URLs from folder names, add submodules, or force-add child files here.

From a fresh parent checkout, run `make bootstrap` to create workspace directories.
Clone or initialize each child separately once its actual repository is known.
Use `templates/project/` as a starting point and add child-specific secret and
data exclusions before the first child commit.

## Normal work cycle

1. Check the status and branch of the repository that owns the change.
2. Fetch its Gitea remote before starting when reachable; preserve local work.
3. Make and validate a focused change. In the parent, run `make check`.
4. Review `git diff`, explicitly stage intended paths, and inspect
   `git diff --cached --stat` and the staged diff before committing.
5. Commit the completed work with the correct attribution. For Codex-generated
   changes, use `bash scripts/commit-ai.sh -m "Message"` or `-F message-file`,
   then inspect `git log -1 --format=fuller`. Follow the
   [AI attribution policy](ai-attribution.md). Run `make sync` in the parent;
   in a child, use its equivalent fetch/fast-forward/push workflow.

`make sync` requires a clean tracked/untracked worktree (ignored files do not
count), an existing commit, an attached branch, and `origin`. It fetches first,
fast-forwards if the corresponding remote branch exists, and pushes the current
branch with upstream tracking. Divergence stops the helper for manual resolution.
It does not auto-commit, force-push, or traverse child repositories.

If a newly initialized local repository meets an existing remote history,
inspect both histories and reconcile deliberately. Do not overwrite the remote.
If the server is unavailable, keep the local commit and report sync as pending.

## GLOBAL.env and authentication

The existing `GLOBAL.env` is preserved and ignored. Current credential keys are
`GITEA_TOKEN` and `GITEA_EMAIL`. The example file adds optional naming/defaults
for later tooling. Never overwrite an existing global file with the example.

Git does not automatically read `GLOBAL.env`. Use a trusted credential helper,
or supply the Gitea username and token through Git's credential prompt or a
temporary askpass helper. Do not put the token in a URL, command argument, Git
configuration, documentation, CI output, or a committed script. Do not shell
`source` an environment file. Parse required keys as data and keep values out of
tool output. `GITEA_EMAIL` is the owner's account email; do not use it for
Codex authorship. Push authentication and commit identity are separate.

The scaffold's scripts do not read credentials. Runtime services must receive
only their own environment variables or secret files. Never use `GLOBAL.env`
as an entire Compose `env_file`, a frontend build input, or an NGINX web asset.
Avoid dumping rendered Compose configuration when it could contain secrets.

Examples are placeholders, not sanitized copies of live credentials. Store
local secrets under `secrets/`, certificates under `certs/`, and installation
overrides under `local/`; all are ignored. Private data, logs, captures, and
backups also belong in ignored storage or the application's designated volume.

## HTTPS trust and connection failures

Keep certificate verification enabled. macOS, Git builds, Ubuntu, and containers
may need their own trust configuration; validate each deployment environment.
When a certificate error actually occurs, install the issuing root/intermediate
CA in the applicable trust store or configure an appropriate scoped CA bundle.
A root certificate is public trust material; its private key is never needed.

Distinguish DNS/TCP reachability from TLS trust and HTTP authentication. A
connection failure before the TLS handshake is not fixed by a CA certificate.
Check the configured hostname/port and network path before changing trust.
Do not work around errors using `http.sslVerify=false` or `curl -k`.

## Owner's Mac Studio without the internal CA — 2026-12-09

The owner's Mac Studio does not have the internal CA that issued Gitea's
certificate, so ordinary verification fails there. The owner instructed Claude
to trust the internal Gitea server from that workstation. Claude does so
narrowly: each Git command pins the server's public key
(`http.pinnedPubkey`), which authenticates the server without the CA chain, and
passes the token through an askpass helper. Nothing is written to Git
configuration, the keychain or the remote URL. This is an owner-approved
exception for that one workstation and server; it is not permission to disable
verification elsewhere. Installing the internal CA on the Mac removes the need
for it and remains the proper fix.

## Known workstation connection issue

**Normal shared-daemon access restored on 2026-12-04.** Start Codex CLI from
the project's directory in VS Code's terminal. For the owner's requested YOLO mode:

```sh
codex --yolo
# To resume an existing conversation instead:
codex --yolo resume
```

`--yolo` controls sandboxing and approval prompts; it does not require bypassing
the daemon or changing Git authentication. The installed CLI 0.174.0 supports
these options; see the
[official CLI reference](https://learn.chatgpt.com/docs/cli/reference).
Ordinary `codex` / `codex resume` also use the repaired shared daemon with their
configured permissions. `--no-daemon` is no longer required. This recovery applies
to the overall repository and independent children on this workstation. Each
repository still needs its own correct Gitea `origin` and authorized credentials.
No per-repository network workaround or global Codex configuration change was needed.

Normal Git `ls-remote`, `fetch origin`, and `push --dry-run` succeeded for both
`TRAVBOAT-OVERALL` and `TRAVBOAT-NAVSOFT` through the restarted shared daemon.
The tests kept TLS
verification enabled and used a temporary askpass helper that read only
`GITEA_TOKEN` as data, with username `sundema`. The helper passed the token to Git
without exposing it in arguments, logs, persistent configuration, or files.
Git does not load `GLOBAL.env` automatically; supply credentials through a
trusted helper or the documented temporary askpass workflow for unattended sync.

### Verified daemon recovery

Observed from 2026-11-29 through the initial 2026-12-04 session: agent-run Git
resolved Gitea correctly but failed before TLS with `No route to host`. Both
Homebrew and system Git failed, while macOS curl reached the same HTTPS service
with certificate verification enabled. The owner's regular Terminal also
successfully authenticated with the existing token.

CLI and VS Code restarts left the same background Codex server running. After
starting with `--no-daemon`, command ancestry ran directly under VS Code and
normal Git succeeded. That established a temporary workaround.

On 2026-12-04, an independent probe connected to the existing daemon's Unix
WebSocket using the documented [app-server protocol](https://learn.chatgpt.com/docs/app-server).
`thread/loaded/list` reported zero loaded sessions. `command/exec`, with the
owner-requested unrestricted execution policy, reproduced `No route to host`
for a direct TCP connection and the Git connection failure. The serving process
had started on December 3 under a background process from November 30.

From the working VS Code terminal, this supported command replaced the serving
process:

```sh
codex app-server daemon restart
```

The same daemon probe then established TCP access and completed authenticated
Git ref checks, fetches, and push dry-runs for both repositories. The CLI and
daemon were both version 0.174.0 before and after the restart. The tests executed
inside the daemon without creating model turns; they did not merely recheck the
working direct CLI environment. TLS verification remained enabled, and no token,
CA, firewall, Git identity, or global Codex configuration was changed.

The old process's precise macOS permission/filter cause remains unproven, but
the observed connection failure is resolved. Do not infer a certificate, token,
Gitea server, or particular app permission was the cause. If it recurs, inspect
the command's actual process ancestry and daemon status with
`codex app-server daemon version`; compare TCP/TLS/authentication failures before
changing settings. Coordinate with active daemon sessions before restarting.
`--no-daemon` remains available for diagnosis or temporary recovery, not routine
startup. A VS Code or CLI restart alone is not a daemon restart.

### Historical fallback

Initialization commits were synchronized using Git smart HTTP over the working
curl transport. These were normal commit/pack transfers preserving remote
history, not API-created replacement commits or force-pushes. The one-off
transport code is not installed in `scripts/sync.sh`; `make sync` uses standard
Git. Use the repaired normal daemon mode for ongoing work.

If the same verified fallback is needed, preserve these checks:

1. Read only `GITEA_TOKEN` as data. Supply HTTPS Basic credentials for the Gitea
   username through a temporary curl configuration on stdin; never expose the
   token in arguments, URLs, files, logs, or persistent Git configuration.
2. Use `/usr/bin/curl -q --http1.1` with normal certificate verification and
   bounded timeouts. Keep requests on the configured Gitea origin.
3. Discover refs using the repository's `info/refs?service=git-receive-pack`
   endpoint. Compare remote `main` with the expected old commit. Stop and fetch/
   reconcile if it changed; verify the old commit is an ancestor of local HEAD.
4. Let Git generate the object pack. Send a smart HTTP ref-update request with
   the expected old and new IDs to `git-receive-pack`, requesting `report-status`.
   The initial history was fetched through `git-upload-pack` and checked with
   `git index-pack --strict`.
5. Require successful unpack/ref status and confirm the new SHA through
   `/api/v1/repos/sundema/TRAVBOAT-OVERALL/branches/main`. Only then update local
   `origin/main` and report synchronization. After an ambiguous network failure,
   inspect the remote before retrying.

This documents the observed recovery method. Do not assume the standard Git
helper works merely because a previous HTTPS fallback push succeeded.

## Before every push

The parent check confirms common exclusion rules and rejects already tracked
files that now match them. It does not prove that arbitrary source text contains
no secrets. Review what is staged, including placeholder examples. Ignore rules
do not remove files already committed, and the parent ignores do not apply to
commits made inside child repositories.

If a credential is committed, rotate it and address Git/Gitea/GitHub history as
a separate remediation. Deleting it from the current tree alone is insufficient.
