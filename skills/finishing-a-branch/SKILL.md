---
name: finishing-a-branch
description: Use when a feature or small work is done and its final checks are green - to fold the fix commits, ask the user whether to push and open a pull request, do it, and later clean up after the merge.
---

# Finishing a branch

<when>
The coordinator comes here after the final report of a feature, with the final run green.
Small work comes here after its last check. A feature writes each step's result in the
journal `progress.md` as a `Finish:` line, in the same step; small work has no journal.
After a break, skip every step that already has its `Finish:` line. The base branch is in
the plan's header; for small work, in the `work.md` file of its working folder.
</when>

<check_the_state>
In the work's copy, check that it is on its branch and that `git status` is clean, apart
from the plugin's working folder, the spec and the plan. A detached HEAD, a rebase left
half done, or code changes nobody committed: tell the user what you see and ask. Do not
guess which state was meant.
</check_the_state>

<parallel_copies>
The journal's `Group copy` lines name the copies of parallel tasks and of block simplifiers.
Remove each such copy whose commits are in the feature branch: `git cherry <feature branch>
<task branch>` shows no line that starts with `+`. For a task redone in the feature's copy
after a conflict, its `Group moved` line is the check instead. Remove each copy and its
branch as the rules for working copies say for a task's copy. Do this before the fold:
after the fold, the folded commits no longer match the task branches.
</parallel_copies>

<fold_the_fixups>
Fix commits (`fixup! ...`) are folded into the commits they fix, so that each task ends as
one clean commit. Fold only while the branch has never been pushed (`git ls-remote --heads
origin <branch>` prints nothing): after a push, folding would need a force push, and review
fixes go on top as new commits.
1. Note the current commit: `git rev-parse HEAD`.
2. Find where the branch left its base: `git merge-base HEAD origin/<base branch>`. Fold
   from there, not from the base branch's tip: from the tip, the fold would also move the
   branch onto newer base code and change it.
3. `git rebase --autosquash <that commit>`. Since git 2.44 this folds the fixups without
   `-i` and opens no editor.
4. If the rebase stops, because of a conflict or because fixups undo their commit completely,
   run `git rebase --abort`: the branch is back as it was. Leave its commits unfolded, write
   `Finish: fixups not folded, <why>` instead of the line below, and tell the user, with the
   commits involved.
5. `git diff <noted commit> HEAD` must be empty: the fold changed history, not code, so the
   final run still holds. If it is not empty, show the user the difference and run all
   checks again.
Write `Finish: fixups folded, <old commit> -> <new commit>`.
</fold_the_fixups>

<ask_the_user>
Ask the user one question: push the branch and open a pull request, or keep it as it is.
Wait for the answer; this decision is theirs. Do not offer to merge into the base branch
yourself, and do not offer to throw the work away.
</ask_the_user>

<push_and_pull_request>
1. Push the live branch: `git push -u origin HEAD`. If the push is refused, do not force
   it: find out why, such as new commits on the server, and tell the user.
2. Check whether the branch already has a pull request, with the code host's tool. If it
   has one, send its link and stop. If the check fails, tell the user: an unknown answer is
   not "no pull request".
3. Open the pull request against the base branch with the code host's own tool (GitHub,
   Bitbucket), using the repository's template if it has one. The description is for
   colleagues: what changed, why, and the ticket, short and factual, by the project's and
   the user's rules for text to colleagues. The final report stays in the chat: it holds
   the journal's decisions, and the journal is working notes.
4. Read the pull request back and check that its title and description are there. Then send
   the user the link.
Write `Finish: pushed <commit>, pull request <link>`.

If the user keeps the branch, tell them the branch name and the copy's path, and write
`Finish: kept by user`.

The copy, its branch, the plugin's working folder, the spec and the plan stay until the
merge: review comments are fixed in the copy, and the journal holds the user's decisions.
</push_and_pull_request>

<after_the_merge>
This runs when the user says the pull request is merged, or when you continue work whose
pull request turns out to be merged.
1. Confirm the merge with the code host's tool. If it cannot tell, compare the content:
   run `git fetch origin`, then `git merge-tree --write-tree origin/<base branch> <branch>`.
   If it prints the same tree as `git rev-parse origin/<base branch>^{tree}`, everything
   reached the base, after a squash merge too. If not, stop and show the user.
2. First, while you are still inside the work's copy, remove every copy that a `Group copy`
   line names and that is still left, with its branch, as the rules for working copies say
   for a task's copy. Then remove the work's copy by the rules for working copies. The
   plugin's working folder, the spec and the plan go with it: they are working notes for
   this work only.
3. Delete the local branch with `git branch -D`. A merged branch is safe to delete; `-D` is
   needed because after a squash merge git does not see the commits as merged. Leave the
   branch on the server to the code host or the user.
No question to the user is needed for this cleanup, except what the rules for working
copies send to them.
</after_the_merge>

<throwing_work_away>
Only when the user asks to throw the work away, list what will be lost: the branch, its
commits, whether they were pushed, and the copy. Wait for the user's clear yes to that
list. Then remove the copy by the rules for working copies, and delete the branch with
`git branch -D`.
</throwing_work_away>
