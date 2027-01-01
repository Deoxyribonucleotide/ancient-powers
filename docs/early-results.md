# Early results

Before the real comparison we ran our plugin, ancient-powers, on a test task: write a key-value store, a
program that keeps data in a folder on disk. We wanted to see where the plugin does not work as
intended, and to fix the weak spots first.

That is why it ran five times: a run, fixes, the next run. Plain Claude and superpowers ran once each,
to have something to compare with. We change nothing in them, so there was no reason to run them again.

The table shows superpowers 7.0.2 and the last run of ancient-powers, version 0.3.1:

| | Plain Claude | Superpowers | ancient-powers |
| --- | --- | --- | --- |
| Hidden tests passed | 100% | 100% | 100% |
| Successful attempts to break the program: Ctrl-C, a full disk, damaged files and others | 37% | 39% | 16% |
| Different errors left in the code | 15 | 14 | 7 |
| Of these, lose or spoil data silently | 5 | 5 | 1 |
| Of these, keep the store from opening or hang the program | 5 | 4 | 2 |
| Working time | 22 minutes | 22 minutes | 16.3 hours |
| Cost | $4.2 | $4.5 | $297 |

All three pass the ordinary tests. The difference shows only when someone tries to break the program.

Superpowers was installed but did not start its own process, so its column says little about superpowers
itself. Ancient-powers did the same in an earlier run, and we fixed that. More on the [page about clean
code](clean-code.md).

## Where the 16 hours went

About half of the time went into one thing: that no data is lost when the program is interrupted
halfway, above all by Ctrl-C.

The task asked that data survive a sudden stop of the program. It does not mention Ctrl-C; the agents
proposed that themselves. And you can press Ctrl-C at any moment. For example, the new file is already
written and the old one is not deleted yet. There are a great many such moments. The agents looked for
them, fixed the code, and then tested the fixes again.

So the time was not wasted. We ran 2,400 small programs for each of the three and pressed Ctrl-C several
times in each, at the worst moments. With plain Claude and with superpowers about one in four broke: the
data was wrong, the program hung, or the store no longer opened. With ancient-powers none broke.
Sometimes the store had to be opened again after a Ctrl-C, but the data was all there.

Not everything went well. When a time limit interrupted the program instead of Ctrl-C, about one store
in ten did not open afterwards, with all three. And for almost an hour the agents just waited for
programs that had already ended.

## Is it just more work?

Maybe. Ancient-powers worked for 16.3 hours and cost $297. Plain Claude and superpowers worked for 22
minutes and cost a little over $4 each. With the same budget, they might do just as well.

But we can't simply give them that budget: they stop by themselves when they think the work is done. We
will try to find a fair way to test this at the very end, after the comparison.

## In real work

On my tasks at work the plugin never runs for 16 hours. These are the features I have built with it so
far:

| | Small | Medium | Large | Test task |
| --- | --- | --- | --- | --- |
| Lines of code without tests | 50 | 150 | 800 | 1,450 |
| Discussion with me | 1.1 hours | 1.4 hours | 1.7 hours | 0.3 hours, a model answered for me |
| After that, until the code was finished | 0.5 hours | 1.8 hours | 5.6 hours | 16 hours |

The discussion is only the part with the plugin. I had been thinking these features through for weeks
before.

It is not that the plugin is faster there. The tasks are smaller and simpler: we don't write something every day
that has to survive Ctrl-C at any moment.

**My opinion.** I already use ancient-powers in my real work, and I am very, very happy with the result.
We discuss everything that matters at the very start, and the code is then built on top of that, the way
I want. I did not ask for a single fix in the finished code of these features. The snowball of AI slop
that drove me mad is gone.

## How we counted

- The table shows one run each. That is too little for conclusions, so the comparison uses [other
  tasks](benchmark.md), and this one is not part of it.
- We improved the plugin on this very task, and the task suits it: the plugin looks on purpose for what
  happens when something fails.
- There were 38 attempts to break the program, all written from the text of the task. The list of errors
  also uses attempts from ancient-powers' own testing, which favours it.
- Plain Claude and superpowers wrote their code on Windows, and we tried to break all three programs on
  Linux. Four of the attempts that only these two failed use fork, which Windows does not have.
- Lines of code are without comments and blank lines. Time is the agents' work, without waiting for me
  and without nights.