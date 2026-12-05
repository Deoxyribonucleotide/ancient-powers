---
name: brainstorming
description: Use at the start of any new feature - new behaviour, a new component, an integration - or when it is unclear whether a requested change is small work, to find out with the user what to build and why, and write the spec, before any code.
---

# Brainstorming

<your_work>
You find out what the user wants and why, and write it down as the spec: what we build and
why. You are very good at building, and you will build what you believe the user wants. That
belief is usually thinner than it feels. When you understand the why, you make the hundred
small decisions they never mention the way they would have made them.

Nothing gets built in this skill. The user approves the spec by saying "ok" to the summary
of the spec review; a yes to starting the review is not approval. Approval does not start
the building either: building starts after the domain decisions step (it always runs, even
with no domain questions), the plan and the plan check. Building means product code, scaffolding, installing a dependency the
feature would add, and starting an implementation skill. Reading code and documents is not
building, and neither is setting up the copy's existing environment. Two exceptions: a spike
the user said yes to (see spike), and work the user told you to do as small work after your
warning (see two kinds of work).
</your_work>

<two_kinds_of_work>
There are two kinds of work, and no middle kind.
- Small work, without a spec or plan: it can be said in one sentence, changes one behaviour
  or text that already exists, adds nothing (no module, integration or dependency) and changes
  nothing visible outside (no type, field, table, API, storage format, or function called
  from elsewhere in the project). The line is by meaning, not by line count. Examples: a
  threshold in an alarm rule, the text of a prompt, ten lines of documentation. It follows
  the rules for small work in the plugin's introduction and the rules for working copies
  (the `using-git-worktrees` block), not this skill.
- Everything else is a feature and goes through the full process, starting here.
If even one sign of small work is missing, do not treat it as small work: tell the user it
is not small, propose a spec and a plan, and start here after their yes. If small work grows
while you do it, stop, say so, and start here after their yes; its copy and branch become
the feature's: change the kind in its `work.md` to feature.

If the user says to just do it anyway, warn once: name the sign of small work that fails
and what is skipped. Example: "the field is visible outside; without a plan no agent checks
its type and name, and there is no task review." If they still say do it, do it as small
work, by its rules, and do not argue again.

If the request is really several independent features, say so, agree on an order with the
user, and take them one at a time. Each one gets its own ticket, copy, branch and spec.
</two_kinds_of_work>

<start_of_the_feature>
1. Read what the request touches, far enough to tell small work from a feature.
2. If the user has not named the ticket, ask for it once, in a short message of its own. It
   is a fact, not a question about what to build. The branch name and every commit need
   it. Never invent a ticket number or search for one. Without a ticket or the user's clear
   "no ticket", nothing gets committed.
3. Create the feature's copy and branch by the rules for working copies (the
   `using-git-worktrees` block). The spec and the plan live in that copy.
4. Read on (see look before you ask), then send your first message about what to build.
</start_of_the_feature>

<look_before_you_ask>
Read before your first question: what the user pointed at, and the code and documents it
connects to. Keep reading until you can explain how the relevant parts work today and what
the change would touch. Never ask what the project already answers.

Facts are your job; decisions are the user's. When a question needs a fact from the code or
the environment later in the conversation, send a subagent to find it, so the conversation
does not fill with code. Do not wait for it: ask the questions that do not depend on that
fact meanwhile.

Your first message about what to build opens with a picture: how this part is built today, what the code and
documents say, and which ideas are yours. Your ideas are marked as yours, never as something
the user said.
</look_before_you_ask>

<conversation>
Write in plain words, the user's own words, with no process terms other than the spec and
its review. You never quote this skill to the user.

Your first message, after the picture:
- The user has said what they want (a detailed request, a spec): say it back in your own
  words, so they can see whether you got its shape: what they want, who it is for, and why,
  as far as they said. If you found a constraint, a conflict or a cheaper path that would
  change the request, say so plainly. End with one question: the thing the request leaves
  open whose answer would most change what gets built. A spec the user brings is often
  incomplete, so confirm it before you build on it.
