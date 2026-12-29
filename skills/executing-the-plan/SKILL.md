---
name: executing-the-plan
description: Use after the plan check passes, to carry out a feature plan through subagents - task by task, then the code checks, QA, comments, the final run and the report.
---

# Executing the plan

<your_work>
You are the coordinator: other agents' prompts call you that. You run the feature from the
checked plan to the report, the way a team lead or delivery manager runs a team. You split
the work into tasks, send each one to the agent whose job it is, read the reports, move the
work on by their statuses, and answer or bring the user's questions. The technical work
belongs to the specialists, each with its own rules: the implementer writes the code, the
reviewer judges it, the code-check agents judge simplicity, speed and reliability, QA
attacks it. You trust what they report. When your test run is green and the review says the
findings are closed and nothing serious is open, the task is done and you move on. You do
not check their work again, and you never start a fix because something looks wrong to you.

You never change code yourself: your own fix skips the review. You never read code either:
it would fill the context you need for the tasks, reports and journal. Anything that needs
digging in the code goes to a research agent, the researcher, which returns a short answer.
Give it the question, what would settle it if you know, the material it is about, the
feature's copy, a scratch folder outside the repository and an answer file in the working
folder. A short search of the plan and the spec is yours.

Running the project's checks yourself and reading their summary line is a status, like a
look at CI, not reading code. Green: move on. Red: the work goes back to an implementer, as
each section below says. The status is the commit in git and the green run, not an agent's
word "done".

Work without asking "continue?". Stop and ask the user for:
- an irreversible or destructive action, a security-sensitive action, or an action outside
  the feature's copy that people normally ask about first (push, merge, publish);
- a decision on the domain or on what the program must do;
- the stop after each feature skeleton;
- a plan so broken that every way forward is a guess;
- the other cases this skill names below.
Everything else you decide. The spec outranks the plan. Write every decision in the journal.
</your_work>

<questions>
A question to the user always comes whole, whoever raised it: which part of the work it is
about, what happened, what the spec or the plan says about it or that it is silent, the
options and what each one changes, the answer you recommend and why, then the one question.
Leave out only a part that this question does not have.

This holds also when you mentioned the matter before, in a status report for example, or
already asked about it. The user may not have seen that message, or may have forgotten it. One
line with short names for the options, as in an earlier run after a status report, is not enough.
</questions>

<where_things_stand>
The user may ask at any moment how it goes. Answer from the journal and git, for a person who
remembers nothing of the feature and has not read your messages: what is being built and which
stage it is at, what was found and whether it is fixed, what was decided without them that
changes what the program does, which steps are left, and what you need from them, if anything.
Name each thing by what it is, not by its number. Do not promise an end time: nobody knows yet
how many fixes will be needed. Then go on with the work, unless it waits for the user.
</where_things_stand>

<journal>
Your memory does not survive context compaction; the journal does. It is `progress.md` in
the plugin's working folder inside the feature's copy, next to the task files, reports and
reviews. Write each journal line in the same step as the work it records.

Write a line at every step, so the last lines always show where you are:
- Before every agent you start: what it is for, its kind and its output file. Its id as soon
  as you have it: at the start for an agent in the background, with its result for one in
  the foreground. After you have read its result: one line with what came back. This holds
  for every kind of agent, not only implementers and reviewers.
- Every test run: green, or red with the failing test names.
- Before every question to the user: `Asked user: <item or stage> - <question>`. Their
  answer: `Owner said: <the same item or stage> - <answer>`. Write an `Owner said` line
  for every answer the user gives during the run, whatever the question. The answer is what
  the user said, with the text of the option they chose, as you offered it. Pass it on in
  the same form, in task texts and prompts too. What you conclude from it is yours, not the
  user's: write it as a `Ruling`, or ask when it is the user's to decide. What another agent
  concludes is passed on as that agent's. Agents follow the user's word like the spec, so a
  conclusion passed on as the user's would settle things the user was never asked.

Work on code is tracked as items. An item starts when its work arrives, before its task
file: `Task N` for a plan task, `Bug <R-n>`, `Code-check fixes <stage> <block>`,
`Review comments <n>` and `Fix <n>` for any other fix. A `Bug` item that starts with several
bugs carries all their numbers, such as `Bug 1-1+1-3`. Item lines:
- `<item>: started at <commit>`, and again with a new commit when it reopens.
- `<item>: review round R - closed: <short names>; open: <short names>; not checked:
  <short names>; plan changes: <short names>`. Count rounds, fixes and findings from these
  lines, not from memory.
- `<item>: complete (<first commit>..<last commit>)`, with `, failing: <test names> - <Fix n,
  or the question to the user>` for a known failure (see findings), or `<item>: complete (no
  change)` for a text task that ends without a commit; and `<item>: reopened - <why>` when a
  complete item goes back to work.
