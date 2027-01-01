---
name: process-cleanup
description: How an agent runs programs - which tests it runs, how it notices a program that hangs, how it waits for one to end, when a measured time counts, and how it leaves nothing running when it hands back.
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

<waiting>
Wait for a sign that the program's own end gives, also when it crashes. A search for its name
among the running processes, such as `pgrep -f`, also finds the command that waits, because the
name is in its command line too: that wait never ends. A word in the output, such as "passed",
never comes after a crash.
- Start each long run with the Bash tool's `run_in_background`, as a command of its own that
  writes a file when the program has ended:
  ```bash
  run="<folder>/<name>"; rm -f "$run.exit"; your-program > "$run.log" 2>&1; code=$?; echo $code > "$run.exit"; exit $code
  ```
  `<folder>` is a full path outside the repository, because your next Bash call may start in
  another folder. `<name>` is different for each program. Put no `&` after the program: the
  command would end before it. Pass a `timeout` well above what the run needs: in a session
  that nobody watches, Claude Code by default stops a background command after 10 or 30 minutes
  without one, and after 2 hours at most.
- Claude Code tells you when the command ends. Do your other work until then. When none is
  left, wait for the file in the foreground, also when Claude Code's message says not to sleep
  while waiting. If you end your turn instead, your last message may be taken for the finished
  work, and Claude Code may stop the program.
  ```bash
  run="<folder>/<name>"; for i in $(seq 20); do [ -s "$run.exit" ] && break; sleep 5; done; cat "$run.exit" || tail -n 5 "$run.log"
  ```
- This loop stops after 100 seconds. Set the limit near the time you expect, below the
  `timeout` of the loop's own Bash call. When it is reached, look at what the program has done
  since you last looked, and wait again only if it still moves.
</waiting>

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
