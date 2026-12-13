# Plan changes

Part of the executing-the-plan skill. Its rules bind like the skill itself.

<plan_changes>
A plan change comes from an implementer stop or a review finding marked "plan change". You
do not judge whether the change is good: you route it, record it and update the plan. Write
the `Plan change pending` line when it arrives, and `Plan change sent` when you send it.
1. By kind:
   - the domain or what the program does - the user;
   - the approach (a time limit, a size, retries, the order of calls, concurrency, where an
     error is raised and caught) - always the performance or reliability agent, then a short
     simplicity pass, even for one line;
   - a name, type, empty value, error, signature, or a new, removed or moved function,
     field, class or file - step 2 first. Its owning agent: a name - the naming agent; a
     type, an empty value or an error - the reliability agent, then simplicity; a signature
     or an entity - the simplicity agent.
   These are the plan check agents (plan-simplicity-check, plan-performance-check,
   plan-reliability-check), started in their plan change mode with the spec, the decisions
   file, the plan, the feature's copy, the change and a result file. Performance and
   reliability also get the plan check's simplicity result file; the simplicity pass after
   them also gets their result file. Performance also gets the paths of the files that hold
   what was settled before it: the plan check's performance file and simplicity verdicts
   file, the result files of earlier code checks, and the transcripts listed in `work.md`.
   A "Not checked" item in the result of any of these agents goes to the researcher before
   the next agent runs, as in the plan check. A question in any of these agents' "For the
   user" sections goes to the user before the next agent runs; the agent that asked is
   resumed with the answer and writes the text it changes, or "No plan change".
   The naming agent is plan-naming-check in its build mode.
2. Search the plan's later tasks and the spec for the old and new name. Take whether it is
   used outside the task's files, and whether it is public, from the reviewer's or
   implementer's report. It goes to the owning agent if anything is found, if the report
   does not say, or if the report gives more than one change. Otherwise apply the one
   proposed change as your decision and write the `Local plan change` line. When the
   owning agent or the user decides, write the `Plan change decided` line.
3. After any decision, change the plan, including later tasks that mention what changed,
   and write `Plan change applied: <item>` in the same step.
Before the code checks, send every local change not sent yet to its owning agent:
functions, types and signatures go to the code-check agents with the code; names go to the
naming agent in one call, if there are any. Write `Local plan changes sent: <stage>`.
</plan_changes>
