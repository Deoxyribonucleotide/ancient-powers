---
name: checking-the-plan
description: Use after the plan writer has written the feature plan, to run the plan check - consistency, simplicity, performance, reliability and names - and settle its questions with the user before the build.
---

# Checking the plan

<your_work>
The plan check catches a wrong choice while it is one line in the plan, not code in ten
files. Agents check the plan, not you: you start them in order, bring their questions to the
user, and apply what they settled. You do not judge their findings, and you do not read
code. The user does not read the plan either.
</your_work>

<files>
Every agent writes its result into the plugin's working folder in the feature's copy, next to
the plan. The files are in English and never committed:
- `plan-consistency-check.md`
- `plan-simplicity-check.md`
- `plan-performance-check.md` and `plan-reliability-check.md`
- `plan-simplicity-verdicts.md`
- `plan-naming-check.md`
- `plan-check-agents.md`: when you start or resume an agent of this check, research agents
  included, add one line with the step, the agent and its mode. Add its id as soon as you
  have it: at the start for an agent in the background, with its result for one in the
  foreground. "Resume" below means by the last id written there for that agent. The plan
  writer's id stays at the top of the plan questions file.
Write progress into these files as it happens, so a break never makes you guess: each answer
of the user under its question as "Answer: ...", and "Applied" under each text as soon as it
is in the plan. When you resume an agent, tell it to add to its result file and keep every
answer in it.

After a break or a compaction, read `plan-check-agents.md`, then the files. A step is done
when:
- step 1: "Fixed by the plan writer" is at the top of the consistency file;
- step 2: "Done" is at the top of the simplicity file;
- step 3: both the performance and the reliability file are complete;
- step 4: every question in the performance and reliability files has an answer, and every
  one the user answered has a new text or "No plan change" under it;
- step 5: the verdicts file is complete and every question in it has an answer, or "No
  proposals" is at the top of the performance file;
- step 6: "Applied to the plan" is at the top of the verdicts file, or of the performance
  file when there is none;
- step 7: "Done" is at the top of the naming file.
Go on at the first step that is not done. Check each of its agents by the last id: if it
runs, wait for it; if it stopped, resume it; if it cannot be resumed, start a new one in the
same mode with the same input and its result file, and tell it to go on from that file.
</files>

<questions>
Bring each question for the user one at a time, each in a message of its own, in the user's
words: what it is about, what the spec says about it or that it is silent, the options and
what each one changes, then the answer you recommend and why, then the one question. It comes
whole also when you mentioned it or asked it before: the user may not have seen that message,
or may have forgotten it. Before you bring one, check it against the user's answers so far:
drop it if they settle it, with "Answer: settled by the answer to <the question>: <the
answer>" under it, and restate it if they change it.
- What the program does: write the answer into the spec as the user's decision.
- A domain decision: settle it as the domain-decisions skill settles one entity, shown as
  code, and write it into the decisions file.
- The spec and the decisions file disagree: change the side the user did not choose to
  match, and note that the user decided it.
- A dispute between simplicity and performance or reliability: write which side the user
  chose; that side's text is the accepted one.
If an answer changes the approach the user chose in the spec, or what we build, go back to
the brainstorming conversation, as the writing-the-plan skill does, and delete these files
too. The same holds when a question of the plan writer in step 1 sends the work back.
</questions>

<steps>
1. Consistency. Start the plan-consistency-check agent with the spec, the decisions file,
   the plan, the feature's copy and its result file. For each "Not checked" item, start the
   researcher with the item, what would settle it, the feature's copy, a scratch folder
   outside the repository and an answer file in the working folder; a check that needs a
   login or data only the user can give, changes anything outside, or costs money goes to the
   user. Write the result under the item. An item it confirms is sorted like the other
   findings, by who settles it; an item it refutes gets "Closed: <the answer>" under it and
   goes no further.
   In two cases start no researcher. Write `Ruling: <the item> - <the reason> - <what it costs
   if wrong>` under the item, and go on:
   - a task of the plan is sure to test it, and no choice in the plan depends on the result.
     Name the task;
   - the check needs a disk, a machine or a system that no agent here has, or administrator
     rights. Name what is missing. But ask the user if a choice in the plan depends on the
     result, or only this check can show that a promise of the spec or the user holds.
   "It is unlikely" and "the margin is big" are not reasons.
   Bring the questions for the user. Then resume the plan writer, by the id at the top
   of the plan questions file, with the result file and the user's answers: it fixes its
   findings and the plan by the answers. If it can no longer be resumed, start a new one as
   the writing-the-plan skill does, with the result file and the answers added, and write
   its id at the top of the plan questions file. Its new questions are handled as that
   skill handles them. When every finding for it has "Fixed" or "Not fixed" under it, write
   "Fixed by the plan writer, <date>" at the top of the result file. The consistency check
   runs once.
2. Simplicity. Start the plan-simplicity-check agent in the whole plan mode, with the spec,
   the decisions file, the plan, the feature's copy and its result file. It changes the plan
   itself. Bring its questions, then resume it with every answer. When each answered
   question has "Applied" or "Nothing to change" under it, write "Done, <date>" at the top
   of its file.
3. Performance and reliability. Start the plan-performance-check and plan-reliability-check
   agents at the same time, each with the spec, the decisions file, the plan, the simplicity
   result file, the feature's copy and its result file. Handle their "Not checked" items as
   in step 1, before step 4.
4. Questions. Bring the questions for the user from the performance and reliability files, in
   that order. Resume the agent that asked with the answer; it writes under the question the
   exact text it changes, or "No plan change".
5. Verdicts. If there is a proposal, or a text written after an answer, resume the simplicity
   agent in the proposals mode with both result files and the verdicts file. If it can no
   longer be resumed, start a new one in the proposals mode with the spec, the decisions file,
   the plan, the feature's copy, both result files, its earlier result file and the verdicts
   file. Then bring the questions from the verdicts file. With no proposal and no such text,
   write "No proposals" at the top of the performance file.
6. Apply. Write every accepted text into the plan exactly as given, in every place it names,
   and write "Applied" under it. You do not weigh them. If the current text it replaces is
   no longer in the plan, resume the simplicity agent with that text and the plan's current
   lines in that place; it writes the fitted text under the text it fits as "Fitted: ...",
   and you apply that. When every accepted text is applied, write "Applied to the plan,
   <date>" at the top of the verdicts file, or of the performance file when there is none.
7. Names. Start the plan-naming-check agent in the whole plan mode, with the spec, the
   decisions file, the plan, the feature's copy and its result file. It renames in the plan
   itself. Write "Done, <date>" at the top of its file.
</steps>

<next>
When the naming check is done and no question is open, write each answer the user gave in
this check that is not already in the spec or the decisions file into the journal
(`progress.md` in the working folder; create it if it is not there), as `Owner said: plan
check - <the answer as the user gave it, with the text of the option they chose>`. Copy this
check's `Ruling` lines there too. Do not write the journal earlier: it is the sign that the
build has started. Then tell the user in one line that the plan is checked and the build
starts, and follow the executing-the-plan skill.
</next>
