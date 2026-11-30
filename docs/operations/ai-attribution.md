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
bot badge. The GitHub mirror's resulting UI/account association has not been
verified in this session. A dedicated push account can be configured separately
if the owner also wants Gitea activity attributed to an automation account.

## Earlier initialization work

The following ten commits were produced by Codex in response to the owner's
instructions but inherited the owner's author and committer identity. This
audit records their AI provenance without altering published commit objects.
Their original subjects are retained below, including an interim board model
that was corrected by the subsequent commit.

| Original commit | AI work |
| --- | --- |
| `0f726055196f333cf89caa2a324d8e445e7531fe` | Initialize overall boat integration workspace |
| `9055e6cb6c10e467b807adc1fae1629afae23076` | Confirm 12, 24, and 48 volt DC electrical scope |
| `84b07ef1f5895f59a53ea837a2b299f61952a5cd` | Record Victron Cerbo GX MK3 as specified boat hardware |
| `f8785c34f2612429870672eedd53830dfa755d54` | Record Victron Node-RED upstream starting points |
| `33519e815beff713d4dfa017a2e34f147a10676d` | Confirm Cerbo Node-RED runtime and Exodus Radar starting point |
| `346728b906e9c1b26e5dd3fedd8630ba06bdf754` | Add shared Signal K work to NMEA and radar project scopes |
| `83baf52c8a07f5b9030d7d56f9fb62ee2e43a732` | Add RTL-SDR research source and Digital Yacht AIS hardware scope |
| `747e129cd394dbc739494bd694fc14cd6064d534` | Specify Waveshare PoE CAN relay board and documentation |
| `ada968149f49fb0513de96226c0d29652c5f354c` | Correct Waveshare board selection to ESP32-S3-POE-ETH-8DI-8DO |
| `c549b2ae15686b88cda0e8d352c9dc9aef303d32` | Consolidate project context and add session handoff |

The original `35385275344f38ea24044e8bf54cb7c360957617` (`Add test.txt`) predates
the agent's work and is excluded. Earlier author/committer fields still name
the owner. Changing those fields would create replacement commits and change
every descendant hash, requiring an explicitly approved published-history
rewrite and coordination with the Gitea-to-GitHub mirror. No rewrite or
force-push was performed for this attribution update.
