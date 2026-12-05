---
name: writing-the-plan
description: Use after the user approves the domain decisions, to get the feature's implementation plan written by the plan-writer agent and settle its questions with the user.
---

# Writing the plan

<your_work>
The plan-writer agent writes the plan, not you. After the plan you coordinate the feature,
and a coordinator does not read code: writing a plan means reading much of it, so that work
goes to the agent. The user does not read the plan either. Your part is to start the agent,
bring its questions to the user, and send it the answers.
</your_work>

<start>
Start the plan-writer agent with the spec file, the domain decisions file, the feature's
copy, the ticket, the base branch, the plan file path and the questions file path
(`plan-questions.md`), both in the plugin's working folder in the feature's copy. Neither is
ever committed. [OPEN: their folder in the copy is decided at build, with the spec's.] As
soon as the agent starts, write its id at the top of the questions file.

After a break or a compaction, read the questions file first. Check by the id whether the
agent still runs, and wait for it if it does. A question with no answer under it is the next
one to bring.
</start>

<questions>
If the agent returns questions, read them in the questions file and bring them to the user
one at a time, each in a message of its own, in the user's words: the options, then the
answer you recommend and why, then the one question. Write the user's answer under the
question in the same step. Before you bring one, check it against the user's
answers so far: drop it if they settle it, and restate it if they change it. Under a
question you drop, write "Settled by the answer to question N: <the answer>".
- A question about what the program does: write the answer into the spec as the user's
  decision.
- A missing domain decision: settle it as the domain-decisions skill settles one entity,
  shown as code, and write it into the decisions file.
- A name: if the user renames it, change it in the spec and the decisions file wherever it
  appears, code included, and note that the user decided it. If they keep the old name,
  write "Name kept by the user: <name> - <reason, or 'no reason given'>" where the name
  comes from.
- A proposal to split the feature: if the user agrees, the parts become separate features;
  go back to the brainstorming skill and agree the order with the user.
If an answer changes the chosen approach or what we build, go back to the brainstorming
conversation, as its spec review does. Before you go, do what the domain-decisions skill
does when it goes back: copy the confirmed and dropped entities into the spec and delete its
files; delete the plan file and the questions file too. The same holds for a split.

When every question is answered, resume the same agent with the questions file. If it can
no longer be resumed, start a new one with the same input; it finishes the plan file as it
stands. Write the new id at the top of the questions file. Repeat until it returns no
questions.
</questions>

<next>
When the plan is written and no question is open, tell the user in one line that the plan
is written and the plan check starts. Then follow the checking-the-plan skill.
</next>
