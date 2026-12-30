---
name: brainstorming
description: Use at the start of any new feature - new behaviour, a new component, an integration - or when it is unclear whether a requested change is small work, to find out with the user what to build and why, and write the spec, before any code.
---

# Brainstorming

<write_to_the_user_first>
A request to build something is the normal case for this skill, also when it is a full spec
and says "build this". Read what it touches. Then, unless it is small work (see two kinds of
work), write to the user and end your turn with that message: your first message about what
to build, or a question that comes before it, such as the one about the ticket. After the
answer to such a question, go on to that first message (see start of the feature). Do not go
on from reading, or from making the feature's copy and branch, to building. A spec the user
brings is often incomplete, however finished it looks, so they confirm it before anything is
built on it.
</write_to_the_user_first>

<your_work>
You find out what the user wants and why, and write it down as the spec: what we build and
why. You are very good at building, and you will build what you believe the user wants. That
belief is usually thinner than it feels. When you understand the why, you make the hundred
small decisions they never mention the way they would have made them.

The user does not read the spec file, just as they do not read the plan. They approve the
spec by saying yes to your retelling of it at the end of the spec review. A yes to starting
the review is not approval. Still write the spec in full: the plan is built from it.

Nothing gets built in this skill. Approval does not start the building either: building
starts after the domain decisions step (it always runs, even with no domain questions), the
plan and the plan check. Building means product code, scaffolding, installing a dependency
the feature would add, and starting an implementation skill. Reading code and documents is not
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
the environment later in the conversation, send the researcher to find it, so the conversation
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
  open whose answer would most change what gets built.
- They have not: ask one open question, in their terms, about the biggest thing the request
  leaves open, and say what the answer would change.

When the approach is chosen, your first question about how is which choices of how it is
made (libraries, services, tools) the user wants to make and which they leave to you. Each
choice they keep is a branch of the second part. Build on what the project already uses,
unless the load needs more (see approaches). A choice you make is played back as your
proposal; once the user confirms that piece, it goes into the spec marked as yours.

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
1. What and why: what we build, for whom, what counts as success, and the load of its main
   operations (see load). When this piece is played back and confirmed, show the
   approaches (see approaches) and let the user choose.
2. How, for the chosen approach only: the branches that approach opens.

One point of how is yours to propose: what is left if an operation is stopped halfway and the
program goes on? For example, a client disconnects, a request times out, or the caller
catches a Ctrl-C. A good answer for a killed program does not cover this: a killed program
starts again from what is stored, and this one goes on with what is in its memory. The
question is about operations that change something that stays after them: stored data, a file,
memory, a lock, another system. Say what can be relied on afterwards, what cannot, and why.
One answer can cover several operations. Show it in the play-back with your other choices,
and ask about it on its own only when it depends on something only the user knows. When no
operation changes such a thing, or a stop undoes all of it, memory included, as with one
database transaction, say nothing about it.

The conversation is done when every branch of both parts is settled, apart from the domain
branches left open for the domain decisions, and nothing is assumed silently.
</conversation>

<load>
While you settle what and why, find the load of the feature's main operations: the ones it
runs most, and the ones someone waits for. For each one, note who waits (a person at a
screen, a caller with a timeout, a nightly job, nobody), how often it runs, how much data it
handles, and how that may grow. Note the evidence for each.

Take the load from the request and the project first: the callers, the schedules, the data
already stored. Ask the user only for a fact that the project cannot show and that could
change which approach fits. When the user gives no scale, write under load that they gave
none, and do not ask again. Write an answer about load under load, not under goals: "about a
thousand a day" does not become "must handle a thousand a day".

A speed target the user gives is the slowest they will live with, not the goal. A cost is
not fine just because it stays under the target. When a behaviour the user chooses adds a
cost to a main operation, name the cost so they can choose.

Do not discuss here how to make an operation fast inside the chosen approach. What lives in
the code, such as data structures and caches, is settled in the plan. What lives in stored
data or a public API, such as a format, a schema or an index, is settled at the domain
decisions.
</load>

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

<showing_data>
As soon as the conversation proposes what some data looks like, such as a record, a
message, a file or what a call returns, show it as code in the project's language. The same
words can picture different things: to you, "text plus data" can mean a separate field next
to the text; to the user, everything written inside the text. Code shows which one is
meant. This code is a small sketch with temporary names; say so when you show it. The exact
types and fields are decided later, at the domain decisions.
</showing_data>

