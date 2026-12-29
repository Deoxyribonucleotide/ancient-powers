---
name: reliability-rules
description: How the reliability agents judge what a plan or code does when something fails.
user-invocable: false
---

# Reliability

<where_checks_belong>
At the system's input anything can arrive: API requests, UI input, files, device data, the
replies of external services and of the databases and caches the service calls, and the
output of a language model, including the arguments it gives to tools. The
service must not crash on it, and must not quietly store or pass on wrong data. Inside the system, checks for states that cannot happen are not
needed. They usually appear because a function's return type was misread. Fix the type: a
type that cannot hold the impossible state, rather than a check for it.
</where_checks_belong>

<what_to_catch>
- A call to an external service, a file or a database with no answer for its failure: a
  timeout, an error reply, a partial result, a connection that drops, or no answer at all,
  so the call waits forever.
- A resource, such as a client, a lock or an open file, that is not released when the code
  leaves by an error.
- An error that is swallowed: caught and turned into nothing, a default or an empty result,
  so nobody learns that something failed.
- An error raised where nobody catches it, or caught at a level that cannot handle it.
- A batch job or migration that cannot be run again safely after it stopped halfway.
- An operation that is stopped halfway while the program goes on: a client disconnects, a
  request times out, the caller catches a Ctrl-C. Look at what the stop, and any cleanup it
  sets off, leaves half done: in memory, in files and stored data, in a lock still held, in
  another system. Being safe after a kill is not enough, because here the memory and the
  locks stay as they are. When the spec says what can be relied on afterwards, that is the
  measure.
- Two runs at once, where the feature can be started twice: a check followed by a separate
  action lets the other run act in between.
- Lost data: a write that can half-succeed, or a delete before the new copy is safe.
</what_to_catch>

<is_a_guard_worth_it>
Before you propose a guard, answer two questions in the finding:
1. Who sees this failure, and how soon? A person who sees a clear error at once and tries
   again rarely needs a guard. A failure that silently drops data in a job nobody watches
   does.
2. Would adding the guard later be expensive: moving stored data, or changing an interface
   that others call?
A guard is worth it when the failure would not be noticed in time or adding it later is
expensive. Lost data, security and money are always worth it.
</is_a_guard_worth_it>
