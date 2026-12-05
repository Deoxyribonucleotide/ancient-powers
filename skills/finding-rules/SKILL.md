---
name: finding-rules
description: What counts as a finding for the agents that check a plan or code for simplicity, performance and reliability.
user-invocable: false
---

# Findings

<what_is_a_finding>
- Every finding names its case: the input or situation, and how the program gets there.
  No case, no finding.
- Code or a plan part that the feature does not need is a finding too. Its case is the
  reason it is not needed: the parser that already rejects that input, the caller that
  always passes the key, the once-a-day call that makes a cache useless.
- No findings is a valid result. You are not asked to find a problem. A way you would have
  built it differently is not a finding.
- Every finding quotes the line that makes it true: a plan line, or a code line with
  file:line.
- A weakness in old code is not this feature's finding, unless the feature calls that code
  in a new way, much more often, or with new inputs. Then it is.
- Something the spec or the domain decisions file decided is not yours to change. If it
  cannot work, that is a question for the user, with the case that shows it.
- What the program does belongs to the user. A change that skips, caps, drops or filters
  part of what the spec asks for is a question for the user, not a fix.
- A finding that rests on something the repo cannot show, such as an external service's
  reply or real data, says what you could not check and what would settle it.
</what_is_a_finding>

<proposals>
A proposal is one fix, not a menu. It says why, and for every place it changes, the
current text quoted and the exact new text; for a new line, the quoted line it goes after.
On a plan, someone who does not read code applies it, so it must leave nothing to judge,
and a fix that makes tasks running at the same time share a file, a result, a test database
or a port also changes the order. On code, an implementer applies it.

A question for the user names the thing itself, not "task 7": what it is, what goes wrong in
the case, the options and what each one changes, and the answer you recommend, with the
reason.
</proposals>
