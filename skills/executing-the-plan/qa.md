# QA

Part of the executing-the-plan skill. Its rules bind like the skill itself.

<first_round>
The first round on a finished program, or on a finished part of it, runs beside the code
checks and the tasks that are left. What they all find is then fixed together, once.

1. When the simplifier's commits on the whole branch are in the feature branch, run the full
   tests. Red: the simplifier whose change broke them repairs it, and you run them again.
   Green, or no commit from the simplifier: start all of these in one message. Tell them, and
   every agent you start before the fixes, that other agents run programs at the same time:
   - the QA round (see qa below), in the background, because you go on with other work while it
     runs. Give it also the commit to attack, the one in its `QA round` line, for a copy of its
     own, and the paths of the result files that the two checks will write: it reads them before
     its large attacks;
   - the performance and reliability checks, step 2 of `code-checks.md`;
   - the tasks that the plan runs beside QA, if there are any, by `parallel-groups.md`. Each
     works in a copy of its own, a single task too, so that the program in the feature's copy
     stays as it is. Tasks that the plan runs one after another are groups one after another.
2. Carry on with the tasks, and with the code checks up to the settled proposals. Nobody
   changes the program's code until the fixes start: the simplifier gets an answer to its
   question only then, and every fix waits too.
3. What an agent says still needs a quiet machine waits until nothing heavy runs any more. Then
   resume these agents one at a time. A test that goes over a time limit in your own run while
   QA works is run again then too, before anyone acts on it. While a check still has to measure,
   the settling of the proposals waits for it, so that there is one pass.
4. The fixes start when the round is back with every attack marked, the proposals are settled,
   the groups are done and nothing waits for a quiet machine any more. If QA is BLOCKED, only
   the fixes wait for it. First finish the code checks: the simplifier's change after an
   answer, then the accepted proposals, to their `done` line. Then come the bugs of the round
   and the open `Fix` items.

The checks and QA can find the same thing. An accepted proposal that belongs with a bug, by
one_fix in the main file, joins the bug's item: put its text into the task file and write the
`joined by` line. The code checks do not wait for it. The solution has to cover both, so the
proposal's own text is advice there, not an order. A bug stands also when the simplifier
rejected a proposal about it, because QA showed it in a real run. When a check and QA ask the
user the same, ask once.
</first_round>

<qa>
Before the first round, make an attack folder outside the repository and write `QA attack
folder: <path>`. It stays the same in every round; after a break take it from that line.

For each round, write `QA round R: started at <commit>` with the branch tip and what the
round covers, then start the QA agent for the language of the feature's files. Give it the
spec, the decisions file, the plan, the commit the feature started from, the round number,
the attack folder and a new result file in the working folder. From round 2 on, add the
previous round's result file, the commit the previous round started from, from its `QA round`
line, the `Owner said` lines on QA items, and each QA item the user has not answered yet, as
its result file gives it. Read the project's settings: if they allow a live service, tell QA
so; if they ask for permission per run, ask the user before each round and write the
`Asked user` line.

QA BLOCKED is handled like an implementer's BLOCKED, by the main file. When QA has to go on
and can no longer be resumed, start a new one for the same round with the same inputs: it goes
on from the marks and the result file.

QA marks each attack in `attack-plan.md` in the attack folder. After its report, search that
file only for the lines with `Attack:`. Each needs a mark of this round, such as `| R2`,
or `| out`; in a round on changed code only, a mark of any round is enough. Resume the same QA
with the lines that have none, or wait with one that needs a quiet machine until there is one.
Finding no `Attack:` line at all does not mean that all is marked: the plan goes back to QA to
be written in that form. The round is not finished until every attack has its mark. You do not
judge the attacks. Then write `every attack marked`.

Write `QA round R: <bugs found>` from its report, with the numbers of its bugs and of its items for
the user, and route its findings:
- An old bug, one that fails the same way on the commit the feature started from, goes to
  the report and is not fixed here.
- An item about something the spec excludes, such as an input, an environment or another
  program that the spec says the feature does not handle: QA should not have brought it.
  Write a `Ruling` line with the spec line that excludes it. The item does not go to the
  user and is not fixed.
- A "Spec does not say" item, and any bug where the spec does not say what is right: a
  research agent finds the cause. Then these items go to the user one at a time, each in a
  message of its own, with an `Asked user` line. Write each message in the user's words, in
  this order: what the feature did and on which input; what the spec says, or that it is
  silent; the cause; the options and what each one changes; the answer you recommend and
  why; then the one question. Ask while the other bugs are being fixed, so that the fix for
  a quick answer lands in the same round. Neither the other bugs nor the next round wait for
  an answer. The fix made after the user's answer is a `Bug <R-n>` item of the latest round
  when the answer comes, or joins an item of that round (see one_fix in the main file).
- A previous bug that QA reports as not fixed reopens its item and goes back to an
  implementer, with QA's reason.
- Every other bug is a `Bug <R-n>` item, with QA's number, such as `Bug 2-1`. First put the
  bugs that belong together into one item, by one_fix in the main file. The task script makes
  an item's file from the reports of its bugs, with the near-miss inputs and how far each bug
  reaches, and an implementer fixes it test first. The reviewer checks code and test. Items
  that share no file in their reports may be fixed at the same time, each in its own copy, by
  `parallel-groups.md`; the others one by one.

When the round's fixes are in, write `QA round R: done`. An item whose fix has not started,
because the spec is silent and the user has not answered yet, does not hold the round. A fix
that has started does, also when it waits for an answer: its unfinished work is in the
feature's copy, and QA would attack it.

What comes next:
- The round led to the fix of a bug that QA found, or a mark of this round in the attack
  plan says `next round`: start a full round R+1. QA runs all its attacks again and writes new
  ones only for what changed.
- Otherwise, if the program's code, not only its tests, changed since the round started, as by
  an accepted proposal: start round R+1 and tell QA that it covers only the changed code.
  `git diff --stat <the round's start commit> HEAD` shows which files changed.
- Otherwise the rounds are over, once no bug is left to fix and no item for the user is still
  open, asked or not, the question about a known failure included. When only the user's answers are missing, wait for them. A part that is
  not the last does not wait, unless the next part builds on the open behaviour; a fix after a
  later answer then comes before the next task.

When the rounds are over, the fixes made since the first round started, the `Bug` and `Fix`
items, get their code checks, all of them together, by `code-checks.md`, block by block if
they touch several blocks. The code tasks that ran beside QA are one more block of these
checks, for the simplifier in the block mode: no code check has seen them yet. Skip what the
code checks have already seen, and all of it when nothing is left. If these checks changed the
program's code, a round on the changed code follows, as above. A bug found there goes the same
way as any other, and when the rounds are over again, the code checks look only at the fixes
made since the last checks.

QA ends when the rounds are over, the code checks have seen every fix and every code task that
ran beside QA, and QA has attacked what they changed in the program's code. Write `QA: done`, delete the attack folder and run
`git worktree prune`, which clears a copy that a broken-off round left there; this needs no
question to the user. When the plan has another part, write `QA: part <name> done` instead,
keep the folder and start the next part's first task. That part's first round has the next
number and is a full one: the new part is what changed.

After three rounds on the same program or part with bugs still found, bring the user what is
left and follow their answer. Tell them what still runs if QA ends there: the code checks that
are still due, and the QA round on what those change. Leave these out only if the user says
so. If that round finds a bug, fix it and ask the user again before any full round.
</qa>
