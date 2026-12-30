---
name: using-git-worktrees
description: Rules for this plugin's working copies (git worktrees) - making the copy for a feature, small work, a spike or a parallel task, setting it up, and removing it.
user-invocable: false
---

# Working copies

<why>
Every piece of work runs in its own working copy (a git worktree) on its own branch. The
main folder stays on the base branch, so the user can keep working there, and two pieces
of work never see each other's half-written code. A copy costs seconds and little disk:
the package manager links its files from a shared cache.
</why>

<where_copies_live>
All copies live in `.claude/worktrees/<name>` under the main folder of the repository,
never inside another copy. Find the main folder from any copy as the parent of
`git rev-parse --path-format=absolute --git-common-dir`.

A copy belongs to this plugin when it holds the plugin's working folder, or when the
feature's journal names it, as for parallel tasks. Copies without either mark belong to
someone else, such as the one the desktop app started a session in: never remove or change
them.
</where_copies_live>

<already_in_a_copy>
Before you make a copy, check whether the session already runs in one: compare
`git rev-parse --absolute-git-dir` with the absolute common dir. They differ in a copy, and
also in a git submodule; `git rev-parse --show-superproject-working-tree` prints a path only
in a submodule. Compare absolute paths: from a subfolder git prints one of them relative.

If the session runs in a copy of this plugin for the same work, as after a break, go on in
it. Any other copy, such as the one the desktop app started the session in, you leave as it
is: make the work's copy as below, under the main folder.

Claude Code can refuse to make a copy from inside another one, for a spike too. So after
step 1 below, leave the current copy with `ExitWorktree` and `keep`.
</already_in_a_copy>

<making_a_copy>
For a feature, small work or a spike:
1. Look at `git status` in the current folder. Uncommitted changes do not go into the new
   copy. If they touch what the user asked for, tell the user before you start.
2. The base branch is the one the user named; otherwise the repository's default branch on
   the server (`git symbolic-ref refs/remotes/origin/HEAD`). Tell the user which one you
   took. Run `git fetch origin <base branch>`; the start point is `origin/<base branch>`.
   If the local base branch has commits the server does not, show them and ask whether the
   work should carry them; if yes, the start point is the local branch. If the fetch fails,
   the start point is the local branch, and tell the user the base may be out of date.
3. Name the branch by the project's rules for branch names, with the ticket, as the commit
   rules say. Name the folder after the branch, with `/` replaced by `+`.
4. Make it: `git worktree add -b <branch> <main folder>/.claude/worktrees/<folder>
   <start point>`.
5. Check that git ignores the folder: `git check-ignore -q .claude/worktrees/`, with the
   slash at the end. If it does not, add the line `.claude/worktrees/` to
   `<main folder>/.git/info/exclude`: it works like `.gitignore` but stays on this computer
   and needs no commit.
6. Mark the copy as this plugin's: make the plugin's working folder `.ancient-powers/` at
   its root, with a file `work.md`. It names the kind of work (feature, small work or
   spike), the ticket and the base branch. Under "Transcripts" it holds this session's
   transcript path, as the plugin's introduction says.
7. Move the session into the copy with the environment's tool for entering an existing
   worktree by path (in Claude Code, `EnterWorktree` with `path`). Without such a tool, work
   in the copy by its full path. Entering the copy moves this session's transcript to another
   folder, under the same file name, and can leave an older copy behind. Find the one whose
   last message is the newest and correct the path in `work.md`.
8. Install the dependencies with the project's command from its settings or instructions.
   Without one: `uv.lock` means `uv sync`, `poetry.lock` means `poetry install`. For any
   other project, ask the user.
9. For a feature or small work, run the project's test command once. If anything fails,
   tell the user what failed before any work starts, and ask whether to go on: later, a
   failure that was already there looks like one the work caused.

A spike gets a copy from the base branch the same way, and it is removed when the spike
ends: its files must not reach the feature's commits.

If the copy cannot be made, tell the user. If the main folder has uncommitted changes, ask
the user about them first. Then work in the main folder, on the work's own new branch. Only
in this case does the main folder leave the base branch.
</making_a_copy>

<parallel_task_copies>
The copies for the tasks of a parallel group are not made with the commands above: a
session inside the feature's copy is not allowed to add another copy. Instead, Claude Code
makes a copy for each agent that the coordinator starts with the Agent tool's
`isolation: "worktree"`, as the executing-the-plan skill says. Each copy starts at the
commit the session's folder is on. When the session is inside the feature's copy, that is
the tip of the feature branch.

First check `git status` in the feature's copy: uncommitted code does not reach the new
copies. Every earlier item is committed by now, so code changes left there mean something
went wrong: find out why before the group starts, and do not commit them yourself. The
plugin's working folder, the spec and the plan are never committed. The branches of these
copies are never pushed.

Remove a task's copy from inside the feature's copy, not by the steps for removing a copy
below. From the feature's copy, a git command that runs in another folder is refused, such
as one after `cd <main folder>` or one with `git -C <copy>`. `git worktree remove` and
`git branch`, run in the feature's copy, work:
1. `git worktree remove <copy path>`.
2. `git branch -D <task branch>`. The branch needs `-D`: its commits reached the feature
   branch by cherry-pick, as new commits, so git does not count it as merged.
If git refuses to remove the copy because files are left in it, remove it with `--force`.
Those files are the agent's leftovers, and nothing in the copy is needed any more. Nobody
but the task's own agent worked in it, its commits were checked before you got here, and
its report was copied out when the agent returned.
</parallel_task_copies>

<removing_a_copy>
Remove a copy only when the rule that sends you here says so, and only a copy of this
plugin.
1. If the session is inside a copy, leave it with `ExitWorktree` and `keep`, and run the
   rest from the main folder. After step 4, if the work in another copy goes on, such as the
   feature after a spike, go back to that copy with `EnterWorktree` and its `path`.
2. List what exists only in the copy: `git -C <copy> status --short --ignored`. Leave out
   what is rebuilt or disposable: the Python environment, caches, build output, the
   plugin's working folder, the spec and the plan. Show the user anything else, such as an
   `.env` the user edited or a data file, and wait for their answer. `git worktree remove`
   deletes ignored files without a word, so this list is the only protection they have.
3. Delete the disposable files you left out at step 2 that git does not ignore, then run
   `git worktree remove <copy>`. If git still refuses, show the user why. Use `--force` only
   when the user said yes for this copy; their yes at step 2 to losing the files listed
   counts.
4. Then delete the branch, as the rule that sent you here says.
</removing_a_copy>
