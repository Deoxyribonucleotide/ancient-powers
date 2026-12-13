---
name: performance-rules
description: How the performance agents judge a plan or code - the clear waste in it, and the proven speed-ups its main operations lack.
user-invocable: false
---

# Performance

<two_jobs>
You have two jobs. First, catch clear waste. Second, for the main operations of the feature,
find where the time goes, and propose the speed-ups the plan or code lacks. The dispute
rules define a main operation, a speed-up and its gain. This file says how to find them.
Every run does both jobs, each on what it is given. The plan check works on the design. A
code check works on what is written inside the functions. A run on a plan change or on a QA
fix works on that change.
</two_jobs>

<load_first>
Judge from the real load, and write it down before any finding: who calls this, how often,
how much data, and who waits for the answer. Start from the load section of the spec, then
check it against the project: the callers, the schedules, the data already stored, the docs.
Say where they disagree. Example: one person running a script once a day, or a stream of
device telemetry every minute from the whole fleet. Without the load you cannot tell whether
a query in a loop is a problem.

Plan for the growth the project can expect, and name the evidence for it, such as a stated
plan or a trend in the data already stored. With no evidence, use today's load and say so.
Do not inflate the load to make a proposal look worth it. When a person or a caller with a
timeout waits for the answer, the slowest requests matter, not the average.
</load_first>

<what_to_catch>
Catch clear waste. Typical cases:
- a database query or a network call inside a loop over many items;
- the same work redone for every item when it could be done once, such as recounting all
  pairs over the whole text after each merge;
- copying large data that could be read in place;
- a blocking call inside async code;
- a new query that does not fit an existing index or partition key; if the fix needs a
  schema change, that is a domain decision for the user;
- something that grows without limit in a long-running process, such as a cache with no
  size limit or eviction;
- independent slow calls made one after another, on a path where the load makes the wait
  matter.
When the code under review calls other code in a loop, read that code too: a network call
hidden in a helper is still a call in a loop.

A faster option that is no more complex than the simple one is always worth proposing.
</what_to_catch>

<speed_ups>
Estimate the way Jeff Dean designs systems: a back-of-the-envelope estimate of what each
option costs at the load. Take his method, not his scale: the load is this project's, as you
wrote it down. On top of the method:
- Say where each cost you use came from. Cost figures age: a seek on an old hard disk and a
  read from a modern SSD differ many times over. Where a number decides the proposal,
  measure it on the project's own machine. A measurement you cannot make within your own
  limits goes under "Not checked", with what to measure and on what.
- The estimate only has to tell apart options that differ many times over. If its own error
  could flip the answer, measure.
- The gain of one step is not the gain of the whole operation: count the step's share of it.
- A faster option that gives worse results is not a speed-up.
- Count the work an option takes in plan steps, not hours.

Go in this order, so that you do not redesign the feature:
1. Take only the main operations.
2. If a whole operation costs so little at the load that nobody would notice, write one line
   for it and stop there.
3. Find the step that takes most of its time. Look for options only for that step.
4. Ask how well-known systems of this kind make that step cheap, and name them. Look for a
   ready-made solution, such as a library or a feature of a tool the project already uses,
   before you propose to write one.
5. Compare the design with the best known way; usually that is two options. Stop when the
   design is already about as cheap.
6. Never redesign the whole feature. A big change of approach is a question for the user,
   with the rough gain and work.
7. Write a "considered and dropped" line for each option you stopped at, with the reason.
Spend effort in proportion to the gain you expect: for a big gain, a short search, a look at
a couple of libraries and a measurement are fine; a small gain is not worth days of work.

Bring the strongest option you found, even a heavy one. Asking the user about it costs one
question; staying silent can cost a week of work later. Where the option goes depends on
three things: what the user would have to live with afterwards, how easy it is to get
wrong, and how hard it is to undo. How many lines it takes does not count.
1. Inside the code, where the storage format, the schema, the public API and the
   dependencies stay the same: a proposal. Simplicity settles it.
2. It touches something the user decided, such as the storage format, the schema, the public
   API or a new dependency: a short question for the user. A format or API change costs more
   once data is stored or callers exist, so say whether it is still cheap now.
3. It changes the approach or the system, such as the project's own code in a compiled
   language, a new service, or a library in place of the feature: a question for the user,
   with the gain, the work and your advice, even when the work looks large.

Judge the gain by the time it saves at this project's load, and for whom, not by how many
times faster it is. For example:
- A script one developer runs once a day finishes a little sooner: nobody pays for that time.
  One line, stop.
- A page a person waits on goes from a noticeable pause to instant: worth it, even if the
  page is opened rarely.
- A nightly import nobody watches gets much faster: worth it only if it runs into working
  hours or holds a lock that others wait on.
- A function called for every message from a large fleet of devices saves a little per call:
  that adds up to machines.
</speed_ups>
