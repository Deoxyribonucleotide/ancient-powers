# ancient-powers

> ⚠️ **Warning:** multiple Leviathan-class objects detected in the area. Are you sure you
> want to continue what you are doing?

**A Claude Code plugin forged for exceptionally huge tasks.**

## Why it exists

From April to November 2026 I used [superpowers](https://github.com/obra/superpowers) in
202 sessions on two real projects: 111 in Cursor, then 91 in Claude Code, with about 1,350
subagent runs. In Claude Code it produced 32 specs and 30 plans, and subagents wrote the
code in 20 sessions; one feature often took several sessions. In Cursor I mostly used
Cursor's own plan mode instead: 61 chats had such a plan. All numbers here are counted from
the session transcripts on my computer.

Small changes went fine. Big features did not.

### The code needed cleanup

A feature of 70 files took more days of cleanup after the agents were done than needed:

- names that do not say what a function does;
- comments that retell the code;
- extra files, functions and constants for one line of logic;
- too much defensive programming;
- tests written for the bad code, deleted together with it.

The worst part was the snowball. The plan did not fix how to build things, so the first
agent picked a way, sometimes a bad one, and every next agent built on top of it.

A weaker model made the snowball bigger. Superpowers tells the coordinator to use "the least
powerful model that can handle each role". In one of the two projects, in Claude Code, Sonnet
wrote 67% of the code lines that subagents wrote. Each shortcut it took became the base for the next
task.

### Fixes did not stop

The worst case: a subagent rewrote one failing test four times at random. The last version
passed because of a 0.1-second pause, and that pause survived three review rounds.

This was not a lack of debugging skill. In a manual review of 27 real debugging cases, 93%
were done right: the agent read the error, named the cause and fixed it there. The same
error came back three times or more in only 2.7% of 223 cases. That is the model's own
skill: superpowers' debugging skill was loaded in only 13 of the 202 sessions (6%).

What was missing was a stop when fixes do not help. And the rules the coordinator did follow
pushed the other way: when a finding shows the plan is wrong, choose "the smallest change
that unblocks the dependent work". A small patch is wrong when the cause is big. If the real
cause means the feature has to be built another way, it should be said out loud, and the
feature rebuilt properly.

### Most of its skills rarely ran

Out of the 202 sessions, at least one superpowers skill was loaded in 92 (46%).
Brainstorming ran in 76 of them, mostly because I called it myself.

The other skills ran almost never, and how often depended on the model. The table counts
the sessions where each skill was loaded:

| Superpowers skill | Claude, in Claude Code and Cursor: 145 sessions | OpenAI, in Cursor: 32 chats | Other models in Cursor (Grok, Cursor Composer): 25 chats |
| --- | --- | --- | --- |
| Check before saying "done" | 0 | 5 (16%) | 2 (8%) |
| Debugging | 4 (3%) | 8 (25%) | 1 (4%) |
| Test-driven development | 4 (3%) | 10 (31%) | 3 (12%) |
| Ask for a code review | 1 (1%) | 0 | 2 (8%) |
| Answer a code review | 3 (2%) | 1 (3%) | 2 (8%) |
| Execute the plan without subagents | 1 (1%) | 1 (3%) | 0 |
| Parallel agents | 1 (1%) | 0 | 1 (4%) |
| Git worktrees | 5 (3%) | 1 (3%) | 1 (4%) |
| Finish a branch | 1 (1%) | 1 (3%) | 0 |
| Write a skill | 0 | 1 (3%), I attached it myself | 0 |
| Analyse a failed session | 0 | 0 | 0 |
| Browser server for drawings | 0 | 0 | 0 |

Some of this is fine: a skill for a rare job should be rare. What ancient-powers does with
each one:

| Superpowers skill | In ancient-powers |
| --- | --- |
| Check before saying "done" | The rule is right, but it rarely fired. Of 39 implementers that reported "tests pass", 4 (10%) had not run the tests after their last edit. Now the coordinator runs the tests itself and looks for the commit in git, and does not take the agent's word for it |
| Debugging | Removed: the model debugs well on its own. What stays is the stop after two failed fixes |
| Test-driven development | Rewritten as the testing rules: the plan picks test first, test after, or no test of its own for each task |
| Ask for a code review | Replaced: each step has its own checking agent |
| Answer a code review | Kept, shorter: the implementer reads it when it gets findings |
| Execute the plan without subagents | Removed: ancient-powers always builds through subagents, with a review after each task |
| Parallel agents | Removed as a skill: the plan marks the tasks that may run together. One rule stays: agents that change code and run tests each get their own copy |
| Git worktrees | Rewritten: every piece of work runs in its own copy, without asking |
| Finish a branch | Rewritten |
| Write a skill (about 3,000 lines) | Removed: Claude Code has its own official skill for writing skills |
| Analyse a failed session | Removed. It turns a failed superpowers session into a bug report for the superpowers authors. I never needed that, and it is not clear what counts as a failed session |
| Browser server for drawings (part of brainstorming) | Removed: the agent draws right in the chat, as Claude Code allows |

Superpowers also commits every spec and plan to the repository for good. In my sessions,
94% of the times an agent opened a spec or a plan were in the week it was written, and none
were more than 30 days later. After the merge, the code, the commit messages and the code
comments tell the story. ancient-powers keeps the spec and the plan in the work's copy only,
for as long as the work runs.

### Pressure worked on some models, not on Claude

Superpowers pushes the model hard to use its skills. At the start of every session it says
that if there is "even a 1% chance a skill might apply", the model must load it. Many skills
add more: an "Iron Law", tables of excuses the model must not make, lists of red flags.

Whether this works depends on the model. In Cursor, from 20 April to 30 June, the agent
loaded a skill on its own in 20 of 31 chats on OpenAI models (65%), and in 0 of 24 chats on
Claude models. Up to the end of August, Claude loaded one in 9% of its Cursor chats, close
to what it did in Claude Code. So skills fired rarely because of Claude, not because of
Claude Code.

Claude did not need the pressure. It loads a skill when it sees a use for it, and otherwise
works the way it thinks is right. It loaded the debugging skill in only 2 of 91 Claude Code
sessions, and still debugged well: 93% right in the manual review.

So ancient-powers has no pressure at all: no "you must", no laws, no tables of excuses, no
red flags. Each rule sits in the role of the agent that needs it, with its reason. A hard
rule is there only where real sessions showed the same failure again and again.

### The process needed me all the time

- **I ran it by hand.** I decided which agent to call next and when to stop.
- **I rewrote the text.** Agents wrote in a heavy AI dialect that was hard to read, so I
  asked for plain words again and again.
- **I explained again after every break.** Coming back to a chat a few days later, I had to
  ask the agent to explain everything from the start.
- **The agent forgot what we decided.** One session went through 30 context compactions in
  7 weeks. After that many, the agent asked about things we had settled long ago, and I sent
  it to search the old transcript.

### Patches did not help

I added my own fixes: skills against AI-slop code, review agents, skills and wordings
against the AI dialect. Each one cleaned up the result, but none of them changed the process
that produced it. In the end it was a scattered system of patches across two projects,
built around the problem instead of fixing it.

ancient-powers is that system rebuilt as one plugin. The process itself changed: decisions
are made and checked before any code exists, and every task of the plan is checked by a fresh
agent whose only job is that check. When the same problem survives two fixes, a research
agent looks for the cause, and a big cause becomes a change to the plan, not another patch.

## How a feature goes

![How a feature goes: decide, build, prove](docs/process.png)

The loops inside Build and Prove, step by step:

<details>
<summary><b>How one task goes</b></summary>

![How one task goes](docs/one-task.png)

</details>

<details>
<summary><b>How the code checks go</b></summary>

![How the code checks go](docs/code-checks.png)

</details>

<details>
<summary><b>How the QA rounds go</b></summary>

![How the QA rounds go](docs/qa-rounds.png)

</details>

![Safety rings: you approve the domain, agents check the logic, agents handle the mechanics](docs/safety-rings.png)

Small work, such as a threshold or a prompt edit, skips the spec and the plan, but runs in
its own working copy and is checked before it counts as done.

Work survives breaks and context compaction. Say "let's continue" after lunch or on Monday,
and the agent finds the unfinished work and explains where it stands.

For now, the agents that write and check code work only with Python.

> 🚨 **Turn off superpowers and other process plugins** in the project where you use this
> one. They inject their own process at session start, and two processes get in each
> other's way.

The process keeps its files (spec, plan, journal, reports) in `.ancient-powers/` in the
work's copy. To keep them out of your commits, add `.ancient-powers/` to your `.gitignore`.

The plugin also sets how the agent talks to you in chat: plain words, messages that make sense
on their own, no questions it can settle itself. This is an output style, and while the plugin
is on, it replaces the output style you chose in Claude Code.

## Roadmap

| Step | Status |
| --- | --- |
| The process: spec, domain decisions, checked plan, coordinator, code checks, QA, comments, finish | ✅ Done |
| The plugin assembled; its hook and scripts tested | ✅ Done |
| The first real feature built with it | ✅ Done |
| [Comparison with superpowers](docs/benchmark.md) on the same synthetic tasks | ⏳ In progress |
| Real work: how much of the agents' code I had to redo, with superpowers and with ancient-powers | ⏳ In progress |
| Support for other languages (Rust) | 🔜 Planned |

## Credits

The plugin takes ideas, and sometimes exact wording, from other plugins and skills. Each
idea was read in the original and rewritten for this process.

| Source | What came from it |
| --- | --- |
| [obra/superpowers](https://github.com/obra/superpowers) | The base: brainstorm, plan, subagents, worktrees, finishing a branch. The hook wrapper `hooks/run-hook.cmd` and a few lines of `hooks/session-start` are copied; the superpowers MIT license is at the top of `run-hook.cmd` |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `grill-me`: spec questions as a decision tree, each with a recommended answer. Review on two separate axes, the standard and the spec. The list of bad tests |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | "No concrete case, no finding". A finding for the user in four parts. Simplicity rules. Find every use before changing a signature |
| [unclebob/ub-mode](https://github.com/unclebob/ub-mode) | Design for a new requirement as if it was there from the start. Idempotence. The empty-test check. Check the shared premise after two failed fixes. A glossary of project terms. Wrong states made impossible by types |
| [EveryInc/compound-engineering-plugin](https://github.com/EveryInc/compound-engineering-plugin) | Settled decisions that reviewers do not argue with. Every finding quotes the line that makes it true. An old bug the change starts to trigger belongs to the change |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | What is not a finding. Tests check behaviour, not structure. A quiet fallback on error only when the spec asks for it |
| [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | Touch only what the task needs; remove only what your own change left unused |
| [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | Check what replaced code used to do. A crash on an unreachable case is fine unless you show how to reach it |
| [github/spec-kit](https://github.com/github/spec-kit) | The plan is checked against the real code and against itself |
| [humanlayer](https://github.com/humanlayer/humanlayer) | Stop on a mismatch with the plan as "expected, found, why it matters" |
| [trailofbits/skills](https://github.com/trailofbits/skills) | An answer to every review finding; never weaken the plan to make a finding go away |
| [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) | A finding that depends on data outside the repository is checked, not dropped |
| My own skills | A Python code reviewer, which became the Python standard and the review roles. A skill for writing agent prompts, which became the text writer and the text checker |

Some rules are older than any plugin. They come from well-known books, people and practices:

| Source | What came from it |
| --- | --- |
| Robert C. Martin, SOLID | Single responsibility: a module has one reason to change |
| Bertrand Meyer, *Object-Oriented Software Construction* | Command-query separation: a function changes state or returns data, not both |
| Andrew Hunt and David Thomas, *The Pragmatic Programmer* | DRY: do not repeat yourself |
| Kent Beck and Extreme Programming | YAGNI ("you aren't gonna need it"): no code the feature does not need. Test first, for logic with a clear contract and for every bug fix |
| Gamma, Helm, Johnson and Vlissides, *Design Patterns* | Design patterns. The limit is ours: use one only when it makes the task simpler now |
| Edsger Dijkstra | Separation of concerns. Here it means that HTTP, business rules and storage live apart |
| Alistair Cockburn | The walking skeleton: first build a small, complete path through every layer |
| Kelly Johnson, aircraft engineer, usually named as its author | KISS ("keep it simple, stupid"): the simple way comes first |
| *Software Engineering at Google*, Google's testing blog and style guides | Tests go through the public interface and do not fail on every intended change. How clear a name must be |
| Jeff Dean's talks on building large systems | Back-of-the-envelope estimates: work out what each option costs before building it |