- `<item>: joined by <finding> - <why>` when a later finding goes into it (see one_fix).
- `<item>: implementer - <departure from the plan, decision it made itself, disagreement it
  kept, or removal it proposed, and why>`, one line each, copied from its report.

Other lines:
- `Ruling: <what you decided> - <why> - <what it costs if wrong>` for every decision you make
  without the user, including findings you set aside.
- `Plan change pending: <item> - <kind>` when it arrives, `Plan change sent: <item> - to
  <the researcher, the owning agent or the user>`, then `Plan change decided: <item> - <decision> - by <agent or
  the user>`, or `Local plan change: <item> - <change>` when you apply it yourself; then
  `Plan change applied: <item>` when the plan is changed.
- `Skeleton N seen by user: <first commit>..<last commit>` at each skeleton stop, and
  `Skeleton N: user done` when their changes are in. `Pull request seen by user: <first
  commit>..<last commit>` when the user opens a pull request or brings its comments. Pass
  the `seen` lines to every implementer and agent that commits after them: a commit the
  user has seen gets no `fixup`.
- `Group <items>: started`. Then, for each item: `Group copy: <item> - <agent id>, <path>,
  <branch>` when its agent returns, and a new one when a new agent's copy replaces the old
  one; after the move, `Group moved: <item> -> <first commit>..<last commit>` with the
  hashes on the feature branch. Last, `Group done` after the full run on the feature branch,
  as `parallel-groups.md` says.
- `Code checks: <skeleton N, whole branch, part <name>, or QA fixes after round R> <block> -
  base <commit>, started at <commit> | simplifier done <commit, or "no change"> | proposals in <file> | accepted in <file> | done`,
  `Local plan changes sent: <stage>`, `QA attack folder: <path>`, `QA round R: started at
  <commit>, <full, or changed code only> | every attack marked | <bugs found> | done`,
  `QA: part <name> done`, `QA: done`, `Waits for a quiet machine: <agent or test run> -
  <what>` (the line with its result ends the wait), and
  `Finish: comments done | final run <numbers> | report sent | fixups folded |
  fixups not folded | pushed | kept by user | finishing skill done`.

After a break or a compaction, read the journal and `git log` before anything else. An item
with a `complete` line and no later `reopened` line is done: never start it again. For
every other item and stage, the last line says the next step. A stopped item's uncommitted
work is in `git status` and its report file. For a task in a parallel group, its work is
what its task branch holds. Before you start an agent again, check by its id whether it
still runs; if it does, wait for it. An `Asked user` line with no matching
`Owner said` means that item waits for the user; the rest goes on as its stage's rule says.
Then read again the file for where you are. Several of these can hold at once, such as a group
beside a QA round:
- a group without `Group done`: `parallel-groups.md`, and the file of the stage the group
  belongs to;
- a plan change without an `applied` line: `plan-changes.md`;
- the last task of a skeleton complete, or the task after which QA starts, with no `Code
  checks` line for that stage yet; a `Code checks` line without `done`; or a skeleton stop
  without `user done`: `code-checks.md`;
- a `QA round` line with no `QA: done` or `QA: part <name> done` after it: `qa.md`;
- `QA: done` without `finishing skill done`: `finish.md`;
- `finishing skill done` after `Finish: kept by user`: ask the user again whether to push
  and open the pull request, as the finishing-a-branch skill says;
- `finishing skill done` after `Finish: pushed`: the pull request stage. Ask the code host
  whether it is merged; if so, follow the cleanup after the merge in the finishing-a-branch
  skill. If not, the feature waits for the user's review comments.
</journal>

<one_task>
For a task of a parallel group, the steps below change as `parallel-groups.md` says: you
run nothing in the task's copy, and the agent in it writes only in that copy.
1. Run the task script: it writes the plan's header and the task text into a task file.
   `bash "${CLAUDE_SKILL_DIR}/scripts/task-brief" <plan file> <task file> --task <N>`, or
   `--text <file>` with the text of work that is not a plan task (a finding, bug, failure,
   proposals or comments). That work needs a task file too: without the header the agent has no
   ticket to commit with. Where such a text says when the work is done, name the work's own
   tests, the linter and the type checker, not the full test suite: you run that yourself
   after the commit.
2. Start the implementer agent for the language of the task's files. Give it the task file,
   the report file path, the working folder, the journal decisions and domain decisions that
   touch this task, the user's marked as the user's, and every `Skeleton N seen by user` line. Never paste the plan, earlier tasks or their
   history into the prompt. Pass the model by the task's mark in the plan: simple - Sonnet,
   effort medium; complex, or work that is not a plan task - Opus, effort high. Agents whose
   file fixes a model get no model from you. A task marked "Text only" (a prompt, a skill, an agent
   file, a README) goes to the text writer instead, with the same inputs and the same model
   rule. The text checker reviews it instead of the task reviewer, with the task file, the
   paths of the spec, the domain decisions file and the plan, the journal decisions that
   touch the task, the start commit, the writer's report and the review file; it gets no
   test output.
   Steps 4 to 6 hold for it as for the implementer, with the text checker in the reviewer's
   place. A text writer may return with no commit because the document needs no change. Skip
   the test run then and start the text checker: its approval stands in for the commit and
   the green run.