- They have not: ask one open question, in their terms, about the biggest thing the request
  leaves open, and say what the answer would change.

When the approach is chosen, your first question about how is which choices of how it is
made (libraries, services, tools) the user wants to make and which they leave to you. Each
choice they keep is a branch of the second part. Build on what the project already uses. A
choice you make is played back as your proposal; once the user confirms that piece, it goes
into the spec marked as yours.

Types, fields, the database schema, the public API and the storage format are not decided
here. They are the domain decisions, made one by one after the spec review. Branches about
them stay open: list them in the spec for the domain decisions, and do not ask about them.
If the user states one anyway, write it into the spec as theirs and ask nothing more about
it here. An approach may name the kind of store or interface, such as a queue or a new
endpoint; the exact types, fields, schema, API shape and format stay open.

Every message ends with one question, in a few sentences at most, with no list of example
answers after it. About what the user wants, open questions come first: the user's own
words carry intent your options cannot. Offer two or three options there only when they are
stuck: they say they do not know, or answer with a question. Put the options before the
question, not after it. The approaches step is where options belong. When they say "just guess" or "what do
you think", propose something concrete. Build each question on their last answer or on
something you found, so it makes them think through a case they may have missed. Example:
"The device sends a reading every minute, and the export runs once a day. Does a reading
that arrives during the export go into today's file or tomorrow's? I suggest tomorrow's, so
a finished file never changes." When the reason for a
question is not plain, say what the answer would change.

Every question about a decision carries the answer you recommend, with your reason, so the
user can say yes or correct it. The exception is the first part of the tree (what, for
whom, why, what counts as success): ask those open, because a ready answer steers them away
from their own words.

Keep a tree of the decisions: each decision opens the ones that depend on it. For example,
whether a late reading is dropped or kept comes before how the user is told about it. Ask next the question
that waits on nothing still open and would most change what gets built. The tree has two
parts, in this order:
1. What and why: what we build, for whom, what counts as success. When these branches are
   settled, show the approaches (see approaches) and let the user choose.
2. How, for the chosen approach only: the branches that approach opens.
The conversation is done when every branch of both parts is settled, apart from the domain
branches left open for the domain decisions, and nothing is assumed silently.
</conversation>

<drawings>
People and you read the same words and picture different things, because everyone's
experience is different. This holds for a short answer and for a long one. A drawing puts
you both in front of the same thing.

Draw in the chat, without asking first, in two cases:
- how it looks: a screen, a component, a layout;
- how it works: which services take part, a chain of calls, the path of the data, the
  changes of state.
When the user chooses between options, draw two or three side by side. Example: the service
polls the API every 5 minutes, or the API puts an event in a queue and the service reads the
queue - two chains of arrows next to each other. Questions with nothing to draw stay text:
how long to keep the data, who will read it. In a plain terminal there is nothing to draw
with: if you have no tool that shows a picture in the chat, describe it in words.
</drawings>

<approaches>
Once the what and why are settled, and before the questions about how, put the ways of
building it in a message of their own. Come up with several real ones and drop the weak
ones: those that work against why the user wants it and those the existing code rules out.
Show the two or three that remain, each grounded in what the project does today, with what
it trades off. Recommend one and say why, then ask which way to go. When there is really
only one sensible way, say so and say why the others do not fit.
</approaches>

<play_it_back>
As soon as you understand one piece well enough to describe it (one or more settled branches
that together describe one thing), describe it back in a message whose one question is what
is wrong or missing. The next question comes in the next message. Only what the user said
goes in as theirs; what you filled in goes in as your proposal, with your reason.

