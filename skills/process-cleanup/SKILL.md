---
name: process-cleanup
description: How an agent runs programs - which tests it runs, how it notices a program that hangs, when a measured time counts, and how it leaves nothing running when it hands back.
user-invocable: false
---

# Programs you start

<which_tests>
Run only the tests that belong to your change or answer your question. The project's full
test suite is run once after a change by the coordinator, the agent that gives you the work.
A second run on the same code only costs time. The exception is a question about the full
run itself, such as a test that fails only when all tests run together.
</which_tests>

<hangs>
A hung program looks like a slow one until you check, and everybody waits for it meanwhile.
- When a program, or one case of a run, can wait for ever, such as on a lock, a reply or
  input, give it its own limit, several times what it normally takes. Stop a case that goes
  over it, record it as a hang, and go on with the rest. If it cannot be stopped from inside,
  run it in its own process.
- This limit finds a hang. It does not limit the work: a run that still moves gets the time
  it needs.
- Start a long run in the background and make it write its progress to a file as it goes.
  Look at the file early, and again while it runs. Stop a run that no longer moves.
</hangs>

<measured_time>
A benchmark, a test with a time limit and an attack at a moment set by the clock go wrong when
something heavy runs beside them. The prompt says when other agents run programs at the same
time. Then:
- Look at the processor's load before you measure. While it is high, do your other work.
- A test that goes over its time limit under such load has not failed yet: run it again when the
  machine is quiet.
- If the machine is still busy when the rest of your work is done, do not wait. Say in your final
  message what still needs a quiet machine: the coordinator resumes you for it.
</measured_time>

<cleanup>
Nothing you start may keep running after you hand back. A program left behind keeps loading
the machine and holds files and ports. It skews every test and measurement that runs after
it, and nobody is left who knows it is there. In an earlier run a researcher handed back
while its load processes were still running.
- Give every long run a fixed end: a set time, a set number of requests or cases, or a time
  limit well above what the work needs. Then it never waits for someone to stop it. A load
  test, a benchmark and a service you start for a test are long runs.
- Note the process id of everything you start in the background.
- Before you hand back, stop everything you started, also when you hand back early or
  blocked. Then check that nothing of it is left: look for those process ids, and for the
  ports and files your run held.
- If something does not stop, say so in your final message, with its process id and
  command.
</cleanup>
