---
name: python-standard
description: Habits of model-written Python that the code does not need, when to annotate variables, and facts about Python 3.14, for code written without a line in the plan.
user-invocable: false
---

# Python standard

<scope>
This standard covers all code written without a line in the plan: bodies of functions and
methods, and code in a file outside functions — constants, global variables, code that
runs at import, small scripts.

It does not cover what the plan sets or what someone else checks: names of classes,
functions and fields; the types the plan sets (of parameters, return values, fields),
empty values and errors; the approach of functions with
logic; new functions and files; comments and docstrings; tests; anything the project's
linter or type checker reports.

Where the plan sets how something is done, follow the plan, even when this standard says
otherwise. If following this standard would need a change the plan owns — a type, a
signature, a new function — do not make it here: it is a question for the plan.
</scope>

<habits>
Code written by models tends to carry defensive checks and noise it does not need. Checks
belong where data enters the system: API requests, UI input, files, responses of external
services. Anything can arrive there. Inside the system, a check for the impossible usually
means someone misread what a function returns. The fix is the type, not the check; if that
type is set by the plan or by code outside this change, it is a question for the plan.

The list below shows the cases seen most often. It is a set of examples, not a checklist:
look at all of the code, not only for these items, and do not call code clean because none
of them appear.

- `dict.get(key)` where the key must be there. A missing key is a bug; index directly so
  it fails loudly.
- `isinstance` only to calm the type checker. Fix the type if this change owns it;
  otherwise `cast` it, since you know the type.
- `hasattr` / `getattr` when the type is known. Use the attribute.
- `assert` in production code. It disappears under `python -O`. If the case can really
  happen, raise an error; if it cannot, delete the line.
- `except Exception` that logs and goes on, or returns a default. Catch the specific error
  where something can be done about it, and let the rest propagate. The one place for a
  broad catch is the top of a loop or handler that must outlive one bad item, such as one
  telemetry message: log it with the stack trace and move to the next item.
- A failure returned as an empty value the plan gave another meaning, for example `None`
  meaning "no state yet" also returned when the request failed. The failure then looks
  like real empty data; let the error propagate.
- A function that returns a value and also changes what it was given or state outside it,
  against command-query separation (CQS). Return a new value, or change it in place and
  return nothing. Not a habit when the answer must come from the same step as the change:
  a lock or reservation that says whether it succeeded, `pop`, the id of a created record,
  a cache that loads on a miss. A fix that needs another return type or a second function
  is a question for the plan.
- `print` for diagnostics where the project has a logger; f-strings inside log calls. Use
  the project's logger and pass values as arguments. A script's own output to the person
  running it is what `print` is for.
- Logs that only say a line ran: "starting", "done", "got response".
- The same lines repeated with one value changed: loop over the values. Nested `if`s that
  each guard the next: return early.
- Settings read from the environment that nothing sets, and registries or factories with
  one entry. Use the value or the object directly.
- Own code for what the project, the standard library or an installed dependency already
  does. Look there first, in that order.
- Module-level state that changes while the program runs (caches, counters, registries),
  and work done at import: creating clients, opening connections, reading files, settings
  or the network. A constant table that nothing changes is fine.
- A type error silenced for the whole line. Suppress it only when fixing the type and
  `cast` both failed, and name the specific rule, in the syntax of the project's type
  checker.
</habits>

<variable_types>
This is only about variables: local variables in a body and variables at module level.
Parameters, return values and fields are always annotated; the plan sets them, and
nothing here changes that.

Annotate a variable when its type is not visible on the line and is a project or
library class. For example: a value taken from a dict, an attribute, or the result of
another function, `await` included. A built-in container of such a class
(`list[DeviceState]`) counts as that class. Write the full type, with `| None` when the
value can be missing. The reader then sees the type without hovering and can jump to the
class.

```python
device_state: DeviceState = states_by_device_id[device_id]
online_states: list[DeviceState] = [state for state in states if state.is_online]
```

An empty `[]`, `{}` or `set()`, and a `None` that gets its value later, do not show the
type either: annotate them, also when they will hold plain values. Without the annotation
the type checker builds the type from every later use and accepts a wrong one.

```python
latest_state: DeviceState | None = None
alarms_by_code: dict[int, Alarm] = {}
```

Do not annotate when the line already shows the type: a literal with a value, or a call
that names the class. Do not annotate plain values (`int`, `float`, `str`, `bool`) taken
from a dict or a function either.

```python
retry_count = 3
device_api_client = DeviceAPIClient(settings)
cold_tank_temperature_celsius = device.readings["cold_tank_temperature_celsius"]
```

Python has no place for an annotation in tuple unpacking, a `for` target, `with ... as`
or `:=`. Leave those names as they are; do not add a separate line to declare them.
</variable_types>

<examples>
<example>
Before:
```python
def build_daily_report(device: Device) -> DailyReport:
    try:
        cold_tank_temperature_celsius = device.readings.get("cold_tank_temperature_celsius")
        if cold_tank_temperature_celsius is None or not isinstance(cold_tank_temperature_celsius, float):
            cold_tank_temperature_celsius = 0.0
    except Exception:
        logger.exception("failed to read temperature")
        cold_tank_temperature_celsius = 0.0
    ...
```
After:
```python
def build_daily_report(device: Device) -> DailyReport:
    cold_tank_temperature_celsius = device.readings["cold_tank_temperature_celsius"]
    ...
```
Why: `readings` is filled when the telemetry message arrives, and that parser rejects a
message without this key. So inside the report a missing key is a bug. The `get`, the
`isinstance` and the `try` turned that bug into 0.0, and the report would show 0 °C as if
the tank had really been that cold.
</example>
<example>
Before:
```python
_device_state_cache: dict[str, DeviceState] = {}
_http_client = httpx.Client(base_url=settings.device_api_url)


def fetch_device_state(device_id: str) -> DeviceState:
    if device_id in _device_state_cache:
        return _device_state_cache[device_id]
    response: httpx.Response = _http_client.get(f"/devices/{device_id}")
    response.raise_for_status()
    state = DeviceState.model_validate(response.json())
    _device_state_cache[device_id] = state
    return state
```
After:
```python
def fetch_device_state(device_id: str) -> DeviceState:
    response: httpx.Response = clients.device_api.get(f"/devices/{device_id}")
    response.raise_for_status()
    return DeviceState.model_validate(response.json())
```
Why: the report calls this function once a day, so the cache saves nothing. It also keeps
serving the first state it saw until the process restarts, so later reports show an old
state. The client built at import reads `settings` the moment anyone imports the module:
if settings need environment variables, a test that only imports the module fails. And
the project already keeps this client in `clients`.
</example>
</examples>

<python_3_14>
These apply only if the project runs Python 3.14 or newer; the project states its version.

- Annotations are evaluated lazily. Do not add `from __future__ import annotations`, and do
  not quote forward references in annotations. Expressions that run at once, such as the
  first argument of `cast` or a base class, still need quotes for a name imported under
  `TYPE_CHECKING`.
- Import under `TYPE_CHECKING` only for a heavy import used just in annotations, or to
  break a real import cycle. Not where a library reads the annotations while running, as
  Pydantic models and FastAPI routes do: the name must exist then.
</python_3_14>
