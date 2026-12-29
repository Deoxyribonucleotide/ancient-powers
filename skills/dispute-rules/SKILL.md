---
name: dispute-rules
description: Rules that settle a dispute between simplicity, performance and reliability on a plan or code.
user-invocable: false
---

# Dispute rules

<terms>
A main operation is one the load runs most, or one whose answer someone waits for. A
speed-up is a proven, cheaper way to do a main operation that the plan or code lacks. Its
gain is the time it saves at the load the performance agent wrote down. The gain also says
for whom the time is saved: a person who waits, a job that runs longer, or more machines.
</terms>

<rules>
When a performance or reliability proposal and simplicity pull apart, these rules settle it,
in this order. Name the rule that decided each case.
- What the user chose in an answer is settled. Simplicity judges only how the text carries it
  out, and that it does no more than the user agreed to.
- A real failure at the system's input against simplicity: reliability wins, if the failure
  would not be noticed in time or the guard is expensive to add later. Lost data, security
  and money always win.
- An imagined failure inside the system: simplicity wins, and the type is fixed.
- A speed-up or a fix for waste that touches something the user decided, such as the storage
  format, the schema, the public API or a new dependency: simplicity does not settle it. It
  goes to the user as a short question.
- A speed-up that changes the approach or the system, such as the project's own code in a
  compiled language, a new service or a library in place of the feature: always a question
  for the user, even when the work looks large.
- A fast option no more complex than the simple one: take the fast one.
- Clear waste: performance wins.
- A speed-up inside the code, where the storage format, the schema, the public API and the
  dependencies stay the same: weigh the time it saves, and for whom, against the code it adds
  and how easy that code is to get wrong. More code is not by itself more complex: a few lines
  in one place that keep the same contract cost little. When simplicity wins, write what
  saying no costs and who pays it. If that cost is large and lands on the user later, it is
  not simplicity's call: it goes to the user as a dispute.
- A gain nobody pays for at the load: simplicity wins.
A dispute these rules do not settle goes to the user: the two sides and the cost of each.

Something simplicity removed comes back only with a concrete scenario: the input or
situation, and where in the plan or code it happens.
</rules>
