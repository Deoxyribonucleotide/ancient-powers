---
name: commit-rules
description: "How to commit in this plugin's process: where the project's own commit rules come from, what the message says, the ticket, fixup commits, and what is never committed."
user-invocable: false
---

# Commit rules

<project_rules>
The project sets how a commit looks: the types, the scopes, the branch name format, the
footers, forbidden markers and how the text is written. Read them before your first commit
in the project instructions (such as `CLAUDE.md` or `AGENTS.md`) and in the settings of
the commit message check (such as `.pre-commit-config.yaml` or a `commitlint` config).
Follow all of them, not only the types and scopes. Where the project says nothing, use
Conventional Commits.
</project_rules>

<message>
The first line follows the project's format.

The body says what changed and why. People and agents read the history later to learn
both, so write as much as that needs: do not cut it short and do not pad it.

The last line is the ticket footer, such as `Refs: PROJ-123`, unless the project sets
another form. When the user said there is no ticket, there is no footer.
</message>

<ticket>
The ticket is in the plan's header. Without a plan, the coordinator asks the user for it
once, before the first commit. Do not commit without a ticket or the user's clear "no
ticket". Never make a ticket up and never search for one.
</ticket>

<where>
Commit only to the work's own branch: the feature branch, the small work's branch, or the
branch of the copy Claude Code made for you. Never commit to `master`, `main` or the base
branch the work started from. Push only when the user asks.
</where>

<fixes>
A fix is a `fixup` commit of the commit that wrote the code it changes:
`git commit --fixup=<hash of that commit>`. A fix that changes code from several commits
gets one `fixup` per commit. A commit the user has already reviewed, such as the skeleton's
commits or the commits of a reviewed pull request, never gets a `fixup`: a fix to its code
is a new commit on top.
</fixes>

<never>
Never commit specs and plans, or anything else from the plugin's working folder,
`.ancient-powers/`.
</never>
