# Clean code

The benchmark table has no number for clean code. Here is why.

The code here comes from three early test runs, which are not part of the benchmark's ten tasks. The task was to write a key-value store in a folder on disk. The runs were plain Claude, Claude with Superpowers, and Claude with my plugin, ancient-powers. In its run Superpowers was installed, but its process never started. At the start of the session it tells Claude outright to use its skills, and Claude ignored those instructions. That's just how it is written: it pushes the model with orders, and in my sessions such orders hardly worked on Claude. I describe this in the README of ancient-powers.

My own plugin had the same trouble: it skipped its process too. We noticed it by chance, because we describe the tasks for the test runs in great detail. In an earlier run on the same store, version 0.3.0 decided that with everything already spelled out there was nothing left to discuss, and started writing code at once. So we gave it 10 short starts on that task: it skipped its process 8 times, and after the fix in 0.3.1, 0 times out of 10. The code below was written by 0.3.1, with its process.

First we gave this code to two Claude agents. They did not know who wrote it. They gave plain Claude 7 and 8 out of 10, Superpowers 6 and 7, and my plugin 4 and 4. They criticised the plugin for its size: its code is one and a half times as long as the others', even without descriptions and comments, and its protection against failures is repeated many times.

Then I compared three pieces of this code myself, with the authors' names hidden. It came out exactly the other way round: the plugin was the best in all three, and plain Claude was the worst in all three.

It was a "blind" comparison, and the quotes matter. I knew at once which code was the plugin's, because it is written for people and isn't AI slop. It just screams: look, it's me. Only the comparison of the other two was truly blind: those are two pieces of AI slop, and I could not tell which was plain Claude and which was Claude with Superpowers. Picking the best one was as easy as it gets, but deciding which slop was worse took real brainpower. I also skimmed three more pieces, and it's the same there: night and day.

We did not repeat the scoring with agents. We would have had to give them the same rules that the plugin writes code by, and it would have wiped the floor with the others. You don't even have to guess.

An agent that reads 300 thousand tokens in 15 seconds does not care what things are called: it sees everything at once anyway. But I'm a human, and later I have to look at this code and understand what is going on. It is the same at work: I look at pull requests written with the plugin, and I have no questions about them at all. My reviews used to mean cleaning out AI slop that drove me mad and rewriting huge chunks of code.

This is not a detailed senior-level review; I write those differently. I ran my eyes over the code: about five minutes per example, for all three versions together, so about fifteen minutes in total. These are the things that caught my eye. Some things I noticed, some I didn't, and if you dig, you can surely find a lot more here. The pieces are also cut out of a real program, and the rest of the code would answer some of my questions. So read this as a first impression: whether I understand the code at first glance or not.

## 1. Read one value

The code returns the latest saved value of a key, or `None` if there is no such key.

**Plain Claude.** Typical AI slop, the kind that used to drive me mad. There are functions `_lookup` and `_runs_lookup`, and until you look at the code, you can't tell the difference between them. `_lookup` creates a variable `memtable` for some reason, when you could just write `if key in self._memtable: return self._memtable[key]`. `_runs_lookup` at least has a decent piece of code in it: we loop from the end, get something from some `reader`, check it, and return a value or `None`. But to understand what is going on here, I have to sit and read closely for two or three minutes.

```python
def get(self, key: bytes) -> bytes | None:
    """Return the value stored under ``key``, or None if there is none."""
    self._check_open()
    if type(key) is not bytes:
        raise TypeError(f"key must be bytes, not {type(key).__name__}")
    if not 1 <= len(key) <= MAX_KEY_SIZE:
        return None
    with self._lock:
        self._check_open()
        self._drain_released()
        return self._lookup(key)


def _lookup(self, key: bytes) -> bytes | None:
    memtable = self._memtable
    if key in memtable:
        return memtable[key]
    return self._runs_lookup(key)


def _runs_lookup(self, key: bytes) -> bytes | None:
    if not self._runs:
        return None
    h = key_hash(key)
    for reader in reversed(self._runs):
        found, value = reader.get(key, h)
        if found:
            return value
    return None
```

