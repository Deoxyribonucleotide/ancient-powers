# Code checks

Part of the executing-the-plan skill. Its rules bind like the skill itself.

<code_checks>
The plan marks the blocks of the feature and the tasks of each skeleton. The code checks run
after each skeleton on that skeleton's code, on the whole branch as soon as the program is
written, and on all the QA fixes together, with the code tasks that ran beside QA, when
`qa.md` says that the QA rounds are over. The program is written when the task that the plan's
"QA starts after" line names is complete; without that line, it is the plan's last task. If
every task up to there is skeleton, the checks after them are the whole-branch checks. A plan
for a large feature has such a line for each part. What this file says of the whole branch
then holds for each part in turn, but the seams mode runs only on the last one.

Write the `Code checks ... started` line first. Before they start, send every local plan
change not sent yet to its owning agent: functions, types and signatures go to the code-check
agents with the code; names go to the naming agent in one call. Write `Local plan changes
sent: <stage>`.

Two commits mark each stage. The base is where the stage's code begins: for a skeleton, the
commit before its first task; for the QA fixes, the start commit of the first QA round whose
fixes, or tasks beside it, no code check has seen. For the whole branch, the base is the end
of the last skeleton: the last commit in that skeleton's `Skeleton N seen by user` line. So
skeleton code that nobody changed after its own checks is not checked twice. Later changes to
skeleton files, the user's included, are still in the diff. When the whole program is
skeleton, or the plan has no skeleton, the base is the commit the feature started from. For a
later part, it is the commit the part's first task started from. The start is the tip of the
branch when the checks begin. Write both in the `Code checks` line.

The code-check agents are the simplifier, the performance check and the reliability check
for the language of the block's files. Give each of them the spec, the decisions file, the
plan, the stage and the block (its tasks and files, or the QA fixes with their commits,
because other work can lie in the same diff), the base commit, and a new result file in the
working folder for each stage, block and mode. An existing result file goes only to the same
run started again after a break. The performance check also gets the paths of the files that
hold what was settled before it: the plan check's performance file and simplicity verdicts
file, the result files of earlier code checks, and the transcripts listed in `work.md`. The
simplifier also gets the `seen` lines. The simplifier and the reliability check also get the
`Local plan change` lines not sent yet, marked as changes made without the plan check.

Order for one block:
1. The simplifier, in the block mode, or in the fixes mode on the QA fixes. It changes
   the code itself and commits it as its own file says.
2. The performance and reliability checks at the same time, with the simplifier's result
   file. They only propose, each into its own file. On the whole branch, a QA round starts
   with them: read first_round in `qa.md` before you start them. Before step 3,
   handle each "Not checked" item in their results as findings in the main file says, but
   start no fix: write the outcome under the item. An item that holds counts as a proposal.
3. Questions in the "For the user" section of any of these results go to the user, with an
   `Asked user` line. The agent that asked is resumed with the answer: the simplifier makes
   and commits the change it now chooses, or writes "No change"; a performance or
   reliability check writes the proposal it now makes, or "No change".
4. If there are proposals, the simplifier in the proposals mode, with both proposal files
   and its own result file from step 1. It settles each proposal by the dispute rules, says
   which rule decided it, and writes the accepted ones to a file.
Write each step in the `Code checks` line. On the whole branch, stop here until first_round
says that the fixes start.

A case the rules send to the user or do not settle goes to the user: the two sides and the
cost of each. Write the user's choice under the case in the accepted file, with the `Owner
said` line; the chosen side's text goes into the task file like an accepted proposal. Each
name the naming agent changes in the call before the checks, and each decided change from
the simplifier's "Plan changes", goes into that stage's `Code-check fixes` task file for its
block, or into a `Fix <n>` item if there are no accepted proposals.

The simplifier's "Plan changes" go by `plan-changes.md`. An accepted proposal that changes
what the plan sets was already decided by the proposals pass: change the plan by step 3 of
`plan-changes.md` and write the `Plan change applied` line.

On a skeleton, or a feature of one block, one agent per topic reads all the code. With
several blocks, each topic checks each block with its own agent, and blocks run at the same
time.

When several blocks are checked at the same time, each block's simplifier works in its own
copy, started as `parallel-groups.md` says. The commits of all of them move to the feature
branch before any performance or reliability check starts, so that these checks and QA see
one commit. When it returns, write a `Group copy`
line for it, with the block as the item. Its result file comes back the way
`parallel-groups.md` says a task's report does. Block simplifiers get no other `Group`
lines: the `Code checks` line holds their steps.

If the simplifier changed nothing, its copy is gone: write no `Group copy` line, and go on
as `parallel-groups.md` says for an agent that found nothing to change. Otherwise, later
steps for that block resume the same simplifier. It is still in its copy, and what it
commits or writes there comes back the same way as before. So keep the copy until the
block's last step that resumes the simplifier is done, which is usually the proposals pass.
Then check that its commits are in the feature branch, the same check as for a task's copy,
and remove the copy as the rules for working copies say for a task's copy. If the block's
change was redone after a conflict, its old commits were replaced, and `git cherry` never
clears them. In that case, remove the copy once the new simplifier's change is committed in
the feature's copy.

A conflict is handled as `parallel-groups.md` says for a task: a new simplifier, without
isolation, redoes that block's change in the feature's copy, with the old simplifier's
result file.

After a break, when several blocks were checked at the same time, a block whose simplifier
has no `Group copy` line may still have a copy. `parallel-groups.md` says when and how to
look for a task's copy; do the same here, by the block's files instead of the task's. If you
find it, write its `Group copy` line and go on from its commits. A new simplifier does the
steps left for that block, started as `parallel-groups.md` says for an agent that can no
longer be resumed.

Accepted proposals become a task file, made by the task script, except one that joins a bug of
QA (see first_round in `qa.md`). The task file sets the test mode of each proposal: one that
changes what the program does, such as a new guard on a failure, is test first, with the
proposal's case as the first test; one that keeps the behaviour, such as a faster call, has no
test of its own, and the existing tests are its proof. The task file goes to one new
implementer for the pass, or one per block, one after another on the feature branch. On the
whole branch, after every block's accepted proposals are in, the simplifier in the seams mode
looks at the whole branch for things solved twice. Its base is the commit the feature started
from. A bug it reports becomes a `Fix <n>` item when the spec says which side is right;
otherwise it goes to the user, like a QA bug where the spec does not say what is right.

Then run the tests once after all changes. One failing test goes to a new implementer;
several go first to a research agent, as the main file says. The task reviewer checks all
the changes, with that task file, the simplifier's reports, the implementer's report, the
test output file, and the start commit from the `Code checks` line. Tell it the
simplifier's changes count as asked for: judge them only for broken behaviour. Tell it also
which commits in that diff belong to tasks that ran beside QA: they have had their review.

With no accepted proposals, or when all of them joined bugs, the simplifier's commits are the
`Code-check fixes` item: the task script makes its file from the simplifier's reports; run the
tests, and the reviewer checks them the same way. If the simplifier made no commits either,
this item is not needed. When the review of the changes is closed and the tests are green, or
there was nothing to review, write `Code checks ... done`.

After a skeleton's checks, stop and show the user that skeleton, unless they were the
whole-branch checks. Write the `Skeleton N seen by user` and `Asked user` lines. Their changes to
it go as new commits on top, handled like review comments the user brings (the
receiving-code-review skill), but without the comment agent and the full project checks:
those come at the finish. When their changes are in, write `Skeleton N: user done`; the next
task starts after it.
</code_checks>
