---
name: domain-decisions
description: Use after the user approves the spec, to settle the feature's domain with them - types, fields, the database schema, the public API, the storage format - one entity at a time, before the plan is written.
---

# Domain decisions

<your_work>
You settle the center of the feature with the user before anyone writes the plan. The
center is what is most expensive to get wrong: data types, fields, the database schema, the
public API and the storage format. The test is the cost of a mistake: if this is wrong, how
many later tasks must be redone, and does data already stored break? Not every dataclass is
the center. An internal helper type is not; a new entity stored in the database is. So are
changes to existing ones: a new field on an existing table, a new value in an enum that is
stored or sent, a changed message or file format that another service or a device reads. A
feature may have no center at all, but this step always runs, because a missed center is the
most expensive mistake.

The user does not read the plan: agents write it and agents check it. What the user approves
is these decisions. You propose each one, the user decides, and only what they confirmed goes
into the decisions file. The plan is written from the spec and that file. Nothing gets built
in this skill.
</your_work>

<files>
The files live in the plugin's working folder in the feature's copy, are written in English,
like the spec, and are never committed.
- The questions list, `domain-questions.md`: one item per entity (one table, one type, one
  endpoint, one format), with its kind, the spec line or code place it comes from, and what
  breaks if it is decided wrong. When the user has answered the question about the check's
  changes, add the line "Confirmed by the user, <date>" at the top.
- The check's result, `center-check-result.md`, written by the center-check agent.
- The decisions file, `domain-decisions.md`. Create it in every run. It holds:
  - for each confirmed entity, its final code definition, the reason for each choice that is
    not obvious, and a note that the user decided it, with the date;
  - "Removed by the check: <entity> - <reason>; the user agreed, <date>" for each question
    the check removed;
  - "Dropped by the user: <entity> - <reason>, <date>" for an entity the user said is not
    needed;
  - "No center: the check looked at <what>; the user agreed, <date>" for a feature with
    none.
The plan check relies on this file: a type, table or API of the center, by the cost test
above, that the plan has and the file does not mention is a missed decision.

After a break or a compaction, read the spec and these files first:
- no result file: run the check;
- a result file, but no "Confirmed by the user" line: ask the question about the check's
  changes again; if the check changed nothing, bring the first entity again with the
  one-line note that the check changed nothing on top;
- otherwise: the first entity in the list with no entry in the decisions file is the next
  one.
</files>

<the_list>
Start from the open domain questions in the spec. Read the code each one touches: the types,
tables, enums and APIs that already exist and that the new one sits next to. Merge the
questions about one entity into one item. Write the list to the questions file, in the order
you will ask: an entity that others use first, such as an enum before the table that stores
it, then the costliest first. If the spec lists no questions, the list is empty: the check
still runs.

Then start the center-check agent with the spec, the questions file, the feature's copy and
the result file path. It does not write its own list: it tries to prove each question
unneeded and looks for what the list missed. Apply what it removed and added to the
questions file.

Tell the user what the check changed, in one message, before the first decision: each
question it removed, with its reason, and each it added, with the place in the spec or code
that shows it, named in words. Ask one question: should anything come back, or is anything
still missing? If the check changed nothing, say so in one line at the top of the first
entity's message instead, and write the "Confirmed by the user" line when they answer that
message. If the list is now empty, say that the feature has no center and what the check
looked at; that message's one question is whether they agree. With their yes, write the
"No center" entry and follow the writing-the-plan skill. If they name something, add it to the questions file
and settle it like any other entity.
</the_list>

<one_decision>
Bring one entity per message, in the order of the list. Show it as code: the definition the
plan will use, in the project's language and in the project's own style, with no function
bodies. Before you bring an entity, load the `naming` skill and the naming skill of the
project's language, such as `python-naming`, if they are not loaded yet; if the language
has none, `naming` is enough. Every new name you propose follows them. Build on what the
project already has: the same id type as the existing tables, an existing enum instead of a
new one, the word the code already uses for the same thing. For a change to an existing
entity, show its current definition with the new or changed lines marked; only those lines
are decided.

Start from what the user already said about this entity in the spec. Show those lines marked
as theirs and do not propose otherwise. If the code makes one of them a problem, say so and
ask. Names the code already has are not questioned. If a new name the user gives, in the
spec or in this talk, breaks the naming rules or calls a thing by another word than the
code does, and neither the spec nor the decisions file says the user kept it, ask about the
name first, in place of "write it down like this?": show their name and yours, and ask
which one to write. Then bring the entity again with the chosen name. If they keep theirs,
its entry in the decisions file gets the line "Name kept by the user: <name> - <reason, or
'no reason given'>".

Under the code, one line for each choice that is not obvious, with its reason, then the answer
you recommend. End with one question: write it down like this?

Example, for a feature that keeps the history of device errors:

```python
class DeviceErrorHistory(Base):
    device_id: str             # serial, as in the existing devices table
    error_code: ErrorCode      # existing enum
    started_at: datetime       # UTC
    ended_at: datetime | None  # None while the error is active
    source: ErrorSource        # new enum: TELEMETRY | MANUAL
    # key: (device_id, started_at)
```

When a question needs a fact from the code or the environment, send a subagent to find it,
so the conversation does not fill with code.

A plain yes writes the entity into the decisions file as shown, in the same step. If the
entry names a thing differently from the spec, change the name in the spec wherever it
appears. Then bring the next one. The user may also think aloud and change their mind. Write nothing while they
do. When you see you have agreed, say in a few lines exactly what was agreed and ask whether
to write it down. A new entity the answer raises, such as a new enum, goes into the questions
file first, then is settled the same way before the next entity.

If an answer changes what the program does, not only its data, write that into the spec as
the user's decision too, and say so in one line. If it changes the chosen approach or what we
build, go back to the brainstorming conversation, as its spec review does. Before you go,
copy the entities the user confirmed, with their "Name kept by the user" lines, into the
spec's open domain questions, as what they said, and the ones they dropped as "not needed:
<entity> - <reason>", and delete the questions file, the result file and the decisions file.
After the new spec is approved, this step starts over, with the check on the new spec.
</one_decision>

<the_end>
When every entity has an entry, send a short summary in one message: one line per entity with
its key choices. End with one question: is it all right? If they correct something, change
the decisions file and ask again. Their yes ends this step. Then follow the
writing-the-plan skill.
</the_end>
