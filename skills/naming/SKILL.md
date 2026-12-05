---
name: naming
description: How to choose names for classes, functions, fields, variables and tests, in any language.
user-invocable: false
---

# Naming

Names meet the bar of Google's style guides and of Google's readability review.

<principle>
A name says what the thing is or what it does, clearly at the place where it is read. It is
clear about what it refers to and precise about what it does not refer to.

Length follows clarity, not a rule. Use as many words as it takes to say what the thing
is, and no more. Do not look for the shortest name, and do not make one long on purpose.
When unsure, a little too long beats too short.

How clear a name must be on its own depends on how far it is seen. A class, a function or
a field is read in other files, so it must be clear by itself. A variable that lives for a
few lines can lean on the code around it.
</principle>

<examples>
- `Device` is one word because one word says it.
- `DeviceUpdateRequestReservation` and `DeviceUpdateRequestRefusal`, not `Slot`, or
  `Granted` and `Refused`. A slot of what? Granted what?
- `reserve_request` and `cancel_reservation`, not `take`. `take` does not say what is taken.
- `requests_left` as a field read elsewhere, not `left`. Inside a short loop that counts
  the remaining requests, `left` can be clear enough.
- `seconds_until_allowed`, not `wait`. `wait` reads like a command and says neither until
  what nor in what unit.
</examples>

<leave_out>
A name does not carry:
- The type. `names_by_id`, not `id_to_name_dict`; `holidays`, not `holiday_date_list`.
- What the surrounding class already says, when the name is always read together with it.
  In `AnnualHolidaySale` the field is `rebate`, not `annual_sale_rebate`: it is read as
  `sale.rebate`.
- Words that add nothing, in a name that lives long: `data`, `info`, `object`, `helper`,
  `util`, `processor`, when the name means the same without them. `user.birth_date`, not
  `user_data.user_birthday_date`. A word that is the domain's own term, such as a device's
  state, is not empty.
- Abbreviations a reader outside the project would not know, or words with letters
  dropped (`cstmr_id`). Well-known ones such as `id`, `url` and `http` are fine.
</leave_out>

<one_thing_one_name>
One thing has one name everywhere. If the project has a glossary of terms, use its words.
If the code already calls something a `reservation`, a new place does not call it a
`booking`. A word is shortened the same way everywhere: not `config` in one place and
`cfg` in another.

One name means one thing in the same code. Where two things could share a word, such as
the graph state and a device's state, each gets its own name.
</one_thing_one_name>

<by_kind>
- A function is named by what it does, not by when it is called: `add_item_to_cart`, not
  `handle_click` or `on_click`.
- A class is named by what it is: a noun.
- A value nobody reads, such as a part of an unpacked tuple or a loop counter, is `_`.
  Every value that is read gets a real name.
- A test name says the case and the expected result:
  `test_create_user_raises_duplicate_email_error_when_email_exists`. If the expected result
  needs "and", the test checks two behaviors: split it.
</by_kind>

<given_names>
A name set by something outside the code is kept as it is: a framework hook, a parameter of
an interface or method being implemented or overridden, a key in external data.
</given_names>

<renaming>
A name that no longer fits what the code does gets a new name. A name the plan set changes
only through the plan.
</renaming>
