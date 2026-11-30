# Git, credentials, and synchronization

## Parent and application repositories

The parent remote is
`https://gitea.sundesign.local:3500/sundema/TRAVBOAT-OVERALL.git`.
The initial local branch is `main`. Gitea handles mirroring to GitHub.

The parent ignores all of `PROJECTS/`. Each application will get its own remote
once its URL is known. Do not infer those URLs from folder names, add submodules,
or force-add child files into the parent.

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
5. Commit the completed work, then run `make sync` in the parent. In a child,
   use its equivalent fetch/fast-forward/push workflow.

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
tool output. `GITEA_EMAIL` may be used as local commit identity when appropriate.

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

## Before every push

The parent check confirms common exclusion rules and rejects already tracked
files that now match them. It does not prove that arbitrary source text contains
no secrets. Review what is staged, including placeholder examples. Ignore rules
do not remove files already committed, and the parent ignores do not apply to
commits made inside child repositories.

If a credential is committed, rotate it and address Git/Gitea/GitHub history as
a separate remediation. Deleting it from the current tree alone is insufficient.