**Superpowers.** This one ended up in the middle simply by elimination: plain Claude's code was the one I liked least.

```python
def get(self, key: bytes) -> bytes | None:
    """Return the value stored under ``key``, or None."""
    _check_key(key)
    _check_key_size(key)
    with self._lock:
        self._check_open()
        return self._lookup(key)


def _lookup(self, key: bytes) -> bytes | None:
    memory = self._memory
    if key in memory:
        return memory[key]
    tables = self._tables
    if not tables:
        return None
    h = key_hash(key)
    for table in reversed(tables):
        value = table.get(key, h)
        if not isinstance(value, Missing):
            return value
    return None
```

**ancient-powers.** You can see at once that this is my plugin. I read the description, and it says in plain human language what the function does and which errors it raises. The name `_find_current_value` already hints that it will look for the current value, and the description explains the rest. It's as if a normal developer wrote it for another person.

```python
def get(self, key: bytes) -> bytes | None:
    """Returns the latest value of key, or None if the key is absent or deleted.

    Raises:
        StoreClosedError: the store is closed, or was opened in another process.
        OSError: the store is refused, chained to the failure that refused it.
        CorruptionError: a block read for the key is damaged.
        RuntimeError: this thread is already inside a call of this store.
    """
    self._check_process()
    marker = self._calls_in_progress
    if marker.inside:
        raise RuntimeError(REENTRANT_CALL_MESSAGE)
    state_lock = self._state_lock
    try:
        marker.inside = True
        state_lock.acquire()
        self._check_usable()
        return self._find_current_value(key)
    finally:
        marker.inside = False
        try:
            state_lock.release()
        except RuntimeError:
            pass


def _find_current_value(self, key: bytes) -> bytes | None:
    """Returns the value get would return: the memtable's, else the newest sorted file's.

    Raises:
        CorruptionError: a block read for the key is damaged.
    """
    if key in self._memtable:
        return self._memtable[key]
    digest = key_digest(key)
    for sorted_file in self._sorted_files:
        value = sorted_file.find(key, digest)
        if value is not NO_ENTRY:
            return value
    return None
```

## 2. Decide when to merge files

After a write, the code decides whether it is time to merge the sorted files, and which of them. In plain Claude's version, the check for a full log is in the calling code, which is not shown here.

<details>
<summary>Show the code of the three sides with comments</summary>

**Plain Claude.** The function `_merge_tiers`: it is not clear what it does. There is a `while` loop inside, and I need about five minutes to read it line by line and run it in my head. Then comes `_check_garbage`. What garbage, if we are deciding when to merge files? It counts some `total`, then calls "compact all", which has some `_rotate` and a merge in it. Neither `_merge_tiers` nor `_check_garbage` has a description.

```python
def _merge_tiers(self) -> None:
    runs = self._runs
    if len(runs) < 2:
        return
    first = len(runs) - 1
    newer = runs[first].size
    while first > 0 and runs[first - 1].size <= _TIER_RATIO * newer:
        first -= 1
        newer += runs[first].size
    if first < len(runs) - 1:
        self._merge(first)


def _check_garbage(self) -> None:
    total = sum(r.size for r in self._runs)
    if total > 2 * self._live + 2 * self._limit + _GARBAGE_SLACK:
        self._compact_all()


def _compact_all(self) -> None:
    if self._memtable:
        self._rotate(new_log=self._log_num is not None)
    if self._runs:
        self._merge(0)
```

**Superpowers.** The function is called `_maintain`. Maintain what? My self-esteem? The second line is already `assert self._log is not None`: what is `self._log`, what do we expect here, go read on and work out why it was written. But this one is a little better than plain Claude: `_merge_tiers` has a short description, so I at least understand that the tables must go from old to new, each in a smaller size class than the one before. And the code is split into functions with more or less clear names: `_size_class`, `_disk_estimate`, `_budget`.

