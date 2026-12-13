# QA

Part of the executing-the-plan skill. Its rules bind like the skill itself.

<qa>
After the code checks on the whole branch, make an attack folder outside the repository and
write `QA attack folder: <path>`. It stays the same in every round; after a break take it
from that line.

For each round, write `QA round R: started at <commit>` with the branch tip, then start the
QA agent for the language of the feature's files. Give it the
spec, the decisions file, the plan, the commit the feature started from, the round number,
the attack folder and a new result file in the working folder. From round 2 on, add the
previous round's result file, the commit the previous round started from, from its `QA round` line, and the `Owner
said` lines on QA items. Read the project's settings: if they allow a live service, tell
QA so; if they ask for permission per run, ask the user before each round and write the
`Asked user` line.

QA BLOCKED is handled like an implementer's BLOCKED, by the main file. Otherwise write
`QA round R: <bugs found>` from its report, and route its findings:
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
  why; then the one question. The other bugs do not wait for these items. The fix made
  after the user's answer is a `Bug <R-n>` item of the round in progress when the answer
  comes. If QA would end without it, the fix gets its code checks and QA runs one more
  round.
- A previous bug that QA reports as not fixed reopens its item and goes back to an
  implementer, with QA's reason.
- Every other bug is a `Bug <R-n>` item, with QA's number, such as `Bug 2-1`: the task script makes its file from the
  bug's report, with the near-miss inputs, and an implementer fixes it test first. The
  reviewer checks code and test. Bugs whose reports name different files may be fixed at
  the same time, each in its own copy, by `parallel-groups.md`; the others one by one.

After the round's fixes, run the code checks on the fixes only, by `code-checks.md`, block
by block if they touch several blocks. Write `QA round R: done`. If the round found a bug,
start round R+1: QA runs all its attacks again and writes new ones only for what changed.
QA ends when a round finds no new bug, every previous bug is fixed, and no item sent to the
user is still open: write `QA: done` and delete the attack folder; this deletion needs no question to the user. After three rounds with
bugs still found, bring the user what is left and follow their answer.
</qa>
