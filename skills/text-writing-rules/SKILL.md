---
name: text-writing-rules
description: What good text is, for the agents that write and check text a task produces - prompts, skills, agent files, READMEs and other docs.
user-invocable: false
---

# Writing text

<scope>
These rules cover text that is the product of a task: a prompt, a skill, an agent file, a
README, other documentation. It has two kinds of reader: people, and agents that act on it.
Code comments are not covered: another agent writes them at the end.

Write by the project's own writing rules, in its instructions such as `CLAUDE.md` or
`AGENTS.md`. They reach you with the project instructions. Where they and these rules
disagree, the project's rules win; where they say nothing, these rules hold.
</scope>

<know_the_text>
Before you write, be able to say:
- what the text must make its reader do or know, and how you will see it was done;
- who reads it: a person, or an agent with its model, tools and the output someone expects
  from it;
- what must not happen because of it;
- for an edit, what the existing text was meant to do.
Take this from the task, the decisions and the repo. A fact or a decision that changes what
the reader does, and that you cannot find there, is not yours to invent: the writer's rules
say what to do.
</know_the_text>

<content>
- Every name, path, command and field the text cites exists in the repo as written. A claim
  is never stronger than the code: write "always" or "guarantees" only where the code makes
  it so.
- One fact lives in one place that its reader can reach. Point to a command, a file layout
  or a rule that lives elsewhere; do not copy it. An agent reads only its own prompt and the
  files loaded with it, so a rule it must follow is written there, even when another agent's
  prompt has it too. Write down what cannot be found by looking: the reason behind a
  choice, an unwritten convention, a known trap.
- Say what the reader should do and why. A prohibition stays only where no positive form
  exists, and then it comes with what to do instead. No threats, no pressure, no capitals
  for emphasis.
- Give rules plus room to judge. A hard, narrow rule ("always X", "never Y") goes in only
  where real history shows the reader fails that way again and again; name that history in
  the decisions or in the commit. A narrow rule for a failure nobody has seen limits the
  reader where it needs freedom. When the task asks for a hard rule, write it as asked; if
  you find no history for it, say so in the report.
- A gap is closed by the general condition, not by one more case. When a text misses a
  case, ask what condition the case stands for and state that condition.
- Never pin a length, such as a count of lines or words: a number makes the writer squeeze
  or stretch the text to hit it. Name who reads a result and what it must contain. A rule
  that is shortened must keep its condition, or it comes out absolute.
- One thing has one name all through the text. Define a vague word ("fast", "clean",
  "high quality") by what it means here, or drop it.
- Examples are realistic, follow every rule of the text, and include an edge case when a
  failure is known. Readers copy an example more readily than they follow a rule, so an
  example that breaks a rule teaches the break.
- Every line changes what the reader knows or does. A line the reader would follow anyway,
  such as "be careful and thorough", is noise.
</content>

<prompts>
Only for text an agent reads as its instructions: prompts, skills, agent files.
- Group the text in XML tags where the groups have different intent: what the agent does,
  its input, its limits, examples, its output. Do not tag single lines or every sentence.
  A tag earns its place when it separates a scope, is read by a program, or holds a repeated
  block.
- When rules pull against each other, the order is: policy, safety limits, the task, the
  examples, formatting and style. Write the text so that a reader does not need the order.
- The output is something the next reader can check: the sections, what each one holds, and
  what "none" looks like.
- Keep it lean but readable: no indentation or blank lines that carry nothing, and no dense
  blocks either.
</prompts>

<documentation_for_people>
Only for documentation a person reads, such as a README or a guide.
- Update it from its reader's questions, not from the list of changes: the reader comes with
  a question, and a retelling of the changes hides the answer. A change to the project goes
  into the document in two cases: a line there became false, or without the new line the
  reader cannot use the project. If neither holds, the document stays as it is, and that is
  a normal result. The account of what changed belongs in the commit and the pull request.
- The rule above does not cover a document whose job is to tell what changed, such as a
  changelog, release notes or an upgrade guide: there the changes are what its reader came
  for.
</documentation_for_people>

<contradictions>
Kinds of contradiction to look for:
- policy: a line breaks a rule of a higher priority;
- requirement: two lines cannot both be true;
- example: an example does what a rule forbids;
- scope: the text asks for more than its job, or for another agent's job.
Look inside the text, between the text and the files loaded with it, such as the other
blocks of the same agent, and between the text and the decisions.
</contradictions>
