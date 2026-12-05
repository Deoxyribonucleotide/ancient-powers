---
name: python-docstrings
description: How the comment agent writes Python docstrings and comments.
user-invocable: false
---

# Python docstrings

<style>
Docstrings are prose, in the style of the Google C++ guide: a first line that says what the
function does, then the contract in plain sentences. Write sections only where they add
something the signature does not show.

- `Raises:` always, for every error the function raises or lets through on purpose for its
  caller to handle. The Python signature does not show errors, so this is the only place a
  caller learns them.
- `Args:` and `Returns:` only when they add something beyond the types: units, allowed
  values, what `None` or an empty value means.
- A class docstring carries the invariants of the class: what is always true about an
  object of it.
- A module docstring only when the module's job is not clear from its name and contents.

Anything the project's linter checks about docstrings, such as the first-line format or
which objects need one, follows the linter.
</style>

<example>
```python
def reserve_device_update_request(device_serial: str) -> DeviceUpdateRequestReservation:
    """Reserves one of the device's update requests for the next 24 hours.

    The platform allows 3 update requests per device in any 24 hours. A reservation counts
    against that limit at once, even if the update is never sent.

    Raises:
        DeviceUpdateRequestLimitReached: all 3 requests of the last 24 hours are used.
    """
```
Why: the first line says what it does; the second paragraph says what the name cannot (the
limit and when it counts); `Args` and `Returns` are left out because the signature says all
of it.
</example>
