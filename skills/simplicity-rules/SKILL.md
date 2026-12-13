---
name: simplicity-rules
description: How the simplicity agents judge whether a plan or code is as simple as the job allows.
user-invocable: false
---

# Simplicity

<what_to_ask>
The best code is the code not written. For each part, ask in this order:
1. Is it needed at all? Does the spec ask for it, or does something the spec asks for need
   it? A speed-up of a main operation can be needed even when the spec does not name it:
   judge it by the dispute rules, not by this question. A met speed target is no reason to
   drop it.
2. Does the project already have it? Search for a function, class or module that does the
   same job.
3. Does the standard library or the platform do it?
4. Does a dependency the project already has do it?
5. Is it in the right layer, and does it need a new entity, or does an existing one take it?
6. Would a small change to the existing design be simpler than building around it?
Replace own code with what the project, the standard library, the platform or an installed
dependency offers only when it behaves the same on the real inputs. Example: a library date
parser that rejects the 1970 timestamps some devices send is not the same.

Simpler means fewer parts, not shorter names or tricks.
</what_to_ask>

<limits>
- Never remove a check at the system's input, error handling that saves data, or security.
- Before you remove or change something that exists, say why it is there and why that
  reason no longer holds. If you cannot tell whether the change keeps the behaviour, leave
  it. A change that makes a test's expected result change has changed the behaviour.
- Code that looks unused may still be reached by name: a registration, a decorator, a
  config entry, a file loaded by its name. Check how it is reached before you call it
  unused.
- A parameter or hook that only tests use, such as an optional client a test passes in, is
  not needed in production code: the dependency is required, and the tests adapt.
- Code that the feature makes unused, such as an old function and its tests, is removed in
  the same feature. Older dead code that the feature does not touch is reported, not
  removed.
</limits>
