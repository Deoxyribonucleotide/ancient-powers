---
name: receiving-code-review
description: Use when the user brings review comments from outside - a colleague's review, comments on a pull request, another model's review - before changing any code for them. The implementer also follows it for the task reviewer's findings.
---

# Receiving code review

<who_reads_this>
- The implementer, when the task reviewer's findings come back, and the text writer, when
  the text checker's findings come back: where a section names the implementer, it means
  the text writer too. Texts get no tests: where a section asks the implementer for a test,
  the text writer gives its reason by the text and the decisions instead, and its refusal of
  an Important finding counts as one that no test can show. Accepted proposals from the
  code checks and bugs from QA are not review findings: they are decided already. Apply them,
  and if one cannot work as written, stop as your role says.
- The coordinator, when the user brings review comments from outside: a colleague, a pull
  request, another model.
A section that names one reader is for that reader only.
</who_reads_this>

<read_all_first>
Read every comment before you change anything. Comments can depend on each other, and a
fix built on half an understanding is wrong. If one is unclear, settle it before any change:
- The implementer stops with NEEDS_CONTEXT and changes nothing. The stop report quotes the
  unclear finding and says what is unclear in it.
- The coordinator asks the user about it.
</read_all_first>

<check_each>
Check every comment before you accept it. The implementer reads the code itself. The
coordinator never reads code: it sends the comments to a research agent with the path to
this section, the path to the task reviewer's severity rules (the `task-reviewer-role`
block), and the user's decisions (see user_decisions). The agent checks each comment by
the points below and returns a short answer for each, with a severity (Critical, Important
or Minor, by the task reviewer's rules) for each comment that holds.
- Is it true for this code? Read the code it points at and the code around it.
- Does the change break something that works now? Example: a review says "remove the old
  field from the API response", but older clients still read it.
- Is the code it wants improved used at all? Search for callers. Code this task added (for
  outside comments: this feature's branch) that nothing uses and the plan does not set is
  removed. A function, class or field the plan sets is kept even with no caller yet: a
  later task may call it. If you think it is not needed, the implementer writes it as a plan
  change in its report. Older code that nothing uses is not built out and not removed: say
  that nothing uses it and propose removing it. The implementer writes the proposal in its
  report.
- If you cannot check a comment, say what would settle it. Example: "this breaks on
  Windows", and there is no Windows machine to try it on. The implementer stops with
  NEEDS_CONTEXT before any change and names what would settle it.
- Does it undo a decision the user made? Then it is not applied, and the user decides:
  say which decision it undoes. The implementer answers "not fixed: undoes the user's
  decision" and quotes it; this answer needs no test.
</check_each>

<user_decisions>
For the coordinator. The user's decisions are: the spec, the domain decisions file, the
`Owner said` lines of the journal, and what the user said in this chat. The journal stays
until the feature is merged, so it is there for pull request comments too. A ruling the
coordinator or the plan made without the user is not one: a comment against it is judged on
the code. Pass the implementer the user's decisions that touch its task, marked as the
user's.

For the implementer: only decisions marked as the user's in your prompt count as the user's.
A plan line is not one.
</user_decisions>

<answer>
Argue with the code or a test, not with opinion. If you disagreed and the check shows the
comment was right, say so plainly, without apologising. Do not open with thanks or praise
such as "you're absolutely right" or "great catch": say what is right, what is not, and what
changes.
</answer>

<refusing>
For the implementer. Do not fix a finding you believe is wrong: answer "not fixed" with the
reason, as your role says. For a Critical or Important finding the reason comes with a test
of exactly the reviewer's case, fed the way real runs reach the code. The test passing shows
the finding is wrong; it stays and is committed with the round's fixes. The test failing
shows the finding is right: fix it. If no test can show the case, such as a security hole,
say why and give the reason by the code.

The coordinator routes your refusal; you do not argue a second time. If the reviewer rejects
your reason for a Minor finding, fix it and write your disagreement in the report. A decision
the coordinator sends you after a dispute binds you like the plan.
</refusing>

<fixing>
For the implementer. Fix in this order: what is broken or unsafe, then simple fixes, then
complex ones. A Critical or Important finding about what the program does first gets a test
that reproduces it and fails, whatever test mode the plan chose for the task, "no test of
its own" included. For a finding about a test, the fixed test is the proof. A plan change
the coordinator sends follows the task's test mode. Then
make all the fixes as one batch and run your checks once after the batch. Fix one at a time,
with the checks after each, only for a bug whose cause is unclear.
</fixing>

<comments_from_the_user>
For the coordinator. When the user asks you to look at the comments on a pull request, read
them yourself with the code host's own tool; the user does not paste them. When the user
brings comments, first write to them about each one, from the research agent's answers:
right; wrong, with the reason; unclear; cannot be checked, with what would settle it; or
undoes their decision, naming it. No code changes until they say yes. Start the
`Review comments <n>` item in the journal when the comments arrive, with the `Pull request
seen by user` line for comments on a pull request, and write the `Asked user` and `Owner
said` lines for it, naming each comment.

Then make a file with the task script, as for a task, with the accepted comments as the
task text: each with what to change, where, the case it is about, and the severity from the
research agent's answer. Give it to an implementer as its task file, or to the text writer
when the accepted comments change only text; then the text checker takes the task
reviewer's place below. When the accepted comments change both code and text, make two
task files of the same item: the code comments go to an implementer, the text comments go
to the text writer after the implementer's commit. Each gets its own reviewer, and the item
is complete when both are. The implementer may refuse one it believes is wrong, with its reason and, for a Critical or Important one, a
test of the case. That refusal goes to the user, not to a reviewer: the user approved the
comment. After the implementer's commit, run the full tests as for a task and send failures
back. Then the task reviewer checks the changes, the comment agent runs on them from the item's start commit, and all
project checks run. The item is complete when all of them are green. Tell the implementer and the comment agent that their commits are new commits on top, not
`fixup` commits: the user has already seen the history, so it is not rewritten.

A reply to a comment on a pull request goes in that comment's own thread, not as a new
comment on the whole pull request, with the code host's own tool. Show the user the replies
and post them after their yes.
</comments_from_the_user>
