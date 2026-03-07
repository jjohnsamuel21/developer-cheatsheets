# Redis Streams — Cheatsheet

---

## 1. What is a Redis Stream?

A Redis Stream is an **append-only, persistent log data structure** — similar to Kafka topics but built directly into Redis. Entries are ordered by auto-generated IDs (millisecond timestamp + sequence number). Multiple consumer groups can read the same stream independently, each tracking their own position.

**Why use Redis Streams for a job queue?**
- Entries persist until explicitly deleted (unlike Redis Lists which are destructive on pop)
- Consumer Groups guarantee **at-most-once delivery** per group with PEL (Pending Entry List) tracking
- `XAUTOCLAIM` enables **crash recovery** without a separate watchdog process
- Native support for fan-out: multiple groups reading the same stream independently

---

## 2. Core Concepts

| Term | Description |
|------|-------------|
| **Stream** | Append-only log stored at a Redis key |
| **Entry** | A record in the stream — has an ID + field-value pairs |
| **Entry ID** | `<millisecondsTime>-<sequenceNumber>` e.g. `1700000000000-0` |
| **Consumer Group** | A named group that reads a stream; tracks which entries are "done" |
| **Consumer** | A named worker within a group |
| **PEL** | Pending Entry List — entries delivered to a consumer but not yet ACK'd |
| **XACK** | Acknowledges an entry — removes it from the group's PEL |
| **XAUTOCLAIM** | Re-assigns PEL entries idle longer than N ms to another consumer (crash recovery) |
| **`>`** | Special ID meaning "entries not yet delivered to this group" |
| **`0`** | Special ID meaning "start from the very beginning of the stream" |
| **`$`** | Special ID meaning "only new entries arriving after now" |

---

## 3. All Stream Commands

### XADD — Append to stream
```
XADD key [MAXLEN [~] count] * field value [field value ...]
```
- `*` = auto-generate ID
- `MAXLEN ~ 1000` = trim to approximately 1000 entries (efficient)
- Returns the generated entry ID

```bash
XADD jobs:email * job_id abc123 payload '{"to":"a@b.com"}'
# Returns: "1700000000000-0"

XADD jobs:email MAXLEN ~ 10000 * job_id def456 payload '{...}'
```

---

### XREAD — Read without consumer group
```
XREAD [COUNT count] [BLOCK milliseconds] STREAMS key [key ...] id [id ...]
```
- `id = 0` reads from beginning; `id = $` reads only new entries
- `BLOCK 0` = block forever; `BLOCK 2000` = block 2 seconds then return nil

```bash
XREAD COUNT 10 BLOCK 2000 STREAMS jobs:email 0
# Returns: [["jobs:email", [["1700000000000-0", ["job_id","abc123","payload","..."]], ...]]]
```

---

### XGROUP CREATE — Create consumer group
```
XGROUP CREATE key groupname id [MKSTREAM]
```
- `id = 0` = group will process ALL existing entries
- `id = $` = group only processes new entries from now
- `MKSTREAM` = create the stream if it doesn't exist yet

```bash
XGROUP CREATE jobs:email workers 0 MKSTREAM
# Returns: OK
# Raises BUSYGROUP if group already exists — always wrap in try/except
```

---

### XREADGROUP — Read as a consumer group member
```
XREADGROUP GROUP groupname consumername [COUNT count] [BLOCK ms] [NOACK] STREAMS key [key ...] id [id ...]
```
- `id = >` = only deliver entries not yet delivered to ANY consumer in this group
- `id = 0` = re-read entries in THIS consumer's PEL (unACK'd)
- Delivered entries are immediately added to the PEL

```bash
XREADGROUP GROUP workers worker-1 COUNT 5 BLOCK 2000 STREAMS jobs:email >
# Returns entries and adds them to worker-1's PEL
```

---

### XACK — Acknowledge (remove from PEL)
```
XACK key groupname id [id ...]
```
- Must call after successfully processing an entry
- Removes the entry from the group's PEL
- Does NOT delete the entry from the stream itself

```bash
XACK jobs:email workers 1700000000000-0
# Returns: 1 (number of entries acknowledged)
```

---

### XAUTOCLAIM — Claim idle PEL entries (crash recovery)
```
XAUTOCLAIM key groupname consumername min-idle-time start [COUNT count]
```
- `min-idle-time` = minimum milliseconds an entry has been idle in PEL
- `start = 0-0` = scan from the beginning of the PEL
- Returns: `[next_cursor_id, [[id, fields], ...], [deleted_ids]]`
- Returns empty list when no entries are idle long enough

```bash
XAUTOCLAIM jobs:email workers worker-1 30000 0-0 COUNT 10
# Re-assigns PEL entries idle > 30s to worker-1
# Returns: ["0-0", [["1700000000000-0", ["job_id","abc123",...]]], []]
```

---

### XCLAIM — Manually claim specific PEL entries
```
XCLAIM key groupname consumername min-idle-time id [id ...] [FORCE] [JUSTID]
```
- Lower-level alternative to XAUTOCLAIM; claim specific known IDs

```bash
XCLAIM jobs:email workers worker-2 30000 1700000000000-0
```

---

### XPENDING — Inspect the PEL
```
XPENDING key groupname [[IDLE min-idle-time] start end count [consumername]]
```

```bash
# Summary view
XPENDING jobs:email workers
# Returns: [total_count, min_id, max_id, [[consumer, count], ...]]

# Detail view
XPENDING jobs:email workers - + 10
# Returns: [[id, consumer, idle_ms, delivery_count], ...]

# Filter by consumer
XPENDING jobs:email workers - + 10 worker-1
```

---

### XLEN — Count entries
```
XLEN key
```
```bash
XLEN jobs:email
# Returns: 4200
```

---