```python
def _maintain(self) -> None:
    assert self._log is not None
    if self._log.size >= self._limit:
        self._flush()
        self._merge_tiers()
        if self._disk_estimate() > self._budget(2):
            self._compact_all()
    if self._disk_estimate() > self._budget(3):
        self._compact_all()


def _merge_tiers(self) -> None:
    """Keep table sizes strictly decreasing by size class, oldest to newest."""
    tables = self._tables
    while len(tables) >= 2 and self._size_class(tables[-2].size) <= self._size_class(
        tables[-1].size
    ):
        self._merge(len(tables) - 2)
        tables = self._tables


def _size_class(self, size: int) -> int:
    return (size // self._limit).bit_length()


def _disk_estimate(self) -> int:
    assert self._log is not None
    return sum(t.size for t in self._tables) + self._log.size + _BUDGET_MARGIN


def _budget(self, memtables: int) -> int:
    return 3 * self._live + memtables * self._limit + _BUDGET_SLACK


def _compact_all(self) -> None:
    self._flush()
    if len(self._tables) > 1:
        self._merge(0)
```

**ancient-powers.** You read the name `_flush_and_merge_if_needed`, and it is clear at once what will happen. The code reads the same way: if it is needed, we go inside the `if`, there is a memtable, so we flush it, then we merge the chosen files. `count_files_to_merge` has a description of how it counts the files and what the merge policy is. The plugin's code is easier to read here by a huge margin.

```python
def _flush_and_merge_if_needed(self) -> None:
    """Flushes a non-empty memtable and merges as the merge policy says, if needed now.

    Runs under _write_lock, or in open before any other thread can reach the store.
    Raises what _flush and _merge_newest_files raise.
    """
    if flush_or_merge_needed(
        self._log.size,
        sum(sorted_file.size for sorted_file in self._sorted_files),
        self._live_bytes,
        self._memtable_limit_bytes,
    ):
        if self._memtable:
            self._flush()
        self._merge_chosen_files()


def _merge_chosen_files(self) -> None:
    """Merges the newest sorted files that count_files_to_merge picks, if any."""
    count = count_files_to_merge(
        [sorted_file.size for sorted_file in self._sorted_files],
        self._live_bytes,
        self._memtable_limit_bytes,
    )
    if count > 0:
        self._merge_newest_files(count)


def flush_or_merge_needed(
    log_bytes: int, total_sorted_file_bytes: int, live_bytes: int, memtable_limit_bytes: int
) -> bool:
    """Returns whether the log is full or the sorted files are over their limit.

    Deletes shrink the live data without growing the log, so the store asks this after every
    write, not only when the log is full.
    """
    return log_bytes >= memtable_limit_bytes or total_sorted_file_bytes > sorted_files_limit_bytes(
        live_bytes, memtable_limit_bytes
    )


def count_files_to_merge(
    sorted_file_sizes: Sequence[int], live_bytes: int, memtable_limit_bytes: int
) -> int:
    """Returns how many of the newest sorted files to merge into one; 0 means none.

    sorted_file_sizes is newest first. When the files are over sorted_files_limit_bytes, all
    of them: that drops all dead data. Otherwise, j + 1 for the largest j >= 1 whose file is
    no larger than all newer files together. That keeps each file larger than all newer files
    together, so sizes at least double going older, there are about log2(total / memtable)
    files, and each byte is rewritten about that many times.
    """
    if sum(sorted_file_sizes) > sorted_files_limit_bytes(live_bytes, memtable_limit_bytes):
        return len(sorted_file_sizes)
    files_to_merge = 0
    newer_files_bytes = 0
    for index, size in enumerate(sorted_file_sizes):
        if index >= 1 and size <= newer_files_bytes:
            files_to_merge = index + 1
        newer_files_bytes += size
    return files_to_merge


def sorted_files_limit_bytes(live_bytes: int, memtable_limit_bytes: int) -> int:
    """Returns the most bytes the sorted files may hold once a write's flush and merges end.

    With the log under memtable_limit_bytes, this keeps the directory within the disk bound:
    3 x live + 3 x memtable_limit_bytes + 1 MiB while open, one memtable_limit_bytes less
    after close, when the log is empty.
    """
    return 2 * live_bytes + 2 * memtable_limit_bytes + SPACE_MARGIN_BYTES
```

</details>

## 3. Read the log after a crash

The code reads all complete records from the log and drops the last one if a crash cut it off in the middle.

