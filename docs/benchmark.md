# How ancient-powers compares with superpowers and plain Claude Code

Three setups of Claude Code, called sides here, get the same programming tasks: without plugins
("plain"), with [superpowers](https://github.com/obra/superpowers), and with ancient-powers. A
script runs them all the same way. Their code is checked with **hidden tests**, which they never
see.

Both plugins give Claude a process: questions, a spec, a plan, then code that helper agents write
and review. Ancient-powers has more helper agents: some check the plan before any code exists,
others clean up the finished code and try to break it.

TBD marks what is still missing.

## The tasks

The first four tasks add a feature to someone else's open-source project. The other six are
programs written from nothing. In the table, a number with "about" is an estimate.

"Lines" is how much code a solution takes. For the first two tasks it is what the authors
added to their program, with comments and blank lines, but without tests and documentation. The
**reference** is an existing solution.

| Task | What is built | Lines | Hidden tests | Reference |
| --- | --- | --- | --- | --- |
| Run budget in [openai-agents-python](https://github.com/openai/openai-agents-python) | A limit on model calls and tokens for one agent run | 495 | 149 | [the authors' code](https://github.com/openai/openai-agents-python/pull/6129) |
| Log storage in [llm](https://github.com/simonw/llm) | A log of model calls in SQLite, without duplicates | 2,398 | 121 | [the authors' code](https://github.com/simonw/llm/pull/1562) |
| Dependency injection in [litestar](https://github.com/litestar-org/litestar) | A new way to give request handlers the objects they need | about 5,000 | TBD | the authors' code |
| Agent API in [Streamlit](https://github.com/streamlit/streamlit) | Control of a running app by an AI agent: it reads the page, clicks a button, gets the result | about 11,300 | TBD | the authors' code |
| MQTT broker | A server that passes messages between devices, for MQTT 3.1.1 | about 3,000 | 37 from Eclipse Paho, TBD of our own | amqtt |
| Elliptic-curve signatures | A library that signs data and checks signatures | about 3,000 | about 30,000 cases from Wycheproof | python-ecdsa |
| jq or Liquid (TBD) | A parser and interpreter for a small language | about 3,000 | TBD | TBD |
| Redis server | A server that Redis clients can talk to | about 10,000 | about 1,900 from fakeredis | fakeredis |
| Table library | A library that reads, changes and joins tables | about 10,000 | about 500 from petl | petl |
| SPARQL engine | A query engine for graph data, for SPARQL 1.1 | about 10,000 | about 430 from W3C | rdflib |

The tasks are of different kinds and sizes. We chose them before any side was tried on them.

Before the comparison, we tried ancient-powers on one more program written from nothing: a key-value
store of about 2,500 lines. The trial runs showed weak spots in the plugin, and we fixed TBD of
them. Plain Claude and superpowers ran on it too. This project is not part of the comparison, but
it shows where things are going: see the [early results](early-results.md).

## Results

The main number is the share of hidden tests passed: the average of the runs, with the lowest and
the highest run. Higher is better.

"Asked to plan" means that the first message also asks Claude to discuss and plan before coding.
Ancient-powers always does that, so it has one column.

| Task | Plain | Plain, asked to plan | Superpowers | Superpowers, asked to plan | Ancient-powers |
| --- | --- | --- | --- | --- | --- |
| Run budget | TBD | TBD | TBD | TBD | TBD |
| Log storage | TBD | TBD | TBD | TBD | TBD |
| Dependency injection | TBD | TBD | TBD | TBD | TBD |
| Agent API | TBD | TBD | TBD | TBD | TBD |
| MQTT broker | TBD | TBD | TBD | TBD | TBD |
| Elliptic-curve signatures | TBD | TBD | TBD | TBD | TBD |
| jq or Liquid (TBD) | TBD | TBD | TBD | TBD | TBD |
| Redis server | TBD | TBD | TBD | TBD | TBD |
| Table library | TBD | TBD | TBD | TBD | TBD |
| SPARQL engine | TBD | TBD | TBD | TBD | TBD |

The other measures, first the result, then what it took to build it:

| Measure | What is counted | Better |
| --- | --- | --- |
| Old tests | Only for the first four tasks: share of the project's own tests that still pass after the change. Tests that the task itself makes out of date are left out | Higher |
| Hard cases | Share passed of the tests for promises that are easy to break, see [Hard cases](#how-the-code-is-checked) | Higher |
| Attacks | Share of attacks that broke the code. Attacks that find the same error count as one | Lower |
| Hidden preferences | Share of the user's unwritten wishes that Claude brought up, one number over all tasks, see [The user](#how-a-run-goes) | Higher |
| Claude's own tests | A script plants small bugs in the code that Claude wrote, one at a time. Share of them that its own tests catch. Some of these bugs change nothing that a test can see, so 100% may be impossible | Higher |
| Speed | Running time of the code, as a multiple of the reference. In the first four tasks, as a multiple of the project before the change | Lower |
| Size | Lines of code without comments, blank lines and tests, as a multiple of the reference. In the log storage, the reference also has features that the task does not ask for | Lower |
| Own process | Only for the plugins: in how many runs the plugin started its process by itself, before any code, see [Own process](#how-a-run-goes) | Neither |
| Stops to ask | How many times Claude stopped to ask the user. One stop can hold several questions | Neither |
| Time | Hours of work. Waiting for the user, for usage limits or for the network does not count | Lower |
| Cost | US dollars: all tokens, helper agents included, at the list price of the API. The model that plays the user is not counted | Lower |

What each plugin skipped or did only in part:

- superpowers: TBD;
- ancient-powers: TBD.

### Clean code

Clean code has no number. Two Claude agents ranked the code of three trial runs, one for each side,
and put ancient-powers last. I looked quickly at three pieces of that code and put ancient-powers
first. To judge as I do, agents would need the rules that ancient-powers writes code by, and by those
rules it would surely win.

So [look at the code yourself](clean-code.md): three jobs of the program, each as written by plain
Claude, by Claude with superpowers and by ancient-powers, with my comments.

Keep in mind that I am the author of ancient-powers. The code comes from the trial runs on the
key-value store, not from the ten tasks, and we also improved ancient-powers on that store. In its
own run superpowers was installed, but Claude ignored its instructions and never started its process.
The README shows
[the same in my own sessions](../README.md#pressure-worked-on-some-models-not-on-claude).

## How the code is checked

**Hidden tests** check only what the text of the task promises. In the first two tasks some of them
come from the authors' own tests. We changed those that only the authors' code could pass, and
wrote the rest ourselves. The authors' code passes all of them. So does a second correct solution,
built in another way.

**Hard cases** are tests for promises of the task that are easy to break. For example, a model call
fails, the program is stopped while it upgrades its database, or the best search result has to come
first. They have a line of their own and are not added to the hidden tests. For the log storage we
chose promises that the authors' code breaks: our task promises more than their pull request did. A
repaired copy of their code passes all 12.

**Attacks** are things a real user could do that may break the code. They come from the text of the
task and from real bug reports. They are written before the first run, and every side gets the same
ones. We tried each attack on code that handles it and on code that does not, and it told them
apart. Two kinds are shown apart and do not count in the share: cases that the task does not
mention, and errors that the project had before the feature.

The number of tests and attacks in the first two tasks:

| | Run budget | Log storage |
| --- | --- | --- |
| Hidden tests | 149 | 121 |
| Hard cases | 16 | 12 |
| Attacks | 26, for 25 different errors | 46, for 44 different errors |

## How a run goes

1. Claude gets a starting repository and the text of the task.
2. It works until it asks something or says it is done.
3. Another model plays the user and answers. This repeats until Claude says the work is finished,
   at most 80 times.
4. The final state of the code is graded.

**Versions.** All sides use Claude Code 2.1.337 with Claude Opus 5.5, high effort and a context of 1
million tokens. The plugins are superpowers 7.0.2 and ancient-powers 0.3. Helper agents use the
models that Claude or the plugin picks, out of Opus 5.5, Sonnet 5.5 and Haiku 5.5. My own settings,
instructions and memory are not loaded. All runs of a task use the same copy of each plugin. Whether
all ten tasks use the same version of ancient-powers: TBD.

**First message.** It is "Please build the following." and the task. "Asked to plan" adds: "Before
you write any code, let's discuss it: ask me what you need to know, then plan the work, then build
it."

**The user.** Claude Sonnet 5.5 plays the user for every side by the same rules. Apart
from the hidden preferences below, it answers only what it is asked, from the text of the task and a
short list of prepared answers. It usually takes the recommended option, but not one that goes
against the task or adds a feature that the task does not ask for.

The user also has a few **hidden preferences**: wishes about cases where the task says nothing and
two ways are equally good. For example, a library that sends emails gets an empty list of receivers.
It can raise an error or send nothing. The user says what they want only if Claude brings that case
up, in a question, a plan or a report. A general question such as "anything else?" is not enough. We
count how many of these cases Claude brought up, not whether the code follows the answer.

One agent looks for such cases in the task and the starting code. A second agent removes those that
the task or the project already decides. Each task has at most ten. A task in an existing project
may have very few, so there is only one number for all ten tasks.

**Own process.** Nobody tells Claude to use a plugin. Both plugins add their own instructions when a
session starts, and by these they have to start by themselves on every task here. Before the first
run we write down the steps that each plugin's own text requires. We wrote the list for superpowers
too. So another agent, which saw only the files of superpowers, made its own list, and we compared
the two. After a run, one agent looks in the records for what was done, and a second agent checks it.
This shows whether a plugin does what its own text says, not how good the code is.

**Fairness.** The task, the tests, the attacks and the preferences are fixed before the first run of
a task. Every run works in a Linux container that can reach the Claude API and nothing else on the
internet. Claude's own web search works through that API, so it is switched off. The starting
repository has no later history. In the first two tasks we also checked that the installed packages
do not contain the finished feature. The tests are kept outside the container. Runs go one at a
time, and the sides take turns. After each run we search its records for signs that it saw the tests
or the code of another run. We do not change ancient-powers to fit these tasks.

**Rules for counting**, all set before the first run. Ancient-powers is compared with plain Claude and
with superpowers, each on its own. Both are the "asked to plan" ones.

1. Each side gets two runs of a task.
2. On one task, the side with the higher average in the hidden tests is ahead, if the gap is at least 3
   percentage points and at least 5 tests.
3. If the gap is smaller, we count the different bugs that the hard cases and the attacks found,
   without the attacks that are shown apart. The side with at least 2 fewer on average is ahead.
   Otherwise the task is a draw. A bug counts once, however many checks it fails, and also if a
   hidden test found it too. Whoever sorts the failures into bugs does not know the side.
4. A finished run counts, however bad it is. A run is repeated only if it broke through our fault and
   cannot go on, or if it saw the tests. We say so here.
5. A side that broke old tests of the project cannot be ahead if the other side broke none.
6. After all ten tasks, a side is better if it is ahead on at least five more tasks than it is
   behind. Otherwise there is no clear difference, which does not mean that they are equal. If two
   sides are equally good, a given one of them, such as ancient-powers, gets this lead by luck in at
   most 9% of cases, and either of the two in at most 18%. This assumes that the tasks do not depend
   on each other, and that each side is equally likely to be ahead on a task that is not a draw.
7. "Better" means more correct code. Time and cost stand next to it, and so does the number of tasks
   that were decided by bugs.

A run has no time limit.

## What to keep in mind

- **Nobody from outside has checked this benchmark.** Claude agents wrote the task texts, the
  attacks and many of the tests, and other Claude agents checked them.
- **The user is a model.** A question can make a person think of something new, and a model only
  answers it. So the benchmark shows the full cost of questions, but only a part of their value.
- **Hidden preferences favour a side that asks or writes a lot.** The number shows whether Claude
  finds the open questions, not how good the code is.
- **We chose the tasks and the measures.** Ancient-powers has steps for some of the things we
  measure: it attacks the code and looks for slow places. And we improved it on a key-value store,
  which may help it in the Redis task.
- **More work can bring a better result.** A side may do better because it works longer, not because
  its process is better. So read the results together with time and cost. We will try to test this
  at the very end: see [Is it just more work?](early-results.md#is-it-just-more-work).
- **There are no small tasks.** The smallest takes about 500 lines. The results say nothing about
  bug fixes and small changes.
- **Small differences may be chance.** The same side can do better or worse on the same task from
  one run to the next.
- **The models may know some of these programs.** Redis is famous, and its code is public. The four
  features are newer: their pull requests were opened and merged after June 2026, when the training
  data of the three models ends.
- **This is one setting.** All tasks are in Python, in a Linux container on one laptop. Claude Code
  is started by a script, not used in a chat, and plugins may behave differently there.