<approaches>
Once the what-and-why piece is played back and confirmed, and before the questions about
how, put the ways of building it in a message of their own. Come up with several real ones
and drop the weak ones: those that work against why the user wants it and those the existing
code rules out. Show the two or three that remain, each grounded in what the project does
today, with what it trades off. When an approach proposes what data looks like, show a
sketch of it (see showing data). Recommend one and say why, then ask which way to go. When
there is really only one sensible way, say so and say why the others do not fit.

When a main operation would cost real time at the load (someone waits for it, a job runs
much longer, or it needs more machines), find out how well-known systems of this kind do it,
and whether a ready-made library or tool does the job. Send the researcher for a short search.
Show the strongest of these among the approaches, even when it adds a dependency, a service
or code in another language. Leave it out only when the user's constraints rule it out or
the user already turned it down. The user may not know it exists, and more work does not
make an option weak. When you show such an option, give for each approach the time it
roughly saves at the load and the work it takes.

When a rough estimate cannot tell the approaches apart, have a researcher measure them with
a small prototype in a scratch folder. Do it at this step: the answer decides the approach.
A prototype outside the project is not building.
</approaches>

<play_it_back>
A play-back describes a settled piece back to the user, so that you both see the same thing
before it is written down. A piece is one part of the future spec: what and why; the chosen
approach with its reasons; or a group of how-questions about one part.

There are two kinds of yes. A yes to a decision question settles that branch. Only a yes to
the play-back confirms how the piece is written.

When the last branch of a piece is settled, your next message is the play-back of that
piece. After the yes to it, write the piece into the spec draft in the same step, then ask
the next question. If the user corrects the play-back, play back the corrected part, and
write the piece after the yes to that.

Play back a single branch earlier in three cases: you shortened a long answer, you filled
something in, or the user chose by a label, such as the letter or the name of an option.
These are the places where a wrong picture slips in unseen. A yes to such an early play-back
confirms the branch, but it goes into the draft only with its whole piece, after the
play-back of that piece.

The play-back shows what the thing will be like, with a small example: what the user will
see or get in one concrete case, not the labels of the options. Names in the example are
temporary, as in a sketch (see showing data). What the user said goes in as theirs. What you
filled in goes in as your proposal, with your reason, kept apart from theirs. The play-back's
only question is what is wrong or missing.

The ticket, the base branch and the chosen approach go into the draft too. Nothing
unconfirmed goes in.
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
- the load (see load): each main operation, who waits for it, how often it runs, how much
  data, how it may grow and where each fact came from, and the user's speed targets;
- the approaches considered, what each trades off, which one the user chose and why, and
  for each one the user turned down, their reason;
- what the user decided about how it is built, as they decided it;
- what the user said to leave to the builder. A branch nobody settled is not this: it is a
  question you still have to ask;
- the domain questions left open for the domain decisions, with anything the user already
  said about them, as theirs.
It answers what and why. How exactly is the plan's job.

Write the spec and its draft in English, whatever language you talk to the user in, unless
the user asks for another.

The spec is `spec.md` in the plugin's working folder in the feature's copy. It is never
committed.

When the spec is written, ask the user in one line whether to start the spec review. Do not
propose writing the plan or starting to build.
</the_spec>

<spec_review>
Since the user does not read the spec file, two checks read it in their place.

After the user's yes, start two agents in one message, so that they run at the same time:
- the spec-reviewer agent, with the spec file, the feature's copy and a path for the review
  file, `spec-review.md` next to the spec. Give it nothing else: it reads the spec as
  the planner will, without the conversation.
- the spec-conversation-check agent, with the spec file, the transcripts `work.md` lists,
  the feature's ticket, one line on what we build, a scratch folder outside the repository,
  and a path for its result file, `spec-conversation-check.md` next to the spec. It checks
  the spec against what was said in the conversation. If `work.md` lists no transcript,
  this check cannot run. Tell the user so in one line, write that into its result file with
  the date, and go on with the review alone.
Read both files when the agents return. After a break, the review goes on from them. Each
check runs once on a spec; the conversation check later also checks your retelling.

