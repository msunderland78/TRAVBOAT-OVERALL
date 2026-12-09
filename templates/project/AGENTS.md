# Application working instructions

Replace this outline with the application's scope, dependencies, checks, and
deployment procedures when initializing its independent repository.

## Attribution and repository boundaries

- Commit only changes owned by this application in its own repository.
- Review and stage intended files explicitly; preserve unrelated work.
- Codex-generated commits must have author and committer
  `CODEX <noreply@openai.com>` and the `AI-Generated-By: OpenAI Codex` trailer.
- Claude-generated commits must have author and committer
  `CLAUDE <noreply@anthropic.com>`, the `AI-Generated-By: Anthropic Claude`
  trailer and the same owner co-author trailer. This file is used in place of
  `CLAUDE.md`; do not create one.
  Include `Co-authored-by: Matthew Sunderland <210285349+msunderland78@users.noreply.github.com>`
  for owner-directed collaborative work. This policy covers every TRAVBOAT
  sub-project, including newly initialized repositories.
  In the standard workspace, run
  `bash ../../scripts/commit-ai.sh -m "Message"` from this repository root.
  Use `-F message-file` for longer messages. Provide the same process-scoped
  identity and both trailers if working without the parent helper.
- Preserve the owner's normal Git configuration for human commits. For mixed
  contributions, preserve the human author and disclose Codex with
  `Co-authored-by: CODEX <noreply@openai.com>`. Preserve upstream authorship.
  Use the owner's GitHub-linked co-author trailer for mixed owner/AI work if
  the original owner email is unlinked. Do not relabel unrelated upstream work.
- Inspect `git log -1 --format=fuller` before pushing. The Gitea token controls
  push authentication, not authorship. Keep tokens out of commits and output.
- Follow this repository's own ignore rules; the parent's exclusions do not
  protect files committed here. Keep real credentials and runtime data local.
- In the standard workspace, consult `../../docs/operations/git-and-secrets.md`
  for current shared workstation startup and authentication guidance.