### XRANGE / XREVRANGE — Read a range
```
XRANGE key start end [COUNT count]
XREVRANGE key end start [COUNT count]
```

```bash
XRANGE jobs:email - +              # all entries
XRANGE jobs:email - + COUNT 50    # first 50
XRANGE jobs:email 1700000000000-0 + # from specific ID
XREVRANGE jobs:email + - COUNT 10  # last 10
```

---

### XDEL — Delete specific entries
```
XDEL key id [id ...]
```
```bash
XDEL jobs:email 1700000000000-0
```

---

### XTRIM — Trim stream length
```
XTRIM key MAXLEN [~] count
```
```bash
XTRIM jobs:email MAXLEN 10000       # exact trim
XTRIM jobs:email MAXLEN ~ 10000     # approximate (faster)
```

---

### XINFO — Inspect stream and groups
```
XINFO STREAM key
XINFO GROUPS key
XINFO CONSUMERS key groupname
```
```bash
XINFO GROUPS jobs:email
# Returns group names, pending count, last-delivered-id, consumer count
```

---

## 4. Entry ID Format

```
<millisecondsUnixTimestamp>-<sequenceNumber>
1700000000000-0
1700000000000-1   ← same millisecond, next sequence
1700000000001-0   ← next millisecond
```

- Auto-generated with `*`
- Can be partially specified: `1700000000000-*` (Redis fills sequence)
- Always monotonically increasing — guaranteed ordering

---

## 5. Consumer Group Mechanics

```
Stream: jobs:email
Entries: [A, B, C, D, E, F]

Group: workers
├── worker-1 PEL: [A, C]   ← delivered, not yet ACK'd
├── worker-2 PEL: [B, D]   ← delivered, not yet ACK'd
└── Last delivered: D

XREADGROUP ... > → delivers E to whoever calls first
XREADGROUP ... 0 → re-reads worker's own PEL (A,C or B,D)
XAUTOCLAIM idle 30s → finds A,C,B,D (if all idle) and reassigns
```

**Key guarantee:** An entry in the PEL will NOT be delivered to another consumer via `>` — only via XAUTOCLAIM/XCLAIM.

---

## 6. Retry Counter Pattern

Redis Streams do not have a native retry count. Implement via a separate Hash field:

```
job:{job_id} Hash
  status    → pending | processing | done | failed
  retries   → 0, 1, 2
  error     → "exception message"
  result    → "serialized result"
```

Logic:
1. On processing failure: `HINCRBY job:{id} retries 1`
2. Leave entry in PEL — XAUTOCLAIM will redeliver it
3. Before processing: check `retries` value
4. If `retries >= MAX_RETRY`: XACK (remove from PEL), set status=failed

---

## 7. Crash Recovery Pattern

```
Startup sequence:
1. Try XGROUP CREATE ... MKSTREAM (ignore BUSYGROUP error)
2. Call XAUTOCLAIM with idle > 30s and start = 0-0
3. Process any returned entries (these are orphaned from crashed workers)
4. Begin normal XREADGROUP loop with id = ">"
```

```
Recovery loop pseudo-code:
  cursor = "0-0"
  while True:
    next_cursor, entries, deleted = XAUTOCLAIM(... cursor)
    process(entries)
    if next_cursor == "0-0":
      break   ← full PEL scanned
    cursor = next_cursor
```

---

## 8. Common Patterns & Best Practices

| Pattern | How |
|---------|-----|
| Prevent duplicate processing | Consumer Groups — each entry delivered once per group |
| Crash recovery | XAUTOCLAIM at startup for idle > N seconds |
| Cap stream size | XADD with `MAXLEN ~ 10000` |
| Fan-out to multiple systems | Create separate consumer groups on same stream |
| Inspect stuck jobs | XPENDING detail view |
| Dead-letter queue | After max retries: XACK + write to separate `jobs:failed` stream |
| Priority queues | Use separate streams per priority level |

---

## 9. Interview Questions

**Q: How does a Redis Stream differ from a Redis List (LPUSH/BRPOP)?**
A: Lists are destructive — BRPOP removes the entry as it reads it, so only one consumer can process each message. Streams are non-destructive; entries persist. Consumer groups allow multiple independent groups to read the same data. Streams also have persistent history, entry IDs, and native pending-entry tracking.

**Q: What is the PEL and why does it matter?**
A: The Pending Entry List tracks all entries delivered to consumers but not yet ACK'd. If a consumer crashes, its PEL entries remain in limbo. XAUTOCLAIM detects these (idle > threshold) and reassigns them, enabling automatic crash recovery without a separate process.

**Q: What happens if you never call XACK?**
A: The entry stays in the consumer's PEL forever. The PEL grows unbounded. XAUTOCLAIM will keep redelivering it. The delivery count (visible in XPENDING) increases each time — you can use this as your retry counter.

**Q: What's the difference between `id = >` and `id = 0` in XREADGROUP?**
A: `>` means "give me entries not yet seen by any consumer in this group" — new work. `0` means "give me entries already delivered to ME but not yet ACK'd" — re-process my own pending items. Use `0` at startup to recover your own unfinished work before reading new entries.

**Q: How does MAXLEN work and when should you use `~`?**
A: `MAXLEN N` trims the stream to exactly N entries after each XADD. `MAXLEN ~ N` is approximate — Redis only trims when it can do so efficiently (at radix tree node boundaries), making it ~10x faster. Use `~` in production; exact trimming has overhead on every write.

**Q: Can entries be deleted from a stream while a consumer group is reading it?**
A: Yes, XDEL or XTRIM can remove entries even if they're in someone's PEL. The PEL still references the ID, but when the consumer tries to process it, the entry data will be absent (nil). Your code should handle nil entries gracefully — typically by ACK'ing and skipping them.
