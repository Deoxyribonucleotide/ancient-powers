# Parallel groups

Part of the executing-the-plan skill. Its rules bind like the skill itself.

<parallel_groups>
Tasks run one at a time unless the plan marks a group that may run together. The tasks beside
a QA round always run as a group (see first_round in `qa.md`). A skeleton
always runs alone and first. In a group, each implementer works in its own copy of the
feature branch.

You cannot make these copies yourself: your session is inside the feature's copy, and a
session there is not allowed to add another copy. Claude Code makes them when you start an
agent with the Agent tool's `isolation: "worktree"`. Each such agent gets its own copy under
`.claude/worktrees/`, on its own branch. The copy starts at the commit your session's folder
is on. Your session is inside the feature's copy, so that is the tip of the feature branch.
Uncommitted files do not reach the new copy.

To start a group:
1. Check the feature's copy as the rules for working copies say.
2. Write the `Group ... started` line.
3. Start every implementer of the group with `isolation: "worktree"`, all in one message, so
   that they run at the same time. Tell each one that its copy is new and that it installs
   the dependencies with the project's command before its first run. Give it the tip of the
   feature branch as its start commit.
4. When an implementer returns, its result names its id and its copy's path and branch.
   Write them in a `Group copy` line.

A session can end while the group's agents still run, and then they return to no one. After
such a break, look at each group task without a `Group copy` line. If the journal holds the
result of the last agent you started for it in a copy, go on from that result. If it does
not, the task may still have a copy. Claude Code names each agent's copy and branch after
the agent's id; the branch is `worktree-agent-<id>`. Look in `git worktree list` for such
branches that no `Group copy` line names. The commits a branch has since the group's start
commit show whose it is. Their ticket shows that the branch belongs to this feature. The
files they change and their messages show which task. Write the task's `Group copy` line,
and go on as for an agent that can no longer be resumed. If you find no copy, start the
task again.

A task's copy belongs to the agent that works in it. Only that agent can change files or run
commands there. You, and the agents you start without isolation, can read its files by their
full path. Writing there or running a command there, `git -C` included, is refused. The
agent in the copy can read files in the feature's copy, but it writes only in its own copy.
So the steps for one task change:
- Give the agent its task file and its other inputs by their full path in the feature's
  copy. Give it the names of its report and of any other file it writes for you. It writes
  them into the plugin's working folder at the root of its own copy. When it returns, read
  those files there and copy them into the feature's working folder before you act on them.
  The task's copy is removed later, and after a break you need the files.
- You run no tests per task, and no other agent reruns them. As always, the implementer runs
  its task's tests, the linter and the type checker before it commits. In a group, it also
  writes the output of its last run to a file next to its report. Before you send the task
  to review, read the summary of that file, as you read your own run. If it is red, the task
  goes back to the same implementer with that file, unless the only failures are tests that
  the report puts down to a bug in finished code (see findings in the main file). Otherwise
  the file goes to the reviewer in place of your test run. It also takes the place of your run when Minor
  findings are fixed without another review. A text task has no such file: when its
  writer's commit is there, send the task to the text checker. Your own check is one full
  test run, after every task of the group is moved into the feature branch. If that run is
  red, the rule for failed tests after the move finds the task.
- Start the reviewer, or the text checker for a text task, in the feature's copy, without
  isolation. Besides the start commit, give it the task branch and the copy's path from the
  `Group copy` line. It diffs the start commit against the task branch and reads the files
  from the task's copy.
- Fixes before the move, for review findings or after a stop, go to the same agent: resume
  it. It is still in its copy, on its branch, and its new commits move with the others.
- If the agent can no longer be resumed, start a new agent of the same kind with isolation.
  Its copy starts at the tip of the feature branch, and it cannot work in the old copy. Give
  it the task branch. Tell it to first move its copy onto that branch with `git reset --hard
  <task branch>`, and then go on with the task there. Tell it, as you told the group's first
  agents, that its copy is new and that it installs the dependencies before its first run.
  When it returns, write a new `Group copy` line for the task. Work that the old agent left
  uncommitted does not carry over: the new agent redoes it, with the old report.
- When an isolated agent ends with no commit and no change to a tracked file, Claude Code
  removes its copy. A report in the copy's working folder is removed with it. So if an
  agent's copy is gone when the agent returns, write the report from its final message into
  the feature's working folder. If the agent finished, that is its result, even with
  nothing changed: go on with the next step, without a task branch or a copy's path. If it
  stopped, settle the stop first, as for any stop. Any work left, which is all of it when
  the agent ended without a result, goes to a new agent, started like the group's first
  agents and given the files written so far.

Sometimes a group cannot run this way: the implementers cannot be started in copies of their
own, or your session is not inside the feature's copy, so their copies would start from
another commit. Then tell the user, and meanwhile run the group's tasks one by one in the
feature's copy.

When every task of the group is complete, move the commits of each task without a `Group
moved` line into the feature branch in plan order (for QA bugs, by the first bug of each item),
write the `Group moved` lines with the new hashes, and run the full tests once. If they are
green, or fail only in tests that a `complete` line names as failing, write `Group
done`. Those tests are no failure in the rules below either.

Move each task with its own `git cherry-pick`, not a merge. The feature branch then stays a
plain line of task commits, so at the finish the fix commits can still be folded into them.
On a conflict, undo that task's move with `git cherry-pick --abort` and move no later task
yet. A new implementer redoes that task on the fresh code, and the reviewer reviews it again;
write its `reopened` line, and its `Group moved` line once it is in. Then move the tasks
after it.

If the tests fail after the move, check out on the feature branch the last commit of each
task of the group but the last, in the order they were moved, and run the full tests there;
then go back to the branch tip. The first red one names the task; if all are green, it is
the group's last task. A new implementer fixes that task on the fresh code, with the failed
output, and the reviewer reviews it again; write its `reopened` line. When it is complete
again, run the full tests and write `Group done`.

A redo or a fix after the move runs in the feature's copy, not in the task's copy: the rest
of the group is done, and a QA round beside it has a copy of its own, so nobody else changes
files there. Start the new implementer for it without isolation, with the task file and the
earlier report. Give it the feature's copy and no start commit.

Remove a task's copy once its commits are in the feature branch. The check is that `git
cherry <feature branch> <task branch>` shows no line that starts with `+`. For a task redone
in the feature's copy after a conflict, the check is its `Group moved` line instead: its old
commits were replaced, so `git cherry` never clears it. Remove the copy and its branch as
the rules for working copies say for a task's copy. This needs no question to the user,
except what those rules send to them. A copy that a newer `Group copy` line replaced is
removed the same way, once its commits are in the task branch that replaced it. At the end
and after a break, check `git worktree list`. Remove only copies that a `Group copy` line
names, and only after the same check.
</parallel_groups>
