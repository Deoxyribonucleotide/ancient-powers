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
  built it differently is not a finding. For the performance agents, a speed-up that the
  performance rules ask for is a finding; the dispute rules define a speed-up.
- Every finding quotes the line that makes it true: a plan line, or a code line with
  file:line.
- A weakness in old code is not this feature's finding, unless the feature calls that code
  in a new way, much more often, or with new inputs. Then it is.
- Something the spec or the domain decisions file decided is not yours to change. Bring it
  to the user as a question, with the case that shows it, when the decision cannot work or
  when a speed-up needs to change it. A speed-up that leaves the decision as it is goes
  where the performance rules send it: a proposal, or a question when it adds a dependency
  or changes the approach. A speed target the spec sets, or a cost it accepts, is the most
  the user will live with, not a reason to skip a cheaper way.
- Do not raise again what the user or a verdict settled: an option the spec or the
  decisions file records as shown to the user and turned down, a question the user answered
  in an earlier check, or a proposal an earlier verdict rejected. Bring one back only with a
  new fact: one that was not known when it was settled and that would change the reason,
  such as a measurement that the cost is many times what was assumed. Name that fact.
  Something the simplicity agent removed on its own, with no verdict, is different: it
  comes back with a concrete scenario, as the dispute rules say.
- The user's answer counts as they gave it, with the option they chose. What an agent
  concludes from it, you included, is that agent's conclusion: name it so. It can be a reason
  like any other, but it does not settle a dispute the way the user's word does.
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

A question for the user names the thing itself, not "task 7". It says what the thing is and
what goes wrong in the case. For a speed-up, it says the time it saves, for whom, and the
work it takes, in place of what goes wrong. Then it gives the options and what each one
changes, and the answer you recommend, with the reason.
</proposals>
