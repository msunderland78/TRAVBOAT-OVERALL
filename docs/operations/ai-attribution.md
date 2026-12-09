# AI work attribution

Policy established by the owner on 2026-11-30 and extended on 2026-12-05:
work produced with Codex must remain clearly identifiable as AI work and credit
the owner's collaboration on GitHub. This applies to TRAVBOAT-OVERALL, all six
registered sub-projects, and future TRAVBOAT sub-projects.

## New commits

For Codex-generated work, use:

- Author: `CODEX <noreply@openai.com>`
- Committer: `CODEX <noreply@openai.com>`
- Commit-message trailer: `AI-Generated-By: OpenAI Codex`
- Owner trailer: `Co-authored-by: Matthew Sunderland <210285349+msunderland78@users.noreply.github.com>`

The owner's public GitHub account is `msunderland78`, ID `210285349`. Its
ID-based noreply address follows [GitHub's documented format](https://docs.github.com/en/account-and-profile/reference/email-addresses-reference).
Use this address for the co-author trailer; do not substitute Gitea credentials
or the owner's unlinked work email. The helper adds both trailers without
duplicating identical existing trailers, including with `-F` messages.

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
For mixed owner/AI work whose original human email is unlinked on GitHub, retain
the original author and add the owner's GitHub-linked co-author trailer too.
Do not relabel upstream commits as AI work. These are attribution records, not
cryptographic signatures or evidence of human review.

Only navigation currently has an initialized application repository. The other
five registered directories were checked on 2026-12-05; four contain local
reference material and electrical is empty, with no independent Git histories.
Their future initialization must use the updated `templates/project/AGENTS.md`
and README plus the parent helper or an equivalent local copy. Preserve unrelated
upstream authorship and keep local manuals/reference archives out of the parent.

## Claude-generated work — 2026-12-09

The owner directed that Claude's commits carry the same joint attribution as
Codex's. For Claude-generated work, use:

- Author: `CLAUDE <noreply@anthropic.com>`
- Committer: `CLAUDE <noreply@anthropic.com>`
- Commit-message trailer: `AI-Generated-By: Anthropic Claude`
- Owner trailer: `Co-authored-by: Matthew Sunderland <210285349+msunderland78@users.noreply.github.com>`
- Claude Code's own trailer: `Co-Authored-By: Claude … <noreply@anthropic.com>`

`scripts/commit-ai.sh` sets the Codex identity and is not used for Claude.
Claude sets the identity for the single commit with the `GIT_AUTHOR_NAME`,
`GIT_AUTHOR_EMAIL`, `GIT_COMMITTER_NAME` and `GIT_COMMITTER_EMAIL` environment
variables and adds the trailers with `git commit --trailer`. Git configuration
is not changed and the owner's identity is not replaced. Verify the result with
`git log -1 --format=fuller` before pushing. The rules for mixed, human and
upstream work above apply unchanged, with a `Co-authored-by: CLAUDE
<noreply@anthropic.com>` trailer disclosing Claude on human-authored work.
How GitHub displays the `noreply@anthropic.com` identity has not been checked.

## Gitea and GitHub identities

The existing Gitea credential authenticates pushes as `sundema`. The author and
committer stored inside each commit are separate from that pushing account.
The mirror carries those commit fields and messages to GitHub.

GitHub associates authors and co-authors through their email addresses, separately
from the pushing account. CODEX remains the original author/committer and the
owner is additionally credited as co-author for their collaborative work.
See [GitHub's commit-email documentation](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address).
The CODEX identity and trailer explicitly disclose AI work; they do not create
a Gitea bot account, authenticate as an OpenAI GitHub App, or guarantee a GitHub
bot badge or a separate GitHub AI-usage statistic. GitHub currently associates
`noreply@openai.com` with `codex`. Co-authorship gives `msunderland78` contribution
credit while retaining that AI attribution. See [GitHub's co-author documentation](https://docs.github.com/en/pull-requests/how-tos/commit-changes/creating-a-commit-with-multiple-authors).
The profile graph can take up to 24 hours to refresh after eligible commits
arrive; see [missing contributions](https://docs.github.com/en/account-and-profile/how-tos/contribution-settings/troubleshooting-missing-contributions).

## Authorized co-authorship correction — 2026-12-05

The owner explicitly requested co-authorship for existing and future work and
confirmed that it covers the parent and all sub-projects. Before correction,
all 55 commits already existed in Gitea and GitHub with identical histories:
29 overall and 26 navigation. Both mirrors had sync-on-commit enabled, a one-hour
interval and no recorded error. The missing personal contribution credit was
an attribution issue, not missing synchronization.

The repair adds the owner's GitHub-linked trailer to 28 overall commits and all
26 navigation commits. Of these, 53 retain CODEX authorship; the navigation
reference import retains its original human author and existing CODEX co-author.
The original overall human test commit is unchanged and already associated
with `msunderland78`. Every original file tree, author/committer identity,
author/committer date, and original message text is preserved. Only co-author
trailers and consequent parent references/commit IDs change.

| Repository | Previous main | Rewritten historical checkpoint |
| --- | --- | --- |
| TRAVBOAT-OVERALL | `583a689a76a48119106197b2a57faaade72ca9af` | `41c913925adda62de866de1af2d185dd56278f83` |
| TRAVBOAT-NAVSOFT | `d9b59b0a10871c7a7653896b2d2549a6ef4e07bb` | `1d89b65f32a2b7fdb0e29e3688ba43fee34775f5` |

The [overall commit map](coauthorship-map-2026-12-05.json) and navigation's
`docs/coauthorship-map-2026-12-05.json` preserve exact old/new mappings. Verified
pre-repair bundles remain in each repository's ignored
`backups/coauthorship-2026-12-05/` directory. Both Gitea updates used explicit
leases against the previous main IDs; GitHub received the correction through
the existing mirrors. No direct GitHub push or mirror-setting change was used.
The complete histories and owner co-author recognition were verified on GitHub
at the rewritten checkpoints above. Subsequent policy/documentation commits
use the updated helper and normal fast-forward synchronization.

Old clones must preserve local work and deliberately realign, or be replaced by
fresh clones. Do not merge superseded history back into main. The 2026-11-30
correction below remains a historical record; its replacement IDs now map through
the 2026-12-05 map. This specific owner approval is not standing permission to
rewrite future history or resolve divergence by force.

BOATPI5 was not accessed or changed. Recorded release IDs, runtime selectors,
images and settings stay as deployed; use the maps to find equivalent new source
commits without pretending the historical deployment used different IDs.

## Completed initialization attribution correction

Historical record: these 2026-11-30 replacement IDs were subsequently mapped
by the authorized 2026-12-05 co-authorship correction above.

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
