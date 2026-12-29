# Finish

Part of the executing-the-plan skill. Its rules bind like the skill itself.

<finish>
Start only when no test waits for a fix or for the user's answer any more (see findings in the
main file). In the final run every failure counts.
1. Start the comment agent for the language of the branch's files, with the commit the
   feature started from, the spec, the decisions file, the plan, the `seen` lines and its
   result file. Write `Finish: comments done`.
2. Run all project checks on the final code: tests, type checker, linter. One failure goes
   to a new implementer and the reviewer checks the fix; several failing tests go first to a
   research agent, as the main file says. Run again. Write the `Finish: final run` line.
3. Write the report for the user. Build it from the journal and from the reports, reviews
   and QA files in the working folder, not from memory. It lists facts and does not rank
   them. Each line names
   the place in the code in words, or the file if the branch changed it:
   - the user's decisions: every `Owner said` line;
   - decisions made without the user: every `Ruling`, `Local plan change`, `Plan change
     decided` by an agent, and implementer line from the journal;
   - what the simplifier removed, and the old dead code and old problems that the plan check
     and the simplifier found outside the feature;
   - speed-ups that the plan's simplicity check or the simplifier rejected, each with what
     saying no costs and who pays it;
   - bugs QA found, old bugs this branch did not bring listed apart;
   - bugs in old code that reviewers or implementers found outside the task;
   - names the comment agent suggests changing, and plan claims it found the code does
     not hold;
   - QA's "Spec does not say" items and what the user chose for each;
   - the final run with numbers, such as "412 tests passed, type checker clean, linter
     clean";
   - last: everything any agent could not check, and why, and risks the user should know.
   Send it and write `Finish: report sent`.
4. Use the finishing-a-branch skill. When it ends, write `Finish: finishing skill done`.
</finish>