<details>
<summary>Show the code of the three sides with comments</summary>

**Plain Claude.** The function `_replay`. A replay of what, a film? We open a file, go through two nested loops, count something old, then `_mem_set`; fine, that part you can probably still understand. But `_decode_payload` is very hard to read: there is some adding going on, and it is not clear how it decodes. What are `klen` and `vlen`? It is the same in `decode`: `start` and `end` are the start and end of what, and which header is it in `HEADER.size`?

```python
def _replay(self, path: str) -> None:
    try:
        with open(path, "rb") as f:
            data = f.read()
    except FileNotFoundError:
        raise CorruptionError(f"log {path!r} is missing") from None
    for ops in _wal.decode(data):
        for key, value in ops:
            old = self._lookup(key)
            self._live += counted_size(key, value) - counted_size(key, old)
            self._mem_set(key, value)


def decode(data: bytes) -> Iterator[list[Op]]:
    """Yield the operation groups of a log, stopping at a torn final record."""
    pos = 0
    size = len(data)
    view = memoryview(data)
    while size - pos >= HEADER.size:
        length, payload_crc, header_crc = HEADER.unpack_from(data, pos)
        if zlib.crc32(view[pos : pos + 8]) != header_crc:
            raise CorruptionError("log record header checksum mismatch")
        start = pos + HEADER.size
        end = start + length
        if end > size:
            return  # torn write at the end of the log
        if zlib.crc32(view[start:end]) != payload_crc:
            raise CorruptionError("log record checksum mismatch")
        yield _decode_payload(data, start, end)
        pos = end


def _decode_payload(data: bytes, pos: int, end: int) -> list[Op]:
    ops: list[Op] = []
    try:
        while pos < end:
            op = data[pos]
            if op == OP_PUT:
                _, klen, vlen = _PUT.unpack_from(data, pos)
                pos += _PUT.size
                key = data[pos : pos + klen]
                pos += klen
                value: bytes | None = data[pos : pos + vlen]
                pos += vlen
            elif op == OP_DELETE:
                _, klen = _DEL.unpack_from(data, pos)
                pos += _DEL.size
                key = data[pos : pos + klen]
                pos += klen
                value = None
            else:
                raise CorruptionError("unknown log operation")
            if pos > end or not 1 <= klen <= 1024:
                raise CorruptionError("malformed log record")
            ops.append((key, value))
    except (struct.error, IndexError) as exc:
        raise CorruptionError("malformed log record") from exc
    return ops
```

**Superpowers.** Two functions, and the names at least tell me that the first one reads the log and the second one decodes a payload. The second is easier to read than plain Claude's: there is less adding in it. But what the payload is and how exactly it gets decoded is not clear here either. And `read_log` returns `tuple[list[list[Op]], int]`: I read this type and don't know what to expect in it.

```python
def read_log(path: Path) -> tuple[list[list[Op]], int]:
    """Return the complete records of a log and the length of the valid prefix.

    A record that the file ends before is the result of a crash during a write
    and is dropped. A complete record that fails its checksum is corruption.
    """
    try:
        data = path.read_bytes()
    except FileNotFoundError as exc:
        raise CorruptionError(f"log file {path.name} is missing") from exc
    records: list[list[Op]] = []
    pos = 0
    size = len(data)
    while size - pos >= _HEADER.size:
        payload_len, payload_crc, header_crc = _HEADER.unpack_from(data, pos)
        if zlib.crc32(data[pos : pos + _HEADER_PREFIX.size]) != header_crc:
            raise CorruptionError(f"log file {path.name}: bad record header at {pos}")
        start = pos + _HEADER.size
        end = start + payload_len
        if end > size:
            break  # cut short by a crash
        payload = data[start:end]
        if zlib.crc32(payload) != payload_crc:
            raise CorruptionError(f"log file {path.name}: bad record checksum at {pos}")
        records.append(_decode_payload(payload))
        pos = end
    return records, pos


def _decode_payload(payload: bytes) -> list[Op]:
    ops: list[Op] = []
    pos = 0
    end = len(payload)
    try:
        while pos < end:
            kind, key_len, value_len = _OP.unpack_from(payload, pos)
            pos += _OP.size
            key = payload[pos : pos + key_len]
            pos += key_len
            if kind == _PUT:
                value: bytes | None = payload[pos : pos + value_len]
                pos += value_len
            elif kind == _DELETE and value_len == 0:
                value = None
            else:
                raise CorruptionError("log record holds an unknown operation")
            if pos > end or key_len == 0:
                raise CorruptionError("log record holds a malformed operation")
            ops.append((key, value))
    except struct.error as exc:
        raise CorruptionError("log record holds a malformed operation") from exc
    if not ops:
        raise CorruptionError("log record is empty")
    return ops
```

