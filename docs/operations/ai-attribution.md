# AI work attribution

Policy established by the owner on 2026-11-30: work produced by Codex must be
clearly identifiable as AI work in Git, Gitea, and the GitHub mirror.

## New commits

For Codex-generated work, use:

- Author: `CODEX <noreply@openai.com>`
- Committer: `CODEX <noreply@openai.com>`
- Commit-message trailer: `AI-Generated-By: OpenAI Codex`

Review and stage the intended files, then run from the repository being changed:

```sh
bash scripts/commit-ai.sh -m "Describe the completed change"
git log -1 --format=fuller
```

For a longer message, use `-F message-file`. The helper commits only the staged
changes and sets identity for that process. It does not stage files, push,
change Git configuration, or read `GLOBAL.env`. It rejects history-editing
arguments and an in-progress merge, cherry-pick, revert, or rebase. A child in
the standard workspace can call `bash ../../scripts/commit-ai.sh` from its root.

Use ordinary Git with the owner's identity for the owner's own work. Separate
contributions where practical; for mixed human/AI work, preserve the human
author and include `Co-authored-by: CODEX <noreply@openai.com>` in the message.
Do not relabel upstream commits as AI work. These are attribution records, not
cryptographic signatures or evidence of human review.

## Gitea and GitHub identities

The existing Gitea credential authenticates pushes as `sundema`. The author and
committer stored inside each commit are separate from that pushing account.
The mirror carries those commit fields and messages to GitHub.

GitHub associates commits with accounts by their author email, so changing only
the name while retaining the owner's email would not separate attribution.
See [GitHub's commit-email documentation](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address).
The CODEX identity and trailer explicitly disclose AI work; they do not create
a Gitea bot account, authenticate as an OpenAI GitHub App, or guarantee a GitHub
bot badge. The GitHub API confirmed the corrected commits' author and committer
fields on 2026-11-30. A dedicated push account can be configured separately if
the owner also wants Gitea activity attributed to an automation account.

## Completed initialization attribution correction

On 2026-11-30, the owner explicitly approved correcting the ten initialization
commits that had inherited the owner's author and committer identity. Those
commits now use `CODEX <noreply@openai.com>` for both fields and include
`AI-Generated-By: OpenAI Codex`. The subsequent attribution-policy commit already
had the correct identity; its replacement only updates the parent reference.

Every replacement preserves its original file tree, message text, author date,
and committer date. The first ten messages gain the AI trailer. The original
human commit `35385275344f38ea24044e8bf54cb7c360957617` (`Add test.txt`) remains
unchanged. Its later file deletion is preserved as part of the initialization.

The published `main` update was guarded by the exact previous tip,
`47ba6ad8e8eaf6389a32296cc6d4f4c688a16be5`, after verifying the local backup and
all replacements. Gitea and its configured GitHub mirror were both verified at
[the corrected checkpoint](https://github.com/msunderland78/TRAVBOAT-OVERALL/commit/3c98293229d14a46c6de3245d138f69308ec56ea).
GitHub's API confirmed CODEX authorship, committer identity, and AI trailers on
all eleven replacement commits. Later documentation commits follow this checkpoint.

| Original commit | Replacement commit | Work |
| --- | --- | --- |
| `0f726055196f333cf89caa2a324d8e445e7531fe` | `8df24043498e1c20e6173a0ba225a34f5e240a2a` | Initialize overall boat integration workspace |
| `9055e6cb6c10e467b807adc1fae1629afae23076` | `4fd59d3a4e6b1426c4e944cafc666c6512e75222` | Confirm 12, 24, and 48 volt DC electrical scope |
| `84b07ef1f5895f59a53ea837a2b299f61952a5cd` | `e3b9e20337f1730ccb9bd7f557c83b707db97059` | Record Victron Cerbo GX MK3 as specified boat hardware |
| `f8785c34f2612429870672eedd53830dfa755d54` | `622c0578281d4b4cbeba495c1a62875c6c3c3a98` | Record Victron Node-RED upstream starting points |
| `33519e815beff713d4dfa017a2e34f147a10676d` | `3e2c14821d4c74a62907912f1755a03ce463fe6e` | Confirm Cerbo Node-RED runtime and Exodus Radar starting point |
| `346728b906e9c1b26e5dd3fedd8630ba06bdf754` | `e8091f5ceb7b0fce591db17208d54d7141fb76d3` | Add shared Signal K work to NMEA and radar project scopes |
| `83baf52c8a07f5b9030d7d56f9fb62ee2e43a732` | `d0e19ac186d52e284a8607be94b7d99adc405b3b` | Add RTL-SDR research source and Digital Yacht AIS hardware scope |
| `747e129cd394dbc739494bd694fc14cd6064d534` | `caee12063918f469021a6bfb6713697bf95cbf6b` | Specify Waveshare PoE CAN relay board and documentation |
| `ada968149f49fb0513de96226c0d29652c5f354c` | `829574bb33a0b10906844cf2ab4ac8ddaa4182dd` | Correct Waveshare board selection to ESP32-S3-POE-ETH-8DI-8DO |
| `c549b2ae15686b88cda0e8d352c9dc9aef303d32` | `41e5324a4d9b43fa1c287ce4fa5af4bb8696890a` | Consolidate project context and add session handoff |
| `47ba6ad8e8eaf6389a32296cc6d4f4c688a16be5` | `3c98293229d14a46c6de3245d138f69308ec56ea` | Record CODEX authorship and preserve AI work provenance |

The pre-correction history is retained locally in the verified, ignored bundle
`backups/before-ai-attribution-47ba6ad.bundle`. Do not push that backup history
back onto `main`. Superseded objects may remain accessible by their old IDs;
they are no longer ancestors of the corrected `main` branch.

Existing clones based on the old history need to preserve any local work and
realign with the corrected remote branch, or make a fresh clone. Do not merge
the old history back into `main`. This was a specifically approved attribution
repair; routine synchronization remains fast-forward-only.