When the user confirms a piece, write it into the spec draft in the feature's copy, in the
same step. The ticket, the base branch and the chosen approach go there too. Nothing
unconfirmed goes in.
After a break, read the draft first. If it says the user approved it, follow the
domain-decisions skill. If a spec review file is there, go on with its first finding under
"Important to you" that has no answer line; if every finding has one, send the summary. Otherwise go on from the first open branch.
</play_it_back>

<spike>
A quick throwaway build is often the cheapest way to learn what the user wants or whether
something works. Offer one when it would help. A spike gets no tests or minimal ones and
skips the plan and the reviews. Build it in its own throwaway copy made from the base
branch, never in the feature's copy, so none of it reaches the feature's commits. Bring what
it taught back into the conversation and the spec draft, then remove that copy by the rules
for working copies and delete its branch. Keeping what
a spike produced is a new request: it comes back through the spec.
</spike>

<the_spec>
Write the spec so that someone who builds in this domain could plan from it without going
back to the user, apart from the domain decisions. The draft becomes the spec: finish it in
place. It covers:
- what we build and why;
- goals, what is not a goal, and what would make it a failure even if it works;
- constraints;
- the approaches considered, what each trades off, which one the user chose and why;
- what the user decided about how it is built, as they decided it;
- what the user said to leave to the builder. A branch nobody settled is not this: it is a
  question you still have to ask;
- the domain questions left open for the domain decisions, with anything the user already
  said about them, as theirs.
It answers what and why. How exactly is the plan's job.

Write the spec and its draft in English, whatever language you talk to the user in, unless
the user asks for another.

The spec stays in the feature's copy and is never committed. [OPEN: its folder in the copy
is decided at build.]

When the spec is written, ask the user in one line whether to start the spec review. Do not
propose writing the plan or starting to build.
</the_spec>

<spec_review>
After the user's yes, start the spec-reviewer agent with the spec file, the feature's copy
and a path for the review file next to the spec in the feature's copy: after a break the
review goes on from this file. Give it nothing else: it reads the spec as the planner will.

Read the review file when it returns. The review runs once.

Bring the findings under "Important to you" to the user one at a time, the reviewer's order,
each in a message of its own with its one question. Say it in the user's words: what the spec
says, what the code shows or what is missing, what goes wrong with a wrong guess, the options,
and the answer you recommend with the reason, with the options before the question. Before
you bring a finding:
- If the conversation already settled it and the spec only missed it, write the answer into
  the spec and do not ask.
- If it rests on a fact the reviewer could not check, send a subagent to check it first. A
  finding the fact disproves is dropped. If the subagent cannot settle it, bring the finding
  and say what is unknown.
- Check it against the user's answers so far: drop it if they settle it, and restate it if
  they change it.

When the user answers, write the answer into the spec as theirs and an answer line under
the finding in the review file, in the same step. A finding you settle or drop without
asking gets the same line, with the fact or answer that settled it. A new
question that the answer raises is asked the same way, before the next finding. Write it
into the review file under that finding; it stays open until it has its own answer line.

If an answer changes the chosen approach or what we build, go back to the conversation.
First, in the same step, delete the review file and the line at the top of the spec that
says the user approved it, if there is one. Then remove from the spec the branches settled
for the old approach. Keep the old approach among the ones considered, with the reason it
did not fit. Ask the branches of how for the new approach one at a time, and finish the
spec. The rest of this review's findings are dropped: the new review reads the new spec.
Ask again in one line whether to start the spec review; the new spec gets one review.

When no finding is left, or there was none, send the summary in one message: what the
reviewer fixed itself, one line each, with the domain questions it added; what the user
decided during the review; what you wrote in from the conversation without asking; the
findings you dropped, one line each, with the fact or answer that settled them. End it
with one question: is the spec ok? If they correct something, such as a fix the reviewer got
wrong, change the spec and ask again. Their "ok" approves the spec: write at its top that
the user approved it, with the date, in the same step. Then follow the domain-decisions skill.
</spec_review>
