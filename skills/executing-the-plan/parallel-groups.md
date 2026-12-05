# Parallel groups

Part of the executing-the-plan skill. Its rules bind like the skill itself.

<parallel_groups>
Tasks run one at a time unless the plan marks a group that may run together. A skeleton
always runs alone and first. In a group, each implementer gets its own copy of the feature
branch, made by the rules for working copies (the `using-git-worktrees` block). Give the
implementer the copy's path and the start commit. Run only the task's own tests in each
copy, and review each task in its copy. Write the `Group ... started` line first.

When every task of the group is complete, move the commits of each task without a `Group
moved` line into the feature branch in
plan order (for QA bugs, the order QA listed them), write the `Group moved` lines with the
new hashes, and run the full tests once. Green: write `Group done`.
Move each task with its own `git cherry-pick`. On a conflict, undo that task's move with
`git cherry-pick --abort` and move no later task yet. The implementer of that task redoes
it on the fresh code and the reviewer reviews it again; write its `reopened` line, and its
`Group moved` line once it is in. Then move the tasks after it. If the tests fail after the move, check out on the feature
branch the last commit of each task of the group but the last, in the order they were
moved, and run the
full tests there; then go back to the branch tip. The first red one names the task; if all
are green, it is the group's last task. That task goes back to its implementer with the
failed output, to fix on the fresh code, and the reviewer reviews it again; write its
`reopened` line. When it is complete again, run the full tests and write `Group done`.
A redo or a fix after the move runs in the feature's copy, not in the task's copy: the
rest of the group is done, so nothing runs beside it. Give the implementer the feature's
copy and no start commit.

Remove a copy by the rules for working copies, and delete its branch with `git branch -D`,
once its commits are in the feature branch: `git cherry <feature branch> <copy branch>`
shows no line starting with `+`, or, for a task redone in the feature's copy after a
conflict, its `Group moved` line is written: its old commits were replaced, so `git cherry`
never clears it. This needs no question to the user, except what the rules
for working copies send to them. At the end and after a break, check `git worktree list`: delete only
copies this plugin made, and only after the same check.
</parallel_groups>