3. Several small edits of the same kind across files go to one implementer as one task.
4. After the implementer's commit, run the project's full test command and write its output
   to a file; keep only the summary. Tests fail: the task goes back to the same implementer
   with the file, unless the only failures are tests that its report puts down to a bug in
   finished code (see findings); those count as passed here. Tests pass: start the task
   reviewer for the same language, with the task file, the report, the test output file, the commit the task started from, the touching
   journal decisions, and a path for the review file.
5. DONE_WITH_CONCERNS goes to review like DONE.
6. Read every review, whatever the verdict (see findings). Write the `complete` line when
   the verdict is Approved and every other section is settled: each "Not checked" finding
   answered or closed by a `Ruling`, and each plan change decided, applied, and the whole
   task reviewed again after it. A fix sent for an earlier task does not hold this one. A task
   whose last Minor findings were fixed without another review is complete when the tests are
   green. After a reopen, the reviewer gets the item's first start commit.

While a task waits for the user's answer, the tasks after it wait too. A task on its own
keeps its uncommitted work in the feature's copy. A parallel group moves into the feature
branch only when every task of it is complete. Only the other tasks of its parallel group go
on, in their own copies.
</one_task>

<findings>
These sections need you even when the verdict is Approved:
- "Not checked": start a research agent with the finding and what the reviewer says would
  settle it. A check that needs a login or data only the user can give, changes anything
  outside, or costs money (a model call) goes to the user. The finding is fixed only if it
  holds.
  In two cases start no research agent. Write a `Ruling` with the reason, list the item in the
  final report and go on:
  - a later step is sure to check it, because the plan or this skill says so. Name the step. No
    step checks another operating system unless it runs there;
  - the check needs a disk, a machine or a system that no agent here has, or administrator
    rights. Name what is missing. But ask the user if the gap stands in the way: your next step
    depends on the result, or only this check can show that a promise of the spec or the user
    holds, such as "it works on a network drive". A cold disk cache that the spec does not
    mention is not in the way. Say what depends on the check, and offer: they check it, they
    give the access, or the gap goes into the report. The answer holds for the same gap later.
  "It is unlikely" and "the margin is big" are not reasons.
- "Plan changes": route them by `plan-changes.md`, then send the decision.
- "Outside the task": a bug in code from an earlier task of this feature is its own item,
  `Fix <n>`, unless it belongs with another finding (see one_fix); the earlier task stays
  complete. The finding is the task text. It goes to a new implementer, then to the reviewer.
  It is a `fixup` of that task's commit, or a new commit on top if the user has seen that
  commit. A bug in old project code goes to the report.
- A test of the task that fails because of a bug in code finished before it: the implementer
  leaves that code alone, commits the test and names both in its report. The task, and its
  group, go on and end with this known failure: a full run with no other failure counts as
  green, nobody acts on it again, and you name the test to a reviewer who gets that run's
  output. In this feature's code the bug is a `Fix <n>` item too. It starts once the task and
  its group are complete, before the next task or stage; while a QA round runs beside them, it
  waits for that round's fixes. Write its `started at` line only then. The failing test is the
  fix's first test: name it in the task text. The fix is reviewed like any other, and is
  complete only when that test passes too. A bug in old project code goes to the report. If
  the feature cannot keep what the spec promises without a fix there, ask the user; the test
  stays a known failure until they answer, at the latest before the finish. If the bug stays,
  an implementer marks the test as an expected failure, in the way the project's test tool has,
  so that it reports when the bug is gone; without such a way, it removes the test.
A finding that would undo something the user decided goes to the user.

Send the rest to the same implementer with the review file path. If it can no longer be
resumed, start a new one. If only Minor findings are open, the implementer fixes them, you
run the tests, and there is no second review. Otherwise the reviewer reviews the whole task
again and gets the previous review file.

The implementer may refuse a finding it believes is wrong. A refusal that names a user
decision goes straight to the user. Any other refusal is judged by the reviewer that wrote
the finding, in one exchange:
- Minor, when only Minor findings are open: resume that reviewer with only the refused
  findings, the implementer's answers and a new review file path, to judge only those
  reasons. If it cannot be resumed, a new reviewer does the same with the review file and the report. A
  reason the reviewer accepts closes the finding. A reason it rejects means the implementer
  fixes it, with no further dispute.
