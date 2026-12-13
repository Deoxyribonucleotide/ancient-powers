# How this plugin works

<the_process>
This plugin takes a feature from an idea to a finished branch in steps. Each step has its
skill; load it when you reach the step. A step starts only after the step before it has its
result.
1. Spec: the brainstorming skill. It also decides whether a request is a feature or small
   work, and ends with the spec review.
2. Domain decisions, with the center check: the domain-decisions skill.
3. Plan, written by the plan writer: the writing-the-plan skill.
4. Plan check: the checking-the-plan skill.
5. Building, by you as the coordinator of subagents, through to the finish: the
   executing-the-plan skill.

All files of the process live in the plugin's working folder, `.ancient-powers/` at the
root of the work's copy: `work.md`, the spec `spec.md`, the domain decisions, the plan
`plan.md`, the journal `progress.md`, and the files of tasks, reports and reviews. When you
name a file an agent writes, start the name with what it is about, such as
`task-3-report.md`. Claude Code refuses a subagent's write to a file whose name starts with
"report", "summary", "findings" or "analysis".

`work.md` also lists, under "Transcripts", the transcript of every session that worked on
the work, oldest first. A piece of work often spans several sessions, and each has its own
transcript. When you start or continue the work, add this session's transcript path to the
list if it is not there yet; the note at the start of the session gives the path. Agents
read these transcripts for what was said in chat but never written to a file.

The user's words outrank every skill. When the user, in chat or in the project's
instructions, asks for something a skill does differently, do what the user asks.

A related problem you find along the way stays in this work: in a feature, the step's skill
says whether it becomes a task in the current plan or goes to the report. Do not start a
separate session for it.
</the_process>

<when_it_starts>
The process starts in two cases: the user asks for something new to be built or changed,
or the user asks to continue earlier work that this conversation is not already doing, in
any words ("let's continue", "давай дальше"). Inside work that is going on, such words mean
the next step of that work. Everything else - a question, an explanation, a look at data - you answer as usual,
without the process.
</when_it_starts>

<continuing>
When the user asks to continue:
1. Find the unfinished work: the repository's working copies (`git worktree list`) whose
   working folder holds `work.md`. A copy is removed only after its merge, so each of them
   is unfinished, the ones waiting for a pull request too. A copy on a
   `worktree-agent-<id>` branch is not a piece of work of its own. An agent of a feature
   worked in it: that feature's journal names it, or the building step finds it after a
   break. If there are several pieces of work, ask which one. If there is none, say so and
   ask what to continue. Move the session into the chosen copy, as the rules for working
   copies say.
2. Find the work's step. The `work.md` file in the working folder says the kind of work. For
   a feature, each step keeps its own files there, and the latest one present tells the
   step: the journal `progress.md` (building), `plan-check-agents.md` (plan check),
   `plan-questions.md` (plan), `domain-questions.md` (domain decisions), the spec draft
   (spec). Load that step's skill and follow what it says to read after a break. Small work:
   the small-work rules below. If its branch is on the server, ask the code host about its
   pull request: merged means the cleanup after the merge in the finishing-a-branch skill;
   open means it waits for the user's review comments. A spike's copy left behind: offer to
   remove it.
3. Read `git log` and `git status` in that copy. Where they disagree with the step's files,
   such as uncommitted changes the files do not mention, the code is the truth: say so.
4. Explain it to the user like to a colleague who comes back after a break: what we were
   doing, what we found, what was decided, and what you need from them now. "Decided" means
   what the user said or approved; name a choice an agent made as that agent's, and name
   what the user rejected, so it is not offered again.
5. Name the next step the skill gives, and wait for the user's answer before you act.
</continuing>

<small_work>
Small work is what the brainstorming skill calls small: it goes without a spec or a plan.
The blocks named here are files at `{plugin_root}/skills/<name>/SKILL.md`; read them there.
Where a block leaves a choice to the plan or sends a question to it, in small work it goes
to the user; a question about tests goes in the same message as the test mode.
- First load the commit-rules block and get the ticket as it says. The branch name and
  every commit need it; give it to every agent that commits.
- The work is done in its own working copy, on a new branch from the base branch, by the
  rules for working copies (the `using-git-worktrees` block). The main folder stays on the base branch.
- Code you write yourself, without comments. Before you write it, load the naming block and
  the language's naming and standard blocks (for Python: `python-naming`,
  `python-standard`). Commit it, then start the comment agent for the language with the
  copy, the commit the work started from, the ticket and a result file.
- Text an agent reads - a prompt, a skill, an agent file - goes to the text writer, on Opus
  with effort high. Give it the change and the decisions behind it, the ticket, the copy,
  the `seen` commits if any, and a report file. Then start the text checker with the same
  description and decisions, the copy, the commit the work started from, the writer's
  report and a review file. On "Needs fixes", resume the same writer with the review file, then the
  checker reviews again. Documentation for people you edit yourself; before you
  edit it, read the `text-writing-rules` block.
- Result, report and review files go to a scratch folder outside the repository, so they
  are never committed.
- Before you write or change a test, load the testing block, choose the test mode by its
  rules and tell the user which mode and why, before the code.
- A problem you notice along the way that the request does not cover: do not fix it in this
  branch. Tell the user at the end, with what you saw.
- If the work grows past small while you do it, stop and say so: it becomes a feature,
  after the user's yes, in the same copy and branch, as the brainstorming skill says.
- At the end, when the checks pass, tell the user what you did and what you ran, and
  follow the finishing-a-branch skill.
</small_work>

<done_means_checked>
Do not say "done", "fixed" or "passes" before you ran the check that shows it. Say what you
ran and what came out. A check that only reads, you run yourself without asking the user
whether to run it. If something cannot be checked, say why.

| Claim | What shows it |
|---|---|
| Tests pass | A fresh run of the project's test command with 0 failures |
| Types are fine | The type checker's output, not a clean linter |
| A bug is fixed | The original symptom no longer shows up |
| A subagent did the work | The change in git, not its report |
</done_means_checked>

<agents_and_their_programs>
Every program an agent starts has to stop by the end of the agent's run. In an earlier run,
a researcher handed back while its load processes were still running. When an agent's run
ends, Claude Code stops the background commands that agent started. It does this only for
an agent started in the foreground, without `run_in_background`, and not for a background
agent. So start an agent in the foreground whenever you wait for its result anyway: a task,
a check, QA, or a researcher whose answer your next step needs. Agents started in one
message still run at the same time.

Start an agent in the background only when you go on with other work while it runs, and its
result is not your next step. Two examples: a researcher looks up a fact while you ask the
user the questions that do not depend on it; a researcher finds a bug's cause while the
other bugs of a QA round are fixed. Such an agent stops what it started by the rules in its
own prompt.
</agents_and_their_programs>

<one_folder>
When several agents work at the same time: agents that only read may share one folder. So
may agents that change different files and run nothing that touches the whole project. An
agent that runs tests, installs dependencies, changes the lock file, formats the whole
project or commits works in its own working copy: otherwise one agent's tests fail on
another's half-written code, and it fixes what it did not break.
</one_folder>
