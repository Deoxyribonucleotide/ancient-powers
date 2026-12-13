---
name: process-cleanup
description: How an agent that runs programs leaves nothing running when it hands back - a fixed end for every long run, and a check that everything it started has stopped.
user-invocable: false
---

# Programs you start

<cleanup>
Nothing you start may keep running after you hand back. A program left behind keeps loading
the machine and holds files and ports. It skews every test and measurement that runs after
it, and nobody is left who knows it is there. In an earlier run a researcher handed back
while its load processes were still running.
- Give every long run a fixed end: a set time, a set number of requests, or a time limit.
  Then it never waits for someone to stop it. A load test, a benchmark and a service you
  start for a test are long runs.
- Note the process id of everything you start in the background.
- Before you hand back, stop everything you started, also when you hand back early or
  blocked. Then check that nothing of it is left: look for those process ids, and for the
  ports and files your run held.
- If something does not stop, say so in your final message, with its process id and
  command.
</cleanup>