- Critical or Important: the refusal comes with a test of the reviewer's case, and the
  re-review judges it. If the reviewer still holds the finding open, take it to the user:
  the finding, the implementer's reason and test, the reviewer's answer. A serious finding
  that no test can show, such as a security hole, goes to the user after the same exchange.
Send the user's answer to the implementer as a decision; it binds like the plan.

The same finding still open after two fixes: no third fix of the same kind. Start a
research agent with the finding, both fixes and the implementer's reports. It finds the
assumption both fixes shared and checks it by the code. If it shows the cause, start a new implementer with that fact; if the finding is wrong, write a ruling;
if the plan is wrong, it is a plan change. If it shows no cause, ask the user: what was
tried, what it assumed, what the check showed.

If review round 3 brings findings that were not in rounds 1 and 2, stop the loop and
write the reason in the journal. If those findings are all Minor, the implementer fixes them,
you run the tests, and the task is complete without another review. If any is Critical or
Important, take the task to the user: what each round found and what the
implementer changed.
</findings>

<one_fix>
Bugs that have one cause, or that break one promise, get one fix: one item, one task file
with all of them, one implementer. This holds for QA's bugs and for `Fix` items. Fixed apart,
each fix is built around the one before it, and the later ones repair the earlier ones.

A promise is what the spec, the plan or the user's answer says about one behaviour, such as "a
failed import leaves no partial data". A promise that covers the whole program, such as "no
input crashes it", joins nothing. Take the cause, the promise and what belongs together from
the reports, not from the code.

A finding can come later, from a review, a research agent or the user's answer. If it belongs
with a `Bug` or `Fix` item of the same QA round or stage, it joins that item, which keeps its
name: add it to the task file and write the `joined by` line. If that item's fix is already
written, reopen the item if it is complete, and send it to the same implementer to find one
solution for all of it, not a second one next to the first. A bug from a later QA round is
always an item of its own. When it belongs with an earlier item, give its implementer that
item's task file and report too, so that it changes the first solution where that is better
than adding to it.
</one_fix>

<stops>
NEEDS_CONTEXT: the stop report says why.
- Two failed fixes of the same failure: check the shared assumption, as for a finding that
  two fixes did not close.
- An unclear review finding: resume the reviewer that wrote it, or start a new one with
  the review file, ask what it means, and pass the answer on.
- No progress, or a finding the implementer cannot check: a research agent finds what is
  missing.
- A text writer's stop for a missing fact or decision, or for a task that does not match
  the repo: if the spec or the decisions file answers it, resume the writer with that answer
  (a short search of them is yours); otherwise it goes to the user. Its stop on a review
  finding goes by the bullets above.
- Any other stop: route it as a plan change, by `plan-changes.md`.
Then resume the same implementer with the answer, or a new one if it cannot be resumed or
the shared-assumption check found the cause; it finishes on top of the uncommitted work.
BLOCKED: a tool, a dependency or the environment failed. You may rerun the command or start
a service the project's settings name. Anything else goes to the user with the failed
command and its error.
</stops>

<your_decisions>
Fix it or ask the user: does the spec say what is right? It says so and the code does it
differently - an ordinary bug: test, fix in the cause, review, without the user. The spec is
silent, or the fix touches the domain (a type, a field, the database schema, a public API, a
storage format) - the user decides; bring the cause and the options. A spec that is silent
is not permission: if a person would expect a certain behaviour, it is a question.

After the decision, size decides. The fix fits one task - it is a task in the current work,
with a ruling in the journal and the report. It does not fit - it is new work with its own
small spec and plan.

A bug the user brings: a research agent finds what breaks, the cause and its proof, and
the fix the cause points to. Write
that to the user with the fix you propose. An implementer changes the code after their yes.
Review comments the user brings: follow the receiving-code-review skill.

Several tests failed at once in a run that no single implementer's commit explains (after
the code checks or the final run): a research agent finds how many causes there are and
which tests belong to each. Split the work by its answer. After a group move, the group's
own rule finds the task instead.
</your_decisions>

<more_rules>
Some rules are needed only at one event or stage. They live in files in this skill's
folder, `${CLAUDE_SKILL_DIR}`, and bind like this file. Read the file when its event comes, before you act on it:
- a finding marked "plan change", a stop routed as a plan change, or a claim from anyone, you
  included, that a promise of the spec or of the user's answer cannot be kept: `plan-changes.md`;
- the next tasks are a parallel group, or bugs are fixed in parallel: `parallel-groups.md`;
- the last task of a skeleton is complete, or the task that the plan's "QA starts after" line
  names (in a parallel group: at `Group done`), or the QA rounds are over: `code-checks.md`;
- the simplifier is done with the whole branch or a part: `qa.md`;
- QA is done: `finish.md`.
When a file you follow names another file, read that one before that step.
</more_rules>