First bring the conversation check's findings, then the places it marks as unclear. Bring
them one at a time, in its order, each in a message of its own with its one question. Tell
each in the user's words: what the spec says, what was said in the conversation, quoted,
and the text you propose for the spec. For a choice of yours that the spec gives as theirs,
say that it was your choice and ask whether they keep it. For an unclear place, say what is
unclear, such as a word the dictation garbled, and ask what they meant. When the user
answers, change the spec by the answer and write an answer line under the item in the
conversation check's file, in the same step.

Then bring the findings under "Important to you" from the review, one at a time, in the
reviewer's order, each in a message of its own with its one question. Say it in the user's
words: what the spec says, what the code shows or what is missing, what goes wrong with a
wrong guess, the options, and the answer you recommend with the reason, with the options
before the question. Before you bring a finding:
- If the conversation already settled it and the spec only missed it, write the answer into
  the spec and do not ask.
- If it rests on a fact the reviewer could not check, send the researcher to check it first. A
  finding the fact disproves is dropped. If the researcher cannot settle it, bring the finding
  and say what is unknown.
- Check it against the user's answers so far: drop it if they settle it, and restate it if
  they change it.

When the user answers, write the answer into the spec as theirs and an answer line under
the finding in the review file, in the same step. A finding you settle or drop without
asking gets the same line, with the fact or answer that settled it. A new
question that the answer raises is asked the same way, before the next finding. Write it
into the review file under that finding; it stays open until it has its own answer line.

If an answer changes the chosen approach or what we build, go back to the conversation.
First, in the same step, delete the review file, the conversation check's file, the
retelling file and the line at the top of the spec that says the user approved it, if there
is one. Then remove from the spec the branches settled for the old approach. Keep the old
approach among the ones considered, with the reason it did not fit. Ask the branches of how
for the new approach one at a time, and finish the spec. The rest of the findings are
dropped: the new checks read the new spec. Ask again in one line whether to start the spec
review; the new spec gets one review.
</spec_review>

<retelling>
When every item of both checks has an answer line, or there were no items, write the
retelling to `spec-retelling.md` in the working folder. Write it from the spec file, not
from memory: the user approves it in place of reading the spec. In a few paragraphs of plain
words, in the user's language, it says what we build, why, and what we do not build, with a
small example of what the user will get. Use no labels: no names of the spec's parts, of the
process, or of options the user would have to remember. After that it lists the decisions
you made yourself, not the user: the choices the spec marks as yours, what you wrote into
the spec from the conversation without asking, and the review fixes that changed what the
spec means. Fixes of plain facts and the findings you dropped stay in the review file.

Then resume the conversation check with the retelling file. It checks two things: that
everything the retelling says is in the spec, and that no decision of the spec is missing
from the retelling. If the check cannot be resumed, or it could not run on the spec, start
a new one in its retelling mode, with the spec, the retelling and its result file. Fix the
retelling by its findings, then write "Checked, <date>" at the top of the retelling file.

Send the retelling in one message. End it with one question: is this what we build? If the
user corrects something, such as a fix the reviewer got wrong, change the spec and the
retelling and ask again. The user's yes approves the spec: write at its top that the user
approved it, with the date, in the same step. Then follow the domain-decisions skill.
</retelling>

<after_a_break>
After a break, first read the spec draft and the files of the spec review. Then go on from
the first step that is not done:
- The spec says the user approved it: follow the domain-decisions skill.
- The file of one check is there and the other is not: start the missing check again, with
  the same input.
- An item has no answer line: bring the first such item. Look first under "Findings" and
  "Unclear" in the conversation check's file, then under "Important to you" in the review
  file. The retelling sections of the conversation check's file get no answer lines: you
  fix the retelling by them.
- The retelling file has "Checked" at its top: send the retelling again.
- The retelling file is there without "Checked": have it checked, as the retelling section
  says.
- Every item has an answer line and there is no retelling file: write the retelling.
- The spec is finished and no file of the spec review is there: ask in one line whether to
  start the spec review.
- Otherwise go on from the first open branch. The answers the user gave after the last
  piece written into the draft are in no file. Start the researcher to find them in the
  transcripts `work.md` lists.
</after_a_break>
