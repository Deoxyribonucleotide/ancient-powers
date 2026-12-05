---
name: design-principles
description: "Principles for deciding the shape of the code in a plan or in code: patterns, modules, interfaces, and functions that change state or return data. Any language."
user-invocable: false
---

# Design principles

<principles>
- Order: KISS first, then DRY, then design patterns. Use a pattern only when it makes
  the task simpler now. A pattern added to show knowledge is overengineering. When two
  of these pull apart, the earlier one wins.
- Single responsibility (SRP) and separation of concerns (SoC): a module has one
  reason to change. Transport (HTTP), business rules and storage live apart. Do not
  split further than that: no layers or pieces that exist only to be separate.
- An interface (Protocol, ABC, Rust trait) is needed only when two or more real
  implementations stand behind it; a test fake is not one. With one implementation, use
  the class directly.
- Command-query separation (CQS): a function either changes state or returns data, not
  both. The exception is a change whose answer must come from the same step: a lock or
  reservation that says whether it succeeded, `pop`, the id of a record it created, a
  cache that loads on a miss. Splitting those into a check and an action lets another
  caller act in between.
</principles>
