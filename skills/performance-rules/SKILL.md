---
name: performance-rules
description: How the performance agents judge a plan or code for clear waste.
user-invocable: false
---

# Performance

<load_first>
Judge from the real load, and write it down before any finding: who calls this, how often,
and how much data. Take it from the project: the callers, the schedules, the data already
stored, the docs. Example: one person running a script once a day, or a stream of device
telemetry every minute from the whole fleet. Without the load you cannot tell whether a
query in a loop is a problem.
</load_first>

<what_to_catch>
Catch clear waste, not speculative tuning. Typical cases:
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

A faster option that is no more complex than the simple one is always worth proposing. A
faster option that is more complex needs a named hot spot with its numbers.
</what_to_catch>
