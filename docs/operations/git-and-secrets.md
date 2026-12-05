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

## Known workstation connection issue

Observed during initialization on 2026-11-29 and rechecked on 2026-11-30:
the standard Git client fails to connect to `gitea.sundesign.local:3500` before
the TLS handshake. Both the default and system Git were tried during the session.
The same workstation's `/usr/bin/curl` successfully reached Gitea over HTTPS
with certificate verification enabled. The underlying Git connection cause has
not been established; do not label it a certificate or token failure without
new evidence.

Initialization commits were synchronized using Git smart HTTP over the working
curl transport. These were normal commit/pack transfers preserving remote
history, not API-created replacement commits or force-pushes. The one-off
transport code is not installed in `scripts/sync.sh`; `make sync` still uses
standard Git. Prefer repairing normal Git connectivity for ongoing work.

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