**ancient-powers.** `read_log` has a proper description, and it returns `LogContents`: from the name you can guess that it is a class with the contents of the log. I see `batches` and understand that one list of operations is one batch. `body_start` is the offset plus `RECORD_HEADER_SIZE`, so it is the start of the record's body and not just the start of something, and `key_length` and `value_length` are written out in full. There is a downside too: `_decode_body` has no description, and it is not very clear what it does. The long names make the code look denser, but it is many times easier to run your eyes over it.

```python
def read_log(path: Path) -> LogContents:
    """Reads every complete record of the log at path.

    The tail an interrupted write leaves is dropped: fewer than 16 bytes after the last
    record, or a record whose length checksum is right but whose body the file ends before.
    Reads the whole file into memory.

    Raises:
        CorruptionError: a complete record fails a checksum, 16 or more bytes after the last
            record have a wrong length checksum, or a body is not exactly a list of
            operations of known kinds. The message names the file and the offset.
        OSError: the file cannot be read, including FileNotFoundError.
    """
    with open(path, "rb") as log_file:
        content = log_file.read()
    batches: list[list[Operation]] = []
    offset = 0
    while len(content) - offset >= RECORD_HEADER_SIZE:
        length, length_crc, body_crc = struct.unpack_from("<QII", content, offset)
        if length_crc != zlib.crc32(content[offset : offset + 8]):
            raise CorruptionError(f"{path}: offset {offset}: wrong record length checksum")
        body_start = offset + RECORD_HEADER_SIZE
        body_end = body_start + length
        if body_end > len(content):
            break
        if body_crc != zlib.crc32(content[body_start:body_end]):
            raise CorruptionError(f"{path}: offset {offset}: wrong record body checksum")
        batches.append(_decode_body(path, content, body_start, body_end))
        offset = body_end
    return LogContents(batches, offset)


def _decode_body(path: Path, content: bytes, start: int, end: int) -> list[Operation]:
    if end - start < 4:
        raise CorruptionError(f"{path}: offset {start}: record body has no operation count")
    (operation_count,) = struct.unpack_from("<I", content, start)
    offset = start + 4
    operations: list[Operation] = []
    for _ in range(operation_count):
        if offset + _OPERATION_HEADER_SIZE > end:
            raise CorruptionError(f"{path}: offset {offset}: operation runs past its record")
        kind, key_length = struct.unpack_from("<BH", content, offset)
        key_start = offset + _OPERATION_HEADER_SIZE
        key_end = key_start + key_length
        if kind == _DELETE:
            if key_end > end:
                raise CorruptionError(f"{path}: offset {offset}: operation runs past its record")
            operations.append((content[key_start:key_end], None))
            offset = key_end
        elif kind == _PUT:
            if key_end + _VALUE_LENGTH_SIZE > end:
                raise CorruptionError(f"{path}: offset {offset}: operation runs past its record")
            (value_length,) = struct.unpack_from("<I", content, key_end)
            value_start = key_end + _VALUE_LENGTH_SIZE
            value_end = value_start + value_length
            if value_end > end:
                raise CorruptionError(f"{path}: offset {offset}: operation runs past its record")
            operations.append((content[key_start:key_end], content[value_start:value_end]))
            offset = value_end
        else:
            raise CorruptionError(f"{path}: offset {offset}: unknown operation kind {kind}")
    if offset != end:
        raise CorruptionError(f"{path}: offset {offset}: {end - offset} bytes after the operations")
    return operations
```

</details>
