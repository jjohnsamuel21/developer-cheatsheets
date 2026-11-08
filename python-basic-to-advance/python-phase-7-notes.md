# 🐍 Python Learning Plan — Phase 7: Data Structures & Algorithms

> Study notes for **Lessons D1 – D22**. The lessons are numbered **D1, D2, …** (D for DSA) and follow the topic order of the Master Curriculum Index, so D1 is the first topic of Phase 7 and D22 is the last.
>
> This is the phase that teaches you to think about **the cost of the code you write**. Phases 1–6 taught you to build programs and systems that work; this phase teaches you why one correct program survives a million records and another collapses at ten thousand, and gives you the standard solutions for the problems that keep recurring: searching, ordering, connecting, optimising and counting.
>
> These notes are written to be read slowly. Each lesson builds the idea from an everyday analogy, shows complete runnable code, counts the real work the code does, **tests the fast solution against a slow one that is obviously correct**, and ends with a checkpoint so you can test yourself.

---

## 📖 How to Study This File

1. **Read one lesson at a time, in order.** The lessons are a chain: Big-O (D1) is the vocabulary for everything after it; arrays, strings and hash tables (D2–D4) are the raw material; the techniques that follow (D5–D22) are built from them. If a lesson feels hard, the earlier lesson it points back to is the fix.
2. **Predict before you read the answer.** Whenever a lesson says *"Take a moment and predict it"*, stop and do it. A wrong guess on paper costs nothing; a wrong guess about performance in production costs a night.
3. **Run the code yourself.** Almost every snippet is complete and runnable. Save it as `test.py` and run it from CMD:

   ```bat
   python test.py
   ```

   The outputs shown were produced by actually running the code, so if yours differs, something in your setup differs, and that is worth investigating. (Outputs that depend on a random generator use a fixed seed so they repeat.)
4. **Type the first version of each algorithm yourself.** Reading an algorithm gives you the feeling of understanding; writing it from a blank file gives you the understanding. Do it for at least the classics: binary search, merge sort, BFS, a DP table.
5. **Do the stress test every time.** The habit that runs through this phase is *race the clever solution against a slow, obviously correct one on thousands of random small inputs*. It is how professionals find bugs in algorithms, and it removes the need to "feel" that code is right. The capstone's Problem-Solving Gym turns it into a reusable tool.
6. **Count, don't guess.** Many lessons add counters (comparisons, swaps, nodes visited, recursive calls) to the code. Big-O is a prediction; the counters are the experiment that confirms it.
7. **Use the checkpoints.** Each lesson ends with questions. Try them first, then open the *Show answers* block.
8. **Tick the exit checklist** at the end of the file once you can explain each item out loud.

> **A note on versions.** Every output in this file was produced with **Python 3.13**. Nothing here needs a third-party package: only the standard library (`collections`, `heapq`, `bisect`, `itertools`, `functools`, `graphlib`, `random`, `unittest`). Two features need a minimum version: `int.bit_count()` (Python 3.10) and `graphlib.TopologicalSorter` (Python 3.9).

> **A note on commands.** Everything you type in a terminal is given as **Windows CMD**. If a command is only for PowerShell, it is labelled **PowerShell** explicitly.

> **A note on the operating system.** The outputs were produced on Linux. Algorithms and data structures behave identically on Windows. Only *timings* differ between machines, which is why this phase mostly **counts operations** instead of measuring seconds: counts are the same everywhere.

---

## 🧰 What You Need from Earlier Phases

| Idea | Why Phase 7 needs it |
|------|----------------------|
| Lists, tuples, dicts, sets, slicing, comprehensions (the early phases) | The raw material of every lesson |
| Functions, default arguments, recursion basics, closures (Phase 1) | Algorithms are functions; helpers are closures |
| Classes, `__init__`, `__repr__`, `__iter__`, `__len__`, operator methods (the object-oriented lessons) | We build stacks, queues, linked lists, trees, heaps and graphs as classes |
| Generators and `yield` (Phase 3) | Lazy sequences, tree traversals, streaming results |
| Exceptions (Phase 3) | Empty-structure errors, `CycleError` |
| Decorators and `functools` (`cache`, `lru_cache`, `cmp_to_key`) (Phases 3–4) | Memoisation (D11, D21) and custom sort orders (D13) |
| Type hints, `dataclass` (Phase 4) | Readable node and record types |
| `re` (Phase 4) | The parser in the capstone |
| Threads and queues (Phase 5) | The thread-safe `queue.Queue` in D9 |
| Reading `unittest` or `pytest` output (Phases 4–6) | The capstone tool ships with a test suite |

---

## 🗺️ Phase 7 Roadmap

```text
Phase 6 (Pydantic, FastAPI, production structure)
        ↓
PART 1 — Foundations: cost, sequences and lookup               D1 – D4
   Big-O → arrays → strings → hash tables
        ↓
PART 2 — Techniques that beat nested loops                      D5 – D7
   two pointers → sliding window → prefix sums
        ↓
PART 3 — Linear structures                                      D8 – D10
   stack → queue → linked list
        ↓
PART 4 — Recursion, searching and sorting                       D11 – D13
   recursion → binary search → sorting algorithms
        ↓
PART 5 — Trees, heaps and graphs                                D14 – D18
   binary trees → binary search trees → heaps / priority queues
   → graphs → BFS and DFS (and Dijkstra, topological sort)
        ↓
PART 6 — Problem-solving strategies                             D19 – D22
   backtracking → greedy → dynamic programming
   → advanced patterns (bits, tries, range trees, randomised tricks)
        ↓
CAPSTONE — the Problem-Solving Gym + the Dependency Analyzer
        ↓
End of the curriculum
```

---

## 🏁 The Two Capstone Projects

| Project | What it is | Skills it exercises |
|---------|------------|---------------------|
| **The Problem-Solving Gym** | A reusable `race()` harness that pits any fast solution against a brute-force reference and reports the smallest failing input; a 14-question pattern-recognition drill; **eight challenges** (⭐ to ⭐⭐⭐) with fully stress-tested solutions | Everything: choosing the right technique, writing it, and *proving it* by testing |
| **The Dependency Analyzer** | A command-line tool that reads ABAP-like source files and reports build order, parallel build layers, impact of a change, dependency chains, dependency cycles, dead code and the most critical objects; 26 automated tests | Graphs, BFS/DFS, topological sort, strongly connected components, heaps, dynamic programming, regular expressions |

You will meet both in the capstone at the end of this file. Every lesson also marks, in its *Where this appears in the real world* section, how its idea shows up in SAP landscapes, in APIs like the one you built in Phase 6, and in agentic AI.

---

## ✅ Phase 7 Progress Tracker

**Legend:** ✅ Studied · 🟡 In progress · ⬜ Not started

Update the status column as you finish each lesson.

| Lesson | Topic                                  | Status | Builds on                                         |
|:------:|----------------------------------------|:------:|---------------------------------------------------|
| D1     | Big-O                                  | ⬜ | Loops, functions, lists, dicts                    |
| D2     | Arrays                                 | ⬜ | D1                                                |
| D3     | Strings                                | ⬜ | D1, D2                                            |
| D4     | Hash tables                            | ⬜ | D1 – D3, `dict` and `set`                         |
| D5     | Two pointers                           | ⬜ | D2, D3                                            |
| D6     | Sliding window                         | ⬜ | D2 – D5                                           |
| D7     | Prefix sums                            | ⬜ | D2, D4, D6                                        |
| D8     | Stack                                  | ⬜ | D1, D2, classes                                   |
| D9     | Queue                                  | ⬜ | D8, Phase 3 (generators), Phase 5 (`queue`)       |
| D10    | Linked list                            | ⬜ | D8, D9, classes                                   |
| D11    | Recursion                              | ⬜ | D8 (the call stack), Phase 4 (`functools.cache`)  |
| D12    | Binary search                          | ⬜ | D2, D11                                           |
| D13    | Sorting algorithms                     | ⬜ | D1, D11, D12                                      |
| D14    | Trees                                  | ⬜ | D9, D10, D11                                      |
| D15    | Binary search trees                    | ⬜ | D12, D14                                          |
| D16    | Heap / priority queue                  | ⬜ | D13, D14, D15                                     |
| D17    | Graphs                                 | ⬜ | D4, D14                                           |
| D18    | BFS / DFS                              | ⬜ | D8, D9, D16, D17                                  |
| D19    | Backtracking                           | ⬜ | D11, D18                                          |
| D20    | Greedy                                 | ⬜ | D13, D16, D18                                     |
| D21    | Dynamic programming                    | ⬜ | D11, D12, D19, D20                                |
| D22    | Advanced problem-solving patterns      | ⬜ | D1 – D21                                          |

---

# Lesson D1 — Big-O

Two programs can both be **correct** and still be worlds apart. One answers in a blink; the other, given ten times more data, takes a hundred times longer, and given a thousand times more data, a million times longer. The second program works perfectly on your laptop with 50 rows and quietly dies in production with 5 million.

**Big-O** is the language we use to describe *how the cost of an algorithm grows as its input grows*. Every other lesson in this phase uses it, so this lesson is the foundation: take your time with it.

> **Analogy: finding a name in a phone book.**
> *Method 1:* start at page 1 and read every name until you find it. Twice as many pages, twice as long: the cost grows **in step with the size**.
> *Method 2:* open in the middle, see whether your name comes before or after, throw away half the book, and repeat. Doubling the size of the book adds only **one more step**.
> Both methods find the name. Big-O is the vocabulary that says, precisely and briefly, *how differently they behave as the book gets bigger*.

---

## 1. Why "it works" is not enough

Here is a perfectly reasonable question: *does this list contain a duplicate?* Two correct solutions:

```python
def has_duplicate_slow(items):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False


def has_duplicate_fast(items):
    seen = set()
    for item in items:
        if item in seen:
            return True
        seen.add(item)
    return False


data = [3, 8, 1, 9, 4]
print(has_duplicate_slow(data), has_duplicate_fast(data))
print(has_duplicate_slow([3, 8, 1, 3]), has_duplicate_fast([3, 8, 1, 3]))
```

```text
False False
True True
```

Same answers. Same results on small inputs, every time. So how do we tell which one is better? We *measure how much work each does* as the list grows.

---

## 2. Count steps, not seconds

The obvious way to compare is a stopwatch. But a stopwatch measures your **machine** (CPU, other programs running, Python version), not the **algorithm**. Run the same code on a laptop and on a server and you get different numbers, and neither number tells you what will happen when the input gets ten times larger.

So we count **basic operations** instead: comparisons, additions, assignments, lookups. The count depends only on the algorithm and the input, and it is the same on every computer.

Let's instrument both functions so they count how many comparisons or lookups they perform. (For the slow version we count each `items[i] == items[j]` comparison; for the fast version, each membership check and each insertion.)

```python
def slow_steps(items):
    steps = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            steps += 1                      # one comparison
            if items[i] == items[j]:
                return True, steps
    return False, steps


def fast_steps(items):
    steps = 0
    seen = set()
    for item in items:
        steps += 1                          # one membership check
        if item in seen:
            return True, steps
        steps += 1                          # one insertion
        seen.add(item)
    return False, steps


print(f"{'n':>6} {'slow steps':>12} {'fast steps':>12}")
for n in (10, 100, 1000, 2000):
    no_duplicates = list(range(n))          # worst case: we must look at everything
    print(f"{n:>6} {slow_steps(no_duplicates)[1]:>12} {fast_steps(no_duplicates)[1]:>12}")
```

```text
     n   slow steps   fast steps
    10           45           20
   100         4950          200
  1000       499500         2000
  2000      1999000         4000
```

Look at the pattern as `n` doubles from 1000 to 2000:

- the **fast** version goes from 2,000 to 4,000 steps: it doubles;
- the **slow** version goes from about half a million to about two million: it **quadruples**.

At n = 1,000,000 the fast version needs about two million steps, and the slow version needs about **five hundred billion**. That is the difference between "instant" and "go and make dinner" (and beyond). Big-O names these two behaviours: the fast one is **O(n)** ("order n", *linear*), the slow one is **O(n²)** ("order n squared", *quadratic*).

---

## 3. The common growth rates

Almost every algorithm you will meet falls into one of a handful of families. Here they are, from the best to the worst, each with a tiny example. The table that follows each is produced by *really counting*.

| Big-O | Name | In plain words | Typical example |
|-------|------|----------------|-----------------|
| O(1) | constant | the cost doesn't depend on `n` | read `items[5]`, dictionary lookup |
| O(log n) | logarithmic | each step throws away a *fraction* (usually half) of the problem | binary search |
| O(n) | linear | touch every item once | sum a list, linear search |
| O(n log n) | linearithmic | "split in half" repeatedly, doing linear work at each level | merge sort, `sorted()` |
| O(n²) | quadratic | for every item, look at every item | compare all pairs, bubble sort |
| O(2ⁿ) | exponential | every extra item *doubles* the work | all subsets, naive Fibonacci |
| O(n!) | factorial | every ordering | all permutations |

Let's compute how many steps each family needs for different `n`:

```python
import math

families = {
    "O(1)":       lambda n: 1,
    "O(log n)":   lambda n: math.ceil(math.log2(n)) if n > 1 else 1,
    "O(n)":       lambda n: n,
    "O(n log n)": lambda n: n * math.ceil(math.log2(n)) if n > 1 else 1,
    "O(n^2)":     lambda n: n * n,
    "O(2^n)":     lambda n: 2 ** n,
}

sizes = (1, 2, 4, 8, 16, 32, 64)
print(f"{'n':>12}" + "".join(f"{n:>10}" for n in sizes))
for name, f in families.items():
    print(f"{name:>12}" + "".join(f"{f(n):>10}" if f(n) < 10**9 else f"{'huge':>10}" for n in sizes))
```

```text
           n         1         2         4         8        16        32        64
        O(1)         1         1         1         1         1         1         1
    O(log n)         1         1         2         3         4         5         6
        O(n)         1         2         4         8        16        32        64
  O(n log n)         1         2         8        24        64       160       384
      O(n^2)         1         4        16        64       256      1024      4096
      O(2^n)         2         4        16       256     65536      huge      huge
```

(`huge` means "more than a billion steps".) Read the columns from left to right:

- **O(1)** never moves. **O(log n)** barely moves: going from 32 to 64 items costs *one* extra step.
- **O(n)** doubles when `n` doubles. **O(n log n)** is only slightly worse than linear.
- **O(n²)** quadruples each time `n` doubles.
- **O(2ⁿ)** is already unusable at n = 32 and astronomically large at 64. Exponential algorithms are only for very small inputs.

> **Why `log₂`?** `log₂(n)` answers "how many times can I halve `n` before reaching 1?" For n = 1,000,000 the answer is only about 20. That is why a million sorted items can be searched in 20 steps. In Big-O the base of the logarithm doesn't matter (changing the base multiplies by a constant), so we simply write `log n`.

### Take a moment and predict it

How many times can you halve 1,000,000,000 (a billion) before you get down to 1 or less?

```python
n = 1_000_000_000
halvings = 0
while n > 1:
    n //= 2
    halvings += 1
print(halvings)
```

Take a moment and predict it.

```text
29
```

Only **29** (the first power of two above a billion is 2³⁰). A billion items, 29 halvings: that's the magic of O(log n). It is the reason databases can find one row among billions almost instantly.

---

## 4. The rules for simplifying: drop constants and small terms

Suppose you count carefully and find that an algorithm takes exactly

> f(n) = 3n² + 5n + 100 steps.

Big-O doesn't care about the "3", the "5n" or the "100". It cares about what dominates when `n` is large. Watch what happens to the ratio between f(n) and plain n²:

```python
def f(n):
    return 3 * n * n + 5 * n + 100


print(f"{'n':>10} {'f(n)':>16} {'f(n)/n^2':>10}")
for n in (1, 10, 100, 1_000, 100_000, 10_000_000):
    print(f"{n:>10} {f(n):>16} {f(n) / n**2:>10.4f}")
```

```text
         n             f(n)   f(n)/n^2
         1              108   108.0000
        10              450     4.5000
       100            30600     3.0600
      1000          3005100     3.0051
    100000      30000500100     3.0001
  10000000  300000050000100     3.0000
```

As `n` grows, `f(n)/n²` settles at 3. The "5n" and "100" become irrelevant: they are rounding errors next to 3n². And the factor 3 just says "a constant number of times n²", which doesn't change the *shape* of the growth. So we write **f(n) = O(n²)**.

The formal definition, in plain words: **f(n) is O(g(n)) if, beyond some point, f(n) is never more than a fixed multiple of g(n).** (More precisely: there exist constants *c* and *n₀* such that f(n) ≤ c·g(n) for all n ≥ n₀.) Here, with c = 4 and n₀ = 13, the inequality 3n²+5n+100 ≤ 4n² holds for every n ≥ 13:

```python
c, n0 = 4, 13
print(all(3 * n * n + 5 * n + 100 <= c * n * n for n in range(n0, 100_000)))
print(3 * 12 * 12 + 5 * 12 + 100 <= c * 12 * 12)     # fails just before n0: that's allowed
```

```text
True
False
```

### The simplification rules

1. **Drop constant factors.** `O(5n)` → `O(n)`; `O(n/2)` → `O(n)`; `O(2n + 3)` → `O(n)`.
2. **Drop lower-order terms.** `O(n² + n)` → `O(n²)`; `O(n + log n)` → `O(n)`; `O(2ⁿ + n³)` → `O(2ⁿ)`.
3. **Keep different inputs separate.** If a function takes two lists of sizes `a` and `b`, the cost might be `O(a + b)` or `O(a · b)`. You may *not* collapse them to `n` unless you know they're comparable.
4. **Big-O ignores the machine and the language**, but constants *do* matter in the real world when `n` is small (section 12).

---

## 5. Reading code: how to find the Big-O

You rarely need a formula; you read the *shape* of the loops. Here are the patterns, each verified by counting.

### 5.1 One loop over the input: O(n)

```python
def total(items):
    steps = 0
    result = 0
    for x in items:
        steps += 1
        result += x
    return result, steps


for n in (10, 100, 1000):
    print(n, total(range(n))[1])
```

```text
10 10
100 100
1000 1000
```

### 5.2 Nested loops: multiply, O(n²)

```python
def all_pairs(items):
    steps = 0
    for a in items:
        for b in items:
            steps += 1
    return steps


for n in (10, 100, 1000):
    print(n, all_pairs(range(n)))
```

```text
10 100
100 10000
1000 1000000
```

`n` iterations of the outer loop, each doing `n` iterations of the inner one: n × n.

### 5.3 The triangular loop: still O(n²)

The inner loop starts at `i + 1`, so it does fewer iterations each time: (n−1) + (n−2) + … + 1 + 0 = n(n−1)/2.

```python
def triangle(n):
    steps = 0
    for i in range(n):
        for j in range(i + 1, n):
            steps += 1
    return steps


for n in (10, 100, 1000):
    print(n, triangle(n), "formula n(n-1)/2 =", n * (n - 1) // 2)
```

```text
10 45 formula n(n-1)/2 = 45
100 4950 formula n(n-1)/2 = 4950
1000 499500 formula n(n-1)/2 = 499500
```

n(n−1)/2 = ½n² − ½n. Drop the constant ½ and the lower term −½n: **O(n²)**. A loop that "does less than the full square" is still quadratic. This is exactly `has_duplicate_slow`.

### 5.4 A loop that halves: O(log n)

```python
def halve(n):
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps


for n in (16, 1024, 1_000_000):
    print(n, halve(n))
```

```text
16 4
1024 10
1000000 19
```

The same applies to a loop that **doubles** (`i *= 2` until `i >= n`) or searches by discarding half. Whenever the remaining work shrinks (or grows) by a *constant factor* each iteration, think **log n**.

### 5.5 Sequential blocks add; the biggest wins: O(n + n²) = O(n²)

```python
def two_phases(n):
    steps = 0
    for _ in range(n):                 # phase 1: n steps
        steps += 1
    for _ in range(n):                 # phase 2: n * n steps
        for _ in range(n):
            steps += 1
    return steps


for n in (10, 100):
    print(n, two_phases(n), "=", n, "+", n * n)
```

```text
10 110 = 10 + 100
100 10100 = 100 + 10000
```

### 5.6 A loop over `n` with a halving loop inside: O(n log n)

```python
def n_log_n(n):
    steps = 0
    for _ in range(n):                 # n times...
        k = n
        while k > 1:                   # ...do log n work
            k //= 2
            steps += 1
    return steps


for n in (16, 1024):
    print(n, n_log_n(n))
```

```text
16 64
1024 10240
```

16 × 4 = 64 and 1024 × 10 = 10,240. This pattern is the heart of merge sort and every good sort.

### 5.7 Two different inputs: O(a + b) versus O(a · b)

```python
def common_items_slow(list_a, list_b):
    steps = 0
    common = []
    for x in list_a:
        for y in list_b:
            steps += 1
            if x == y:
                common.append(x)
                break
    return common, steps


def common_items_fast(list_a, list_b):
    steps = 0
    lookup = set(list_b)
    steps += len(list_b)               # building the set touches each item of b once
    common = []
    for x in list_a:
        steps += 1
        if x in lookup:
            common.append(x)
    return common, steps


a = list(range(0, 2000, 2))            # 1000 even numbers
b = list(range(1, 2001, 2))            # 1000 odd numbers: nothing in common (worst case)
print("slow:", common_items_slow(a, b)[1], "steps   -> O(a * b)")
print("fast:", common_items_fast(a, b)[1], "steps   -> O(a + b)")
```

```text
slow: 1000000 steps   -> O(a * b)
fast: 2000 steps   -> O(a + b)
```

One million versus two thousand. Notice we wrote the cost in terms of **two** sizes, `a` and `b`; pretending both are "n" would hide what is going on when one list is tiny and the other huge.

### Quick recipe

| What you see | Cost |
|--------------|------|
| statements, arithmetic, one lookup in a dict/set/list by index | O(1) |
| a loop that cuts the problem in half (or doubles) each time | O(log n) |
| one loop over `n` items | O(n) |
| a loop over `n` containing a loop over `n` | O(n²) |
| a loop over `n` containing a halving loop | O(n log n) |
| code that branches into two copies of itself (recursion) | often O(2ⁿ) (Lesson D11) |
| loops over two different inputs, one after another | O(a + b) |
| loops over two different inputs, one inside the other | O(a · b) |

---

## 6. Best case, worst case, average case

Many algorithms do different amounts of work for different inputs of the **same size**. Take linear search:

```python
def linear_search(items, target):
    steps = 0
    for i, x in enumerate(items):
        steps += 1
        if x == target:
            return i, steps
    return -1, steps


items = list(range(1, 101))            # 1..100
cases = {
    "best  (first item)":   1,
    "middle item":          50,
    "worst (last item)":    100,
    "worst (not present)":  1000,
}
for label, target in cases.items():
    index, steps = linear_search(items, target)
    print(f"{label:<22} target={target:<5} index={index:<4} steps={steps}")
```

```text
best  (first item)     target=1     index=0    steps=1
middle item            target=50    index=49   steps=50
worst (last item)      target=100   index=99   steps=100
worst (not present)    target=1000  index=-1   steps=100
```

- **Best case:** 1 step, O(1) (the target is first).
- **Worst case:** `n` steps, O(n) (last item or absent).
- **Average case:** about n/2 steps (if the target is equally likely to be anywhere): still O(n).

**When people say "this is O(n)" without qualification, they mean the worst case**, because it is the guarantee: "it will never be slower than this growth". Where the average and worst differ a lot, we say so explicitly (for example, quicksort is O(n log n) on average but O(n²) in the worst case; a hash table lookup is O(1) on average but O(n) in the worst case).

> **Three symbols you will meet.** *O* is an **upper** bound ("no worse than"), *Ω* (omega) is a **lower** bound ("no better than"), and *Θ* (theta) means both at once ("exactly this growth"). In everyday engineering conversation people say "O" for all of them. In this phase we use O the way most interviewers do: the tightest honest statement of the worst case.

---

## 7. Space complexity: memory counts too

**Time complexity** counts steps. **Space complexity** counts the *extra memory* an algorithm needs as `n` grows, not counting the input itself (this is called **auxiliary space**).

```python
def reverse_in_place(items):
    """O(1) extra space: two index variables, no matter how long the list is."""
    i, j = 0, len(items) - 1
    while i < j:
        items[i], items[j] = items[j], items[i]
        i += 1
        j -= 1
    return items


def reverse_copy(items):
    """O(n) extra space: builds a whole new list."""
    return [items[i] for i in range(len(items) - 1, -1, -1)]


print(reverse_in_place([1, 2, 3, 4, 5]))
print(reverse_copy([1, 2, 3, 4, 5]))
```

```text
[5, 4, 3, 2, 1]
[5, 4, 3, 2, 1]
```

Both are O(n) in *time*, but the first needs O(1) extra memory and the second O(n). On a 10-million-element list, that is the difference between "no extra memory" and "ten million more slots".

### Recursion uses memory: the call stack

Each recursive call that hasn't finished yet sits on the **call stack**. A function that recurses `n` levels deep uses O(n) stack space, even if it creates no lists at all:

```python
def count_down(n, depth=1):
    """Returns the deepest nesting reached."""
    if n == 0:
        return depth
    return count_down(n - 1, depth + 1)


for n in (5, 50, 500):
    print(n, "->", count_down(n), "frames at the deepest point")
```

```text
5 -> 6 frames at the deepest point
50 -> 51 frames at the deepest point
500 -> 501 frames at the deepest point
```

Python also limits how deep recursion may go (about 1000 frames by default), a point we return to in Lesson D11.

> **Time/space trade-off.** The fast duplicate-finder from section 1 is O(n) time but needs O(n) extra space (the `seen` set). The slow one needs O(1) extra space but O(n²) time. A great many algorithms are choices on this trade-off: **spend memory to save time** (hash sets, caches, memoisation) or **spend time to save memory**.

---

## 8. Amortized cost: "usually cheap, occasionally expensive"

Appending to a Python list is described as O(1), yet sometimes the list has to grow, which means allocating a bigger block and copying every element, an O(n) job. How can both be true?

The answer is **amortized analysis**: if an expensive step happens rarely enough, its cost spread (*amortized*) over many cheap steps is still small. The trick is how the list grows. Let's simulate the idea with a "dynamic array" that **doubles** its capacity whenever it is full, and count the copies:

```python
def simulate_doubling(appends):
    capacity, size, copies = 1, 0, 0
    for _ in range(appends):
        if size == capacity:           # full: allocate double the space, copy everything over
            copies += size
            capacity *= 2
        size += 1
    return copies


print(f"{'appends':>10} {'total copies':>14} {'copies per append':>20}")
for n in (10, 100, 1_000, 100_000, 1_000_000):
    copies = simulate_doubling(n)
    print(f"{n:>10} {copies:>14} {copies / n:>20.3f}")
```

```text
   appends   total copies    copies per append
        10             15                1.500
       100            127                1.270
      1000           1023                1.023
    100000         131071                1.311
   1000000        1048575                1.049
```

The copies per append never reach 2, no matter how many appends: the ratio wobbles between about 1 and 2 depending on how recently the array doubled, but it never grows. Total copying is always **less than 2n** (the doublings copy 1 + 2 + 4 + … elements, a geometric series that sums to less than twice the last term), so each append is *amortized O(1)*.

Now compare with a "bad" strategy that grows by only **one slot** each time:

```python
def simulate_grow_by_one(appends):
    copies, size = 0, 0
    for _ in range(appends):
        copies += size                 # every append copies everything already stored
        size += 1
    return copies


for n in (10, 100, 1_000, 10_000):
    print(f"{n:>8} appends -> {simulate_grow_by_one(n):>12} copies")
```

```text
      10 appends ->           45 copies
     100 appends ->         4950 copies
    1000 appends ->       499500 copies
   10000 appends ->     49995000 copies
```

That's n(n−1)/2: **quadratic**. The whole performance difference comes from *growing by a multiplicative factor instead of a constant amount*. That is why every serious dynamic array (Python's `list`, Java's `ArrayList`, C++'s `vector`) over-allocates by a proportion.

You can watch real CPython do this. `sys.getsizeof(list)` reports the list object's memory, which jumps whenever Python re-allocates:

```python
import sys

items = []
last = sys.getsizeof(items)
print(f"empty list: {last} bytes")
for i in range(1, 41):
    items.append(i)
    size = sys.getsizeof(items)
    if size != last:
        print(f"after {i:>2} items the size became {size} bytes")
        last = size
```

```text
empty list: 56 bytes
after  1 items the size became 88 bytes
after  5 items the size became 120 bytes
after  9 items the size became 184 bytes
after 17 items the size became 248 bytes
after 25 items the size became 312 bytes
after 33 items the size became 376 bytes
```

These byte counts are for 64-bit CPython 3.13 and may differ slightly on other versions, but the *shape* is the point: the size changes only occasionally (six times in 40 appends), and each jump allocates room for several more elements than needed. Lesson D2 builds this data structure from scratch.

---

## 9. What Python's own operations cost

Knowing the cost of the built-ins is half of writing efficient Python. Memorise this table; it will keep paying you back.

| Operation | `list` | `dict` / `set` | `deque` | `str` |
|-----------|:------:|:--------------:|:-------:|:-----:|
| index / get by position or key | O(1) | O(1) avg | O(n) in the middle | O(1) |
| `len(x)` | O(1) | O(1) | O(1) | O(1) |
| add at the **end** (`append`, `add`, `d[k]=v`) | O(1) amortized | O(1) avg | O(1) | n/a |
| add / remove at the **front** | **O(n)** | n/a | **O(1)** | n/a |
| remove from the end (`pop()`) | O(1) | n/a | O(1) | n/a |
| insert / delete in the middle | O(n) | n/a | O(n) | n/a |
| `x in container` | **O(n)** | **O(1) avg** | O(n) | O(n) (substring search) |
| iterate everything | O(n) | O(n) | O(n) | O(n) |
| slice `x[a:b]` | O(b − a) | n/a | n/a | O(b − a) |
| concatenate `a + b` | O(len a + len b) | n/a | n/a | O(len a + len b) |
| `min`, `max`, `sum`, `.index`, `.count` | O(n) | n/a | O(n) | O(n) |
| sort (`sorted`, `.sort()`) | O(n log n) | n/a | n/a | n/a |

"avg" means **on average**: a hash table can degrade in the worst case (Lesson D4 explains exactly why and when).

The most expensive mistake in this table is the row **`x in container`**. Let's prove the difference by counting how many *equality comparisons* Python performs. We build a small class whose `__eq__` increments a counter:

```python
class Probe:
    """An int-like object that counts how many times it is compared for equality."""
    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return hash(self.value)

    def __eq__(self, other):
        Probe.comparisons += 1
        return self.value == other.value


n = 1000
as_list = [Probe(i) for i in range(n)]
as_set = set(as_list)
target = Probe(n - 1)                  # the last item: the worst case for a list

Probe.comparisons = 0
print("in list:", target in as_list, "-", Probe.comparisons, "comparisons")

Probe.comparisons = 0
print("in set: ", target in as_set, "-", Probe.comparisons, "comparison")
```

```text
in list: True - 1000 comparisons
in set:  True - 1 comparison
```

A list checks one item after another (1,000 comparisons for the last element). A set computes the hash, jumps to the right slot, and does one confirming comparison. With a million items the list would need a million comparisons; the set still needs one. **Whenever you ask "is this value in that collection?" repeatedly, use a set or a dict.**

### Take a moment and predict it

Here is a deceptively innocent function. What is its Big-O, and how many comparisons will it perform for 500 items with no duplicates?

```python
class Probe:
    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return hash(self.value)

    def __eq__(self, other):
        Probe.comparisons += 1
        return self.value == other.value


def has_duplicate(items):
    for i in range(len(items)):
        if items[i] in items[:i]:        # <-- a hidden O(i) scan, plus an O(i) slice
            return True
    return False


items = [Probe(i) for i in range(500)]
print(has_duplicate(items), Probe.comparisons)
```

Take a moment and predict it.

```text
False 124750
```

124,750 = 500 × 499 / 2. The code *looks* like one loop, so it seems O(n); but each iteration does `x in items[:i]`, which builds a slice (O(i)) and scans it (O(i)). The total is 0 + 1 + 2 + … + 499: **quadratic**. This is the commonest way beginners write an O(n²) algorithm without noticing: **a hidden linear operation inside a loop**. The fix is the set from section 1.

---

## 10. More hidden costs to watch for

Each of these *looks* cheap but is linear in the size of the data.

### 10.1 `list.pop(0)` and `list.insert(0, x)`

Removing from the front forces every other element to shift one place left. Count the shifts:

```python
def pop_front_cost(n):
    data = list(range(n))
    shifts = 0
    while data:
        shifts += len(data) - 1        # elements that move when the first one is removed
        data.pop(0)
    return shifts


for n in (10, 100, 1000):
    print(n, pop_front_cost(n))
```

```text
10 45
100 4950
1000 499500
```

Draining a list from the front is O(n²) in total. The right tool is `collections.deque`, where `popleft()` is O(1) (Lesson D9).

### 10.2 Building a string with `+=` in a loop

Strings are immutable (Lesson D3), so `s += piece` may build a brand-new string each time, copying everything already in it. Collecting the pieces in a list and calling `"".join(...)` once is O(total length):

```python
pieces = [f"row-{i}" for i in range(5)]

slow = ""
for piece in pieces:
    slow += piece + ";"                # potentially copies the whole string every time

fast = ";".join(pieces) + ";"          # one pass, one allocation
print(slow == fast, fast)
```

```text
True row-0;row-1;row-2;row-3;row-4;
```

(CPython sometimes optimises `+=` on a string, but you must not rely on it: `join` is the portable, always-linear idiom.)

### 10.3 Slicing and copying inside a loop

`items[1:]`, `items[:]`, `list(items)` and `items + [x]` each copy O(n) elements. Doing one per iteration of a loop makes the loop O(n²). A recursive function that passes `items[1:]` to itself is quadratic for this reason alone.

### 10.4 Sorting inside a loop

`sorted(items)` is O(n log n). Call it inside a loop of `n` iterations and you have O(n² log n). Sort **once**, outside.

### 10.5 `max(items)` / `len(...)` inside a loop condition

`len` is O(1), but `max(items)` is O(n), and writing `while i < max(items):` re-computes it on every iteration. Compute once, before the loop.

---

## 11. Can my input size run fast enough?

Big-O lets you do a back-of-the-envelope feasibility check *before* writing code. A very rough rule of thumb is that Python executes **on the order of ten million simple operations per second** (the true figure depends heavily on the machine and on what the operations are). A typical time limit of a second or two then suggests how many steps you can afford, and so which complexities fit which input sizes:

| Largest `n` you can handle | Roughly the algorithm you need |
|---------------------------:|--------------------------------|
| up to ~10 | O(n!) is acceptable (all orderings) |
| up to ~20–25 | O(2ⁿ) (all subsets) |
| up to ~200–500 | O(n³) |
| up to ~5,000 | O(n²) |
| up to ~1,000,000 | O(n log n) or O(n) |
| beyond that | O(n), O(log n) or O(1) per query |

So: if a problem says "n can be up to 100,000", an O(n²) solution (10 billion steps) is too slow, and you should be thinking sorting, hashing, two pointers or binary search. This habit alone eliminates most wrong approaches in minutes.

---

## 12. Measuring real time, and why constants still matter

Big-O describes the *shape* of growth. For small inputs, a "worse" algorithm with a tiny constant can beat a "better" one with a large constant, and in real systems it is still a good idea to measure. Python's `timeit` module runs a snippet many times and reports the total.

From the Command Prompt (the numbers you see will depend on your machine, so none are shown here):

```text
python -m timeit -s "data = list(range(100000))" "99999 in data"
python -m timeit -s "data = set(range(100000))" "99999 in data"
```

And from inside Python. To keep this output stable we print only whether the set was faster, not the times themselves:

```python
import timeit

n = 50_000
as_list = list(range(n))
as_set = set(as_list)

list_time = timeit.timeit(lambda: (n - 1) in as_list, number=200)
set_time = timeit.timeit(lambda: (n - 1) in as_set, number=200)
print("set lookup faster than list lookup:", set_time < list_time)
print("by more than 100x:", list_time > 100 * set_time)
```

```text
set lookup faster than list lookup: True
by more than 100x: True
```

The hierarchy of what to trust: **first** pick an algorithm with the right growth rate (Big-O), **then** measure before micro-optimising, **never** the other way round. Shaving 20% off an O(n²) loop is pointless if an O(n log n) algorithm exists.

---

## 13. Where this appears in the real world

### Phase 6: the N+1 problem, in numbers

In Lesson 116 you saw 3 projects need 4 queries and 3,000 need 3,001. That is exactly "one loop containing an O(1)-looking call that is secretly expensive". Counting makes it plain:

```python
def queries_n_plus_1(projects):
    return 1 + projects                # one query for the list, one more per project


def queries_batched(projects):
    return 2                           # one for the list, one for ALL related rows (selectinload)


for p in (3, 300, 30_000):
    print(f"{p:>6} projects: N+1 = {queries_n_plus_1(p):>6} queries, batched = {queries_batched(p)}")
```

```text
     3 projects: N+1 =      4 queries, batched = 2
   300 projects: N+1 =    301 queries, batched = 2
 30000 projects: N+1 =  30001 queries, batched = 2
```

### SAP: calling a function per record

A loop that makes one RFC call per material is the same shape. If each round trip costs 50 ms, then 10,000 materials is 500 seconds of pure waiting, but a bulk call that returns them all at once pays the round-trip cost *once*. Network and database round trips are the "operations" that usually dominate real systems, which is why Big-O thinking applies to **calls**, not just to loop iterations. Likewise, reading an SAP table without using its key fields (or an index) is a full scan, O(n) over the table, which is the same lesson as `x in list` versus `x in set`.

### Pagination

`LIMIT 20 OFFSET 100000` must skip 100,000 rows to find the starting point, O(offset); a keyset cursor (`WHERE id > :last LIMIT 20`) jumps straight there using an index, O(log n). You met both in Lessons 114 and the capstone challenges.

---

## ✅ Takeaways

- Big-O describes **how cost grows with input size**, not how long something takes in seconds. Count operations, not time.
- The families, best to worst: **O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ) < O(n!)**.
- **Drop constants and lower-order terms**: 3n² + 5n + 100 is O(n²). Keep independent inputs separate (O(a + b), O(a · b)).
- Read the shape of the code: one loop O(n); nested loops multiply; a halving loop is O(log n); sequential blocks add (largest wins).
- Unless stated otherwise, Big-O means the **worst case**; also know the best and average cases. O is an upper bound, Ω a lower bound, Θ both.
- **Space complexity** counts extra memory (auxiliary space). Recursion depth costs stack space. Time and space are often traded against each other.
- **Amortized** O(1) means "occasional expensive step, cheap on average"; growing a dynamic array by a *factor* is what makes `append` cheap.
- Know the built-in costs: `x in list` is O(n) but `x in set/dict` is O(1) on average; `pop(0)` / `insert(0, ...)` are O(n); slicing and `+` copy; `sorted` is O(n log n).
- Watch for **hidden linear work inside loops**: membership tests on lists, slices, `pop(0)`, string `+=`, `sorted`/`max` inside the loop.
- Use input-size limits to pick an algorithm *before* coding. Choose the right growth rate first, then measure.

---

## 🎯 Checkpoint D1

**Q1**

```python
# Q1
def mystery(n):
    steps = 0
    i = 1
    while i < n:
        i *= 3
        steps += 1
    return steps

print(mystery(1), mystery(3), mystery(81), mystery(1000))
```

**Q2**

```python
# Q2
def f(n):
    steps = 0
    for i in range(n):
        for j in range(i, n):
            steps += 1
    for k in range(n):
        steps += 1
    return steps

print(f(4), f(10))
```

**Q3**

```python
# Q3
def simulate(appends):
    capacity, size, copies = 4, 0, 0
    for _ in range(appends):
        if size == capacity:
            copies += size
            capacity *= 2
        size += 1
    return copies

print(simulate(4), simulate(5), simulate(8), simulate(9), simulate(17))
```

**Q4**

```python
# Q4
class Probe:
    n = 0
    def __init__(self, v):
        self.v = v
    def __eq__(self, other):
        Probe.n += 1
        return self.v == other.v
    __hash__ = None

items = [Probe(i) for i in range(10)]
Probe.n = 0
Probe(3) in items
a = Probe.n
Probe.n = 0
Probe(42) in items
b = Probe.n
print(a, b)
```

**Q5 — explain in words:** A function does `for x in a: for y in b: ...` where `a` has 1,000 items and `b` has 5 items. What is its Big-O? Is it fair to call it O(n²)?

**Q6 — explain in words:** Why is `list.append` called O(1) even though Python sometimes copies the whole list? Why would growing the list by exactly one slot each time ruin it?

**Q7 — explain in words:** You must find, for each of 100,000 customer ids in file A, whether it appears among 100,000 ids in file B. Describe an O(n²) approach and an O(n) approach, and say what the O(n) one costs in memory.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
0 1 4 7
```

The output is `0 1 4 7`. `i` takes the values 1, 3, 9, 27, … so the loop runs about log₃(n) times: 0 for n=1, 1 for n=3, 4 for n=81 (1,3,9,27 → 81), and 7 for 1000 (1, 3, …, 729). Base 3 instead of 2 changes only a constant, so it's still O(log n).

**Q2**

```text
14 65
```

The output is `14 65`. For n=4 the triangular part runs 4+3+2+1 = 10 times and the second loop 4 times: 14. For n=10: 55 + 10 = 65. In general n(n+1)/2 + n, which is O(n²).

**Q3**

```text
0 4 4 12 28
```

The output is `0 4 4 12 28`. With capacity 4, the first four appends fit (0 copies). The fifth append copies 4 elements and doubles the capacity to 8; the ninth copies 8 and doubles to 16; the seventeenth copies 16. Total copies after 17 appends: 4 + 8 + 16 = 28 (still below 2×17).

**Q4**

```text
4 10
```

The output is `4 10`. Searching for an item at index 3 does 4 comparisons (positions 0 to 3). Searching for something absent compares against all 10 items. (We set `__hash__ = None` so the class is unhashable and can only be searched linearly, as in a list.)

**Q5**

The cost is O(a · b) = O(1000 × 5) = O(5000), and since `b` is a small constant here, it is effectively O(a), linear in the large list. Calling it O(n²) would be misleading: the two inputs are not the same size. Keeping the two sizes separate (O(a · b)) tells the reader exactly how it behaves if either one grows.

**Q6**

When the list is full, Python allocates a larger block (over-allocating by a proportion of the current size) and copies the elements: an O(n) step. But because the capacity grows geometrically, these expensive steps happen less and less often, and the total copying over `n` appends is under 2n, so the *average* (amortized) cost per append is O(1). If it grew by one slot every time, *every* append would copy the entire list, giving 0 + 1 + 2 + … + (n−1) = n(n−1)/2 copies in total: O(n²).

**Q7**

The O(n²) approach: for each id in A, scan list B (`id in list_b`), up to 100,000 × 100,000 = 10 billion comparisons. The O(n) approach: put B's ids into a `set` once (O(n)), then check each id of A with an O(1) average lookup, about 200,000 operations in total. The price is O(n) extra memory for the set (space traded for time).

</details>

**Next: Lesson D2 — Arrays. How a list really lives in memory, how to build a dynamic array yourself, and the in-place techniques every later lesson relies on.**

---

# Lesson D2 — Arrays

The array is the most important data structure there is. Almost every other structure in this phase (strings, stacks, queues, heaps, hash tables) is built on top of one. If you understand exactly how an array lives in memory, you understand *why* some operations are instant and others are slow, and that understanding carries into everything that follows.

> **Analogy: a street of identical houses.**
> Imagine a street where every house is exactly the same width, and the houses are numbered from 0. If house 0 starts at the 1000-metre mark and each house is 10 metres wide, you can compute where house 7 starts without walking past the others: 1000 + 7 × 10 = 1070. You *jump* straight there.
> That is an array: items of the same size, side by side in one unbroken block, found by arithmetic. The price: the street has a **fixed length**. To add a house in the middle you must shift every house after it one place down the street; to build beyond the end you must move to a longer street.

---

## 1. What an array is

An **array** is a block of memory holding `n` items **of the same size, one after another**. Because the items are the same size and contiguous, the address of item `i` is

> address(i) = start + i × item_size

That one multiplication is why reading or writing `a[i]` is **O(1)**, no matter whether the array has 10 items or 10 million. Let's play the memory game with made-up addresses:

```python
start = 1000          # where the block begins (a made-up address)
item_size = 4         # bytes per item (like a 32-bit integer)
values = [10, 20, 30, 40, 50]

for i, value in enumerate(values):
    print(f"a[{i}] = {value:>2} lives at address {start + i * item_size}")
```

```text
a[0] = 10 lives at address 1000
a[1] = 20 lives at address 1004
a[2] = 30 lives at address 1008
a[3] = 40 lives at address 1012
a[4] = 50 lives at address 1016
```

No searching, no walking from the start: just arithmetic. This is called **random access**.

The same picture also explains the weak spots:

```text
index:      0     1     2     3     4
          +-----+-----+-----+-----+-----+
          | 10  | 20  | 30  | 40  | 50  |      <- contiguous block
          +-----+-----+-----+-----+-----+
address:  1000  1004  1008  1012  1016

insert 25 at index 2  ->  everything from index 2 onward must move one slot right
          +-----+-----+-----+-----+-----+-----+
          | 10  | 20  | 25  | 30  | 40  | 50  |
          +-----+-----+-----+-----+-----+-----+
```

- **Insert or delete in the middle** → shift everything after it: O(n).
- **No room at the end** → allocate a bigger block and copy everything: O(n) (rare, and amortized away, Lesson D1).
- **Search for a value** → look at items one by one: O(n) (unless the array is sorted; see Lesson D12).

---

## 2. Python's `list` is a dynamic array of *references*

Python's built-in `list` is an array, with two twists you must know.

**Twist 1: it holds references (pointers), not the values themselves.** Every slot is the same size (a pointer), which is how a single list can hold an `int`, a string and another list. The objects live elsewhere in memory; the list stores where to find them.

```python
a = ["x"]
b = a * 3                      # three slots, all pointing at the SAME string object
print(b)
print(b[0] is b[1] is b[2])    # True: one object, three references

nested = [[0, 0]] * 2          # two slots pointing at the SAME inner list
nested[0][0] = 99
print(nested)                  # both "rows" changed: they are one list
```

```text
['x', 'x', 'x']
True
[[99, 0], [99, 0]]
```

That second result is the single most common array bug in Python; we come back to it in section 7.

**Twist 2: it is dynamic.** A list over-allocates and grows automatically as you append (Lesson D1, section 8). You never manage capacity yourself.

For compact, same-type numbers there is `array.array`, which really does store raw values side by side:

```python
import sys
from array import array

n = 1000
as_list = list(range(n))
as_array = array("i", range(n))              # "i" = signed 32-bit integers

print("array item size:", as_array.itemsize, "bytes")
print("array payload  :", as_array.itemsize * len(as_array), "bytes")
print("list pointer table is about", sys.getsizeof(as_list), "bytes, before counting the int objects it points to")
```

```text
array item size: 4 bytes
array payload  : 4000 bytes
list pointer table is about 8056 bytes, before counting the int objects it points to
```

(Exact byte counts depend on your platform and Python version. The point: the list stores 8 bytes per *pointer* plus the separate `int` objects; the `array` stores 4 bytes per value and nothing else.) For serious numeric work the next step up is NumPy, which builds on the same idea.

---

## 3. Operations and their costs

| Operation | Example | Cost | Why |
|-----------|---------|:----:|-----|
| read / write by index | `a[i]`, `a[i] = x` | O(1) | address arithmetic |
| length | `len(a)` | O(1) | stored with the list |
| append at the end | `a.append(x)` | O(1) amortized | usually a free slot |
| remove from the end | `a.pop()` | O(1) | nothing to shift |
| insert at position `i` | `a.insert(i, x)` | O(n − i) | shift the tail right |
| delete at position `i` | `a.pop(i)`, `del a[i]` | O(n − i) | shift the tail left |
| search by value | `x in a`, `a.index(x)` | O(n) | check one by one |
| copy / slice | `a[:]`, `a[i:j]` | O(k) | copies `k` references |
| iterate | `for x in a` | O(n) | visit each |

Let's count the shifts for inserts at three different positions in a 1,000-item list, using a helper that does by hand what `insert` does internally:

```python
def insert_with_count(items, index, value):
    """Insert like list.insert, but count how many items had to move."""
    items.append(None)                          # make room at the end
    moved = 0
    for i in range(len(items) - 1, index, -1):  # shift the tail one place to the right
        items[i] = items[i - 1]
        moved += 1
    items[index] = value
    return moved


for label, position in (("front", 0), ("middle", 500), ("end", 1000)):
    data = list(range(1000))
    moved = insert_with_count(data, position, "new")
    print(f"insert at the {label:<6} (index {position:>4}): {moved:>4} items moved")
```

```text
insert at the front  (index    0): 1000 items moved
insert at the middle (index  500):  500 items moved
insert at the end    (index 1000):    0 items moved
```

Front: everything moves. End: nothing moves. This is why `pop(0)` and `insert(0, x)` are the things to avoid, and why you take from the *end* of a list whenever you can.

---

## 4. Build a dynamic array yourself

The best way to *own* this knowledge is to build the structure. We will implement a simplified Python list on top of a fixed-size block. To model "a fixed-size block of memory" we use `[None] * capacity` and promise never to resize it in place: when it is full, we allocate a new, bigger block and copy.

### 4.1 First version: indexing and append with doubling

```python
class DynamicArray:
    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._block = [None] * self._capacity       # the "raw memory"

    def __len__(self):
        return self._size

    def _check_index(self, index):
        if not -self._size <= index < self._size:
            raise IndexError(f"index {index} out of range for size {self._size}")
        return index + self._size if index < 0 else index    # support negative indices

    def __getitem__(self, index):
        return self._block[self._check_index(index)]

    def __setitem__(self, index, value):
        self._block[self._check_index(index)] = value

    def _resize(self, new_capacity):
        new_block = [None] * new_capacity
        for i in range(self._size):                 # O(n) copy
            new_block[i] = self._block[i]
        self._block = new_block
        self._capacity = new_capacity

    def append(self, value):
        if self._size == self._capacity:
            self._resize(2 * self._capacity)        # double when full
        self._block[self._size] = value
        self._size += 1

    def __repr__(self):
        return "[" + ", ".join(repr(self._block[i]) for i in range(self._size)) + "]"


arr = DynamicArray()
for x in "abcde":
    arr.append(x)
    print(f"appended {x!r}: size={len(arr)} capacity={arr._capacity} -> {arr}")

print("arr[0] =", arr[0], "| arr[-1] =", arr[-1])
arr[1] = "B"
print(arr)
try:
    arr[5]
except IndexError as error:
    print("IndexError:", error)
```

```text
appended 'a': size=1 capacity=1 -> ['a']
appended 'b': size=2 capacity=2 -> ['a', 'b']
appended 'c': size=3 capacity=4 -> ['a', 'b', 'c']
appended 'd': size=4 capacity=4 -> ['a', 'b', 'c', 'd']
appended 'e': size=5 capacity=8 -> ['a', 'b', 'c', 'd', 'e']
arr[0] = a | arr[-1] = e
['a', 'B', 'c', 'd', 'e']
IndexError: index 5 out of range for size 5
```

Watch the capacity: 1 → 2 → 4 → 8. Each doubling copies the existing items; every other append is a single assignment. Capacity is always at most twice the size, so the wasted space is at most O(n).

### 4.2 Insert, delete and pop

Inserting in the middle means shifting the tail; popping from the end means just decreasing the size.

```python
class DynamicArray:
    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._block = [None] * self._capacity

    def __len__(self):
        return self._size

    def _check_index(self, index):
        if not -self._size <= index < self._size:
            raise IndexError(f"index {index} out of range for size {self._size}")
        return index + self._size if index < 0 else index

    def __getitem__(self, index):
        return self._block[self._check_index(index)]

    def __setitem__(self, index, value):
        self._block[self._check_index(index)] = value

    def _resize(self, new_capacity):
        new_block = [None] * new_capacity
        for i in range(self._size):
            new_block[i] = self._block[i]
        self._block = new_block
        self._capacity = new_capacity

    def append(self, value):
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        self._block[self._size] = value
        self._size += 1

    def insert(self, index, value):
        if not 0 <= index <= self._size:
            raise IndexError("insert position out of range")
        if self._size == self._capacity:
            self._resize(2 * self._capacity)
        for i in range(self._size, index, -1):      # shift the tail right, last item first
            self._block[i] = self._block[i - 1]
        self._block[index] = value
        self._size += 1

    def pop(self, index=-1):
        index = self._check_index(index)
        value = self._block[index]
        for i in range(index, self._size - 1):      # shift the tail left
            self._block[i] = self._block[i + 1]
        self._block[self._size - 1] = None          # let go of the reference
        self._size -= 1
        return value

    def __iter__(self):
        for i in range(self._size):
            yield self._block[i]

    def __repr__(self):
        return "[" + ", ".join(repr(x) for x in self) + "]"


arr = DynamicArray()
for x in (10, 20, 30, 40):
    arr.append(x)
arr.insert(2, 25)
print(arr)
arr.insert(0, 5)
print(arr)
print("popped:", arr.pop(), "->", arr)
print("popped index 1:", arr.pop(1), "->", arr)
print("as a normal list:", list(arr), "| sum =", sum(arr))
```

```text
[10, 20, 25, 30, 40]
[5, 10, 20, 25, 30, 40]
popped: 40 -> [5, 10, 20, 25, 30]
popped index 1: 10 -> [5, 20, 25, 30]
as a normal list: [5, 20, 25, 30] | sum = 80
```

Because we wrote `__iter__`, our array works with `list(...)`, `sum(...)`, `for ... in` and everything else that iterates. That is the Python data model at work (Phase 3).

### 4.3 Shrinking, and why the threshold is a quarter, not a half

A list that has grown to a million items and then been emptied should give its memory back. A natural rule is "if the array is half empty, halve the capacity". **That rule is a trap.** Count the copies for a workload that pushes and pops right at the boundary:

```python
def copies_for(shrink_when_fraction, operations=1000):
    """Capacity doubles when full; halves when size <= fraction * capacity. Returns total copies."""
    capacity, copies = 8, 0
    size = capacity                               # start exactly full, then alternate push / pop
    for step in range(operations):
        if step % 2 == 0:                         # push
            if size == capacity:
                copies += size
                capacity *= 2
            size += 1
        else:                                     # pop
            size -= 1
            if size <= shrink_when_fraction * capacity and capacity > 1:
                copies += size
                capacity //= 2
    return copies


print("shrink at 1/2 full:", copies_for(0.5), "copies in 1000 operations")
print("shrink at 1/4 full:", copies_for(0.25), "copies in 1000 operations")
```

```text
shrink at 1/2 full: 8000 copies in 1000 operations
shrink at 1/4 full: 8 copies in 1000 operations
```

With the half rule, the array is full, a push doubles it, and the next pop leaves it exactly half full, which halves it again, over and over: **every operation copies the whole array** (thrashing: O(n) per operation). Shrinking only at one **quarter** full leaves a wide gap: after any resize, at least n/2 cheap operations must happen before the next one. That restores the amortized O(1) guarantee. Real implementations use a gap like this one.

### 4.4 Your array versus Python's

```python
class DynamicArray:
    def __init__(self):
        self._capacity, self._size, self._block = 1, 0, [None]

    def __len__(self):
        return self._size

    def append(self, value):
        if self._size == self._capacity:
            self._capacity *= 2
            bigger = [None] * self._capacity
            bigger[:self._size] = self._block[:self._size]
            self._block = bigger
        self._block[self._size] = value
        self._size += 1

    def __getitem__(self, i):
        if not 0 <= i < self._size:
            raise IndexError(i)
        return self._block[i]


mine, theirs = DynamicArray(), []
for i in range(1000):
    mine.append(i * i)
    theirs.append(i * i)

print(all(mine[i] == theirs[i] for i in range(1000)), len(mine) == len(theirs))
```

```text
True True
```

Python's real list is written in C, grows by about 12.5 % plus a constant (not exactly 2×, which saves memory at a small cost in copies), and is far faster, but the *idea* is exactly what you just built.

---

## 5. Walking an array: the loops you will write a thousand times

### 5.1 Four ways to loop, and when to use which

```python
temperatures = [21, 24, 19, 30, 27]

for t in temperatures:                          # just the values
    pass

for i in range(len(temperatures)):              # the index (when you need to modify or compare neighbours)
    pass

for i, t in enumerate(temperatures):            # both: preferred over range(len(...))
    pass

for i in range(len(temperatures) - 1, -1, -1):  # backwards
    pass

# comparing each item with its neighbour needs len - 1 iterations
rises = [temperatures[i + 1] - temperatures[i] for i in range(len(temperatures) - 1)]
print(rises)
print(list(zip(temperatures, temperatures[1:])))     # a tidy alternative for pairs
```

```text
[3, -5, 11, -3]
[(21, 24), (24, 19), (19, 30), (30, 27)]
```

### 5.2 The classic bug: off-by-one

```python
data = [5, 3, 8]

# Wrong: range(len(data)) goes up to index 2, so data[i + 1] fails on the last step
try:
    gaps = [data[i + 1] - data[i] for i in range(len(data))]
except IndexError as error:
    print("IndexError:", error)

# Right: stop one early
gaps = [data[i + 1] - data[i] for i in range(len(data) - 1)]
print(gaps)
```

```text
IndexError: list index out of range
[-2, 5]
```

Whenever a loop uses `i + 1` or `i - 1`, ask: "what happens at the first and last iteration?" Python's negative indices make some of these bugs *silent* instead: `data[i - 1]` with `i = 0` quietly reads the **last** item instead of failing.

### 5.3 Never modify a list while you loop over it

```python
numbers = [2, 4, 6, 1, 3]
for n in numbers:
    if n % 2 == 0:
        numbers.remove(n)          # shifts the tail left while the loop's counter moves right
print(numbers)                     # we wanted every even number gone: [1, 3]
```

Take a moment and predict it.

```text
[4, 1, 3]
```

We wanted `[1, 3]`, and the `4` survived. Here is why. The `for` loop keeps a hidden position counter. At position 0 it sees `2` and removes it; everything shifts left, so `4` is now at position 0, but the counter moves on to position 1, which holds `6`. **The `4` was skipped**, never looked at. (Then `6` is removed, the counter reaches position 2, and the loop ends.) Removing during iteration skips the neighbour of every removed item. The safe patterns:

```python
numbers = [2, 4, 6, 1, 3]

evens_removed = [n for n in numbers if n % 2 != 0]       # 1. build a new list (usually best)
print(evens_removed)

numbers[:] = [n for n in numbers if n % 2 != 0]          # 2. replace the contents in place
print(numbers)

more = [2, 4, 6, 1, 3]
for i in range(len(more) - 1, -1, -1):                   # 3. loop backwards, deleting by index
    if more[i] % 2 == 0:
        del more[i]
print(more)
```

```text
[1, 3]
[1, 3]
[1, 3]
```

---

## 6. Essential techniques on arrays

### 6.1 One pass, constant memory: running minimum, maximum, second maximum

```python
def largest_two(numbers):
    if len(numbers) < 2:
        raise ValueError("need at least two numbers")
    first = second = float("-inf")
    for x in numbers:
        if x > first:
            first, second = x, first          # the old champion becomes the runner-up
        elif x > second:
            second = x
    return first, second


print(largest_two([4, 9, 2, 9, 7]))
print(largest_two([1, 2]))
print(largest_two([-5, -1, -3]))
```

```text
(9, 9)
(2, 1)
(-1, -3)
```

One loop, O(n) time, O(1) space, no sorting. The duplicate 9 shows a design decision: here "second" means the second item in sorted order, so it may equal the first. If you need the second-largest *distinct* value, change the `elif` to `elif second < x < first:`.

### 6.2 Rotate an array by `k` places: the three-reversals trick

Rotating `[1, 2, 3, 4, 5, 6, 7]` right by 3 gives `[5, 6, 7, 1, 2, 3, 4]`. Doing it element by element is clumsy, but there is a beautiful in-place solution: **reverse everything, then reverse the first `k` items, then reverse the rest.**

```python
def reverse_range(a, left, right):
    while left < right:
        a[left], a[right] = a[right], a[left]
        left += 1
        right -= 1


def rotate_right(a, k):
    n = len(a)
    if n == 0:
        return a
    k %= n                                # rotating by n gives the original; k > n wraps around
    reverse_range(a, 0, n - 1)            # [7, 6, 5, 4, 3, 2, 1]
    reverse_range(a, 0, k - 1)            # [5, 6, 7, 4, 3, 2, 1]
    reverse_range(a, k, n - 1)            # [5, 6, 7, 1, 2, 3, 4]
    return a


print(rotate_right([1, 2, 3, 4, 5, 6, 7], 3))
print(rotate_right([1, 2, 3, 4, 5, 6, 7], 10))        # 10 % 7 == 3: same result
print(rotate_right([1, 2], 0))
print(rotate_right([], 5))

# the slicing version is shorter but uses O(n) extra space:
a = [1, 2, 3, 4, 5, 6, 7]
k = 3
print(a[-k:] + a[:-k])
```

```text
[5, 6, 7, 1, 2, 3, 4]
[5, 6, 7, 1, 2, 3, 4]
[1, 2]
[]
[5, 6, 7, 1, 2, 3, 4]
```

Each element is touched a constant number of times: O(n) time, **O(1) extra space**. Don't forget `k %= n`; without it, a large `k` would index out of range.

### 6.3 Maximum subarray sum (Kadane's algorithm)

*Given a list of numbers (some negative), find the contiguous stretch with the largest sum.* The brute force tries every start and end: O(n²) (or O(n³) if you re-add each time). Kadane's insight: at each position, the best sum **ending here** is either "start fresh from this number" or "extend the best sum ending at the previous position". Keep a running value and a best-so-far:

```python
def max_subarray(numbers):
    best = current = numbers[0]
    for x in numbers[1:]:
        current = max(x, current + x)       # extend the previous run, or start over at x
        best = max(best, current)
    return best


def max_subarray_slow(numbers):               # the obvious O(n^2) check, for comparison
    best = numbers[0]
    for i in range(len(numbers)):
        total = 0
        for j in range(i, len(numbers)):
            total += numbers[j]
            best = max(best, total)
    return best


data = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print(max_subarray(data), max_subarray_slow(data))        # the stretch [4, -1, 2, 1]
print(max_subarray([-3, -1, -2]), max_subarray_slow([-3, -1, -2]))   # all negative: the single best item
print(max_subarray([7]))
```

```text
6 6
-1 -1
7
```

Trace `current` for the first example to see it reset: starting at −2; then `max(1, -2+1)` = 1; then `max(-3, 1-3)` = −2; then `max(4, -2+4)` = 4 (a fresh start beats extending); then 3, 5, 6, then 1, then 5. The best was 6. Kadane's algorithm is also your first taste of **dynamic programming** (Lesson D21): the answer for position *i* is built from the answer for position *i − 1*.

### 6.4 The missing number

*A list holds the numbers 0 to n, with exactly one missing. Find it.* Three solutions, three trade-offs:

```python
def missing_by_set(nums):                 # O(n) time, O(n) space
    present = set(nums)
    for x in range(len(nums) + 1):
        if x not in present:
            return x


def missing_by_sum(nums):                 # O(n) time, O(1) space
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)   # the sum 0+1+...+n is n(n+1)/2


def missing_by_xor(nums):                 # O(n) time, O(1) space, can't overflow in other languages
    result = len(nums)
    for i, x in enumerate(nums):
        result ^= i ^ x                   # equal numbers cancel: a ^ a == 0
    return result


nums = [3, 0, 1, 5, 2]                    # 0..5 with 4 missing
print(missing_by_set(nums), missing_by_sum(nums), missing_by_xor(nums))
print(missing_by_set([0]), missing_by_sum([0]), missing_by_xor([0]))           # n = 1: the missing one is 1
print(missing_by_set([1]), missing_by_sum([1]), missing_by_xor([1]))           # missing 0
```

```text
4 4 4
1 1 1
0 0 0
```

Same answer three ways. A recurring theme: when a problem has a **mathematical property** (a known sum), you can often replace a data structure with a formula.

### 6.5 Keeping a list sorted: `bisect`

If a list is kept sorted, `bisect` finds the insertion point in O(log n) (Lesson D12) and `insort` inserts there. Finding is fast, but the *insert itself* still shifts the tail, so each insertion is O(n):

```python
import bisect

scores = [10, 20, 30, 40]
position = bisect.bisect_left(scores, 25)        # where would 25 go?
print("insert position:", position)
bisect.insort(scores, 25)
print(scores)
bisect.insort(scores, 5)
bisect.insort(scores, 99)
print(scores)
```

```text
insert position: 2
[10, 20, 25, 30, 40]
[5, 10, 20, 25, 30, 40, 99]
```

---

## 7. Two-dimensional arrays (matrices)

A matrix is an array of arrays: `grid[row][col]`. In Python it is a list of lists.

### 7.1 The shared-rows trap

```python
rows, cols = 3, 4

wrong = [[0] * cols] * rows               # one inner list, referenced three times
wrong[1][2] = 7
print("wrong:  ", wrong)

right = [[0] * cols for _ in range(rows)] # a NEW inner list for every row
right[1][2] = 7
print("right:  ", right)

print("rows are different objects:", right[0] is not right[1])
```

```text
wrong:   [[0, 0, 7, 0], [0, 0, 7, 0], [0, 0, 7, 0]]
right:   [[0, 0, 0, 0], [0, 0, 7, 0], [0, 0, 0, 0]]
rows are different objects: True
```

`[[0] * cols] * rows` repeats the *reference* to a single row three times (section 2). The comprehension runs `[0] * cols` once per row and creates three separate lists. (`[0] * cols` itself is safe, because the items are immutable integers.)

### 7.2 Traversals

```python
grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
n_rows, n_cols = len(grid), len(grid[0])

print("row by row   :", [grid[r][c] for r in range(n_rows) for c in range(n_cols)])
print("column by col:", [grid[r][c] for c in range(n_cols) for r in range(n_rows)])
print("main diagonal:", [grid[i][i] for i in range(min(n_rows, n_cols))])
print("anti-diagonal:", [grid[i][n_cols - 1 - i] for i in range(min(n_rows, n_cols))])
print("row sums     :", [sum(row) for row in grid])
print("column sums  :", [sum(grid[r][c] for r in range(n_rows)) for c in range(n_cols)])
print("transpose    :", [list(col) for col in zip(*grid)])
```

```text
row by row   : [1, 2, 3, 4, 5, 6, 7, 8, 9]
column by col: [1, 4, 7, 2, 5, 8, 3, 6, 9]
main diagonal: [1, 5, 9]
anti-diagonal: [3, 5, 7]
row sums     : [6, 15, 24]
column sums  : [12, 15, 18]
transpose    : [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
```

Every full traversal is O(rows × cols), i.e. O(N) in the total number of cells. `zip(*grid)` is the idiomatic transpose: it unpacks the rows as arguments and `zip` regroups them by column.

### 7.3 Rotate an image 90° clockwise

Transpose, then reverse each row:

```python
def rotate_90_clockwise(grid):
    return [list(reversed(col)) for col in zip(*grid)]        # transpose + reverse = rotate


def rotate_in_place(grid):
    n = len(grid)                                             # square matrices only
    for i in range(n):                                        # transpose in place
        for j in range(i + 1, n):
            grid[i][j], grid[j][i] = grid[j][i], grid[i][j]
    for row in grid:                                          # reverse every row
        row.reverse()
    return grid


square = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(rotate_90_clockwise(square))
print(rotate_in_place([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(rotate_90_clockwise([[1, 2, 3], [4, 5, 6]]))             # works for non-square too (new matrix)
```

```text
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
[[4, 1], [5, 2], [6, 3]]
```

### 7.4 Spiral order

Walk the border clockwise, then shrink the border by one and repeat. Four boundaries track what's left:

```python
def spiral(grid):
    if not grid:
        return []
    top, bottom, left, right = 0, len(grid) - 1, 0, len(grid[0]) - 1
    order = []
    while top <= bottom and left <= right:
        for c in range(left, right + 1):               # left -> right along the top
            order.append(grid[top][c])
        top += 1
        for r in range(top, bottom + 1):               # top -> bottom down the right side
            order.append(grid[r][right])
        right -= 1
        if top <= bottom:                              # guard: a single remaining row
            for c in range(right, left - 1, -1):       # right -> left along the bottom
                order.append(grid[bottom][c])
            bottom -= 1
        if left <= right:                              # guard: a single remaining column
            for r in range(bottom, top - 1, -1):       # bottom -> top up the left side
                order.append(grid[r][left])
            left += 1
    return order


print(spiral([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(spiral([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]))
print(spiral([[1], [2], [3]]))
print(spiral([[1, 2, 3]]))
print(spiral([]))
```

```text
[1, 2, 3, 6, 9, 8, 7, 4, 5]
[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
[1, 2, 3]
[1, 2, 3]
[]
```

The two `if` guards are the whole difficulty of this problem: without them, a single leftover row or column gets walked twice. Test the thin cases (one row, one column, empty) every time you write a boundary-shrinking loop.

---

## 8. Slicing, copying, and shallow versus deep

`a[i:j]` creates a **new** list of references, O(j − i). It is a *shallow* copy: the new list has its own slots, but the objects in the slots are shared.

```python
import copy

original = [[1, 2], [3, 4]]
shallow = original[:]                    # same as list(original) or original.copy()
deep = copy.deepcopy(original)

original[0].append(99)                   # mutate an inner list
print("original:", original)
print("shallow :", shallow)              # sees the change: shares the inner lists
print("deep    :", deep)                 # independent

original.append([5, 6])                  # change the OUTER list
print("shallow has the new row:", len(shallow) == len(original))
```

```text
original: [[1, 2, 99], [3, 4]]
shallow : [[1, 2, 99], [3, 4]]
deep    : [[1, 2], [3, 4]]
shallow has the new row: False
```

A shallow copy protects you from changes to the *outer* list but not from mutation of *shared inner objects*. For a list of numbers or strings (immutable), a shallow copy is all you need.

Slice assignment lets you replace a range **in place**, including changing the length:

```python
a = [0, 1, 2, 3, 4, 5]
a[1:3] = ["x", "y", "z"]         # replace two items by three: the list grows
print(a)
a[::2] = [100, 200, 300, 400]    # extended slice: replace every second item (sizes must match)
print(a)
del a[1:3]
print(a)
a[:] = []                        # clear in place (other references to this list see it)
print(a)
```

```text
[0, 'x', 'y', 'z', 3, 4, 5]
[100, 'x', 200, 'z', 300, 4, 400]
[100, 'z', 300, 4, 400]
[]
```

---

## 9. Choosing the right tool

| You need... | Use |
|-------------|-----|
| fast access by position; mostly append/pop at the end | `list` |
| many pushes/pops at **both** ends (queue) | `collections.deque` (Lesson D9) |
| fast "is it in there?" | `set` / `dict` (Lesson D4) |
| millions of same-type numbers, compact | `array.array` or NumPy |
| keeping items sorted with fast search | sorted list + `bisect` (small data), or a tree/heap structure (later lessons) |
| fixed, immutable sequence (usable as a dict key) | `tuple` |

And a mental checklist before you write array code:

1. **Empty input?** `[]`, one element, two elements.
2. **Negative indices** silently wrap in Python: make sure that's what you want.
3. **Am I modifying while iterating?** Don't.
4. **Do I need the original?** Copy first, or promise in the docstring that you mutate.
5. **Is there a hidden O(n) inside my loop?** (`in list`, `pop(0)`, slice, `insert(0, ...)`, `sorted`.)

---

## 10. Where this appears in the real world

- **Every JSON array** you receive from an API becomes a Python list; the `items` of the `Page[T]` response in TaskDesk is one. Paging through large results is just slicing an array one window at a time.
- **SAP internal tables.** ABAP's standard internal tables are index-accessed arrays: reading by index is O(1), reading by a field value is a linear scan unless you first `SORT` the table and use `READ TABLE ... BINARY SEARCH`. Hashed and sorted tables exist precisely to avoid that scan. It is the same trade-off as `list` versus `set` in Lesson D1.
- **Buffers and batches.** Reading a big file in 64 KB chunks, batching 500 rows per database insert, and collecting results before one bulk RFC call are all "work on a window of an array".
- **Matrices** underlie images (a grid of pixels), game boards, spreadsheets, and the embeddings that agentic-AI systems store: a vector of floats is an array, and a batch of vectors is a matrix.

---

## ✅ Takeaways

- An array stores same-sized items **contiguously**; item `i` is found by `start + i × size`, so indexing is **O(1)**.
- Because items are packed together, inserting or deleting in the middle shifts everything after: **O(n)**; at the end it is O(1). Prefer working at the end.
- Python's `list` is a **dynamic array of references**: it over-allocates and grows by a proportion, giving amortized O(1) `append`. `array.array` stores raw typed values compactly.
- Building a `DynamicArray` yourself shows the mechanism: doubling when full; shrinking only below **one quarter** full to avoid thrashing.
- Loop with `enumerate` or `zip`; guard every `i + 1` / `i - 1`; **never modify a list while iterating over it**: build a new one, slice-assign, or loop backwards.
- Techniques to remember: single-pass running max/second max, **three-reversal rotation**, **Kadane's** maximum subarray, and formulas (sum, XOR) that replace extra memory.
- A matrix is a list of lists. Build rows with a comprehension (`[[0]*c for _ in range(r)]`), **never** `[[0]*c]*r`. Transpose with `zip(*grid)`; rotate = transpose + reverse rows.
- Slices are **shallow copies** (O(k)); use `copy.deepcopy` for nested mutable data; slice assignment (`a[:] = ...`) changes a list in place.

---

## 🎯 Checkpoint D2

**Q1**

```python
# Q1
a = [[0] * 2] * 2
a[0][1] = 5
b = [[0] * 2 for _ in range(2)]
b[0][1] = 5
print(a, b)
```

**Q2**

```python
# Q2
def rotate_right(a, k):
    n = len(a)
    k %= n
    a[:] = a[n - k:] + a[:n - k]
    return a

print(rotate_right([1, 2, 3, 4, 5], 2), rotate_right([1, 2, 3, 4, 5], 7))
```

**Q3**

```python
# Q3
data = [1, 2, 3, 4, 5]
for x in data:
    if x < 3:
        data.remove(x)
print(data)
```

**Q4**

```python
# Q4
def kadane(nums):
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best

print(kadane([5, -9, 6, -2, 3]), kadane([-4, -1]), kadane([2, -1, 2, -1, 2]))
```

**Q5 — explain in words:** Why is `a[i]` O(1) on an array but finding `x in a` is O(n)? What extra thing would you have to know about the array to make the search faster?

**Q6 — explain in words:** A `DynamicArray` doubles when full. Someone suggests it should halve its capacity as soon as it is less than half full. Why is that a bad idea?

**Q7 — explain in words:** `grid = [[0] * 3] * 3; grid[0][0] = 1` makes all three rows start with 1. Explain what actually happened in memory and give two correct ways to build the grid.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[[0, 5], [0, 5]] [[0, 5], [0, 0]]
```

In `a`, the outer list holds two references to the *same* inner list, so changing "row 0" changes "row 1" too. In `b`, each row is its own list.

**Q2**

```text
[4, 5, 1, 2, 3] [4, 5, 1, 2, 3]
```

Rotating right by 2 moves the last two items to the front. For k = 7 on 5 items, `7 % 5 = 2`, so the result is identical. (This version builds new slices, so it uses O(n) extra space; the three-reversals version in the lesson uses O(1).)

**Q3**

```text
[2, 3, 4, 5]
```

Removing `1` shifts the rest left, so the loop's next index lands on `3`, skipping `2`. The result `[2, 3, 4, 5]` still contains a value (2) that satisfies the condition. Mutating a list while iterating over it skips elements.

**Q4**

```text
7 -1 4
```

For `[5, -9, 6, -2, 3]` the best stretch is `[6, -2, 3]` = 7. For all-negative `[-4, -1]` the best is the single largest item, −1. For `[2, -1, 2, -1, 2]` the whole array sums to 4.

**Q5**

An array computes the address of item `i` directly (`start + i × size`), so reading it costs the same whatever `n` is. Searching for a *value* has no such formula: nothing tells you where `x` is, so you must check items one by one. If you know the array is **sorted**, you can use binary search (O(log n)); or you can keep a separate index such as a `set`/`dict` that maps values to positions (O(1) average, at the cost of extra memory).

**Q6**

Suppose the array is exactly full and doubles on the next push, and the following pop leaves it just below half full, which triggers halving. A workload that alternates push/pop right at that boundary would resize (copying all `n` items) on *every* operation, so each operation costs O(n) instead of amortized O(1). Shrinking only when the array is a quarter full leaves a large gap, so at least about n/2 cheap operations happen between resizes and the amortized cost stays O(1).

**Q7**

`[[0] * 3] * 3` creates the inner list `[0, 0, 0]` once and then makes an outer list holding **three references to that one list**. Setting `grid[0][0] = 1` changes that single inner list, which all three rows share. Correct builds: `[[0] * 3 for _ in range(3)]` (a fresh inner list per row) or `[[0, 0, 0], [0, 0, 0], [0, 0, 0]]` written out; a loop that appends `[0] * 3` each time also works.

</details>

**Next: Lesson D3 — Strings. Immutable sequences of characters: what that means for cost, how Unicode changes "length", and the toolbox of string algorithms.**

---

# Lesson D3 — Strings

Text is the most common data you will ever handle: names, e-mail addresses, log lines, JSON, SQL, SAP material numbers, prompts sent to an LLM. A string looks like a simple thing, but two facts about it have large consequences for correctness and for speed:

1. A Python string is **immutable**: it can never be changed after it is created.
2. A Python string is a sequence of **Unicode code points**, which is not the same thing as "the characters you see" or "the bytes on disk".

This lesson explains both, builds the toolbox of everyday string operations, and then works through the classic string algorithms.

> **Analogy: engraved name plates.**
> A string is an engraved brass plate. You can read any letter instantly (`plate[3]`) and you can copy a section onto a new plate (`plate[2:5]`), but you cannot change a letter on the plate itself. To "change" it you must engrave a **new plate**. If you glue a new word on the end of a long plate 10,000 times, you have engraved 10,000 plates, each one longer than the last. That, in one picture, is why string building has a performance trap.

---

## 1. Strings are immutable sequences

A string is an ordered sequence, so everything you learned about arrays applies: `s[i]` is O(1), `len(s)` is O(1), slicing copies, and you can iterate.

```python
word = "python"
print(word[0], word[-1], word[1:4], word[::-1], len(word))

try:
    word[0] = "P"
except TypeError as error:
    print("TypeError:", error)

capitalised = "P" + word[1:]           # build a NEW string; the old one is unchanged
print(capitalised, word)
print(id(word) == id(capitalised))
```

```text
p n yth nohtyp 6
TypeError: 'str' object does not support item assignment
Python python
False
```

Every "modifying" method (`upper`, `replace`, `strip`, …) **returns a new string** and leaves the original alone. A common beginner mistake is forgetting to use the result:

```python
name = "  Ada Lovelace  "
name.strip()                           # result thrown away!
print(repr(name))
name = name.strip()                    # rebind the name to the new string
print(repr(name))
```

```text
'  Ada Lovelace  '
'Ada Lovelace'
```

### What immutability buys you

- **Safety:** a string you pass to a function can never be changed behind your back.
- **Hashability:** strings can be dictionary keys and set members (Lesson D4), because their value never changes.
- **Sharing:** Python can reuse the same string object in many places.

### What it costs

Anything that "edits" a string copies it, O(n). We measure that cost next.

---

## 2. The cost of building strings

Appending to a string in a loop *looks* like appending to a list, but the list grows in place while the string is rebuilt each time. Let's count the characters copied by a naive model (each `+=` copies the whole existing string plus the new piece) against `join` (one pass):

```python
def copies_with_plus_equals(pieces):
    total_copied, current_length = 0, 0
    for piece in pieces:
        current_length += len(piece)
        total_copied += current_length          # the new string is built from scratch
    return total_copied


def copies_with_join(pieces):
    return sum(len(p) for p in pieces)           # each character is copied once, at the end


print(f"{'pieces':>8} {'+= copies':>12} {'join copies':>12}")
for n in (10, 100, 1000, 10000):
    pieces = ["abcd"] * n                        # n pieces of 4 characters each
    print(f"{n:>8} {copies_with_plus_equals(pieces):>12} {copies_with_join(pieces):>12}")
```

```text
  pieces    += copies  join copies
      10          220           40
     100        20200          400
    1000      2002000         4000
   10000    200020000        40000
```

This is the same quadratic growth as `pop(0)` in Lesson D1: building a string of length `N` by `+=` copies O(N²) characters in total in the worst case. (CPython has an optimisation that can sometimes grow a string in place when nothing else references it, but you must not rely on it: other Python implementations don't have it, and it silently stops working as soon as a second reference exists.) The portable, always-linear idioms:

```python
# 1. collect pieces in a list, join once
parts = []
for i in range(5):
    parts.append(f"row{i}")
print(",".join(parts))

# 2. generator expression straight into join
print(",".join(f"row{i}" for i in range(5)))

# 3. io.StringIO behaves like a file you write to, then read back
import io
buffer = io.StringIO()
for i in range(5):
    buffer.write(f"row{i}\n")
print(buffer.getvalue().splitlines())
```

```text
row0,row1,row2,row3,row4
row0,row1,row2,row3,row4
['row0', 'row1', 'row2', 'row3', 'row4']
```

Rule: **in a loop, never `+=` onto a growing string; collect the pieces and `join`.**

---

## 3. Unicode: characters, code points and bytes

A Python `str` is a sequence of **code points**: numbers that identify each symbol in the Unicode standard. A `bytes` object is what actually gets stored in a file or sent over the network, after **encoding** the code points (nearly always as UTF-8).

```python
text = "héllo"
print(len(text), "code points")
print([ord(ch) for ch in text])                  # the number behind each character
print(text.encode("utf-8"), len(text.encode("utf-8")), "bytes")
print("é".encode("utf-8"), "|", "€".encode("utf-8"), "|", "A".encode("utf-8"))
print(chr(233), chr(8364), chr(65))              # chr is the inverse of ord
```

```text
5 code points
[104, 233, 108, 108, 111]
b'h\xc3\xa9llo' 6 bytes
b'\xc3\xa9' | b'\xe2\x82\xac' | b'A'
é € A
```

UTF-8 uses 1 byte for plain ASCII letters and more for others (2 for `é`, 3 for `€`, 4 for most emoji). So **`len(text)` is not the byte size**. This matters whenever a limit is expressed in bytes (a database column, an HTTP header, an SAP field) but you counted characters, or vice versa.

### 3.1 One "character" can be several code points

What you see as a single symbol can be more than one code point:

```python
flag = "🇮🇳"                         # a flag is two "regional indicator" code points
thumbs = "👍"
accent_precomposed = "é"            # one code point: U+00E9
accent_combining = "é"        # 'e' followed by a combining acute accent

print(len(flag), len(thumbs), len(accent_precomposed), len(accent_combining))
print(accent_precomposed, accent_combining)           # they look the same on screen...
print(accent_precomposed == accent_combining)          # ...but they are NOT equal
```

```text
2 1 1 2
é é
False
```

Two strings that look identical can compare unequal. The fix is to **normalise** before comparing. NFC composes sequences into the shortest form:

```python
import unicodedata

a = "é"
b = "é"
print(a == b)
print(unicodedata.normalize("NFC", a) == unicodedata.normalize("NFC", b))
print(len(unicodedata.normalize("NFC", b)), len(unicodedata.normalize("NFD", a)))
```

```text
False
True
1 2
```

Python's `len` counts code points, not what a person sees as one letter (technically a "grapheme cluster"). The standard library has no grapheme counter; for truncating text shown to users you would use a dedicated library. The practical rules:

1. Compare user-typed text after `unicodedata.normalize("NFC", ...)`.
2. Do case-insensitive comparison with `casefold()`, not `lower()`:

```python
print("Straße".lower(), "|", "Straße".casefold())
print("STRASSE".lower() == "Straße".lower())
print("STRASSE".casefold() == "Straße".casefold())
```

```text
straße | strasse
False
True
```

3. Know your limits in **bytes or characters** and truncate accordingly. For example, an SAP CHAR field of length 40 counts characters in a Unicode system, but a UTF-8 database column of 40 *bytes* does not.

### 3.2 `isdigit`, `isdecimal`, `isalpha`: Unicode-aware, sometimes surprisingly

```python
tests = ["123", "²", "٣", "12.5", "abc", "ab1", "é", ""]
print(f"{'text':>6} {'isdecimal':>10} {'isdigit':>8} {'isalpha':>8} {'isalnum':>8}")
for t in tests:
    print(f"{t!r:>6} {str(t.isdecimal()):>10} {str(t.isdigit()):>8} {str(t.isalpha()):>8} {str(t.isalnum()):>8}")

try:
    int("²")
except ValueError as error:
    print("int('²') ->", error)
print(int("٣"))                                  # Arabic-Indic digit three
```

```text
  text  isdecimal  isdigit  isalpha  isalnum
 '123'       True     True    False     True
   '²'      False     True    False     True
   '٣'       True     True    False     True
'12.5'      False    False    False    False
 'abc'      False    False     True     True
 'ab1'      False    False    False     True
   'é'      False    False     True     True
    ''      False    False    False    False
int('²') -> invalid literal for int() with base 10: '²'
3
```

`"²".isdigit()` is `True` but `int("²")` fails. When you validate input that you're about to convert with `int()`, use `isdecimal()` (or just try the conversion and catch `ValueError`). Notice also that every `is...` method returns `False` for the empty string.

---

## 4. The everyday toolbox

You should know these by heart. Costs are all O(n) in the length of the string (or of the result).

```python
line = "  Material=000000000000012345 ; Plant=1000 ; Qty=25.5  "

print(repr(line.strip()))                         # trim whitespace on both ends (lstrip / rstrip for one side)
fields = [f.strip() for f in line.split(";")]     # split into a list
print(fields)
key, sep, value = fields[0].partition("=")        # split at the FIRST '=' only, always returns 3 parts
print(key, repr(sep), value)
print(value.lstrip("0"), "|", value.zfill(20), "|", "7".rjust(5, "0"), "|", "x".ljust(4, ".") + "|")
print(line.count(";"), line.find("Plant"), line.find("Nope"), line.startswith("  Mat"), "Qty" in line)
print(",".join(["a", "b", "c"]), "-".join("2026-10-09".split("-")[::-1]))
print("a,b,,c".split(","), "a  b   c".split(), "k=v=w".split("=", 1), "one\ntwo\r\nthree".splitlines())
print("hello world".title(), "Hello".swapcase(), "abc".upper(), "x".center(5, "*"))
print("banana".replace("a", "o"), "banana".replace("a", "o", 2), "banana".rfind("an"), "banana".index("n"))
```

```text
'Material=000000000000012345 ; Plant=1000 ; Qty=25.5'
['Material=000000000000012345', 'Plant=1000', 'Qty=25.5']
Material '=' 000000000000012345
12345 | 00000000000000012345 | 00007 | x...|
2 32 -1 True True
a,b,c 09-10-2026
['a', 'b', '', 'c'] ['a', 'b', 'c'] ['k', 'v=w'] ['one', 'two', 'three']
Hello World hELLO ABC **x**
bonono bonona 3 2
```

Points worth remembering:

- `split()` with **no argument** splits on any run of whitespace and drops empty strings; `split(",")` keeps empty fields (`"a,b,,c"` has four).
- `find` returns `-1` if absent, `index` raises `ValueError`. `in` is the clean test for presence.
- `partition(sep)` is neater than `split(sep, 1)` when you need the separator's presence confirmed.
- `strip("chars")` removes any of the listed characters from the ends, not a prefix string. `"xxabcxx".strip("x")` is `"abc"`; `"www.example.com".strip("w.")` would eat more than you want. Use `removeprefix` / `removesuffix` (Python 3.9+) for exact prefixes:

```python
print("xxabcxx".strip("x"), "|", "www.example.com".strip("w."))
print("www.example.com".removeprefix("www."), "|", "report.csv".removesuffix(".csv"))
```

```text
abc | example.com
example.com | report
```

### 4.1 Translating many characters at once

`str.translate` with a table built by `str.maketrans` replaces or deletes many characters in a single pass:

```python
table = str.maketrans("aeiou", "AEIOU")                     # map each vowel to upper case
print("education".translate(table))
remove_digits = str.maketrans("", "", "0123456789")         # third argument: characters to delete
print("a1b22c333".translate(remove_digits))
```

```text
EdUcAtIOn
abc
```

---

## 5. Character frequency: the building block of many string problems

Many string questions boil down to *"how many of each character?"*. There are two standard tools.

**A fixed-size array of counters.** For lowercase letters there are only 26 possible characters, so use a list of 26 integers indexed by `ord(ch) - ord("a")`. This is O(1) memory (26 is a constant), regardless of the string length:

```python
def letter_counts(text):
    counts = [0] * 26
    for ch in text:
        counts[ord(ch) - ord("a")] += 1       # 'a' -> 0, 'b' -> 1, ...
    return counts


counts = letter_counts("banana")
print({chr(ord("a") + i): c for i, c in enumerate(counts) if c})
```

```text
{'a': 3, 'b': 1, 'n': 2}
```

**A dictionary** (`collections.Counter`), which works for any characters, not just 26 letters:

```python
from collections import Counter

c = Counter("mississippi")
print(c)
print(c.most_common(2), c["s"], c["z"])           # missing keys count as 0
print(sorted(c.items()))
```

```text
Counter({'i': 4, 's': 4, 'p': 2, 'm': 1})
[('i', 4), ('s', 4)] 4 0
[('i', 4), ('m', 1), ('p', 2), ('s', 4)]
```

### 5.1 Are two strings anagrams?

Two words are anagrams if they use the same letters the same number of times. Three solutions with different trade-offs:

```python
from collections import Counter


def anagram_sorted(a, b):                  # O(n log n) time
    return sorted(a) == sorted(b)


def anagram_counter(a, b):                 # O(n) time, O(k) space (k distinct characters)
    return Counter(a) == Counter(b)


def anagram_array(a, b):                   # O(n) time, O(1) space, lowercase letters only
    if len(a) != len(b):
        return False
    counts = [0] * 26
    for x, y in zip(a, b):
        counts[ord(x) - 97] += 1
        counts[ord(y) - 97] -= 1
    return not any(counts)


pairs = [("listen", "silent"), ("triangle", "integral"), ("apple", "pale"), ("rat", "car"), ("", "")]
for a, b in pairs:
    print(f"{a!r:>11} {b!r:>11} {anagram_sorted(a, b)} {anagram_counter(a, b)} {anagram_array(a, b)}")
```

```text
   'listen'    'silent' True True True
 'triangle'  'integral' True True True
    'apple'      'pale' False False False
      'rat'       'car' False False False
         ''          '' True True True
```

### 5.2 First character that appears only once

*Given `"swiss"`, the first non-repeating character is `w`.* Two passes: count, then scan in the original order for the first count of 1:

```python
from collections import Counter


def first_unique(text):
    counts = Counter(text)
    for index, ch in enumerate(text):
        if counts[ch] == 1:
            return index, ch
    return -1, None


for s in ("swiss", "level", "aabb", "z", ""):
    print(repr(s), first_unique(s))
```

```text
'swiss' (1, 'w')
'level' (2, 'v')
'aabb' (-1, None)
'z' (0, 'z')
'' (-1, None)
```

Two passes of O(n) is still O(n). Counting first and then scanning in order is the standard pattern for "first/last item with property X, where X needs a global count".

---

## 6. Palindromes and the "expand around the centre" idea

A palindrome reads the same forwards and backwards. First the simple, careful version:

```python
def is_palindrome(text):
    cleaned = [ch.casefold() for ch in text if ch.isalnum()]      # ignore punctuation, spaces, case
    return cleaned == cleaned[::-1]


for s in ("A man, a plan, a canal: Panama", "race a car", "", "Was it a car or a cat I saw?"):
    print(f"{s!r:<40} {is_palindrome(s)}")
```

```text
'A man, a plan, a canal: Panama'         True
'race a car'                             False
''                                       True
'Was it a car or a cat I saw?'           True
```

That builds a cleaned copy (O(n) space). Lesson D5 shows the same check with two pointers in O(1) space.

### Longest palindromic substring

*Find the longest palindrome inside a string.* Instead of testing all O(n²) substrings (each test is O(n), so O(n³) overall), use the observation that **every palindrome has a centre**, and grows outwards from it while the characters match. There are 2n − 1 centres (n letters, n − 1 gaps between letters, which handle even-length palindromes):

```python
def longest_palindrome(s):
    if not s:
        return ""
    best_start, best_len = 0, 1

    def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return left + 1, right - left - 1          # start and length of the palindrome found

    for centre in range(len(s)):
        for left, right in ((centre, centre), (centre, centre + 1)):   # odd and even centres
            start, length = expand(left, right)
            if length > best_len:
                best_start, best_len = start, length
    return s[best_start:best_start + best_len]


for s in ("babad", "cbbd", "a", "forgeeksskeegfor", "abc", ""):
    print(f"{s!r:<22} -> {longest_palindrome(s)!r}")
```

```text
'babad'                -> 'bab'
'cbbd'                 -> 'bb'
'a'                    -> 'a'
'forgeeksskeegfor'     -> 'geeksskeeg'
'abc'                  -> 'a'
''                     -> ''
```

Time O(n²) in the worst case (a string like `"aaaa…"`), but O(1) extra space and very simple. (`"babad"` has two correct answers, `bab` and `aba`; this version returns the first one it finds. There is an O(n) algorithm, Manacher's, but it is rarely expected.)

---

## 7. Parsing: turning text into structure

### 7.1 Fixed-width records

Older systems, including many SAP interfaces and flat-file extracts, send records where each field has a fixed position instead of a separator. You parse them by slicing at known offsets:

```python
# layout: material (10) | plant (4) | quantity (8, right-aligned) | unit (3)
LAYOUT = [("material", 0, 10), ("plant", 10, 14), ("quantity", 14, 22), ("unit", 22, 25)]


def parse_record(line):
    return {name: line[start:end].strip() for name, start, end in LAYOUT}


#          0         1         2
#          0123456789012345678901234
records = [
    "MAT-0001231000   25.50KG ",
    "MAT-0004562000    3.00PC ",
]
for line in records:
    row = parse_record(line)
    row["quantity"] = float(row["quantity"])
    print(row)
```

```text
{'material': 'MAT-000123', 'plant': '1000', 'quantity': 25.5, 'unit': 'KG'}
{'material': 'MAT-000456', 'plant': '2000', 'quantity': 3.0, 'unit': 'PC'}
```

Slicing is O(field length) per field. Notice that the layout lives in *data* (the `LAYOUT` table), not scattered through the code, so adding a field means adding one row.

### 7.2 Key/value text

```python
def parse_settings(text):
    result = {}
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.split("#", 1)[0].strip()               # drop comments and whitespace
        if not line:
            continue
        key, sep, value = line.partition("=")
        if not sep or not key.strip():
            raise ValueError(f"line {number}: expected key=value, got {raw!r}")
        result[key.strip()] = value.strip()
    return result


config = """
# connection
host = sap-dev.example.com
client=100   # production clients are 200+
language = EN
"""
print(parse_settings(config))
try:
    parse_settings("host=a\nthis is broken")
except ValueError as error:
    print("ValueError:", error)
```

```text
{'host': 'sap-dev.example.com', 'client': '100', 'language': 'EN'}
ValueError: line 2: expected key=value, got 'this is broken'
```

(For real configuration use `pydantic-settings` from Lesson 104, or `configparser`, `json`, `tomllib`. Hand-parsing is the right exercise, not the right tool in production.)

### 7.3 A tiny tokenizer

Expression evaluators, query languages and compilers all begin by splitting text into **tokens**. Here is the idea in a few lines, scanning one character at a time:

```python
def tokenize(expression):
    tokens, i = [], 0
    while i < len(expression):
        ch = expression[i]
        if ch.isspace():
            i += 1
        elif ch.isdigit() or ch == ".":
            start = i
            while i < len(expression) and (expression[i].isdigit() or expression[i] == "."):
                i += 1
            tokens.append(float(expression[start:i]))
        elif ch in "+-*/()":
            tokens.append(ch)
            i += 1
        else:
            raise ValueError(f"unexpected character {ch!r} at position {i}")
    return tokens


print(tokenize("12 + 3.5*(4 - 1)"))
try:
    tokenize("2 $ 3")
except ValueError as error:
    print("ValueError:", error)
```

```text
[12.0, '+', 3.5, '*', '(', 4.0, '-', 1.0, ')']
ValueError: unexpected character '$' at position 2
```

One pass, O(n). You will use this tokenizer again in Lesson D8, where a stack evaluates the expression it produces.

---

## 8. Finding a substring

`needle in haystack` and `haystack.find(needle)` answer "where is this text?". The simplest algorithm tries every starting position and compares character by character. Let's count the comparisons:

```python
def naive_find(haystack, needle):
    comparisons = 0
    for start in range(len(haystack) - len(needle) + 1):
        matched = 0
        while matched < len(needle):
            comparisons += 1
            if haystack[start + matched] != needle[matched]:
                break
            matched += 1
        if matched == len(needle):
            return start, comparisons
    return -1, comparisons


print(naive_find("the quick brown fox", "brown"))
print(naive_find("a" * 20 + "b", "a" * 5 + "b"))           # a nasty case: long partial matches
print(naive_find("a" * 1000, "a" * 500 + "b"))
```

```text
(10, 15)
(15, 96)
(-1, 250500)
```

In the first example the search needed 15 comparisons for a 19-character text: most start positions fail at the first character, so the typical cost is about O(n). In the worst case (long repeated prefixes, as in the third example: 501 start positions × 500 comparisons each = 250,500 comparisons for a 1,000-character text) it approaches **O(n · m)** for text length `n` and pattern length `m`. Python's built-in `in` / `find` uses much smarter algorithms in C, so use them rather than your own loop. The algorithms that avoid re-reading characters (KMP, Rabin–Karp) are covered in Lesson D22.

---

## 9. Classic string problems

Each is short, and each teaches a reusable move.

### 9.1 Reverse the words in a sentence

```python
def reverse_words(sentence):
    return " ".join(reversed(sentence.split()))        # split() also tidies the whitespace


def reverse_each_word(sentence):
    return " ".join(word[::-1] for word in sentence.split())


print(reverse_words("  the sky   is blue "))
print(reverse_each_word("let's take the exam"))
```

```text
blue is sky the
s'tel ekat eht maxe
```

### 9.2 Longest common prefix

*Given `["flower", "flow", "flight"]`, the answer is `"fl"`.* Scan column by column ("vertical scanning") and stop at the first mismatch:

```python
def longest_common_prefix(words):
    if not words:
        return ""
    first = words[0]
    for i, ch in enumerate(first):
        for other in words[1:]:
            if i >= len(other) or other[i] != ch:
                return first[:i]
    return first


for group in (["flower", "flow", "flight"], ["dog", "racecar", "car"], ["same", "same"], ["a"], []):
    print(group, "->", repr(longest_common_prefix(group)))
```

```text
['flower', 'flow', 'flight'] -> 'fl'
['dog', 'racecar', 'car'] -> ''
['same', 'same'] -> 'same'
['a'] -> 'a'
[] -> ''
```

### 9.3 Run-length encoding

Compress `"aaabccdddd"` as `"a3b1c2d4"` and back again. Python's `itertools.groupby` groups *consecutive* equal items:

```python
from itertools import groupby


def rle_encode(text):
    return "".join(f"{ch}{len(list(group))}" for ch, group in groupby(text))


def rle_decode(encoded):
    result, i = [], 0
    while i < len(encoded):
        ch = encoded[i]
        i += 1
        start = i
        while i < len(encoded) and encoded[i].isdigit():
            i += 1
        result.append(ch * int(encoded[start:i]))
    return "".join(result)


for s in ("aaabccdddd", "abc", "", "zzzzzzzzzzzz"):
    encoded = rle_encode(s)
    print(f"{s!r:>16} -> {encoded!r:>12} -> {rle_decode(encoded)!r}")
```

```text
    'aaabccdddd' ->   'a3b1c2d4' -> 'aaabccdddd'
           'abc' ->     'a1b1c1' -> 'abc'
              '' ->           '' -> ''
  'zzzzzzzzzzzz' ->        'z12' -> 'zzzzzzzzzzzz'
```

(Note this encoding breaks if the original text contains digits; a robust version needs an escaping rule. Spotting that edge case is part of the job.)

### 9.4 Is `s` a subsequence of `t`?

A subsequence keeps the order but may skip characters: `"ace"` is a subsequence of `"abcde"`. One pass over `t` with a pointer into `s`:

```python
def is_subsequence(s, t):
    i = 0
    for ch in t:
        if i < len(s) and ch == s[i]:
            i += 1
    return i == len(s)


print(is_subsequence("ace", "abcde"), is_subsequence("aec", "abcde"), is_subsequence("", "abc"), is_subsequence("a", ""))
```

```text
True False True False
```

### 9.5 Roman numerals to integers

A dictionary plus one rule: a smaller value placed before a larger one is *subtracted* (`IV` = 4):

```python
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(s):
    total = 0
    for i, ch in enumerate(s):
        value = ROMAN[ch]
        if i + 1 < len(s) and value < ROMAN[s[i + 1]]:
            total -= value                       # IV, IX, XL, ...
        else:
            total += value
    return total


for numeral in ("III", "IV", "IX", "LVIII", "MCMXCIV"):
    print(numeral, roman_to_int(numeral))
```

```text
III 3
IV 4
IX 9
LVIII 58
MCMXCIV 1994
```

### 9.6 Caesar cipher: shifting characters with `ord` and `chr`

```python
def caesar(text, shift):
    result = []
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(ch)                    # leave spaces and punctuation alone
    return "".join(result)


secret = caesar("Hello, World!", 3)
print(secret, "|", caesar(secret, -3), "|", caesar("xyz", 3))
```

```text
Khoor, Zruog! | Hello, World! | abc
```

The `% 26` makes the alphabet wrap around (`z` + 3 → `c`). This "shift, then wrap with modulo" pattern reappears in circular buffers (Lesson D9) and hash tables (Lesson D4). (A Caesar cipher is a teaching toy, not security.)

---

## 10. When you need a mutable string

Sometimes you really do want to change characters in place. Two options:

```python
# 1. a list of characters: edit, then join
chars = list("hello")
chars[0] = "j"
chars.reverse()
print("".join(chars))

# 2. bytearray: a mutable sequence of bytes (ASCII/UTF-8 data)
data = bytearray(b"hello")
data[0] = ord("J")
data.extend(b" world")
print(data, data.decode("utf-8"))
```

```text
ollej
bytearray(b'Jello world') Jello world
```

A list of characters converts back with one `join`, so the pattern is *convert once, edit freely, convert back once*, which keeps the whole thing O(n) instead of O(n) per edit.

---

## 11. Where this appears in the real world

- **Normalising keys.** SAP stores material numbers as 18-character strings with leading zeros (`"000000000012345678"`), but users type `12345678`. Comparing them without normalising gives "not found" even though the record exists. A single function that strips or pads consistently, used everywhere, removes a whole class of bugs (compare the `.zfill` and `.lstrip("0")` calls in section 4).
- **Fixed-width and delimited files.** Interfaces between systems still exchange flat text; section 7's parsers are the same shape as real ones, including the validation (`ValueError` with a line number) that makes failures debuggable.
- **LLM prompts and tokens.** A prompt is a string, but a model's limit is counted in *tokens*, not characters or bytes. Unicode (section 3) is why `len(prompt)` is only a rough guide. Building prompts with `join` rather than repeated `+=` matters when you assemble thousands of retrieved chunks.
- **Logs.** A log line is a string; finding all lines for one request id is a substring or hash-table lookup over millions of strings, where the cost model of Lesson D1 decides whether the search takes seconds or hours.
- **Security.** Comparing a user-supplied token to a secret with `==` can leak timing information; Lesson 113 used `secrets.compare_digest` for that reason.

---

## ✅ Takeaways

- A `str` is an **immutable sequence of Unicode code points**: O(1) index, O(k) slice, and every "edit" produces a **new** string.
- Building a string with `+=` in a loop is quadratic in the worst case. **Collect pieces and `join`** (or use `io.StringIO`).
- `len` counts code points, not bytes and not visible characters. UTF-8 uses 1–4 bytes per code point. Normalise (`unicodedata.normalize("NFC", ...)`) before comparing user text; use `casefold()` for case-insensitive comparisons.
- Know the toolbox: `split`, `join`, `strip`/`removeprefix`/`removesuffix`, `partition`, `find`/`index`/`in`, `count`, `replace`, `zfill`, `translate`. `split()` with no argument collapses whitespace.
- Character counting: a 26-slot array when the alphabet is fixed (O(1) space), a `Counter`/dict otherwise. It solves anagrams, first-unique, and many more.
- "Expand around the centre" finds the longest palindromic substring in O(n²) time and O(1) space.
- Parse in one pass; keep layouts and rules in data; raise errors that include the position or line number.
- Naive substring search is O(n·m) in the worst case; the built-in `in`/`find` are better. Need to mutate? Use a list of characters or a `bytearray`, then convert back once.

---

## 🎯 Checkpoint D3

**Q1**

```python
# Q1
s = "hello"
t = s.upper()
s.replace("l", "L")
print(s, t, s[1:4], s[::-1], len("naïve".encode("utf-8")))
```

**Q2**

```python
# Q2
print("a,b,,c".split(","), "a,b,,c".split(), " x  y ".split(), "k=v=w".partition("="))
```

**Q3**

```python
# Q3
from collections import Counter

def f(a, b):
    return Counter(a) == Counter(b)

print(f("dusty", "study"), f("aab", "abb"), f("", ""))
```

**Q4**

```python
# Q4
def compress(s):
    out = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append(s[i] + str(j - i))
        i = j
    return "".join(out)

print(compress("aaabbc"), compress("z"), compress(""))
```

**Q5 — explain in words:** A colleague builds a 1-million-line report with `report += line + "\n"` in a loop. What is the problem, how would you fix it, and why does Python being able to optimise it sometimes not make the original code acceptable?

**Q6 — explain in words:** Two strings both display as "café", but `a == b` is `False` and `len(a) != len(b)`. Explain what has happened and how to compare them correctly.

**Q7 — explain in words:** You must check whether two strings of lowercase letters are anagrams. Compare the sorting, `Counter`, and 26-slot-array solutions on time and memory, and say when you would pick each.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
hello HELLO ell olleh 6
```

`s.replace(...)` returns a new string that we threw away, so `s` is still `hello`; `upper()` gave a new string `HELLO` in `t`. `"naïve"` has 5 characters but `ï` takes 2 bytes in UTF-8, so 6 bytes.

**Q2**

```text
['a', 'b', '', 'c'] ['a,b,,c'] ['x', 'y'] ('k', '=', 'v=w')
```

`split(",")` keeps the empty field between the two commas. `split()` with no argument splits on whitespace (so `"a,b,,c"` has none and stays one piece) and ignores leading/trailing/multiple spaces. `partition` splits at the first `=` only and returns `(before, separator, after)`.

**Q3**

```text
True False True
```

`dusty`/`study` use exactly the same letters. `aab` and `abb` have different counts. Two empty strings trivially have equal (empty) counters.

**Q4**

```text
a3b2c1 z1
```

The loop finds each run of equal characters (`i` to `j`) and emits the character and the run length. An empty string has no runs, so the result is empty.

**Q5**

Strings are immutable, so each `+=` can create a brand-new string and copy everything accumulated so far; over a million lines that is on the order of N² character copies in the worst case. Fix: append each line to a list and `"".join(lines)` once at the end (or write to `io.StringIO`, or write straight to a file), which copies every character once: O(N). CPython can sometimes extend a string in place when only one reference to it exists, but that is an implementation detail, absent from other Python implementations and silently lost if anything else references the string; code that is only fast "if the interpreter happens to help" is a latent bug.

**Q6**

One string uses the precomposed character `é` (a single code point), the other uses `e` plus a combining accent (two code points). They render identically but are different sequences of code points, so `==` is `False` and `len` differs. Compare after normalising both to the same form: `unicodedata.normalize("NFC", a) == unicodedata.normalize("NFC", b)` (and use `casefold()` too if case should be ignored).

**Q7**

Sorting both and comparing: O(n log n) time, O(n) extra memory for the sorted copies; shortest to write. `Counter`: O(n) time, O(k) memory for k distinct characters; works for any characters. 26-slot array: O(n) time and O(1) memory (the array size is fixed), but only valid for a known small alphabet such as lowercase `a-z`. Choose `sorted` when the inputs are short or you want the simplest code, `Counter` for general text (Unicode), and the array when the alphabet is fixed and performance or memory matters.

</details>

**Next: Lesson D4 — Hash tables. How a dictionary finds a key in one step, what collisions are, how to build a hash table from scratch, and the patterns that turn O(n²) problems into O(n).**

---

# Lesson D4 — Hash Tables

If you could keep only one data structure in your toolbox, it would be this one. Python's `dict` and `set` are hash tables, and a huge number of problems that look like "O(n²)" at first glance collapse to "O(n)" the moment you ask: *"could I just look this up instead of searching for it?"*

> **Analogy: a cloakroom with numbered hooks.**
> Imagine a cloakroom with 100 hooks. Instead of hanging coats in arrival order (and searching the whole row when someone comes back), the attendant uses a **rule** that turns each person's name into a hook number: say, add up the letters and take the remainder after dividing by 100. To store a coat, compute the hook and hang it there. To retrieve it, compute the *same* hook and go straight to it. No searching.
> Two difficulties follow naturally: **(1)** two different names may give the same hook number (a *collision*) and **(2)** when the cloakroom gets crowded, collisions become frequent, so you need a bigger cloakroom. Everything in this lesson is the answer to those two problems.

---

## 1. The idea in one picture

A hash table stores **key → value** pairs in an array. A **hash function** turns the key into a number, and that number (reduced to a valid position) tells you which slot to use:

```text
key "ada"  --hash-->  1,883,772  --% 8-->  slot 4        slots (an array of 8):
key "bob"  --hash-->  9,120,517  --% 8-->  slot 5          0: .
key "eve"  --hash-->    544,036  --% 8-->  slot 4  <- collision with "ada"
                                                           4: ada -> ...
                                                           5: bob -> ...
```

Reading a key costs: compute the hash (cost depends on the *key's* size, not on the table's), jump to the slot, compare. That is **O(1) on average**, however many items are stored. Compare that with `x in some_list`, which looks at items one by one (Lesson D1).

---

## 2. Hash functions

A **hash function** maps a key to an integer. A good one is:

1. **Deterministic:** the same key always gives the same number (within one run of the program).
2. **Consistent with equality:** if `a == b` then `hash(a) == hash(b)`. (The reverse is *not* required; different keys may share a hash.)
3. **Uniform:** keys spread evenly over the possible numbers, so slots fill evenly.
4. **Fast.**

Python gives every hashable object a `hash()`:

```python
print(hash(42), hash(7), hash(-3))
print(hash(1) == hash(1.0) == hash(True))          # equal values must hash equally
print(hash((1, 2)) == hash((1, 2)), hash((1, 2)) == hash((2, 1)))
print(hash("ada") == hash("ada"))
print(hash(-1))                                     # a famous quirk: -1 is reserved internally as an error code
```

```text
42 7 -3
True
True False
True
-2
```

(Small integers hash to themselves. Strings hash to a number that is **different in every Python process**; see section 6 for why, so we never print one.)

### 2.1 Only immutable things can be keys

If an object could change *after* being stored, its hash would change and you would look in the wrong slot forever. So Python refuses to hash mutable containers:

```python
for candidate in ([1, 2], {"a": 1}, {1, 2}, (1, 2), "text", 3.5, frozenset({1, 2}), (1, [2, 3])):
    try:
        hash(candidate)
        print(f"{candidate!r:<18} hashable")
    except TypeError as error:
        print(f"{candidate!r:<18} {error}")
```

```text
[1, 2]             unhashable type: 'list'
{'a': 1}           unhashable type: 'dict'
{1, 2}             unhashable type: 'set'
(1, 2)             hashable
'text'             hashable
3.5                hashable
frozenset({1, 2})  hashable
(1, [2, 3])        unhashable type: 'list'
```

A `tuple` is hashable **only if everything inside it is hashable**. When you need a list as a key, convert it: `tuple(items)` (order matters) or `frozenset(items)` (order doesn't).

### 2.2 The equality/hash contract for your own classes

If you define `__eq__` on a class, you must define `__hash__` consistently, or the class becomes unhashable (Python sets `__hash__` to `None`). The easiest correct way is a frozen dataclass:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class MaterialKey:
    material: str
    plant: str


stock = {
    MaterialKey("M-100", "1000"): 25,
    MaterialKey("M-100", "2000"): 7,
}
print(stock[MaterialKey("M-100", "2000")])               # a new, equal object finds the entry
print(MaterialKey("M-100", "1000") in stock, MaterialKey("M-999", "1000") in stock)


class Broken:
    def __init__(self, v):
        self.v = v

    def __eq__(self, other):
        return self.v == other.v                          # __eq__ defined, __hash__ not


try:
    {Broken(1): "x"}
except TypeError as error:
    print("TypeError:", error)
```

```text
7
True False
TypeError: unhashable type: 'Broken'
```

Composite keys such as `(material, plant)` are everywhere in SAP data (a table's primary key is often several fields). A tuple or a frozen dataclass models that perfectly.

### Take a moment and predict it

Python treats `1`, `1.0` and `True` as equal with equal hashes. What does this dictionary contain?

```python
d = {1: "int", 1.0: "float", True: "bool"}
print(d, len(d))
```

Take a moment and predict it.

```text
{1: 'bool'} 1
```

All three are the *same key*. The first insertion creates the entry with key `1`; the later ones find that entry (equal key, equal hash) and only replace the **value**. The key object stays the original `1`, but the value is the last one assigned. This surprises people who mix numeric types or booleans in keys.

---

## 3. From a hash to a slot, and collisions

The hash can be any integer (huge, even negative), but the table has only `m` slots. The simplest way to pick one is the remainder: `slot = hash(key) % m`. Python's `%` gives a non-negative result for a positive `m`, so negative hashes are fine.

```python
m = 8
for key in (10, 18, 26, 3, 11, -5):
    print(f"key {key:>3}: hash {hash(key):>3} -> slot {hash(key) % m}")
```

```text
key  10: hash  10 -> slot 2
key  18: hash  18 -> slot 2
key  26: hash  26 -> slot 2
key   3: hash   3 -> slot 3
key  11: hash  11 -> slot 3
key  -5: hash  -5 -> slot 3
```

Keys 10, 18 and 26 all land in slot 2. That is a **collision**, and by the *pigeonhole principle* collisions are unavoidable: with more possible keys than slots, some keys must share. You cannot prevent collisions; you can only decide **what to do when they happen**. There are two classical answers.

---

## 4. Collision strategy 1: separate chaining

Each slot holds a small list (a "bucket") of every pair that landed there. To look up a key, jump to its bucket and scan the (hopefully tiny) list.

```text
slot 0: []
slot 1: []
slot 2: [(10,'a')] -> [(18,'b')] -> [(26,'c')]      <- three keys share slot 2
slot 3: [(3,'d')] -> [(11,'e')]
...
```

Let's build it. We count `probes` (key comparisons) so we can *see* the cost.

```python
class ChainedHashTable:
    def __init__(self, capacity=4, max_load=0.75):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0
        self._max_load = max_load
        self.probes = 0                       # how many keys we compared (for demonstration)
        self.resizes = 0

    def __len__(self):
        return self._size

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            self.probes += 1
            if k == key:                      # key already present: replace the value
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / len(self._buckets) > self._max_load:
            self._resize(2 * len(self._buckets))

    def get(self, key, default=None):
        for k, v in self._bucket(key):
            self.probes += 1
            if k == key:
                return v
        return default

    def delete(self, key):
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            self.probes += 1
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def __contains__(self, key):
        sentinel = object()
        return self.get(key, sentinel) is not sentinel

    def _resize(self, new_capacity):
        old_items = [pair for bucket in self._buckets for pair in bucket]
        self._buckets = [[] for _ in range(new_capacity)]     # a bigger cloakroom
        for k, v in old_items:                                # every key is re-hashed into the new table
            self._buckets[hash(k) % new_capacity].append((k, v))
        self.resizes += 1

    def load_factor(self):
        return self._size / len(self._buckets)

    def longest_chain(self):
        return max(len(b) for b in self._buckets)


table = ChainedHashTable(capacity=8, max_load=10)        # a huge max_load: never resize (yet)
for key, value in [(10, "a"), (18, "b"), (26, "c"), (3, "d"), (11, "e")]:
    table.put(key, value)
for i, bucket in enumerate(table._buckets):
    print(i, bucket)
print("get(18) =", table.get(18), "| get(99) =", table.get(99), "| 26 in table:", 26 in table)
print("delete(18):", table.delete(18), "| delete(18) again:", table.delete(18), "| size:", len(table))
```

```text
0 []
1 []
2 [(10, 'a'), (18, 'b'), (26, 'c')]
3 [(3, 'd'), (11, 'e')]
4 []
5 []
6 []
7 []
get(18) = b | get(99) = None | 26 in table: True
delete(18): True | delete(18) again: False | size: 4
```

### 4.1 Why resizing matters: the load factor

The **load factor** is `items / slots`. With chaining, the average chain length *is* the load factor. If the table never grows, a million items in 8 slots gives chains of about 125,000, and a "hash table" becomes eight slow lists. Resizing (doubling when the load factor passes a threshold, typically around 0.7 to 1) keeps chains short. Compare a table that grows with one that doesn't:

```python
def build(n, max_load):
    t = ChainedHashTable(capacity=8, max_load=max_load)
    for k in range(n):
        t.put(k * 7, k)
    t.probes = 0
    for k in range(n):                       # now look up every key once
        t.get(k * 7)
    return t


# (the class from above, repeated so this example runs on its own)
class ChainedHashTable:
    def __init__(self, capacity=4, max_load=0.75):
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0
        self._max_load = max_load
        self.probes = 0
        self.resizes = 0

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            self.probes += 1
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size / len(self._buckets) > self._max_load:
            self._resize(2 * len(self._buckets))

    def get(self, key, default=None):
        for k, v in self._bucket(key):
            self.probes += 1
            if k == key:
                return v
        return default

    def _resize(self, new_capacity):
        old_items = [pair for bucket in self._buckets for pair in bucket]
        self._buckets = [[] for _ in range(new_capacity)]
        for k, v in old_items:
            self._buckets[hash(k) % new_capacity].append((k, v))
        self.resizes += 1

    def longest_chain(self):
        return max(len(b) for b in self._buckets)


n = 2000
growing = build(n, max_load=0.75)
fixed = build(n, max_load=10**9)                       # never resizes: stays at 8 slots
print(f"{'':<10} {'slots':>6} {'resizes':>8} {'longest chain':>14} {'probes for 2000 lookups':>24}")
print(f"{'growing':<10} {len(growing._buckets):>6} {growing.resizes:>8} {growing.longest_chain():>14} {growing.probes:>24}")
print(f"{'fixed':<10} {len(fixed._buckets):>6} {fixed.resizes:>8} {fixed.longest_chain():>14} {fixed.probes:>24}")
```

```text
            slots  resizes  longest chain  probes for 2000 lookups
growing      4096        9              1                     2000
fixed           8        0            250                   251000
```

The table that grows keeps its chains tiny (the longest has a single entry) and needs exactly one probe per lookup. The fixed one has 2,000 keys squeezed into 8 buckets, so every bucket holds about 250 entries and an average lookup scans about 125 of them (251,000 probes for 2,000 lookups): effectively a list search. Resizing costs O(n) when it happens (every key is re-hashed, because its slot depends on the table size), but, exactly like the dynamic array of Lesson D2, doubling makes it **amortized O(1) per insert**.

---

## 5. Collision strategy 2: open addressing

Instead of chains, keep **one pair per slot**. If the slot you want is taken, **probe** for another one by following a fixed rule. The simplest rule, *linear probing*, tries the next slot, then the next, wrapping around:

```text
insert 10 -> slot 2        insert 18 -> slot 2 taken -> slot 3        insert 26 -> slots 2,3 taken -> slot 4

slot:   0    1    2    3    4    5    6    7
        .    .   10   18   26    .    .    .
```

Lookup follows the same path: start at the key's home slot and keep going until you find the key or hit an **empty** slot (which proves the key is absent).

### 5.1 The deletion problem and tombstones

What if we delete 18? If we simply empty slot 3, the lookup for 26 starts at slot 2, sees 10, moves on to slot 3, finds it **empty**, and wrongly concludes "26 is not here". The probe chain has been broken. The fix is a **tombstone**: mark the slot "deleted" (not empty), so searches continue past it. Let's build the table and see both behaviours:

```python
_EMPTY = object()
_DELETED = object()                              # the tombstone


class LinearProbingTable:
    def __init__(self, capacity=8, use_tombstones=True):
        self._slots = [_EMPTY] * capacity
        self._use_tombstones = use_tombstones
        self._size = 0

    def _find(self, key):
        """Return the slot index holding key, or None. Stops at the first truly empty slot."""
        m = len(self._slots)
        index = hash(key) % m
        for _ in range(m):
            slot = self._slots[index]
            if slot is _EMPTY:
                return None
            if slot is not _DELETED and slot[0] == key:
                return index
            index = (index + 1) % m                # next slot, wrapping around
        return None

    def put(self, key, value):
        found = self._find(key)
        if found is not None:
            self._slots[found] = (key, value)
            return
        m = len(self._slots)
        index = hash(key) % m
        while self._slots[index] is not _EMPTY and self._slots[index] is not _DELETED:
            index = (index + 1) % m
        self._slots[index] = (key, value)
        self._size += 1

    def get(self, key, default=None):
        found = self._find(key)
        return default if found is None else self._slots[found][1]

    def delete(self, key):
        found = self._find(key)
        if found is None:
            return False
        self._slots[found] = _DELETED if self._use_tombstones else _EMPTY
        self._size -= 1
        return True

    def layout(self):
        names = {_EMPTY: ".", _DELETED: "X"}
        return [names[s] if s is _EMPTY or s is _DELETED else s[0] for s in self._slots]


for use_tombstones in (False, True):
    t = LinearProbingTable(capacity=8, use_tombstones=use_tombstones)
    for key in (10, 18, 26):                     # all three want slot 2
        t.put(key, str(key))
    print("layout          :", t.layout())
    t.delete(18)
    print(f"tombstones={use_tombstones!s:<5} after delete(18):", t.layout(), "-> get(26) =", t.get(26))
```

```text
layout          : ['.', '.', 10, 18, 26, '.', '.', '.']
tombstones=False after delete(18): ['.', '.', 10, '.', 26, '.', '.', '.'] -> get(26) = None
layout          : ['.', '.', 10, 18, 26, '.', '.', '.']
tombstones=True  after delete(18): ['.', '.', 10, 'X', 26, '.', '.', '.'] -> get(26) = 26
```

Without a tombstone, `get(26)` returns `None` even though 26 is in the table: a nasty bug that only appears after a deletion. With the tombstone (`X`), the search skips over the deleted slot and finds 26. Tombstones are reused by later inserts and cleaned up when the table is rebuilt during a resize.

### 5.2 Clustering

Linear probing has a weakness: filled slots form long **clusters**, and a new key hashing anywhere into a cluster has to walk to its end (which makes the cluster longer still). Better probe sequences, such as pseudo-random jumps, reduce this. **CPython's `dict` uses open addressing with a pseudo-random probe sequence** derived from the hash, together with a compact layout. At a high level (details vary between versions):

```text
 indices (a small sparse array)                 entries (dense, in insertion order)
 +----+----+----+----+----+----+----+----+      +----------------------+
 | -  | 1  | -  | 0  | -  | 2  | -  | -  |      | 0: hash, "ada", 36   |
 +----+----+----+----+----+----+----+----+      | 1: hash, "bob", 41   |
   ^ the hash picks a position here;             | 2: hash, "eve", 29   |
     the number found there says                 +----------------------+
     WHICH ENTRY to look at
```

The sparse `indices` array is the hash table proper; the dense `entries` array stores the actual keys and values in the order they were added. That is why dictionaries are **iteration-ordered by insertion** (guaranteed since Python 3.7) and why they use less memory than the older design.

---

## 6. Cost: average O(1), worst case O(n), and why it matters

With a good hash function and a table that keeps its load factor bounded, each of `put`, `get` and `delete` takes **O(1) on average**. But "average" depends on the hash function spreading keys out. If many keys share a hash, every one collides with the others, and the table degrades into a list. We can *make* that happen with a key class whose hash is a constant, and count the equality checks:

```python
class Key:
    comparisons = 0

    def __init__(self, value, bad_hash):
        self.value = value
        self.bad_hash = bad_hash

    def __hash__(self):
        return 1 if self.bad_hash else hash(self.value)

    def __eq__(self, other):
        Key.comparisons += 1
        return self.value == other.value


def comparisons_to_insert(n, bad_hash):
    Key.comparisons = 0
    d = {}
    for i in range(n):
        d[Key(i, bad_hash)] = i
    return Key.comparisons


print(f"{'n':>6} {'good hash':>10} {'constant hash':>14}")
for n in (100, 200, 400, 800):
    print(f"{n:>6} {comparisons_to_insert(n, False):>10} {comparisons_to_insert(n, True):>14}")
```

```text
     n  good hash  constant hash
   100          0           4950
   200          0          19900
   400          0          79800
   800          0         319600
```

With a good hash the number of comparisons stays at 0 (distinct hashes, so no key ever needs to be compared with another). With a constant hash the count roughly **quadruples when `n` doubles**: n inserts cost O(n²) in total, since every insert has to be compared against the keys already stored. This is the worst case, and it is why people say "dict lookup is O(1) on average, O(n) worst case".

> **Hash flooding.** An attacker who knows your hash function can send you thousands of keys that all collide (for example, specially crafted form field names or JSON keys) and turn your O(1) lookups into O(n), exhausting the CPU of a web service. To stop this, Python **randomises the hash of strings and bytes per process** (using a keyed hash, SipHash). That is why `hash("ada")` differs every time you start Python and why you must never store string hashes or rely on their values. Integers are not randomised.

Now we know the whole price list:

| Operation | Average | Worst case | Notes |
|-----------|:-------:|:----------:|-------|
| `d[k]`, `k in d`, `d[k] = v`, `del d[k]` | O(1) | O(n) | needs a good hash |
| insert when a resize happens | O(n) once | | amortized O(1) |
| iterate keys/values/items | O(n) | O(n) | in insertion order |
| `len(d)` | O(1) | O(1) | |
| hashing the key itself | O(size of key) | | hashing a 1 MB string is not free |
| set operations `a & b` | O(min(len a, len b)) | | iterate the smaller, look up in the larger |
| `a | b`, `a - b`, `a ^ b` | O(len a + len b) | | |

---

## 7. Python's `dict` and `set` in practice

### 7.1 The essential dict operations

```python
stock = {"M-100": 25, "M-200": 0}

stock["M-300"] = 12                          # insert
stock["M-100"] += 5                          # update
print(stock.get("M-999"), stock.get("M-999", -1))      # safe lookup with a default
try:
    stock["M-999"]
except KeyError as error:
    print("KeyError:", error)

print(stock.pop("M-200"), stock.pop("M-200", "already gone"))
print(list(stock), list(stock.values()), list(stock.items()))
print(stock | {"M-400": 1}, stock)           # | merges into a NEW dict (Python 3.9+)
stock.update({"M-300": 99, "M-500": 5})      # update merges in place; later values win
print(stock)
print({k: v * 2 for k, v in stock.items()})  # dict comprehension
```

```text
None -1
KeyError: 'M-999'
0 already gone
['M-100', 'M-300'] [30, 12] [('M-100', 30), ('M-300', 12)]
{'M-100': 30, 'M-300': 12, 'M-400': 1} {'M-100': 30, 'M-300': 12}
{'M-100': 30, 'M-300': 99, 'M-500': 5}
{'M-100': 60, 'M-300': 198, 'M-500': 10}
```

### 7.2 Counting and grouping without `if key in d`

Two patterns appear constantly: **count occurrences** and **group items by key**. The naive version tests whether the key exists first; Python offers cleaner tools:

```python
from collections import Counter, defaultdict

words = ["apple", "bob", "cat", "apple", "bob", "apple"]

counts_plain = {}
for w in words:
    if w in counts_plain:
        counts_plain[w] += 1
    else:
        counts_plain[w] = 1

counts_get = {}
for w in words:
    counts_get[w] = counts_get.get(w, 0) + 1

print(counts_plain == counts_get == dict(Counter(words)))

by_first_letter = defaultdict(list)          # missing key -> a new empty list, automatically
for w in ["apple", "avocado", "bob", "banana", "cat"]:
    by_first_letter[w[0]].append(w)
print(dict(by_first_letter))

groups = {}
for w in ["apple", "avocado", "bob"]:
    groups.setdefault(w[0], []).append(w)    # the same idea without importing defaultdict
print(groups)
```

```text
True
{'a': ['apple', 'avocado'], 'b': ['bob', 'banana'], 'c': ['cat']}
{'a': ['apple', 'avocado'], 'b': ['bob']}
```

### 7.3 Traps with dictionaries

```python
# 1. Changing a dict's size while iterating over it
d = {"a": 1, "b": 2, "c": 3}
try:
    for key in d:
        if d[key] == 2:
            del d[key]
except RuntimeError as error:
    print("RuntimeError:", error)
for key in list(d):                           # iterate over a COPY of the keys instead
    if d[key] == 2:
        del d[key]
print(d)

# 2. dict.fromkeys shares ONE value object across all keys
shared = dict.fromkeys(["x", "y"], [])
shared["x"].append(1)
print(shared)
separate = {k: [] for k in ["x", "y"]}
separate["x"].append(1)
print(separate)

# 3. defaultdict creates entries when you merely LOOK
from collections import defaultdict
dd = defaultdict(int)
_ = dd["ghost"]
print(dict(dd))

# 4. NaN is not equal to itself, so lookups depend on object identity
nan = float("nan")
holder = {nan: "found"}
print(nan in holder, float("nan") in holder)
```

```text
RuntimeError: dictionary changed size during iteration
{'a': 1, 'c': 3}
{'x': [1], 'y': [1]}
{'x': [1], 'y': []}
{'ghost': 0}
True False
```

### 7.4 Sets: a hash table with keys only

A `set` stores unique items with O(1) average membership tests. It also gives you the mathematics of sets in one operator each:

```python
a = {1, 2, 3, 4}
b = {3, 4, 5}
print(a | b, a & b, a - b, a ^ b)                 # union, intersection, difference, symmetric difference
print(a <= {1, 2, 3, 4, 5}, a.isdisjoint({9}), 3 in a)

ids = [5, 3, 5, 1, 3, 2]
print(set(ids))                                   # order is NOT guaranteed for sets
print(list(dict.fromkeys(ids)))                   # remove duplicates AND keep first-seen order
print(sorted(set(ids)))                           # unique and sorted
```

```text
{1, 2, 3, 4, 5} {3, 4} {1, 2} {1, 2, 5}
True True True
{1, 2, 3, 5}
[5, 3, 1, 2]
[1, 2, 3, 5]
```

`set(ids)` loses the order; `dict.fromkeys(ids)` (a dict preserves insertion order) is the idiom for *ordered de-duplication*.

---

## 8. The patterns: turning searches into lookups

Almost every hash-table interview problem is one of these moves.

### 8.1 Two Sum: store what you've seen, look up the complement

*Given a list of numbers and a target, return the indices of two numbers that add up to the target.* The brute force checks all pairs: O(n²). Instead, for each number `x`, ask "have I already seen `target - x`?", which is a dictionary lookup:

```python
def two_sum_slow(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]
    return None


def two_sum(nums, target):
    seen = {}                                   # value -> index where we saw it
    for i, x in enumerate(nums):
        complement = target - x
        if complement in seen:
            return [seen[complement], i]
        seen[x] = i                             # add AFTER checking, so an item can't pair with itself
    return None


nums = [2, 7, 11, 15]
print(two_sum_slow(nums, 9), two_sum(nums, 9))
print(two_sum([3, 2, 4], 6), two_sum([3, 3], 6), two_sum([1, 2], 10))
```

```text
[0, 1] [0, 1]
[1, 2] [0, 1] None
```

One pass, O(n) time, O(n) space. The pattern, **"remember what you've seen in a dict, and look up what you need"**, solves a whole family of problems.

### 8.2 Group anagrams: choose the right key

*Group words that are anagrams of each other.* The art is picking a **key that is identical for all members of a group**. For anagrams, the sorted letters work (`"eat"`, `"tea"`, `"ate"` all become `"aet"`):

```python
from collections import defaultdict


def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)       # key: the word's letters, sorted
    return list(groups.values())


def group_anagrams_counts(words):                        # O(n * k) instead of O(n * k log k): count letters
    groups = defaultdict(list)
    for word in words:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - 97] += 1
        groups[tuple(counts)].append(word)               # a tuple of counts is hashable; a list is not
    return list(groups.values())


words = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(group_anagrams(words))
print(group_anagrams_counts(words))
```

```text
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```

### 8.3 Longest consecutive sequence in O(n)

*Given an unsorted list, find the length of the longest run of consecutive integers (`[100, 4, 200, 1, 3, 2]` → `1, 2, 3, 4` → 4).* Sorting gives O(n log n). With a set we can do O(n): only start counting from numbers that begin a run (those with no `x - 1` in the set), then walk upwards:

```python
def longest_consecutive(nums):
    present = set(nums)
    best = 0
    for x in present:
        if x - 1 not in present:               # x is the START of a run
            length = 1
            while x + length in present:
                length += 1
            best = max(best, length)
    return best


print(longest_consecutive([100, 4, 200, 1, 3, 2]))
print(longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))
print(longest_consecutive([]), longest_consecutive([5]), longest_consecutive([1, 1, 1]))
```

```text
4
9
0 1 1
```

It looks like a loop inside a loop, but each number is *walked over* only by the one run it belongs to (we skip every non-start number immediately), so the total work is O(n). Always look at *how many times each item is touched in total*, not just at the nesting.

### 8.4 Duplicates within a distance `k`

*Is there a pair of equal values at most `k` positions apart?* Keep a dict of each value's most recent index:

```python
def contains_nearby_duplicate(nums, k):
    last_seen = {}
    for i, x in enumerate(nums):
        if x in last_seen and i - last_seen[x] <= k:
            return True
        last_seen[x] = i                         # always remember the LATEST position
    return False


print(contains_nearby_duplicate([1, 2, 3, 1], 3), contains_nearby_duplicate([1, 2, 3, 1], 2))
print(contains_nearby_duplicate([1, 0, 1, 1], 1), contains_nearby_duplicate([], 5))
```

```text
True False
True False
```

### 8.5 One-to-one mappings (isomorphic strings)

*Can the letters of `s` be replaced consistently to get `t`?* (`"egg"` → `"add"` yes; `"foo"` → `"bar"` no; `"badc"` → `"baba"` no, because two different letters would map to the same one.) You need two dictionaries so the mapping is a **bijection**:

```python
def isomorphic(s, t):
    if len(s) != len(t):
        return False
    s_to_t, t_to_s = {}, {}
    for a, b in zip(s, t):
        if s_to_t.setdefault(a, b) != b or t_to_s.setdefault(b, a) != a:
            return False
    return True


print(isomorphic("egg", "add"), isomorphic("foo", "bar"), isomorphic("badc", "baba"), isomorphic("paper", "title"))
```

```text
True False False True
```

### 8.6 A hash join: matching two tables

This is exactly how a database joins two tables, and how you should combine two lists of records. Suppose you have 2,000 stock rows and 500 material-master rows, and you want each stock row enriched with the material description. The nested-loop approach compares every pair; the hash join builds a dictionary on one side and looks up from the other:

```python
materials = [{"id": f"M{i:04}", "description": f"Part {i}"} for i in range(500)]
stock_rows = [{"material": f"M{i % 500:04}", "qty": i} for i in range(2000)]


def join_nested(stock_rows, materials):
    comparisons, result = 0, []
    for row in stock_rows:
        for material in materials:
            comparisons += 1
            if material["id"] == row["material"]:
                result.append({**row, "description": material["description"]})
                break
    return result, comparisons


def join_hash(stock_rows, materials):
    lookups = 0
    by_id = {m["id"]: m for m in materials}               # build once: O(len(materials))
    result = []
    for row in stock_rows:
        lookups += 1
        result.append({**row, "description": by_id[row["material"]]["description"]})
    return result, lookups + len(materials)


slow, slow_cost = join_nested(stock_rows, materials)
fast, fast_cost = join_hash(stock_rows, materials)
print(slow == fast, slow[1234])
print(f"nested loops: {slow_cost} comparisons | hash join: {fast_cost} operations")
```

```text
True {'material': 'M0234', 'qty': 1234, 'description': 'Part 234'}
nested loops: 501000 comparisons | hash join: 2500 operations
```

Same result, roughly **200 times fewer operations**, and the gap widens as the tables grow: O(n · m) versus O(n + m). The principle: **build an index once, then probe it**.

### 8.7 Memoisation: a dict as a cache

A function that is slow to compute and called repeatedly with the same inputs can remember its answers in a dictionary (Lesson D11 develops this fully; `functools.lru_cache` does it for you):

```python
calls = 0


def slow_square(n):
    global calls
    calls += 1
    return n * n


cache = {}


def cached_square(n):
    if n not in cache:
        cache[n] = slow_square(n)
    return cache[n]


for n in [4, 5, 4, 4, 5, 6]:
    cached_square(n)
print("calls to the slow function:", calls, "| cache:", cache)
```

```text
calls to the slow function: 3 | cache: {4: 16, 5: 25, 6: 36}
```

---

## 9. Hash table or something else?

| You need... | Choose | Why |
|-------------|--------|-----|
| exact lookup by key, fast | hash table (`dict`, `set`) | O(1) average |
| keys in **sorted order**, or "the next larger key", or a **range** of keys | sorted list + `bisect`, or a balanced tree (Lessons D12, D15) | hashing destroys order |
| the smallest/largest item repeatedly | heap (Lesson D16) | O(log n) for exactly that need |
| a small number of items (a handful) | a plain list or tuple | no hashing overhead, simpler |
| keys that can't be hashed (lists, dicts) | convert (`tuple`, `frozenset`) | hashing requires immutability |

Hash tables are fast but unordered *by value* (a dict remembers insertion order, not key order), cost extra memory (the table must stay partly empty), and make no promises about range queries.

---

## 10. Where this appears in the real world

- **Python itself.** Variable names in a module, attributes of an object (`obj.__dict__`), keyword arguments, and class namespaces are all dictionaries. `globals()` and `locals()` return them.
- **Databases.** An index is a lookup structure; a *hash index* is exactly this lesson, and a *hash join* is section 8.6. (B-tree indexes, which also support ranges and ordering, are the tree structures of Lessons D14 and D15.)
- **SAP.** Hashed internal tables in ABAP (`TYPE HASHED TABLE ... WITH UNIQUE KEY`) give O(1) reads by the full key, whereas a standard table read by a non-key field is a linear scan. Choosing the table type is choosing the data structure. Composite primary keys (`MATNR` + `WERKS`) map directly onto tuple keys.
- **Web services.** TaskDesk's idempotency store (Challenge 8) is a dict keyed by `(user_id, key)`; the login rate limiter keys a deque by client and username; the job manager keys jobs by id. Caches (Redis, `lru_cache`, a CDN) are hash tables with an eviction policy.
- **Agentic AI.** A "registry of tools" is a dict from tool name to function; deduplicating retrieved document chunks is a set of their ids; a conversation memory keyed by session id is a dict of lists.

---

## ✅ Takeaways

- A hash table stores key→value pairs in an array. A **hash function** turns the key into a number, `hash % size` picks the **slot**, and lookups jump straight there: **O(1) on average**.
- Equal keys must have equal hashes. Only **immutable** (hashable) objects can be keys: `int`, `str`, `tuple` of hashables, `frozenset`, frozen dataclasses. Lists, dicts and sets are not hashable.
- **Collisions are unavoidable.** *Chaining* keeps a list per slot. *Open addressing* probes for another slot; deleting needs **tombstones** or lookups break. CPython's `dict` uses open addressing with a compact, insertion-ordered layout.
- Keep the **load factor** low by **resizing** (doubling and re-hashing): this makes inserts amortized O(1). A table that never grows degrades to a list.
- Worst case is O(n) when many keys collide. Python randomises string hashes per process to defeat hash-flooding attacks, so never depend on `hash("text")` values.
- Know the toolbox: `get`, `setdefault`, `defaultdict`, `Counter`, `dict.fromkeys`, `|` merge, set operators. Beware mutating a dict while iterating, `fromkeys` sharing one list, and `defaultdict` creating keys on read.
- The core patterns: **count/group by key**, **remember what you've seen and look up the complement** (Two Sum), **design a canonical key** (anagram groups), **a set for O(1) membership** (longest consecutive run), **build an index once and probe it** (hash join), **dict as cache** (memoisation).
- Use something else when you need **order, ranges, or min/max**: sorted arrays with `bisect`, trees, heaps.

---

## 🎯 Checkpoint D4

**Q1**

```python
# Q1
d = {}
d[(1, 2)] = "a"
d[(2, 1)] = "b"
d[1] = "c"
d[1.0] = "d"
d[True] = "e"
print(len(d), d[(1, 2)], d[1])
```

**Q2**

```python
# Q2
def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i

print(two_sum([3, 3], 6), two_sum([1, 5, 3, 7], 10), two_sum([4, 1], 9))
```

**Q3**

```python
# Q3
from collections import Counter

c = Counter("abracadabra")
print(c.most_common(2), c["z"], len(c), sum(c.values()))
```

**Q4**

```python
# Q4
data = dict.fromkeys(["a", "b", "c"], [])
data["a"].append(1)
fixed = {k: [] for k in ["a", "b", "c"]}
fixed["a"].append(1)
print(data["b"], fixed["b"], data["a"] is data["c"])
```

**Q5 — explain in words:** Why is `x in some_set` O(1) on average but `x in some_list` O(n)? What assumption does the O(1) claim depend on, and what happens when it fails?

**Q6 — explain in words:** In an open-addressing table with linear probing, why can't you delete a key by simply marking its slot empty? What do real implementations do instead?

**Q7 — explain in words:** You have two lists, one with 50,000 order lines and one with 20,000 customers, and you must attach each customer's name to every order line. Describe the O(n · m) approach and the O(n + m) approach, and the memory the second one needs.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
3 a e
```

`(1, 2)` and `(2, 1)` are different tuples, so they are two keys, and `1`, `1.0` and `True` are all the same key (equal values, equal hashes). So there are three keys: `(1,2)`, `(2,1)` and `1`, and the value stored under `1` is the last one assigned, `"e"`.

**Q2**

```text
[0, 1] [2, 3] None
```

For `[3, 3]` the first 3 is stored; at the second 3 the complement 3 is found: indices 0 and 1. For `[1, 5, 3, 7]` with target 10 the pair is 3 and 7 (indices 2 and 3). For `[4, 1]` and 9 there is no pair, so the function falls off the end and returns `None`.

**Q3**

```text
[('a', 5), ('b', 2)] 0 5 11
```

`abracadabra` has a×5, b×2, r×2, c×1, d×1: five distinct letters, 11 characters in total. `most_common(2)` lists `a` first, then the first of the count-2 letters (`b`, because ties keep first-seen order). Looking up a missing key in a `Counter` gives 0 without inserting it.

**Q4**

```text
[1] [] True
```

`dict.fromkeys(keys, [])` uses the *same* list object for every key, so appending through `"a"` shows up under `"b"` and `"c"` too, and `data["a"] is data["c"]` is `True`. The dict comprehension creates a new list per key.

**Q5**

A set computes the key's hash, jumps to the corresponding slot, and compares only the few keys that landed there, a constant amount of work whatever the size of the set. A list has no way to know where a value is, so it must compare against the items one by one. The O(1) claim assumes the hash function spreads keys evenly and the table is kept at a bounded load factor. If many keys collide (a bad hash function, an attack that crafts colliding keys, or a table that never resizes), the chains/probe sequences grow and lookups degrade towards O(n).

**Q6**

Lookups follow the probe sequence from the key's home slot and stop at the first *empty* slot, treating it as proof that the key is absent. If you empty the slot of a deleted key, you can cut the chain that other keys were placed along, so a search for one of them stops too early at the new hole and wrongly reports "not found". Real implementations put a **tombstone** (a "deleted" marker) in the slot: searches continue past it, inserts may reuse it, and the table cleans out tombstones when it is rebuilt during a resize.

**Q7**

O(n · m): for each of the 50,000 order lines scan the 20,000 customers for the matching id, up to 1 billion comparisons. O(n + m): build a dictionary `customer_id → name` once (20,000 inserts), then look up each order line's customer id (50,000 O(1) lookups), about 70,000 operations. The price is memory for the dictionary of 20,000 customers (O(m) extra space); build it on the smaller side.

</details>

**Next: Lesson D5 — Two pointers. Using two indices that move through an array together to replace nested loops, one of the most reusable ideas in the whole phase.**

---

# Lesson D5 — Two Pointers

Up to now, whenever a problem asked about *pairs* of elements, our first idea was two nested loops: O(n²). This lesson introduces the first big **pattern**: instead of one index sweeping through the array while another restarts for every item, use **two indices that move together**. Each one only ever moves forward (or inward), so the whole job takes a single pass, O(n).

> **Analogy: two people searching a sorted guest list.**
> You must find two guests whose table numbers add up to 100. The list is sorted by table number. One person stands at the top of the list, one at the bottom. If the two numbers add up to *less* than 100, the person at the top needs a bigger number, so they step down the list. If the sum is *more* than 100, the person at the bottom needs a smaller number, so they step up. Neither ever steps backwards, and together they cross the list only once.
> The whole technique is that one sentence: *each step lets you rule out a whole group of possibilities, not just one.*

---

## 1. The three shapes of two pointers

| Shape | Pointers start | They move | Typical problems |
|-------|----------------|-----------|------------------|
| **Opposite ends** (converging) | one at each end | towards each other | pair with a given sum in a sorted array, palindromes, container with most water |
| **Same direction** (read/write, slow/fast) | both at the start | forward, at different speeds or under different conditions | remove duplicates in place, move zeroes, partition, detect cycles |
| **Two sequences** (merge style) | one at the start of each array | each advances when its element is consumed | merge sorted arrays, intersection, reconciliation |

We take them in turn. Everything is verified by running it, and at the end of the lesson we add a powerful safety net: testing a clever algorithm against a simple brute-force one on random data.

---

## 2. Shape 1: opposite ends

### 2.1 Pair with a given sum in a sorted array

*Given a **sorted** list and a target, find two positions whose values sum to the target.*

The brute force tries all pairs: O(n²). With two pointers, `left` starts at the smallest value and `right` at the largest:

- `nums[left] + nums[right] == target` → found.
- The sum is **too small** → the only way to increase it is a larger left value, so `left += 1`. (Pairing the current `left` with any *smaller* `right` would be even smaller, so this `left` can never be part of an answer; we can discard it for good.)
- The sum is **too big** → `right -= 1`, for the mirror-image reason.

```python
def pair_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return None


nums = [1, 3, 4, 6, 8, 11, 15]
print(pair_sum_sorted(nums, 14))                  # 3 + 11
print(pair_sum_sorted(nums, 100))
print(pair_sum_sorted([5], 10), pair_sum_sorted([], 10))
print(pair_sum_sorted([2, 2], 4))
```

```text
(1, 5)
None
None None
(0, 1)
```

`left < right` (strict) is deliberate: an element must not pair with itself. Each loop iteration moves one pointer by one, and the pointers can move at most n − 1 times in total, so the cost is **O(n) time, O(1) space**.

Let's count the work against the brute force, in the worst case (no pair exists):

```python
def brute_pairs_examined(nums, target):
    examined = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            examined += 1
            if nums[i] + nums[j] == target:
                return examined
    return examined


def two_pointer_steps(nums, target):
    steps, left, right = 0, 0, len(nums) - 1
    while left < right:
        steps += 1
        total = nums[left] + nums[right]
        if total == target:
            return steps
        if total < target:
            left += 1
        else:
            right -= 1
    return steps


print(f"{'n':>6} {'brute force':>12} {'two pointers':>13}")
for n in (10, 100, 1000, 5000):
    nums = list(range(n))                    # 0..n-1; a target of -1 can never be reached
    print(f"{n:>6} {brute_pairs_examined(nums, -1):>12} {two_pointer_steps(nums, -1):>13}")
```

```text
     n  brute force  two pointers
    10           45             9
   100         4950            99
  1000       499500           999
  5000     12497500          4999
```

This is Lesson D1 in action: n(n−1)/2 versus n − 1.

> **Sorted is a precondition.** The argument "too small, so move left" only works because everything to the right of `left` is at least as big. On unsorted data you would first sort (O(n log n)), or use the hash-table approach of Lesson D4 (O(n) but O(n) memory). Two pointers shines when the data is *already* sorted or you must keep O(1) memory.

### 2.2 Palindrome check, in place

The check from Lesson D3 built a cleaned copy. With two pointers we compare from both ends and skip non-alphanumeric characters on the fly: O(1) extra space.

```python
def is_palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        while left < right and not text[left].isalnum():       # skip punctuation on the left
            left += 1
        while left < right and not text[right].isalnum():      # skip punctuation on the right
            right -= 1
        if text[left].casefold() != text[right].casefold():
            return False
        left += 1
        right -= 1
    return True


for s in ("A man, a plan, a canal: Panama", "race a car", "", ".,", "ab", "Aa"):
    print(f"{s!r:<34} {is_palindrome(s)}")
```

```text
'A man, a plan, a canal: Panama'   True
'race a car'                       False
''                                 True
'.,'                               True
'ab'                               False
'Aa'                               True
```

Notice the inner `while` loops repeat the `left < right` guard. Without it, a string made only of punctuation (`".,"`) would run the pointers past each other and raise an `IndexError` or give a wrong answer. **Every inner loop that moves a pointer must re-check the pointer's bounds.**

### 2.3 Container with most water

*Given the heights of vertical lines at positions 0, 1, 2, …, choose two lines that, together with the x-axis, hold the most water. The amount is `width × min(height_left, height_right)`.*

Start with the widest container (first and last line). Then think: if we move a pointer *inward*, the width shrinks, so the only way to improve is to find a **taller** line on the side that was limiting us. Moving the *taller* line's pointer can't help (the height is capped by the shorter line). So we always move the pointer at the **shorter** line:

```python
def max_water(heights):
    left, right = 0, len(heights) - 1
    best = 0
    while left < right:
        width = right - left
        best = max(best, width * min(heights[left], heights[right]))
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best


print(max_water([1, 8, 6, 2, 5, 4, 8, 3, 7]))        # lines at positions 1 and 8: width 7, height 7
print(max_water([1, 1]), max_water([4, 3, 2, 1, 4]), max_water([1, 2, 1]))
```

```text
49
1 16 2
```

The proof idea matters more than the code: **each pointer move discards candidates that provably cannot beat the best we already recorded.** That is how two pointers get from O(n²) to O(n) without losing correctness.

### 2.4 Squares of a sorted array

*Given a sorted array that may contain negatives, return the squares in sorted order.* Squaring doesn't preserve order (−9 squared is larger than 2 squared), but the largest square is always at one of the **two ends**. Fill the result from the back, taking the bigger end each time:

```python
def sorted_squares(nums):
    n = len(nums)
    result = [0] * n
    left, right = 0, n - 1
    for position in range(n - 1, -1, -1):             # fill from the largest square downwards
        if abs(nums[left]) > abs(nums[right]):
            result[position] = nums[left] ** 2
            left += 1
        else:
            result[position] = nums[right] ** 2
            right -= 1
    return result


print(sorted_squares([-4, -1, 0, 3, 10]))
print(sorted_squares([-7, -3, 2, 3, 11]))
print(sorted_squares([-5, -4, -3]), sorted_squares([1, 2]), sorted_squares([]))
```

```text
[0, 1, 9, 16, 100]
[4, 9, 9, 49, 121]
[9, 16, 25] [1, 4] []
```

`sorted(x*x for x in nums)` also works but costs O(n log n); two pointers exploit the existing order to get O(n).

---

## 3. Shape 2: same direction (read and write pointers)

Here both pointers start at the front and move forward, but at different rates. A very common version: a **read pointer** `i` scans every element; a **write pointer** `k` marks where the next "kept" element should be placed. You *compact* the array in place in one pass.

```text
nums = [0, 0, 1, 1, 1, 2, 2, 3]       goal: keep one copy of each value, at the front

 read i ->  scans every element
 write k -> the next free position in the "answer so far" region

[ answer so far | still to look at ... ]
  0 .. k-1         i .. n-1
```

### 3.1 Remove duplicates from a sorted array, in place

Because the array is sorted, duplicates are adjacent. A new value is one that differs from the last value we kept:

```python
def remove_duplicates(nums):
    if not nums:
        return 0
    k = 1                                       # nums[0] is always kept
    for i in range(1, len(nums)):
        if nums[i] != nums[k - 1]:              # a value we haven't kept yet
            nums[k] = nums[i]
            k += 1
    return k                                    # the first k items are the unique values


data = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
k = remove_duplicates(data)
print(k, data[:k], "| leftover tail (ignored):", data[k:])
print(remove_duplicates([]), remove_duplicates([7]), remove_duplicates([5, 5, 5]))
```

```text
5 [0, 1, 2, 3, 4] | leftover tail (ignored): [2, 2, 3, 3, 4]
0 1 1
```

One pass, O(n) time, **O(1) extra space**: the array is rewritten from the inside. The contents beyond position `k` are leftovers and are simply ignored (the function returns how many values are valid).

### 3.2 Remove all occurrences of a value

```python
def remove_element(nums, value):
    k = 0
    for x in nums:
        if x != value:
            nums[k] = x
            k += 1
    return k


data = [3, 2, 2, 3, 4, 3, 5]
k = remove_element(data, 3)
print(k, data[:k])
```

```text
4 [2, 2, 4, 5]
```

### 3.3 Move zeroes to the end, keeping the order of the rest

This is the same idea plus filling the tail with zeroes. The relative order of the non-zero items is preserved (the technique is *stable*):

```python
def move_zeroes(nums):
    k = 0
    for x in nums:                      # first pass: copy the non-zeros to the front
        if x != 0:
            nums[k] = x
            k += 1
    for i in range(k, len(nums)):       # second pass: fill the rest with zeros
        nums[i] = 0
    return nums


print(move_zeroes([0, 1, 0, 3, 12]))
print(move_zeroes([0, 0, 0]), move_zeroes([1, 2, 3]), move_zeroes([]))
```

```text
[1, 3, 12, 0, 0]
[0, 0, 0] [1, 2, 3] []
```

### Take a moment and predict it

What does this *swap-based* variant produce? It uses one pass and swaps instead of overwriting.

```python
def move_zeroes_swap(nums):
    k = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[k], nums[i] = nums[i], nums[k]
            k += 1
    return nums


print(move_zeroes_swap([0, 1, 0, 3, 12]))
```

Take a moment and predict it.

```text
[1, 3, 12, 0, 0]
```

The same answer, in a single pass. When `k` and `i` are equal the "swap" does nothing (an item swapped with itself); when they differ, `k` points at a zero, so the zero is carried towards the back. Both versions are O(n) time and O(1) space; the swap version writes more but never needs a second loop.

### 3.4 Partition: evens before odds

Partitioning is the heart of quicksort (Lesson D13). Here with opposite-end pointers, which swap a misplaced pair each time:

```python
def evens_first(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        if nums[left] % 2 == 0:
            left += 1                                   # already in the right zone
        elif nums[right] % 2 == 1:
            right -= 1                                  # already in the right zone
        else:
            nums[left], nums[right] = nums[right], nums[left]   # odd on the left, even on the right: swap
            left += 1
            right -= 1
    return nums


print(evens_first([3, 1, 2, 4, 7, 6]))
print(evens_first([1, 3, 5]), evens_first([2, 4]), evens_first([]))
```

```text
[6, 4, 2, 1, 7, 3]
[1, 3, 5] [2, 4] []
```

This partition is **not stable** (it may reorder items within the odd or even group), but it is fast: each element is examined once and swapped at most once.

### 3.5 Sort colours: the Dutch national flag (three pointers)

*An array contains only 0s, 1s and 2s (think red, white, blue). Sort it in place in a single pass, with no sort call and no counting array.* We maintain three regions with three pointers: everything before `low` is 0, everything after `high` is 2, and `mid` scans the unknown middle:

```text
[ 0 0 0 | 1 1 1 | ? ? ? ? | 2 2 2 ]
          ^low    ^mid     ^high
```

```python
def sort_colours(nums):
    low, mid, high = 0, 0, len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:                                            # a 2: send it to the back
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1                                    # do NOT advance mid: the swapped-in item is unknown
    return nums


print(sort_colours([2, 0, 2, 1, 1, 0]))
print(sort_colours([2, 0, 1]), sort_colours([1]), sort_colours([]), sort_colours([2, 2, 0, 0]))
```

```text
[0, 0, 1, 1, 2, 2]
[0, 1, 2] [1] [] [0, 0, 2, 2]
```

The subtle line is the comment: after swapping with `high`, the item that arrived at `mid` has not been looked at yet, so `mid` must not move. Forgetting this is the classic bug in this problem.

---

## 4. Shape 3: two sequences (merge style)

When the inputs are two **sorted** sequences, keep one pointer in each and advance the one whose element is smaller. This is the "merge" step that powers merge sort (Lesson D13), database merge joins, and sorted-file reconciliation.

### 4.1 Merge two sorted lists

```python
def merge_sorted(a, b):
    i = j = 0
    merged = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:                 # <= takes from `a` first on ties: keeps the merge stable
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    merged.extend(a[i:])                 # one side is exhausted; the other's leftovers are already sorted
    merged.extend(b[j:])
    return merged


print(merge_sorted([1, 4, 7], [2, 3, 9, 10]))
print(merge_sorted([], [1, 2]), merge_sorted([5], []), merge_sorted([1, 1], [1]))
```

```text
[1, 2, 3, 4, 7, 9, 10]
[1, 2] [5] [1, 1, 1]
```

O(a + b) time. The standard library's `heapq.merge` does the same lazily for any number of sorted inputs.

### 4.2 Intersection of two sorted lists

```python
def intersect_sorted(a, b):
    i = j = 0
    common = []
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            if not common or common[-1] != a[i]:         # keep each common value once
                common.append(a[i])
            i += 1
            j += 1
        elif a[i] < b[j]:
            i += 1
        else:
            j += 1
    return common


print(intersect_sorted([1, 2, 2, 3, 5], [2, 2, 4, 5, 6]))
print(intersect_sorted([1, 2], [3, 4]), intersect_sorted([], [1]))
```

```text
[2, 5]
[] []
```

Compare with the `set` approach from Lesson D4: sets are simpler and also O(n), but need O(n) memory. Two pointers need O(1) extra memory (apart from the result) and work on **streams too large to hold in memory**, as long as both are sorted.

### 4.3 A practical one: reconcile two extracts

You have two sorted lists of document numbers: those found in system A and those found in system B (say, an SAP extract and a downstream reporting system). Which documents are missing from each side? Two pointers answer in one pass:

```python
def reconcile(sorted_a, sorted_b):
    only_a, only_b, both = [], [], []
    i = j = 0
    while i < len(sorted_a) and j < len(sorted_b):
        if sorted_a[i] == sorted_b[j]:
            both.append(sorted_a[i])
            i += 1
            j += 1
        elif sorted_a[i] < sorted_b[j]:
            only_a.append(sorted_a[i])
            i += 1
        else:
            only_b.append(sorted_b[j])
            j += 1
    only_a.extend(sorted_a[i:])
    only_b.extend(sorted_b[j:])
    return only_a, only_b, both


sap = [4900001, 4900002, 4900004, 4900007, 4900009]
reporting = [4900001, 4900003, 4900004, 4900008, 4900009, 4900010]
only_sap, only_reporting, matched = reconcile(sap, reporting)
print("missing in reporting:", only_sap)
print("missing in SAP      :", only_reporting)
print("matched             :", matched)
```

```text
missing in reporting: [4900002, 4900007]
missing in SAP      : [4900003, 4900008, 4900010]
matched             : [4900001, 4900004, 4900009]
```

This is exactly how a database's *merge join* works and how tools like `diff` and `comm` compare sorted files. If the lists are huge, you never need them in memory at the same time: you can stream both.

---

## 5. Three Sum: sort, fix one, two-pointer the rest

*Find all unique triples in a list that sum to zero.* The brute force tests every triple: O(n³). The standard solution:

1. **Sort** the list (O(n log n)).
2. For each position `i`, treat `nums[i]` as the first number and run the *sorted pair-sum* search (section 2.1) on the part to its right, looking for a pair summing to `-nums[i]`.
3. **Skip duplicates** so the same triple isn't reported twice.

```python
def three_sum(nums):
    nums = sorted(nums)
    triples = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:             # same first number as before: skip
            continue
        if nums[i] > 0:                                  # everything to the right is positive: no way to reach 0
            break
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total == 0:
                triples.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:      # skip duplicate second numbers
                    left += 1
                while left < right and nums[right] == nums[right + 1]:    # skip duplicate third numbers
                    right -= 1
            elif total < 0:
                left += 1
            else:
                right -= 1
    return triples


print(three_sum([-1, 0, 1, 2, -1, -4]))
print(three_sum([0, 0, 0, 0]), three_sum([1, 2, 3]), three_sum([]), three_sum([-2, 0, 0, 2, 2]))
```

```text
[[-1, -1, 2], [-1, 0, 1]]
[[0, 0, 0]] [] [] [[-2, 0, 2]]
```

The cost: the outer loop runs n times, and each inner two-pointer sweep is O(n), so **O(n²)** overall (the initial sort, O(n log n), is dominated by it). Let's see how much better that is than O(n³) by counting inner steps on a list of all-positive numbers (no zero-sum triple exists, so every sweep runs to the end):

```python
def three_sum_brute_steps(n):
    return n * (n - 1) * (n - 2) // 6                    # number of triples examined


def three_sum_pointer_steps(n):
    nums = list(range(1, n + 1))                          # all positive: worst-case-ish, but we count full sweeps
    steps = 0
    for i in range(len(nums) - 2):
        left, right = i + 1, len(nums) - 1
        while left < right:
            steps += 1
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            else:
                right -= 1
    return steps


print(f"{'n':>6} {'all triples':>14} {'two pointers':>13}")
for n in (10, 100, 500):
    print(f"{n:>6} {three_sum_brute_steps(n):>14} {three_sum_pointer_steps(n):>13}")
```

```text
     n    all triples  two pointers
    10            120            36
   100         161700          4851
   500       20708500        124251
```

---

## 6. Fast and slow pointers: detecting a cycle

A variation of "same direction" has the pointers move at **different speeds**: a `slow` pointer takes one step, a `fast` pointer takes two. If there is a cycle, the fast pointer eventually laps the slow one and they meet; if there isn't, fast reaches the end first. This is **Floyd's cycle detection** (the tortoise and the hare). The classic data structure for it is the linked list (Lesson D10); here is an elegant array-free example, the *happy number*:

*Repeatedly replace a number by the sum of the squares of its digits. If it reaches 1, it is "happy"; otherwise it loops forever in a cycle.*

```python
def next_value(n):
    return sum(int(digit) ** 2 for digit in str(n))


def is_happy(n):
    slow, fast = n, next_value(n)
    while fast != 1 and slow != fast:
        slow = next_value(slow)                  # one step
        fast = next_value(next_value(fast))      # two steps
    return fast == 1


print([n for n in range(1, 30) if is_happy(n)])
print(is_happy(19), is_happy(2))
```

```text
[1, 7, 10, 13, 19, 23, 28]
True False
```

The sequence for 19 is 19 → 82 → 68 → 100 → 1 (happy). The sequence for 2 goes 2 → 4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4 …, a cycle that never contains 1, and Floyd's method detects it using **O(1) memory** instead of a set of "numbers already seen".

---

## 7. Two pointers over two strings: backspaces

*Two strings are typed into an editor where `#` means backspace. Are the results equal?* Building both final strings costs O(n) memory. Walking **backwards** with two pointers, skipping characters cancelled by `#`, does it in O(1):

```python
def backspace_equal(s, t):
    def next_valid(text, index):
        skip = 0
        while index >= 0:
            if text[index] == "#":
                skip += 1
            elif skip > 0:
                skip -= 1                         # this character is erased
            else:
                return index                      # a character that survives
            index -= 1
        return -1

    i, j = len(s) - 1, len(t) - 1
    while True:
        i, j = next_valid(s, i), next_valid(t, j)
        if i < 0 and j < 0:
            return True                           # both exhausted at the same time
        if i < 0 or j < 0 or s[i] != t[j]:
            return False
        i -= 1
        j -= 1


tests = [("ab#c", "ad#c"), ("ab##", "c#d#"), ("a#c", "b"), ("a##c", "#a#c"), ("", "#")]
for s, t in tests:
    print(f"{s!r:>8} {t!r:>8} {backspace_equal(s, t)}")
```

```text
  'ab#c'   'ad#c' True
  'ab##'   'c#d#' True
   'a#c'      'b' False
  'a##c'   '#a#c' True
      ''      '#' True
```

Going **backwards** is the trick: a `#` affects the characters *before* it, so scanning from the end you always know how many characters to skip.

---

## 8. Testing a clever algorithm against a simple one

Two-pointer code is short but unforgiving: one wrong `<` versus `<=`, one missing guard, and it fails only on odd inputs. The professional safety net is a **randomised comparison with a brute-force version**. Write the obviously-correct slow solution, then check that the fast one agrees on thousands of small random inputs:

```python
import random


def max_water_fast(heights):
    left, right, best = 0, len(heights) - 1, 0
    while left < right:
        best = max(best, (right - left) * min(heights[left], heights[right]))
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best


def max_water_brute(heights):
    best = 0
    for i in range(len(heights)):
        for j in range(i + 1, len(heights)):
            best = max(best, (j - i) * min(heights[i], heights[j]))
    return best


def pair_sum_fast(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return True
        if total < target:
            left += 1
        else:
            right -= 1
    return False


def pair_sum_brute(nums, target):
    return any(nums[i] + nums[j] == target for i in range(len(nums)) for j in range(i + 1, len(nums)))


random.seed(2026)                                        # fixed seed: the same "random" cases every run
for case in range(2000):
    size = random.randint(0, 8)
    heights = [random.randint(0, 9) for _ in range(size)]
    assert max_water_fast(heights) == max_water_brute(heights), heights
    nums = sorted(random.randint(-5, 5) for _ in range(size))
    target = random.randint(-8, 8)
    assert pair_sum_fast(nums, target) == pair_sum_brute(nums, target), (nums, target)
print("2000 random cases: fast and brute force agree")
```

```text
2000 random cases: fast and brute force agree
```

Small sizes (0 to 8) are on purpose: they hit every edge case (empty, single item, duplicates, ties) and a failing case is small enough to understand. This technique, called **stress testing** or *differential testing*, finds bugs that hand-picked examples miss. Make it a habit for every algorithm you write in this phase.

To see it catch a bug, here is a deliberately broken pair-sum that uses `<=`, letting an element pair with itself:

```python
import random


def pair_sum_buggy(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:                                   # BUG: should be left < right
        total = nums[left] + nums[right]
        if total == target:
            return True
        if total < target:
            left += 1
        else:
            right -= 1
    return False


def pair_sum_brute(nums, target):
    return any(nums[i] + nums[j] == target for i in range(len(nums)) for j in range(i + 1, len(nums)))


random.seed(7)
for case in range(1000):
    size = random.randint(0, 6)
    nums = sorted(random.randint(0, 6) for _ in range(size))
    target = random.randint(0, 12)
    if pair_sum_buggy(nums, target) != pair_sum_brute(nums, target):
        print("first counterexample:", nums, "target", target)
        break
```

```text
first counterexample: [5] target 10
```

For `[5]` with target 10 the buggy version pairs the 5 with itself, so it answers `True` where the correct answer is `False`. The very first counterexample is a one-element list, which is why tiny random tests are so effective: the failing input is already small enough to understand.

---

## 9. How to recognise a two-pointer problem

Ask yourself:

1. **Is the input sorted** (or can I sort it cheaply)? A sorted array plus "pair", "triple", "closest" or "sum" almost always means two pointers.
2. **Do I need to compare or combine elements from both ends** (palindromes, containers)?
3. **Do I need to modify the array in place** with O(1) extra space (dedupe, filter, partition)? Read/write pointers.
4. **Are there two sorted sequences** to merge, intersect or reconcile?
5. **Could a cycle exist** in a sequence of states? Fast/slow pointers.

And a skeleton to start from:

```text
# converging
left, right = 0, len(a) - 1
while left < right:
    ...decide using a[left], a[right]...
    ...move left up, or right down, or both...

# read / write
write = 0
for read in range(len(a)):
    if keep(a[read]):
        a[write] = a[read]
        write += 1

# merge style
i = j = 0
while i < len(a) and j < len(b):
    ...take the smaller, advance that pointer...
```

Common mistakes:

- `left <= right` vs `left < right` (depends on whether one element may pair with itself).
- Forgetting to advance a pointer in some branch → **infinite loop**.
- Inner `while` loops without re-checking bounds → `IndexError`.
- Not handling duplicates (Three Sum) → repeated results.
- Applying converging pointers to unsorted data.

---

## 10. Where this appears in the real world

- **Merge joins and external sorting.** When a database joins two tables that are both sorted on the join key, it walks them with two pointers (section 4). The same idea merges the sorted chunks produced by an external sort of a file too big for memory.
- **Reconciliation and diffing.** Comparing two sorted extracts (SAP versus a data warehouse, yesterday's versus today's master data) uses the pattern of section 4.3 to list missing, extra and matching records in one pass.
- **Log processing.** De-duplicating consecutive identical lines, collapsing runs, and compacting buffers are read/write pointer jobs.
- **Streaming and sliding.** Two pointers marking the start and end of a range is the seed of the *sliding window* technique, the next lesson.
- **Text processing.** Palindromes, spell-checking edits, and comparing a typed text against a pattern with backspaces all walk two cursors.

---

## ✅ Takeaways

- **Two pointers** replaces nested loops with one pass by letting each move rule out many candidates: typically O(n²) → O(n), with O(1) extra space.
- **Opposite ends**: use on sorted data or symmetric problems. Too small → move left up; too big → move right down. Pair sum, palindrome, container with most water, sorted squares.
- **Same direction (read/write)**: compact an array in place: remove duplicates, remove a value, move zeroes, partition. Three pointers solve the Dutch flag problem in one pass.
- **Two sequences**: merge, intersect and reconcile sorted data, even streams that don't fit in memory.
- **Three Sum** = sort + fix one element + two pointers for the rest: O(n²); skip duplicates carefully.
- **Fast/slow** pointers detect cycles in O(1) memory (Floyd).
- Every inner pointer-moving loop needs its own bounds check; every branch must make progress; mind `<` versus `<=`.
- **Stress-test** against a brute-force solution on thousands of tiny random inputs. It finds the bugs hand-written examples miss.

---

## 🎯 Checkpoint D5

**Q1**

```python
# Q1
def f(nums, target):
    left, right = 0, len(nums) - 1
    steps = 0
    while left < right:
        steps += 1
        s = nums[left] + nums[right]
        if s == target:
            return (left, right, steps)
        left, right = (left + 1, right) if s < target else (left, right - 1)
    return (None, None, steps)

print(f([1, 2, 4, 7, 11, 15], 15), f([1, 2, 3], 10))
```

**Q2**

```python
# Q2
def dedupe(nums):
    k = 0
    for x in nums:
        if k == 0 or x != nums[k - 1]:
            nums[k] = x
            k += 1
    return k

a = [1, 1, 2, 3, 3, 3, 4]
k = dedupe(a)
print(k, a[:k], a)
```

**Q3**

```python
# Q3
def squares(nums):
    out = [0] * len(nums)
    l, r = 0, len(nums) - 1
    for pos in range(len(nums) - 1, -1, -1):
        if abs(nums[l]) > abs(nums[r]):
            out[pos] = nums[l] ** 2
            l += 1
        else:
            out[pos] = nums[r] ** 2
            r -= 1
    return out

print(squares([-6, -2, 1, 5]))
```

**Q4**

```python
# Q4
def merge(a, b):
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return out + a[i:] + b[j:]

print(merge([1, 5, 9], [2, 2, 10, 11]), merge([3], [3]))
```

**Q5 — explain in words:** In the sorted pair-sum search, why is it safe to discard `nums[left]` for ever when the sum is too small? Why does that argument fail if the array is not sorted?

**Q6 — explain in words:** In the "Sort colours" solution, after swapping a 2 to the back we do `high -= 1` but not `mid += 1`, while after swapping a 0 forward we do advance `mid`. Why the difference?

**Q7 — explain in words:** You must compare two huge sorted files of invoice numbers (too big for memory) and list the numbers present in only one file. Why is two pointers a better fit than putting one file into a `set`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
(2, 4, 4) (None, None, 2)
```

For `[1, 2, 4, 7, 11, 15]` and 15 the pointers move: (1+15=16, too big) → (1+11=12, too small) → (2+11=13) → (4+11=15) found after 4 steps at indices (2, 4). For `[1, 2, 3]` and 10 no pair exists: two steps, then the pointers meet.

**Q2**

```text
4 [1, 2, 3, 4] [1, 2, 3, 4, 3, 3, 4]
```

Four unique values (`1, 2, 3, 4`) are packed at the front. The rest of the list still holds leftovers from the original (`3, 3, 4` here); only the first `k` items are meaningful, and the function returns `k` for exactly that reason.

**Q3**

```text
[1, 4, 25, 36]
```

The largest absolute value is always at an end: 6, then 5, then 2, then 1 gives the squares 36, 25, 4, 1 placed from the back to the front, so the list reads `[1, 4, 25, 36]`.

**Q4**

```text
[1, 2, 2, 5, 9, 10, 11] [3, 3]
```

The merge takes the smaller front element each time; `<=` takes from the first list on ties. When one list is exhausted, the other's remainder is appended as it is (it is already sorted).

**Q5**

When `nums[left] + nums[right]` is too small, `nums[right]` is the **largest** value remaining, so pairing `nums[left]` with any other (smaller or equal) value to the left of `right` gives a sum that is no bigger, so it is also too small. Therefore `nums[left]` can't be in any valid pair with any remaining element and may be discarded. This reasoning depends on "everything between the pointers is ≤ `nums[right]` and ≥ `nums[left]`", which is exactly what sortedness guarantees. In an unsorted array the largest remaining value could be anywhere, so nothing can be safely discarded.

**Q6**

After swapping a 0 with the element at `low`, the element that lands at `mid` came from the region *behind* `mid` (it is a 1 that had already been inspected), so `mid` can safely move on. After swapping a 2 with the element at `high`, the element that lands at `mid` came from the unexamined region at the back, so it could be a 0, 1 or 2 and still has to be looked at: `mid` must stay put.

**Q7**

A set would need to hold one entire file in memory, which is impossible if the file is huge. With both files sorted you only ever need the *current* line of each: read the next line from whichever file has the smaller value, advance, and write out the unmatched ones. Memory stays O(1) (plus I/O buffers), and each file is read exactly once, sequentially, which is also the fastest way to read from disk.

</details>

**Next: Lesson D6 — Sliding window. Two pointers that mark the two ends of a stretch of the array, so you can answer questions about every contiguous subarray or substring in one pass.**

---

# Lesson D6 — Sliding Window

In Lesson D5 two pointers moved through an array to examine *pairs*. This lesson uses two pointers for a different job: they mark the **two ends of a contiguous stretch**, a *window*, and slide it along the data. Anything that asks about "every subarray" or "every substring" with some property (largest sum, longest without repeats, shortest containing…) is a candidate.

> **Analogy: a magnifying glass moving along a line of text.**
> You do not re-read the whole page every time you move the glass one word to the right. A word leaves the field of view on the left, a new word enters on the right, and you update only what changed. That "update, don't recompute" idea is the entire technique.

Without it, checking every window means re-adding or re-scanning its contents each time. With it, each element enters the window once and leaves once: **O(n)** in total.

---

## 1. The problem it solves: contiguous ranges

A **subarray** (or **substring**) is a contiguous part of a sequence: `nums[i:j]`. An array of n items has n(n+1)/2 of them, so a brute force that looks at every one and then does work *inside* it is O(n²) at best, and O(n³) if it re-sums each one.

```python
nums = [2, 1, 5, 1, 3, 2]
n = len(nums)
print("number of non-empty subarrays:", n * (n + 1) // 2)
print("subarrays of length 3:", [nums[i:i + 3] for i in range(n - 2)])
```

```text
number of non-empty subarrays: 21
subarrays of length 3: [[2, 1, 5], [1, 5, 1], [5, 1, 3], [1, 3, 2]]
```

There are two families, and they use two different window shapes:

| Family | Window size | Typical question | Section |
|--------|-------------|------------------|---------|
| **Fixed-size** | exactly `k` | maximum sum of any `k` consecutive items; averages; counting anagrams of a pattern | 2 |
| **Variable-size** | grows and shrinks | longest substring *with* a property; shortest subarray *with* a property | 3–6 |

---

## 2. Fixed-size windows

### 2.1 Maximum sum of `k` consecutive items

*Given numbers and `k`, find the largest sum of any `k` consecutive items.*

The slow way re-adds `k` numbers for every start position: O(n·k).

```python
def max_sum_slow(nums, k):
    best, adds = None, 0
    for start in range(len(nums) - k + 1):
        total = 0
        for x in nums[start:start + k]:
            total += x
            adds += 1
        best = total if best is None else max(best, total)
    return best, adds


print(max_sum_slow([2, 1, 5, 1, 3, 2], 3))
```

```text
(9, 12)
```

The sliding way keeps a **running sum**. Moving the window one step right means: *add the item entering, subtract the item leaving*:

```text
[2 1 5] 1 3 2     sum = 8
 2 [1 5 1] 3 2    sum = 8 - 2 + 1 = 7
 2 1 [5 1 3] 2    sum = 7 - 1 + 3 = 9   <- maximum
 2 1 5 [1 3 2]    sum = 9 - 5 + 2 = 6
```

```python
def max_sum_window(nums, k):
    if k <= 0 or k > len(nums):
        return None
    window = sum(nums[:k])                       # the first window, built once
    best = window
    for right in range(k, len(nums)):
        window += nums[right]                    # item entering on the right
        window -= nums[right - k]                # item leaving on the left
        best = max(best, window)
    return best


print(max_sum_window([2, 1, 5, 1, 3, 2], 3))
print(max_sum_window([4, -1, -2, 5], 2), max_sum_window([7], 1), max_sum_window([1, 2], 3), max_sum_window([], 1))
```

```text
9
3 7 None None
```

Counting the arithmetic operations shows the gain:

```python
def adds_slow(n, k):
    return (n - k + 1) * k


def adds_window(n, k):
    return k + 2 * (n - k)                       # build the first window, then one add + one subtract per slide


print(f"{'n':>7} {'k':>6} {'recompute':>12} {'sliding':>10}")
for n, k in ((10, 3), (1000, 100), (100000, 1000), (100000, 50000)):
    print(f"{n:>7} {k:>6} {adds_slow(n, k):>12} {adds_window(n, k):>10}")
```

```text
      n      k    recompute    sliding
     10      3           24         17
   1000    100        90100       1900
 100000   1000     99001000     199000
 100000  50000   2500050000     150000
```

The sliding cost does not depend on `k` once the first window is built. (Notice the last row: when `k` is huge, recomputing is dramatically worse, while the window barely notices.)

### 2.2 The same idea with `itertools.accumulate`

The running-sum trick is exactly what prefix sums (Lesson D7) formalise. A quick preview using the standard library:

```python
from itertools import accumulate

nums = [2, 1, 5, 1, 3, 2]
prefix = [0] + list(accumulate(nums))
k = 3
sums = [prefix[i + k] - prefix[i] for i in range(len(nums) - k + 1)]
print(prefix)
print(sums, max(sums))
```

```text
[0, 2, 3, 8, 9, 12, 14]
[8, 7, 9, 6] 9
```

Prefix sums use O(n) extra memory but then answer *any* range query in O(1). The sliding window uses O(1) memory but only moves forward. We will compare the two in Lesson D7.

### 2.3 Moving average and a streaming version

Averaging the last `k` readings of a sensor, or the last `k` request latencies, is a fixed window over a **stream** where you cannot look ahead. A `deque` with a maximum length makes it natural:

```python
from collections import deque


class MovingAverage:
    def __init__(self, k):
        self.k = k
        self.items = deque()
        self.total = 0

    def add(self, value):
        self.items.append(value)
        self.total += value
        if len(self.items) > self.k:
            self.total -= self.items.popleft()        # the value that slid out of the window
        return self.total / len(self.items)


avg = MovingAverage(3)
print([round(avg.add(x), 2) for x in [10, 20, 30, 40, 50, 5]])
```

```text
[10.0, 15.0, 20.0, 30.0, 40.0, 31.67]
```

Until `k` values have arrived the window is simply smaller (the first answers average 1, then 2 values). The class never stores more than `k` numbers, however long the stream runs.

### 2.4 Fixed window with a frequency table: find all anagrams

*Find every start position in `text` where a substring of length `len(pattern)` is an anagram of `pattern`.* Keep a count of letters in the window and compare with the pattern's counts. We update the counts incrementally: one letter in, one letter out. (Counters are hash tables from Lesson D4.)

```python
from collections import Counter


def find_anagrams(text, pattern):
    k = len(pattern)
    if k > len(text):
        return []
    need = Counter(pattern)
    window = Counter(text[:k])
    result = []
    if window == need:
        result.append(0)
    for right in range(k, len(text)):
        window[text[right]] += 1                      # letter entering
        leaving = text[right - k]
        window[leaving] -= 1                          # letter leaving
        if window[leaving] == 0:
            del window[leaving]                       # so the Counters compare equal
        if window == need:
            result.append(right - k + 1)
    return result


print(find_anagrams("cbaebabacd", "abc"))
print(find_anagrams("abab", "ab"), find_anagrams("a", "ab"), find_anagrams("aaaa", "aa"))
```

```text
[0, 6]
[0, 1, 2] [] [0, 1, 2]
```

The `del` line keeps the window's keys tidy. Whether it is *required* depends on how `Counter` compares equal, which is exactly what the next example checks.

### Take a moment and predict it

What does this show about equality of `Counter` objects?

```python
from collections import Counter

a = Counter("abc")
b = Counter("abcz")
b["z"] -= 1
print(a == b, dict(b))
b += Counter()                                   # drops zero and negative counts
print(a == b, dict(b))
```

Take a moment and predict it.

```text
True {'a': 1, 'b': 1, 'c': 1, 'z': 0}
True {'a': 1, 'b': 1, 'c': 1}
```

In Python 3.10 and later, `Counter` equality treats a missing key as a count of 0, so `{'z': 0}` and "no `z`" compare **equal** (the first line prints `True`). On older Pythons the first comparison would be `False`. The `del` in `find_anagrams` is therefore a safety measure for older versions and keeps the window small, but it is *essential* later in Section 3.3, where we count distinct keys with `len(counts)`. Don't assume how a container compares: run it and see.

---

## 3. Variable-size windows: the grow-and-shrink loop

For "longest" and "shortest" questions the window size is not given. We use a standard pattern:

1. **Grow**: move `right` forward, adding the new item to the window's state.
2. **Shrink**: while the window is *invalid* (or, for "shortest", while it is *valid*), move `left` forward, removing items.
3. **Record** the answer when the window is in the state you want.

```python
left = 0
for right in range(len(data)):
    add(data[right])                      # grow
    while window_is_invalid():
        remove(data[left])                # shrink
        left += 1
    best = max(best, right - left + 1)    # record (for "longest valid")
```

The nested `while` looks like O(n²), but `left` only ever moves forward and never exceeds `right`. Across the *whole* run `left` moves at most n times and `right` moves exactly n times, so the total is **O(n)**. This is an amortised argument, the same style as the dynamic array in Lesson D1.

### 3.1 Longest substring without repeating characters

*Find the length of the longest substring in which all characters are different.* The window state is the *set of characters currently inside*. When the new character is already inside, shrink from the left until it isn't:

```python
def longest_unique(text):
    seen = set()
    left = 0
    best = 0
    for right, ch in enumerate(text):
        while ch in seen:
            seen.remove(text[left])
            left += 1
        seen.add(ch)
        best = max(best, right - left + 1)
    return best


for s in ("abcabcbb", "bbbbb", "pwwkew", "", "abcdef", "dvdf"):
    print(f"{s!r:>12} -> {longest_unique(s)}")
```

```text
  'abcabcbb' -> 3
     'bbbbb' -> 1
    'pwwkew' -> 3
          '' -> 0
    'abcdef' -> 6
      'dvdf' -> 3
```

Trace `"pwwkew"` to see the window move. This version also records the window text so you can see it:

```python
def trace_unique(text):
    seen, left = set(), 0
    for right, ch in enumerate(text):
        while ch in seen:
            seen.remove(text[left])
            left += 1
        seen.add(ch)
        print(f"right={right} ch={ch!r} window={text[left:right + 1]!r} length={right - left + 1}")


trace_unique("pwwkew")
```

```text
right=0 ch='p' window='p' length=1
right=1 ch='w' window='pw' length=2
right=2 ch='w' window='w' length=1
right=3 ch='k' window='wk' length=2
right=4 ch='e' window='wke' length=3
right=5 ch='w' window='kew' length=3
```

When the second `w` arrives, the window `"pw"` already contains a `w`, so `left` jumps past the first `w`. The window is `"w"` and growth resumes.

### 3.2 A faster shrink: jump `left` directly

Instead of removing characters one at a time, store the **last index** of each character and jump `left` straight past the previous occurrence:

```python
def longest_unique_jump(text):
    last_index = {}
    left = best = 0
    for right, ch in enumerate(text):
        if ch in last_index and last_index[ch] >= left:       # the previous copy is inside the window
            left = last_index[ch] + 1
        last_index[ch] = right
        best = max(best, right - left + 1)
    return best


print([longest_unique_jump(s) for s in ("abcabcbb", "bbbbb", "pwwkew", "", "abcdef", "dvdf", "abba")])
```

```text
[3, 1, 3, 0, 6, 3, 2]
```

The test `last_index[ch] >= left` is the subtle part: the dictionary also remembers characters that were **already evicted**. With `"abba"`, when the final `a` arrives, its old position (0) is *left of the window*, so it must not drag `left` backwards. Without that condition the function returns the wrong answer on `"abba"`.

### 3.3 Longest substring with at most `k` distinct characters

The state is now a *count per character*. The window is invalid when it contains more than `k` different characters:

```python
from collections import defaultdict


def longest_k_distinct(text, k):
    counts = defaultdict(int)
    left = best = 0
    for right, ch in enumerate(text):
        counts[ch] += 1
        while len(counts) > k:
            leaving = text[left]
            counts[leaving] -= 1
            if counts[leaving] == 0:
                del counts[leaving]                 # a character fully leaves the window
            left += 1
        best = max(best, right - left + 1)
    return best


print(longest_k_distinct("eceba", 2), longest_k_distinct("aa", 1), longest_k_distinct("abcadcacacaca", 3))
print(longest_k_distinct("abc", 0), longest_k_distinct("", 2), longest_k_distinct("abc", 10))
```

```text
3 2 11
0 0 3
```

The `del` here *is* essential: `len(counts)` is how we count distinct characters, so zero-count entries must disappear.

### 3.4 Longest run of 1s if you may flip at most `k` zeros

*In a binary list, find the longest stretch of 1s you can obtain by flipping at most `k` zeros.* Reword it: **find the longest window containing at most `k` zeros.** The window state is just the number of zeros inside:

```python
def longest_ones(bits, k):
    zeros = left = best = 0
    for right, bit in enumerate(bits):
        if bit == 0:
            zeros += 1
        while zeros > k:
            if bits[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


print(longest_ones([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2))
print(longest_ones([0, 0, 0], 0), longest_ones([0, 0, 0], 2), longest_ones([1, 1], 0), longest_ones([], 3))
```

```text
6
0 2 2 0
```

> **The most valuable skill in this lesson** is *rephrasing*. "Flip at most k zeros to make the longest run of ones" and "longest window with at most k zeros" are the same problem, but only the second one looks like a sliding window.

---

## 4. Shortest windows: shrink while *valid*

For "shortest subarray that satisfies …" the roles of grow and shrink swap: **grow until the window is valid, then shrink as far as it stays valid, recording the length at each step**.

### 4.1 Smallest subarray with sum at least `target` (positive numbers)

```python
def min_subarray_len(target, nums):
    left = 0
    total = 0
    best = None
    for right, x in enumerate(nums):
        total += x
        while total >= target:                       # valid: try to make it shorter
            length = right - left + 1
            best = length if best is None or length < best else best
            total -= nums[left]
            left += 1
    return best


print(min_subarray_len(7, [2, 3, 1, 2, 4, 3]))
print(min_subarray_len(100, [1, 2, 3]), min_subarray_len(4, [1, 4, 4]), min_subarray_len(1, []))
```

```text
2
None 1 None
```

> **This only works when all numbers are positive.** Shrinking assumes that removing an item can only *reduce* the sum, and adding one can only *increase* it. With negative numbers that monotonic behaviour breaks and a different technique is needed (prefix sums with a hash map, Lesson D7).

### 4.2 Minimum window substring

*Given `text` and `chars`, find the shortest substring of `text` that contains every character of `chars` (with multiplicity).* A classic and hard-looking problem that is simply the grow-then-shrink pattern with a smart validity counter.

- `need[c]`: how many of each character we still require.
- `missing`: how many characters are still *unsatisfied* in total. The window is valid exactly when `missing == 0`, and tracking it as a number avoids re-comparing whole dictionaries.

```python
from collections import Counter


def min_window(text, chars):
    if not chars or len(chars) > len(text):
        return ""
    need = Counter(chars)
    missing = len(chars)                              # total characters still needed
    left = 0
    best_start, best_len = 0, None
    for right, ch in enumerate(text):
        if need[ch] > 0:
            missing -= 1                              # this character satisfied one requirement
        need[ch] -= 1                                 # may go negative = surplus inside the window
        if missing == 0:                              # valid window: shrink
            while need[text[left]] < 0:               # the left character is surplus: safe to drop
                need[text[left]] += 1
                left += 1
            if best_len is None or right - left + 1 < best_len:
                best_start, best_len = left, right - left + 1
            need[text[left]] += 1                     # drop one needed character: window becomes invalid
            missing += 1
            left += 1
    return "" if best_len is None else text[best_start:best_start + best_len]


print(repr(min_window("ADOBECODEBANC", "ABC")))
print(repr(min_window("a", "a")), repr(min_window("a", "aa")), repr(min_window("ab", "b")), repr(min_window("", "a")))
```

```text
'BANC'
'a' '' 'b' ''
```

Why does the code use a negative `need` value? Once a required letter has been seen enough times, any extra copy pushes its count below zero. That surplus tells us the leftmost copy of that letter is safe to throw away. The invariant "`need[c] < 0` means `c` is in surplus" is what makes the shrink loop correct.

---

## 5. Windows with a maximum or minimum: the monotonic deque

Sometimes the window state is "the largest value inside". Recomputing `max(window)` costs O(k) each time. A **monotonic deque** keeps candidates for the maximum in decreasing order, so the current maximum is always at the front, and every element is pushed and popped at most once.

*Return the maximum of every window of size `k`.*

```python
from collections import deque


def sliding_window_max(nums, k):
    dq = deque()                                      # indices; their values are in decreasing order
    result = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:               # smaller values behind x can never be a maximum again
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:                            # the front slid out of the window
            dq.popleft()
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result


print(sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3))
print(sliding_window_max([9, 8, 7], 2), sliding_window_max([1], 1), sliding_window_max([4, 4, 4], 2))
```

```text
[3, 3, 5, 5, 6, 7]
[9, 8] [1] [4, 4]
```

Why it works: when `x` arrives, every earlier value `≤ x` is both *older* (it will leave the window sooner) and *smaller* (it can never beat `x`). They are useless forever, so we discard them. Let's confirm the operation count is linear while the naive method is not:

```python
from collections import deque


def naive_max_ops(nums, k):
    ops = 0
    for i in range(len(nums) - k + 1):
        ops += k                                      # scanning k items to find the maximum
    return ops


def deque_ops(nums, k):
    dq, ops = deque(), 0
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
            ops += 1
        dq.append(i)
        ops += 1
        if dq[0] <= i - k:
            dq.popleft()
            ops += 1
    return ops


nums = list(range(2000, 0, -1)) + list(range(1, 2001))            # a down slope, then an up slope
print(f"{'k':>6} {'naive scans':>12} {'deque ops':>10}")
for k in (10, 100, 1000):
    print(f"{k:>6} {naive_max_ops(nums, k):>12} {deque_ops(nums, k):>10}")
```

```text
     k  naive scans  deque ops
    10        39910       7999
   100       390100       7999
  1000      3001000       7999
```

The deque operations stay around 2n regardless of `k`: each index is appended once and removed at most once.

---

## 6. When a sliding window does *not* apply

A window only works if you can **update the state incrementally** and the "valid/invalid" decision is **monotonic**: growing the window never makes an invalid window valid again unless you shrink, or vice versa.

| Situation | Why it fails | Alternative |
|-----------|--------------|-------------|
| Subarray sum equals `target`, numbers may be negative | adding an item can raise *or* lower the sum, so shrinking isn't monotonic | prefix sums + hash map (D7) |
| Longest subarray with sum ≥ target, negatives allowed | same | prefix sums + more advanced structures |
| Non-contiguous selections (subsequences) | a window is by definition contiguous | dynamic programming (D21) |

A quick demonstration of the failure: the window method for "sum equals target" is wrong when negatives appear.

```python
def subarray_sum_window(nums, target):
    left = total = 0
    count = 0
    for right, x in enumerate(nums):
        total += x
        while total > target and left <= right:
            total -= nums[left]
            left += 1
        if total == target and left <= right:
            count += 1
    return count


def subarray_sum_brute(nums, target):
    return sum(1 for i in range(len(nums)) for j in range(i + 1, len(nums) + 1) if sum(nums[i:j]) == target)


for nums in ([1, 2, 3, 4], [3, -1, 1, 1], [2, -1, 2]):
    print(nums, "window:", subarray_sum_window(nums, 2), "brute:", subarray_sum_brute(nums, 2))
```

```text
[1, 2, 3, 4] window: 1 brute: 1
[3, -1, 1, 1] window: 0 brute: 2
[2, -1, 2] window: 1 brute: 2
```

With only positive numbers the two agree; once negatives appear the window method misses valid subarrays (it finds 0 of the 2 in `[3, -1, 1, 1]`, and 1 of the 2 in `[2, -1, 2]`). A fast algorithm is only valuable if it is *correct* on the inputs you will really get, so always check the preconditions.

---

## 7. Stress-testing the window code

As in Lesson D5, compare against brute force on thousands of small random inputs:

```python
import random
from collections import Counter


def longest_unique_fast(s):
    last, left, best = {}, 0, 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best


def longest_unique_brute(s):
    best = 0
    for i in range(len(s)):
        for j in range(i, len(s)):
            if len(set(s[i:j + 1])) == j - i + 1:
                best = max(best, j - i + 1)
    return best


def min_len_fast(target, nums):
    left = total = 0
    best = None
    for right, x in enumerate(nums):
        total += x
        while total >= target:
            length = right - left + 1
            best = length if best is None or length < best else best
            total -= nums[left]
            left += 1
    return best


def min_len_brute(target, nums):
    best = None
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            if sum(nums[i:j + 1]) >= target:
                length = j - i + 1
                best = length if best is None or length < best else best
    return best


random.seed(11)
for case in range(3000):
    s = "".join(random.choice("abc") for _ in range(random.randint(0, 9)))
    assert longest_unique_fast(s) == longest_unique_brute(s), s
    nums = [random.randint(1, 6) for _ in range(random.randint(0, 8))]
    target = random.randint(1, 20)
    assert min_len_fast(target, nums) == min_len_brute(target, nums), (target, nums)
print("3000 random cases: window and brute force agree")
```

```text
3000 random cases: window and brute force agree
```

The test data deliberately uses a tiny alphabet (`abc`) so that repeats are frequent and the tricky `"abba"`-style cases show up often.

---

## 8. How to recognise a sliding-window problem

Look for these phrases: **"contiguous"**, **"subarray"**, **"substring"**, **"consecutive"**, **"window of size k"**, together with *longest*, *shortest*, *maximum*, *at most k*, *exactly k* (usually solved as "at most k" minus "at most k−1").

Decision guide:

```text
Is the window size given?
 ├─ yes -> fixed window: running sum / counter / deque (sections 2, 5)
 └─ no  -> what do you want?
        ├─ LONGEST valid window  -> grow; shrink while INVALID; record after shrinking
        └─ SHORTEST valid window -> grow; shrink while VALID;   record inside the shrink loop
Can the state be updated in O(1) when one item enters or leaves? (sum, counts, a set, a deque)
 └─ no -> a plain window won't work; think prefix sums or DP
Does adding an item always push the window towards invalid (monotonic)?
 └─ no (negative numbers!) -> prefix sums + hash map
```

Common mistakes:

- Updating the answer at the wrong moment (after a shrink for "longest", *inside* the shrink for "shortest").
- Forgetting to remove the item at `left` from the state *before* moving `left`.
- Not deleting zero-count keys when the number of distinct keys matters.
- Using a window when numbers can be negative.
- Off-by-one in the window length: it is `right - left + 1`.

---

## 9. Where this appears in the real world

- **Rate limiting.** "No more than 100 requests per minute per user" is a sliding window over timestamps: new requests enter on the right, expired ones leave from the left (the deque of Section 2.3). Your API gateway or an LLM-calling agent loop uses exactly this to respect a provider's tokens-per-minute limit.
- **Monitoring and alerting.** "Error rate over the last 5 minutes", moving averages for dashboards, and anomaly detection over recent metrics are fixed windows over streams.
- **Network and streaming.** TCP's *sliding window* flow control is the same idea at the protocol level: the sender may have a window of unacknowledged packets in flight.
- **Text processing.** Finding the shortest passage that contains all the query words (the minimum window problem) is how search engines pick *snippets*.
- **Agentic AI.** An agent with a limited context size keeps the most recent *k* messages or tokens, dropping the oldest as new ones arrive. Summarising a conversation once it exceeds the window is the same sliding behaviour, with compression added.
- **SAP.** Rolling-window reports such as "sales over the trailing 12 months", moving averages in planning, and checking "no more than N postings for the same account in an hour" all slide a window over time-ordered records.
- **TaskDesk (Phase 6).** A per-user rate limiter on the API (for example "30 requests per minute") is a deque of timestamps exactly as in Section 2.3.

---

## ✅ Takeaways

- A **sliding window** is two pointers marking a contiguous range; moving it updates the state by adding what enters and removing what leaves instead of recomputing: O(n) instead of O(n·k) or O(n²).
- **Fixed size**: running sum, counters (anagrams), moving averages with a deque.
- **Variable size**: *grow* with `right`, *shrink* with `left`. For **longest** record after shrinking while invalid; for **shortest** record inside a shrink-while-valid loop.
- The nested `while` is still O(n): `left` and `right` each move at most n times (an amortised argument).
- The window state can be a sum, a set, a count per key, a number of zeros, a "missing" counter, or a monotonic deque for max/min.
- **Rephrase** the question until it sounds like "longest/shortest window with property P" (flip k zeros → at most k zeros).
- The technique requires incremental updates and monotonic validity. With **negative numbers** use prefix sums (next lesson).
- Test against brute force on small random inputs, with a small alphabet to force repeats.

---

## 🎯 Checkpoint D6

**Q1**

```python
# Q1
def best(nums, k):
    window = sum(nums[:k])
    top = window
    for r in range(k, len(nums)):
        window += nums[r] - nums[r - k]
        top = max(top, window)
    return top

print(best([1, 4, 2, 10, 2, 3, 1, 0, 20], 4), best([5], 1))
```

**Q2**

```python
# Q2
def longest(s):
    seen, left, top = set(), 0, 0
    for right, ch in enumerate(s):
        while ch in seen:
            seen.remove(s[left])
            left += 1
        seen.add(ch)
        top = max(top, right - left + 1)
    return top

print(longest("abcabcbb"), longest("abba"), longest("tmmzuxt"))
```

**Q3**

```python
# Q3
def shortest(target, nums):
    left = total = 0
    best = len(nums) + 1
    for right, x in enumerate(nums):
        total += x
        while total >= target:
            best = min(best, right - left + 1)
            total -= nums[left]
            left += 1
    return best if best <= len(nums) else 0

print(shortest(11, [1, 2, 3, 4, 5]), shortest(15, [1, 2, 3, 4, 5]), shortest(16, [1, 2, 3, 4, 5]))
```

**Q4**

```python
# Q4
from collections import deque

def window_max(nums, k):
    dq, out = deque(), []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out

print(window_max([4, 2, 12, 3, 8, 1], 3))
```

**Q5 — explain in words:** The shrink loop sits inside the `for right` loop, yet the whole algorithm is O(n), not O(n²). Explain why.

**Q6 — explain in words:** In "longest substring without repeating characters" with the last-index dictionary, why is the condition `last_index[ch] >= left` necessary? Give an input where removing it gives a wrong answer.

**Q7 — explain in words:** Why can't the "shortest subarray with sum ≥ target" window algorithm be used when the list contains negative numbers? What would you try instead?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
24 5
```

There are six windows of size 4, with sums 17, 18, 17, 16, 6 and 24; the last window `[3, 1, 0, 20]` is the largest. A single-element list with `k = 1` just returns that element.

**Q2**

```text
3 2 5
```

For `"abcabcbb"` the window `"abc"` has length 3 and nothing beats it. For `"abba"` the window `"ab"` is length 2; when the second `b` arrives `left` moves past the first `b`, and when the final `a` arrives the window is `"b"`, so `"ba"` has length 2 again. For `"tmmzuxt"` the best is `"mzuxt"` with length 5.

**Q3**

```text
3 5 0
```

For 11: `[3, 4, 5]` sums to 12, so the shortest window has length 3. For 15 the whole list is needed (length 5). For 16 even the whole list (sum 15) is not enough, so the function returns 0.

**Q4**

```text
[12, 12, 12, 8]
```

The windows are `[4,2,12]`, `[2,12,3]`, `[12,3,8]`, `[3,8,1]` whose maxima are 12, 12, 12, 8. The deque holds indices whose values are in decreasing order; when 12 arrives it removes 4 and 2 because they can never again be the maximum.

**Q5**

`right` moves forward exactly once per element (n moves). `left` only ever moves forward and can never pass `right`, so over the *entire* run it moves at most n times. The `while` loop is therefore executed at most n times in total, not n times for every value of `right`. The total work is at most n + n = 2n steps, which is O(n). It is an amortised argument: some iterations do a lot of shrinking, but they have "paid" for it by earlier cheap iterations.

**Q6**

The dictionary remembers every character ever seen, including ones that have already left the window. If `ch` was last seen *before* `left`, that earlier copy is not inside the current window, so it must not push `left` anywhere. Without the check, `left` could move backwards. With `"abba"`: after reading `"abb"`, `left` is at index 2. The last `a` has `last_index['a'] = 0`; without the condition `left` would become 1, making the window `"bba"` (length 3, wrong). The correct answer is 2.

**Q7**

The algorithm relies on monotonic behaviour: adding an item can only increase the sum and removing one can only decrease it, so when the window is "valid" shrinking is the only direction worth trying and when it is "too small" growing is. Negative numbers break both: adding a negative number lowers the sum, and removing one raises it, so you can no longer decide by looking at the current sum alone, and some valid windows would be skipped. Use prefix sums (a running total `P[i]`) combined with a hash map (for "sum equals target") or a more advanced structure such as a monotonic deque over the prefix sums (for "shortest with sum ≥ target"). Prefix sums are the subject of the next lesson.

</details>

**Next: Lesson D7 — Prefix sums. Precomputing running totals so that the sum of any range can be answered instantly, and so that problems with negative numbers become solvable too.**

---

# Lesson D7 — Prefix Sums

In the last lesson a window slid along the data and updated a running total as it moved. That worked, but only moving forward and only for one question at a time. This lesson keeps the *whole* running-total table, so that the sum of **any** range can be answered instantly, in any order. It also unlocks the problems the sliding window could not handle: arrays with negative numbers.

> **Analogy: the odometer of a car.**
> A car's odometer shows the total distance since new. If you wrote down the odometer reading at the start of every day, you could tell how far you drove between *any* two days with a single subtraction: reading on the evening of day 9 minus reading on the morning of day 4. You never add up the individual trips again. A prefix-sum array is that list of odometer readings.

The idea in one line: **spend O(n) once to build a table, then answer each range question in O(1).**

---

## 1. Building the table

Define `prefix[i]` as the sum of the **first `i` items** (so `prefix[0] = 0`, the sum of nothing):

```text
nums    =  [ 3,  1,  4,  1,  5,  9 ]
index         0   1   2   3   4   5

prefix  =  [ 0,  3,  4,  8,  9, 14, 23 ]
index        0   1   2   3   4   5   6      (one longer than nums)
```

```python
nums = [3, 1, 4, 1, 5, 9]

prefix = [0]
for x in nums:
    prefix.append(prefix[-1] + x)

print(prefix)
print(len(nums), len(prefix))
```

```text
[0, 3, 4, 8, 9, 14, 23]
6 7
```

The leading `0` is deliberate. It means "the sum of the first zero items", and it removes a whole class of special cases when the range starts at the beginning.

The standard library's `itertools.accumulate` builds the same thing:

```python
from itertools import accumulate

nums = [3, 1, 4, 1, 5, 9]
print(list(accumulate(nums)))                        # running totals without the leading zero
print([0, *accumulate(nums)])                        # with the leading zero
print(list(accumulate(nums, max)))                   # accumulate can use any 2-argument function: running maximum
print(list(accumulate([1, 2, 3, 4], lambda a, b: a * b)))      # running product
```

```text
[3, 4, 8, 9, 14, 23]
[0, 3, 4, 8, 9, 14, 23]
[3, 3, 4, 4, 5, 9]
[1, 2, 6, 24]
```

---

## 2. Answering a range query in O(1)

The sum of `nums[left:right]` (left included, right excluded, the Python convention) is:

```text
sum(nums[left:right]) = prefix[right] - prefix[left]
```

Why? `prefix[right]` is everything before `right`. `prefix[left]` is everything before `left`. Subtracting removes the part before the range and leaves exactly the range:

```text
nums    = [ 3, 1, 4, 1, 5, 9 ]
range   =       [ 1, 4, 1 ]            left=1, right=4
prefix[4] = 3 + 1 + 4 + 1 = 9
prefix[1] = 3
9 - 3 = 6  =  1 + 4 + 1
```

```python
class RangeSum:
    def __init__(self, nums):
        self.prefix = [0]
        for x in nums:
            self.prefix.append(self.prefix[-1] + x)

    def sum(self, left, right):                      # sum of nums[left:right]
        return self.prefix[right] - self.prefix[left]


rs = RangeSum([3, 1, 4, 1, 5, 9])
print(rs.sum(1, 4), rs.sum(0, 6), rs.sum(2, 3), rs.sum(3, 3))
print(sum([3, 1, 4, 1, 5, 9][1:4]))
```

```text
6 23 4 0
6
```

`rs.sum(3, 3)` is an empty range and correctly gives 0 (`prefix[3] - prefix[3]`). That works only because of the leading zero convention.

### Why bother? Counting the work

If you must answer q range queries on an array of n items, compare the two approaches:

```python
def total_ops_naive(n, queries):
    return sum(right - left for left, right in queries)       # adds each time


def total_ops_prefix(n, queries):
    return n + 2 * len(queries)                                # build once, then 1 subtraction (2 lookups) per query


import random
random.seed(3)
n = 10000
print(f"{'queries':>8} {'naive adds':>12} {'prefix ops':>11}")
for q in (1, 10, 100, 1000):
    queries = []
    for _ in range(q):
        a, b = sorted((random.randint(0, n), random.randint(0, n)))
        queries.append((a, b))
    print(f"{q:>8} {total_ops_naive(n, queries):>12} {total_ops_prefix(n, queries):>11}")
```

```text
 queries   naive adds  prefix ops
       1         5811       10002
      10        40556       10020
     100       330193       10200
    1000      3282534       12000
```

For **one** query the naive way is cheaper (building the table costs n). The table pays for itself once you ask many questions. This is a general principle you will meet again: **pre-processing trades one-off cost for fast repeated queries**.

### Take a moment and predict it

What does this print? Remember `prefix` has one more item than `nums`.

```python
nums = [10, 20, 30]
prefix = [0, 10, 30, 60]
print(prefix[3] - prefix[0], prefix[2] - prefix[1], prefix[1] - prefix[1])
```

Take a moment and predict it.

```text
60 20 0
```

The whole array (60), the single item `nums[1]` (20), and an empty range (0).

---

## 3. Variants you will use

### 3.1 Average and count queries

The same trick works for anything that can be *subtracted*: sums, counts, XOR, products with care (division), and so on. To count how many items match a condition in a range, prefix-sum a 0/1 array:

```python
temps = [21, 25, 31, 33, 28, 35, 22, 30]
hot = [1 if t >= 30 else 0 for t in temps]
hot_prefix = [0]
for h in hot:
    hot_prefix.append(hot_prefix[-1] + h)

print(hot)
print(hot_prefix)
print("hot days in positions 2..5:", hot_prefix[6] - hot_prefix[2])
print("average over positions 1..3:", (sum(temps[1:4])) / 3)
```

```text
[0, 0, 1, 1, 0, 1, 0, 1]
[0, 0, 0, 1, 2, 2, 3, 3, 4]
hot days in positions 2..5: 3
average over positions 1..3: 29.666666666666668
```

### 3.2 Prefix sums for characters

*How many vowels are in `s[i:j]`?* Build a prefix count of "is this character a vowel" once:

```python
def build_vowel_prefix(s):
    prefix = [0]
    for ch in s:
        prefix.append(prefix[-1] + (ch.lower() in "aeiou"))      # True counts as 1
    return prefix


text = "Sliding windows and prefix sums"
vp = build_vowel_prefix(text)
print(text[0:7], "->", vp[7] - vp[0])
print(text[8:15], "->", vp[15] - vp[8])
print("total vowels:", vp[-1])
```

```text
Sliding -> 2
windows -> 2
total vowels: 8
```

### 3.3 Equilibrium (pivot) index

*Find an index where the sum of everything to its left equals the sum of everything to its right.* With a prefix table: left sum is `prefix[i]`, right sum is `total - prefix[i+1]`:

```python
def pivot_index(nums):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    total = prefix[-1]
    for i in range(len(nums)):
        left_sum = prefix[i]
        right_sum = total - prefix[i + 1]
        if left_sum == right_sum:
            return i
    return -1


print(pivot_index([1, 7, 3, 6, 5, 6]), pivot_index([1, 2, 3]), pivot_index([2, 1, -1]), pivot_index([]))
```

```text
3 -1 0 -1
```

For `[1, 7, 3, 6, 5, 6]` the pivot is index 3: left `1+7+3 = 11`, right `5+6 = 11`. You can even drop the table and keep just two running numbers (`left_sum` growing and `total - left_sum - x`), a good O(1)-memory exercise.

### 3.4 Product of the rest (prefix and suffix)

*For each position, compute the product of all the other items, without division.* Build a **prefix product** (everything to the left) and a **suffix product** (everything to the right) and multiply them:

```python
def product_except_self(nums):
    n = len(nums)
    result = [1] * n
    running = 1
    for i in range(n):                         # result[i] = product of everything to the left
        result[i] = running
        running *= nums[i]
    running = 1
    for i in range(n - 1, -1, -1):             # multiply in the product of everything to the right
        result[i] *= running
        running *= nums[i]
    return result


print(product_except_self([1, 2, 3, 4]))
print(product_except_self([2, 0, 3]), product_except_self([0, 0]), product_except_self([5]))
```

```text
[24, 12, 8, 6]
[0, 6, 0] [0, 0] [1]
```

This is the "prefix" idea turned around: instead of one table you make two passes, one from each side. It handles zeros correctly because it never divides.

---

## 4. The two-dimensional version

A grid (a matrix) can have a **2D prefix table**: `P[r][c]` is the sum of the rectangle from the top-left corner `(0, 0)` up to, but not including, row `r` and column `c`. Then *any* rectangle sum is four lookups by inclusion–exclusion:

```text
        c1      c2
   r1   +-------+
        |   R   |       sum(R) = P[r2][c2] - P[r1][c2] - P[r2][c1] + P[r1][c1]
   r2   +-------+                (big)       (strip above)  (strip left)  (corner counted twice)
```

Building the table uses the same idea: each cell is the item itself plus the table cell above plus the one on the left, minus the corner that those two share.

```python
class RegionSum:
    def __init__(self, grid):
        rows, cols = len(grid), len(grid[0]) if grid else 0
        self.P = [[0] * (cols + 1) for _ in range(rows + 1)]
        for r in range(rows):
            for c in range(cols):
                self.P[r + 1][c + 1] = (grid[r][c]
                                        + self.P[r][c + 1]          # block above
                                        + self.P[r + 1][c]          # block to the left
                                        - self.P[r][c])             # counted twice

    def sum(self, r1, c1, r2, c2):                                    # rows r1..r2-1, columns c1..c2-1
        P = self.P
        return P[r2][c2] - P[r1][c2] - P[r2][c1] + P[r1][c1]


grid = [
    [3, 0, 1, 4],
    [5, 6, 3, 2],
    [1, 2, 0, 1],
    [4, 1, 0, 1],
]
region = RegionSum(grid)
print("whole grid:", region.sum(0, 0, 4, 4))
print("middle 2x2 (rows 1-2, cols 1-2):", region.sum(1, 1, 3, 3))
print("one cell (row 1, col 2):", region.sum(1, 2, 2, 3))
print("check:", sum(grid[r][c] for r in range(1, 3) for c in range(1, 3)))
```

```text
whole grid: 34
middle 2x2 (rows 1-2, cols 1-2): 11
one cell (row 1, col 2): 3
check: 11
```

The practical use: image processing (box blur, "integral images"), game maps ("how many trees in this area?"), and spreadsheets or reporting cubes ("total sales for this region and these months").

---

## 5. Difference arrays: the inverse trick (range updates)

Prefix sums make **queries** cheap. The mirror image makes **updates** cheap. Suppose you must apply many operations of the form "add `v` to every item between `left` and `right`", and only read the array at the end. Doing each update item by item costs O(length) each.

A **difference array** records only the *changes at the boundaries*: add `v` at `left`, subtract `v` just after `right`. At the end, a prefix sum of the difference array reconstructs the real values:

```python
def apply_updates(size, updates):
    diff = [0] * (size + 1)                       # one spare slot so right+1 is always valid
    for left, right, value in updates:            # add `value` to positions left..right inclusive
        diff[left] += value
        diff[right + 1] -= value
    result, running = [], 0
    for i in range(size):
        running += diff[i]                        # a prefix sum of the differences
        result.append(running)
    return result


updates = [(1, 3, 2), (2, 4, 3), (0, 1, 10)]
print(apply_updates(5, updates))

# Verify against doing it the slow way.
slow = [0] * 5
for left, right, value in updates:
    for i in range(left, right + 1):
        slow[i] += value
print(slow)
```

```text
[10, 12, 5, 5, 3]
[10, 12, 5, 5, 3]
```

Counting the work on a bigger example:

```python
import random

random.seed(5)
size, q = 100000, 1000
updates = []
for _ in range(q):
    a, b = sorted((random.randrange(size), random.randrange(size)))
    updates.append((a, b, random.randint(1, 5)))

slow_ops = sum(b - a + 1 for a, b, _ in updates)
fast_ops = 2 * q + size
print("item-by-item additions:", slow_ops)
print("difference array ops  :", fast_ops)
```

```text
item-by-item additions: 33946849
difference array ops  : 102000
```

The practical shape of this problem: *booking systems* ("add one occupied seat from day 3 to day 9"), *flight bookings*, *"how many meetings overlap at time t"*, and any time you add something to a whole interval.

---

## 6. Prefix sums + hash map: subarray sum equals `k`

This is the problem the sliding window could not solve (negative numbers allowed). *Count the subarrays whose sum equals `k`.*

A subarray from `i` to `j` has sum `prefix[j+1] - prefix[i]`. We want that to equal `k`, i.e. `prefix[i] = prefix[j+1] - k`. So, as we sweep, for the current running total `now` we ask: **"how many earlier prefix values equal `now - k`?"** A hash table (Lesson D4) answers in O(1):

```python
from collections import defaultdict


def count_subarrays_sum_k(nums, k):
    seen = defaultdict(int)
    seen[0] = 1                         # the empty prefix: lets a subarray start at index 0
    running = 0
    count = 0
    for x in nums:
        running += x
        count += seen[running - k]      # earlier prefixes that make a subarray sum to k
        seen[running] += 1
    return count


print(count_subarrays_sum_k([1, 1, 1], 2))
print(count_subarrays_sum_k([3, 4, 7, 2, -3, 1, 4, 2], 7))
print(count_subarrays_sum_k([1, -1, 1, -1], 0), count_subarrays_sum_k([], 0), count_subarrays_sum_k([5], 5))
```

```text
2
4
4 0 1
```

The line `seen[0] = 1` is the part most people forget. Without it, a subarray starting at index 0 (running total itself equals `k`) is never counted. Let's see the bug:

```python
from collections import defaultdict


def count_buggy(nums, k):
    seen = defaultdict(int)                 # BUG: forgot seen[0] = 1
    running = count = 0
    for x in nums:
        running += x
        count += seen[running - k]
        seen[running] += 1
    return count


print(count_buggy([5], 5), count_buggy([1, 1, 1], 2))
```

```text
0 1
```

Both answers are wrong (the correct ones are 1 and 2): the subarray `[5]` is lost, and so is the subarray `[1, 1]` that starts at index 0. Only the one starting at index 1 is found.

Let's trace one run so the mechanism is visible:

```python
from collections import defaultdict

nums, k = [3, 4, 7, 2, -3, 1, 4, 2], 7
seen = defaultdict(int)
seen[0] = 1
running = count = 0
print(f"{'x':>3} {'running':>8} {'need earlier':>13} {'matches':>8} {'count':>6}")
for x in nums:
    running += x
    matches = seen[running - k]
    count += matches
    seen[running] += 1
    print(f"{x:>3} {running:>8} {running - k:>13} {matches:>8} {count:>6}")
```

```text
  x  running  need earlier  matches  count
  3        3            -4        0      0
  4        7             0        1      1
  7       14             7        1      2
  2       16             9        0      2
 -3       13             6        0      2
  1       14             7        1      3
  4       18            11        0      3
  2       20            13        1      4
```

Each row says: "the prefix total is now `running`; a subarray ending here sums to 7 for every earlier moment when the total was `running - 7`".

### 6.1 Variations on the same theme

The "remember earlier prefix values in a hash map" move solves a family of problems. Change what you store and what you look for:

**Longest subarray with sum `k`** (store the *first index* of each prefix value):

```python
def longest_subarray_sum_k(nums, k):
    first_index = {0: -1}                       # the empty prefix ends before index 0
    running = best = 0
    for i, x in enumerate(nums):
        running += x
        if running - k in first_index:
            best = max(best, i - first_index[running - k])
        first_index.setdefault(running, i)      # keep the EARLIEST index so the subarray is longest
    return best


print(longest_subarray_sum_k([1, -1, 5, -2, 3], 3))
print(longest_subarray_sum_k([-2, -1, 2, 1], 1), longest_subarray_sum_k([1, 2], 10))
```

```text
4
2 0
```

**Subarrays whose sum is divisible by `k`** (two prefixes with the same *remainder* give a divisible difference):

```python
from collections import defaultdict


def count_divisible(nums, k):
    seen = defaultdict(int)
    seen[0] = 1
    running = count = 0
    for x in nums:
        running = (running + x) % k              # Python's % is always >= 0 for a positive k
        count += seen[running]
        seen[running] += 1
    return count


print(count_divisible([4, 5, 0, -2, -3, 1], 5))
print(count_divisible([5], 9), count_divisible([-1, 2, 9], 2))
```

```text
7
0 2
```

**Longest balanced binary subarray** (equal number of 0s and 1s): replace each 0 by −1 and look for the longest subarray with sum 0, which is the same as the first-index solution above with `k = 0`:

```python
def longest_balanced(bits):
    first_index = {0: -1}
    running = best = 0
    for i, bit in enumerate(bits):
        running += 1 if bit == 1 else -1
        if running in first_index:
            best = max(best, i - first_index[running])
        else:
            first_index[running] = i
    return best


print(longest_balanced([0, 1]), longest_balanced([0, 1, 0, 0, 1, 1, 0]), longest_balanced([1, 1, 1]), longest_balanced([]))
```

```text
2 6 0 0
```

---

## 7. Choosing between sliding window and prefix sums

| | Sliding window | Prefix sums |
|---|---|---|
| Memory | O(1) | O(n) |
| Queries | one pass, one question | many arbitrary range queries in O(1) |
| Negative numbers | usually **no** | **yes** |
| Needs monotonic validity | **yes** | no |
| Handles updates in the middle | no | no (Fenwick and segment trees do; see the note below) |

Rule of thumb: if the question is "longest/shortest window with property P" and the numbers are non-negative, try a window first. If you must answer *many* range questions, or negative numbers appear, or the question is "how many subarrays …", reach for prefix sums, often paired with a hash map.

One more limitation: a prefix table is **static**. If an item changes, every prefix after it is out of date, and rebuilding costs O(n). Structures that handle updates plus queries (Fenwick trees, segment trees) are beyond this course, but they are the next step when this matters.

---

## 8. Stress-testing

```python
import random
from collections import defaultdict


def count_fast(nums, k):
    seen = defaultdict(int)
    seen[0] = 1
    running = count = 0
    for x in nums:
        running += x
        count += seen[running - k]
        seen[running] += 1
    return count


def count_brute(nums, k):
    return sum(1 for i in range(len(nums)) for j in range(i + 1, len(nums) + 1) if sum(nums[i:j]) == k)


def longest_fast(nums, k):
    first, running, best = {0: -1}, 0, 0
    for i, x in enumerate(nums):
        running += x
        if running - k in first:
            best = max(best, i - first[running - k])
        first.setdefault(running, i)
    return best


def longest_brute(nums, k):
    best = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums) + 1):
            if sum(nums[i:j]) == k:
                best = max(best, j - i)
    return best


random.seed(21)
for case in range(3000):
    nums = [random.randint(-4, 4) for _ in range(random.randint(0, 9))]
    k = random.randint(-5, 5)
    assert count_fast(nums, k) == count_brute(nums, k), (nums, k)
    assert longest_fast(nums, k) == longest_brute(nums, k), (nums, k)

    size = random.randint(1, 6)
    ups = []
    for _ in range(random.randint(0, 5)):
        a = random.randrange(size)
        b = random.randrange(a, size)
        ups.append((a, b, random.randint(-3, 3)))
    slow = [0] * size
    for a, b, v in ups:
        for i in range(a, b + 1):
            slow[i] += v
    diff = [0] * (size + 1)
    for a, b, v in ups:
        diff[a] += v
        diff[b + 1] -= v
    out, run = [], 0
    for i in range(size):
        run += diff[i]
        out.append(run)
    assert out == slow, (size, ups)
print("3000 random cases: prefix-sum solutions agree with brute force")
```

```text
3000 random cases: prefix-sum solutions agree with brute force
```

---

## 9. Where this appears in the real world

- **Reporting and analytics.** "Cumulative sales to date", "year-to-date", running balances: they are prefix sums. A period-over-period figure is a *difference of two cumulative values*, exactly `prefix[right] - prefix[left]`.
- **SAP.** Account balances are built from line items: the closing balance of a period is the opening balance plus the postings, and the balance between two dates is a difference of two cumulative balances. Planning and CO reports aggregate across periods and cost centres the same way. The 2D table of Section 4 is the shape of a cross-tab report (cost centre × period).
- **Databases.** Window functions such as `SUM(amount) OVER (ORDER BY date)` compute exactly a running total; cumulative histograms and percentile estimates are prefix sums over counts.
- **Image and map processing.** Integral images (2D prefix sums) let a box filter or a feature detector compute any rectangle's total in constant time.
- **Booking and capacity.** The difference array of Section 5 answers "how many rooms are occupied on each night" after many overlapping reservations without ever looping per night per booking. Scheduling checks like "is any time slot over capacity" use it.
- **Agentic AI.** An agent that tracks tokens used across a conversation keeps a running total and can find the tokens spent between two steps by subtraction. Budget tracking and usage metering for LLM calls are cumulative sums with range queries.
- **TaskDesk (Phase 6).** A report such as "tasks completed per day, and the cumulative total" is a prefix sum over the daily counts.

---

## ✅ Takeaways

- A **prefix-sum array** `prefix[i]` holds the sum of the first `i` items, with a leading `0`. Build it once in O(n).
- **Range sum** of `nums[left:right]` = `prefix[right] - prefix[left]` in O(1). Pre-processing pays off when many queries follow.
- It works for any operation that can be *undone* (sums, counts, XOR). `itertools.accumulate` builds it for you.
- **Prefix + suffix** products solve "everything except me" without division.
- **2D prefix sums** give any rectangle in four lookups by inclusion–exclusion.
- **Difference arrays** are the reverse: many range *updates* in O(1) each, then one prefix pass to read the result.
- **Prefix sum + hash map** handles "subarray with sum k" (including negatives): look up `running - k` among earlier prefixes. Remember `seen[0] = 1`.
- Change what the map stores for variations: counts (how many), first index (longest), remainders (divisible by k), ±1 for balanced 0/1.
- Prefix sums are **static**: if the data changes, the table must be rebuilt.

---

## 🎯 Checkpoint D7

**Q1**

```python
# Q1
from itertools import accumulate

nums = [2, 4, 1, 3, 5]
prefix = [0, *accumulate(nums)]
print(prefix)
print(prefix[4] - prefix[1], prefix[5] - prefix[0], prefix[2] - prefix[2])
```

**Q2**

```python
# Q2
def pivot(nums):
    total = sum(nums)
    left = 0
    for i, x in enumerate(nums):
        if left == total - left - x:
            return i
        left += x
    return -1

print(pivot([2, 1, -1]), pivot([1, 2, 3]), pivot([1, 7, 3, 6, 5, 6]))
```

**Q3**

```python
# Q3
def apply(size, updates):
    diff = [0] * (size + 1)
    for l, r, v in updates:
        diff[l] += v
        diff[r + 1] -= v
    out, run = [], 0
    for i in range(size):
        run += diff[i]
        out.append(run)
    return out

print(apply(6, [(0, 2, 5), (1, 4, 3), (3, 5, -2)]))
```

**Q4**

```python
# Q4
from collections import defaultdict

def count(nums, k):
    seen = defaultdict(int)
    seen[0] = 1
    run = c = 0
    for x in nums:
        run += x
        c += seen[run - k]
        seen[run] += 1
    return c

print(count([1, 2, 3], 3), count([1, -1, 0], 0), count([2, 2, 2], 4))
```

**Q5 — explain in words:** Why does the prefix array have `n + 1` entries and start with `0`? What goes wrong if you start it at `nums[0]` instead?

**Q6 — explain in words:** In "subarray sum equals k", why do we need `seen[0] = 1` before the loop? Describe a small input where leaving it out gives the wrong answer.

**Q7 — explain in words:** Give two reasons why the "subarray sum equals k" problem cannot be solved with the sliding-window technique of the previous lesson, and say which property of prefix sums fixes the problem.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[0, 2, 6, 7, 10, 15]
8 15 0
```

`prefix` is `[0, 2, 6, 7, 10, 15]`. `prefix[4] - prefix[1]` is the sum of `nums[1:4]` = 4 + 1 + 3 = 8. `prefix[5] - prefix[0]` is the whole array, 15. `prefix[2] - prefix[2]` is an empty range, 0.

**Q2**

```text
0 -1 3
```

`[2, 1, -1]` has a pivot at index 0 (left sum 0, right sum 1 + (−1) = 0). `[1, 2, 3]` has none. `[1, 7, 3, 6, 5, 6]` has its pivot at index 3 (11 on both sides). This version keeps only a running `left`, so it uses O(1) extra memory.

**Q3**

```text
[5, 8, 8, 1, 1, -2]
```

Position by position: index 0 gets +5; index 1 gets +5 and +3; index 2 gets +5 and +3; index 3 gets +3 and −2; index 4 gets +3 and −2; index 5 gets −2. That gives `[5, 8, 8, 1, 1, -2]`.

**Q4**

```text
2 3 2
```

For `[1, 2, 3]` with `k = 3` the subarrays `[1, 2]` and `[3]` qualify. For `[1, -1, 0]` with `k = 0` the subarrays `[1, -1]`, `[0]` and `[1, -1, 0]` qualify. For `[2, 2, 2]` with `k = 4` the two overlapping subarrays `[2, 2]` count separately.

**Q5**

The extra leading `0` stands for "the sum of zero items", so that `prefix[right] - prefix[left]` works even when the range starts at index 0 (`left = 0`) and for empty ranges (`left == right`). If the table started at `nums[0]` you would need a special case: "if left is 0 use `prefix[right]` as it is, otherwise subtract". Special cases are where off-by-one bugs live. The extra slot makes the formula uniform for every range.

**Q6**

The entry `seen[0] = 1` represents the empty prefix before the first item. When the running total itself equals `k`, the subarray that starts at index 0 must be counted, and that happens because `running - k == 0` finds this entry. For example, `count([5], 5)` must be 1: after reading 5 the running total is 5, we look for `5 - 5 = 0` among earlier prefixes. Without the initial entry nothing is found and the answer is 0.

**Q7**

First, the sliding window only works when growing the window moves the sum in one direction and shrinking moves it in the other, which requires all numbers to be non-negative; with negative numbers adding an item can reduce the sum, so you cannot know whether to grow or shrink. Second, the question asks for *equality* with `k`, and an exact match can occur at several different window shapes, so no monotonic rule tells you which pointer to move. Prefix sums turn "sum of a subarray" into "difference of two numbers", which does not care about signs; then a hash map answers "has an earlier prefix with value `running - k` occurred?" in O(1) for every position.

</details>

**Next: Lesson D8 — Stack. A last-in, first-out structure, behind undo, bracket matching, expression evaluation and the call stack itself.**

---

# Lesson D8 — Stack

So far every structure we met let you reach any position: `nums[i]`, `table[key]`. A **stack** deliberately takes that freedom away. You may only add and remove at **one end**, the *top*. This restriction is not a weakness; it is exactly what makes stacks the right tool for anything that must be *undone in reverse order*: nested brackets, undo history, function calls, backtracking.

> **Analogy: a stack of plates at a buffet.**
> You put a clean plate on top; you take a plate from the top. You cannot pull one out of the middle without lifting everything above it. The last plate placed is the first plate taken: **LIFO, last in, first out**.

---

## 1. The operations

| Operation | Meaning | Cost (good implementation) |
|-----------|---------|----------------------------|
| `push(x)` | place `x` on top | O(1) (amortised for an array) |
| `pop()` | remove and return the top | O(1) |
| `peek()` | look at the top without removing | O(1) |
| `is_empty()` / `len` | is anything there? | O(1) |

In Python the humble `list` is already a perfectly good stack: `append` pushes and `pop()` pops from the end, both amortised O(1) (Lesson D2):

```python
stack = []
stack.append("a")                  # push
stack.append("b")
stack.append("c")
print(stack, "top:", stack[-1])    # peek
print(stack.pop(), stack.pop())    # pop twice: c then b
print(stack, len(stack))
stack.pop()
print(stack, bool(stack))
```

```text
['a', 'b', 'c'] top: c
c b
['a'] 1
[] False
```

Popping from an **empty** list raises `IndexError`, so a robust stack checks first (or handles the exception):

```python
stack = []
try:
    stack.pop()
except IndexError as error:
    print("IndexError:", error)
```

```text
IndexError: pop from empty list
```

> **Do not use `list.insert(0, x)` / `list.pop(0)` as a stack.** Working at the *front* of a list costs O(n) every time because all items shift (Lesson D2). Always treat the **end** of the list as the top.

---

## 2. Building a stack from scratch

### 2.1 An array-backed stack

A class wraps the list and exposes only the stack operations. It protects callers from accidentally using the list's other powers:

```python
class EmptyStackError(Exception):
    pass


class ArrayStack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise EmptyStackError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise EmptyStackError("peek at empty stack")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)

    def __repr__(self):
        return f"ArrayStack({self._items})"


s = ArrayStack()
for word in ("one", "two", "three"):
    s.push(word)
print(s, len(s), s.peek())
print(s.pop(), s.pop(), s.pop(), s.is_empty())
try:
    s.pop()
except EmptyStackError as error:
    print("error:", error)
```

```text
ArrayStack(['one', 'two', 'three']) 3 three
three two one True
error: pop from empty stack
```

### 2.2 A linked stack (preview of Lesson D10)

The same interface can be built from **nodes**, each pointing to the one beneath it. There is no resizing at all: a push creates one node and a pop discards one. Every operation is **truly** O(1), not amortised:

```python
class EmptyStackError(Exception):
    pass


class Node:
    def __init__(self, value, below):
        self.value = value
        self.below = below                  # the node underneath, or None


class LinkedStack:
    def __init__(self):
        self._top = None
        self._size = 0

    def push(self, value):
        self._top = Node(value, self._top)
        self._size += 1

    def pop(self):
        if self._top is None:
            raise EmptyStackError("pop from empty stack")
        value = self._top.value
        self._top = self._top.below
        self._size -= 1
        return value

    def peek(self):
        if self._top is None:
            raise EmptyStackError("peek at empty stack")
        return self._top.value

    def __len__(self):
        return self._size


ls = LinkedStack()
for n in (1, 2, 3):
    ls.push(n)
print(len(ls), ls.peek(), ls.pop(), ls.pop(), len(ls))
```

```text
3 3 3 2 1
```

In Python you will almost always use the list, which is faster in practice (contiguous memory, no per-node objects). The linked version matters when you need to understand *why* push/pop are O(1) without any resizing, and as practice for Lesson D10.

---

## 3. Classic use 1: matching brackets

*Is a string of brackets properly nested?* `"{[()]}"` is, `"([)]"` is not, `"(("` is not.

The rule: every closing bracket must match the **most recent unclosed** opening bracket. "Most recent" is exactly what a stack gives you:

```python
def is_balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False                      # closing with nothing open, or the wrong kind
    return not stack                              # leftovers mean something was never closed


for s in ("{[()]}", "([)]", "((", "", "a(b)c[d]{e}", ")(", "{[}]"):
    print(f"{s!r:>14} {is_balanced(s)}")
```

```text
      '{[()]}' True
        '([)]' False
          '((' False
            '' True
 'a(b)c[d]{e}' True
          ')(' False
        '{[}]' False
```

Three different failure modes are caught by three different lines: an unmatched closer (`")("` finds an empty stack), a crossed pair (`"([)]"` pops the wrong kind), and unclosed openers (`"(("` leaves items on the stack).

### Take a moment and predict it

How does the stack change while checking `"{[()]}"`? Fill in the table mentally, then run the trace:

```python
text = "{[()]}"
pairs = {")": "(", "]": "[", "}": "{"}
stack = []
for ch in text:
    if ch in "([{":
        stack.append(ch)
        action = "push"
    else:
        popped = stack.pop()
        action = f"pop {popped!r}, matches {ch!r}: {popped == pairs[ch]}"
    print(f"{ch}  {action:<28} stack={''.join(stack)!r}")
```

Take a moment and predict it.

```text
{  push                         stack='{'
[  push                         stack='{['
(  push                         stack='{[('
)  pop '(', matches ')': True   stack='{['
]  pop '[', matches ']': True   stack='{'
}  pop '{', matches '}': True   stack=''
```

The stack grows as brackets nest deeper and shrinks as they close. Its **height is the nesting depth**.

### Reporting *where* the error is

A compiler or linter must say *where* the problem is. Push the **position** along with the bracket:

```python
def find_bracket_error(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []                                        # (character, position)
    for position, ch in enumerate(text):
        if ch in "([{":
            stack.append((ch, position))
        elif ch in pairs:
            if not stack:
                return f"position {position}: unexpected {ch!r}"
            opener, where = stack.pop()
            if opener != pairs[ch]:
                return f"position {position}: {ch!r} does not match {opener!r} opened at {where}"
    if stack:
        opener, where = stack[-1]
        return f"position {where}: {opener!r} is never closed"
    return "ok"


for s in ("{[()]}", "([)]", "(()", "x)", "foo(bar[1]"):
    print(f"{s!r:>14} -> {find_bracket_error(s)}")
```

```text
      '{[()]}' -> ok
        '([)]' -> position 2: ')' does not match '[' opened at 1
         '(()' -> position 0: '(' is never closed
          'x)' -> position 1: unexpected ')'
  'foo(bar[1]' -> position 3: '(' is never closed
```

---

## 4. Classic use 2: undo and redo

A text editor, a drawing app, a form wizard: **undo** pops the most recent action. **Redo** needs a *second* stack that holds what was undone. Performing a *new* action clears the redo stack (the old future is gone):

```python
class Editor:
    def __init__(self):
        self.text = ""
        self.undo_stack = []
        self.redo_stack = []

    def type(self, chunk):
        self.undo_stack.append(self.text)
        self.text += chunk
        self.redo_stack.clear()                # a new action invalidates the "future"

    def undo(self):
        if self.undo_stack:
            self.redo_stack.append(self.text)
            self.text = self.undo_stack.pop()

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.text)
            self.text = self.redo_stack.pop()


e = Editor()
e.type("Hello")
e.type(", world")
e.type("!")
print(repr(e.text))
e.undo(); e.undo()
print(repr(e.text))
e.redo()
print(repr(e.text))
e.type(" Bye")                                  # new action: redo history is discarded
e.redo()
print(repr(e.text), "| redo available:", bool(e.redo_stack))
```

```text
'Hello, world!'
'Hello'
'Hello, world'
'Hello, world Bye' | redo available: False
```

Storing the whole text on every step is simple but memory-hungry; real editors push small **commands** (insert "!" at position 12) that know how to reverse themselves. The two-stack structure is the same.

---

## 5. Classic use 3: evaluating expressions

### 5.1 Postfix (reverse Polish) notation

Humans write *infix*: `3 + 4 * 2`. It needs precedence rules and brackets. *Postfix* writes the operator after its operands: `3 4 2 * +`. It needs **no precedence rules and no brackets**, and a stack evaluates it in one left-to-right pass: numbers are pushed; an operator pops two numbers, applies itself, and pushes the result.

```python
def eval_postfix(tokens):
    stack = []
    operations = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b,
    }
    for token in tokens:
        if token in operations:
            right = stack.pop()                     # the second operand is on top
            left = stack.pop()
            stack.append(operations[token](left, right))
        else:
            stack.append(float(token))
    if len(stack) != 1:
        raise ValueError(f"malformed expression, stack = {stack}")
    return stack[0]


print(eval_postfix("3 4 2 * +".split()))            # 3 + 4 * 2
print(eval_postfix("5 1 2 + 4 * + 3 -".split()))    # 5 + (1 + 2) * 4 - 3
print(eval_postfix("10 2 8 * + 3 -".split()))
```

```text
11.0
14.0
23.0
```

Note the order: **the first value popped is the right operand**. For `-` and `/` getting that backwards changes the answer (`4 2 -` must be 2, not −2).

### 5.2 Converting infix to postfix (the shunting-yard algorithm)

Edsger Dijkstra's algorithm reads an ordinary expression and produces postfix, using a stack of **pending operators**:

- A number goes straight to the output.
- An operator waits on the stack, but first any operator already on the stack with **higher or equal precedence** is popped to the output (it binds tighter, so it goes first).
- `(` is pushed; `)` pops operators to the output until the matching `(`.

```python
PRECEDENCE = {"+": 1, "-": 1, "*": 2, "/": 2}


def eval_postfix(tokens):                                  # the evaluator from Section 5.1, shortened
    stack = []
    for token in tokens:
        if token in PRECEDENCE:
            right, left = stack.pop(), stack.pop()
            stack.append({"+": left + right, "-": left - right, "*": left * right, "/": left / right}[token])
        else:
            stack.append(float(token))
    return stack[0]


def to_postfix(expression):
    output, operators = [], []
    for token in expression.split():
        if token in PRECEDENCE:
            while operators and operators[-1] != "(" and PRECEDENCE[operators[-1]] >= PRECEDENCE[token]:
                output.append(operators.pop())
            operators.append(token)
        elif token == "(":
            operators.append(token)
        elif token == ")":
            while operators[-1] != "(":
                output.append(operators.pop())
            operators.pop()                              # discard the "("
        else:
            output.append(token)
    while operators:
        output.append(operators.pop())
    return output


for expr in ("3 + 4 * 2", "( 3 + 4 ) * 2", "10 - 4 - 3", "8 / 4 / 2", "2 * ( 3 + 4 ) - 5"):
    postfix = to_postfix(expr)
    print(f"{expr:<20} -> {' '.join(postfix):<18} = {eval_postfix(postfix)}")
```

```text
3 + 4 * 2            -> 3 4 2 * +          = 11.0
( 3 + 4 ) * 2        -> 3 4 + 2 *          = 14.0
10 - 4 - 3           -> 10 4 - 3 -         = 3.0
8 / 4 / 2            -> 8 4 / 2 /          = 1.0
2 * ( 3 + 4 ) - 5    -> 2 3 4 + * 5 -      = 9.0
```

Using `>=` (rather than `>`) makes equal-precedence operators evaluate left to right: `10 - 4 - 3` is `(10 - 4) - 3 = 3`, not `10 - (4 - 3) = 9`.

This pairing (parse with one stack, evaluate with another) is how calculators, spreadsheets and the formula engines inside tools like SAP's expression parsers work in principle.

---

## 6. The call stack: why recursion needs a stack

Every time a function is called, Python records *where to come back to* and the function's local variables in a **frame**, and pushes it onto the **call stack**. When the function returns, its frame is popped.

```python
def countdown(n):
    if n == 0:
        print("liftoff; stack depth here:", depth())
        return
    countdown(n - 1)


import sys


def depth():
    frame, count = sys._getframe(), 0
    while frame:
        count += 1
        frame = frame.f_back
    return count


print("depth at top level:", depth())
countdown(5)
```

```text
depth at top level: 2
liftoff; stack depth here: 8
```

Each call to `countdown` adds one frame (five nested calls plus the final one for `n == 0`). The stack depth is limited, which is why recursion that goes too deep ends with `RecursionError`:

```python
import sys

print("limit:", sys.getrecursionlimit())


def runaway(n):
    return runaway(n + 1)


try:
    runaway(0)
except RecursionError as error:
    print("RecursionError:", str(error)[:40])
```

```text
limit: 1000
RecursionError: maximum recursion depth exceeded
```

Anything recursion can do, an explicit stack can do too. Replacing recursion by a loop with your own stack is a common way to avoid the limit. Here is a recursive and an iterative **depth-first traversal** of a nested structure:

```python
def flatten_recursive(nested):
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten_recursive(item))
        else:
            result.append(item)
    return result


def flatten_iterative(nested):
    result = []
    stack = [iter(nested)]                      # a stack of iterators: "where am I in each level?"
    while stack:
        try:
            item = next(stack[-1])
        except StopIteration:
            stack.pop()                         # this level is finished: return to the one above
            continue
        if isinstance(item, list):
            stack.append(iter(item))            # descend
        else:
            result.append(item)
    return result


data = [1, [2, [3, [4, 5]], 6], [[7]], 8]
print(flatten_recursive(data))
print(flatten_iterative(data))

deep = []
for _ in range(5000):
    deep = [deep, 1]
print("iterative handles depth 5000:", len(flatten_iterative(deep)))
try:
    flatten_recursive(deep)
except RecursionError:
    print("recursive version: RecursionError")
```

```text
[1, 2, 3, 4, 5, 6, 7, 8]
[1, 2, 3, 4, 5, 6, 7, 8]
iterative handles depth 5000: 5000
recursive version: RecursionError
```

We will lean on this when we reach trees and graphs: depth-first traversal *is* a stack, whether the call stack or one you write.

---

## 7. Classic use 4: the monotonic stack

A **monotonic stack** keeps its items in sorted order (always increasing or always decreasing from bottom to top). Before pushing a new item, you pop everything that would violate the order. Each item is pushed once and popped once, so the whole process is **O(n)**, though a `while` loop sits inside a `for` (the same amortised argument as the sliding window).

It answers questions of the form "for each item, where is the next larger/smaller one?".

### 7.1 Next greater element

*For each number, find the next number to its right that is larger (or −1).* The stack holds numbers still **waiting** for a larger value. When a new number arrives, it resolves everyone on the stack smaller than itself:

```python
def next_greater(nums):
    result = [-1] * len(nums)
    waiting = []                                  # indices whose answer is not yet known
    for i, x in enumerate(nums):
        while waiting and nums[waiting[-1]] < x:
            result[waiting.pop()] = x             # x is the first larger value to their right
        waiting.append(i)
    return result


print(next_greater([2, 1, 2, 4, 3]))
print(next_greater([5, 4, 3]), next_greater([1, 2, 3]), next_greater([]))
```

```text
[4, 2, 4, -1, -1]
[-1, -1, -1] [2, 3, -1] []
```

### 7.2 Daily temperatures

*For each day, how many days until a warmer day?* The same pattern, recording distances instead of values:

```python
def days_until_warmer(temps):
    answer = [0] * len(temps)
    waiting = []
    for day, t in enumerate(temps):
        while waiting and temps[waiting[-1]] < t:
            earlier = waiting.pop()
            answer[earlier] = day - earlier
        waiting.append(day)
    return answer


print(days_until_warmer([73, 74, 75, 71, 69, 72, 76, 73]))
```

```text
[1, 1, 4, 2, 1, 1, 0, 0]
```

A brute force would scan forward for each day: O(n²). Count the work on an awkward input:

```python
def brute_scans(temps):
    steps = 0
    for i in range(len(temps)):
        for j in range(i + 1, len(temps)):
            steps += 1
            if temps[j] > temps[i]:
                break
    return steps


def stack_steps(temps):
    steps, waiting = 0, []
    for day, t in enumerate(temps):
        while waiting and temps[waiting[-1]] < t:
            waiting.pop()
            steps += 1
        waiting.append(day)
        steps += 1
    return steps


for n in (100, 1000, 3000):
    cooling = list(range(n, 0, -1))                 # always getting colder: no day ever has a warmer day after it
    print(f"n={n:>5}  brute force: {brute_scans(cooling):>8}  monotonic stack: {stack_steps(cooling):>6}")
```

```text
n=  100  brute force:     4950  monotonic stack:    100
n= 1000  brute force:   499500  monotonic stack:   1000
n= 3000  brute force:  4498500  monotonic stack:   3000
```

### 7.3 Largest rectangle in a histogram

*Given bar heights, find the area of the largest rectangle that fits entirely inside the bars.* For each bar we need to know how far it can stretch left and right before meeting a shorter bar. A stack of increasing heights finds both boundaries in one pass. When a bar is popped, the bar *below it on the stack* is the nearest shorter bar on the left, and the bar that caused the pop is the nearest shorter on the right:

```python
def largest_rectangle(heights):
    stack = []                                     # indices of bars with increasing heights
    best = 0
    for i, h in enumerate(heights + [0]):          # a final 0-height bar flushes the stack
        while stack and heights[stack[-1]] >= h:
            height = heights[stack.pop()]
            left_edge = stack[-1] if stack else -1  # nearest shorter bar to the left
            width = i - left_edge - 1
            best = max(best, height * width)
        stack.append(i)
    return best


print(largest_rectangle([2, 1, 5, 6, 2, 3]))        # height 5 over the two bars 5 and 6: 5 * 2 = 10
print(largest_rectangle([2, 4]), largest_rectangle([1, 1, 1, 1]), largest_rectangle([5]), largest_rectangle([]))
```

```text
10
4 4 5 0
```

---

## 8. More stack problems

### 8.1 A stack that knows its minimum

*Design a stack where `push`, `pop` and `get_min` are all O(1).* The trick: each entry stores the minimum **at the time it was pushed**:

```python
class MinStack:
    def __init__(self):
        self._items = []                           # pairs: (value, minimum of the stack up to here)

    def push(self, value):
        current_min = min(value, self._items[-1][1]) if self._items else value
        self._items.append((value, current_min))

    def pop(self):
        return self._items.pop()[0]

    def get_min(self):
        return self._items[-1][1]


ms = MinStack()
for v in (5, 3, 7, 3, 2, 8):
    ms.push(v)
    print(f"push {v}: min = {ms.get_min()}")
for _ in range(3):
    print(f"pop {ms.pop()}: min = {ms.get_min()}")
```

```text
push 5: min = 5
push 3: min = 3
push 7: min = 3
push 3: min = 3
push 2: min = 2
push 8: min = 2
pop 8: min = 2
pop 2: min = 3
pop 3: min = 3
```

Because the minimum is stored *with* the entry, popping automatically "restores" the previous minimum. No search needed.

### 8.2 Decode a nested repetition: `3[a2[c]]`

*`k[text]` means text repeated k times. Decode `"3[a2[c]]"` into `"accaccacc"`.* On `[` we must save our current progress and start fresh; on `]` we restore the saved progress. A stack of saved states is the natural fit:

```python
def decode(text):
    stack = []                                      # saved (text_so_far, repeat_count)
    current = ""
    number = 0
    for ch in text:
        if ch.isdigit():
            number = number * 10 + int(ch)
        elif ch == "[":
            stack.append((current, number))
            current, number = "", 0
        elif ch == "]":
            previous, repeat = stack.pop()
            current = previous + current * repeat
        else:
            current += ch
    return current


print(decode("3[a2[c]]"))
print(decode("2[ab]3[c]"), decode("10[x]"), decode("abc"), decode("2[a2[b2[c]]]"))
```

```text
accaccacc
ababccc xxxxxxxxxx abc abccbccabccbcc
```

### 8.3 Simplify a file path

*Convert a Unix path with `.` and `..` into its canonical form.* Each path segment is pushed, `..` pops, `.` and empty segments are ignored:

```python
def simplify_path(path):
    stack = []
    for part in path.split("/"):
        if part == "..":
            if stack:
                stack.pop()
        elif part and part != ".":
            stack.append(part)
    return "/" + "/".join(stack)


for p in ("/home/", "/a/./b/../../c/", "/../", "/a//b///c", "/"):
    print(f"{p!r:>22} -> {simplify_path(p)!r}")
```

```text
              '/home/' -> '/home'
     '/a/./b/../../c/' -> '/c'
                '/../' -> '/'
           '/a//b///c' -> '/a/b/c'
                   '/' -> '/'
```

### 8.4 Validate a push/pop sequence

*Given the order in which numbers are pushed and a proposed pop order, could that pop order actually happen?* Simulate: push in order; whenever the top equals the next expected pop, pop it.

```python
def valid_sequence(pushed, popped):
    stack = []
    j = 0
    for x in pushed:
        stack.append(x)
        while stack and j < len(popped) and stack[-1] == popped[j]:
            stack.pop()
            j += 1
    return j == len(popped)


print(valid_sequence([1, 2, 3, 4, 5], [4, 5, 3, 2, 1]))
print(valid_sequence([1, 2, 3, 4, 5], [4, 3, 5, 1, 2]))
```

```text
True
False
```

The second order is impossible: after popping 4 and 3 and 5, item 2 is on top of item 1, so 2 must leave before 1.

---

## 9. Stress-testing the monotonic stack

```python
import random


def next_greater_fast(nums):
    result = [-1] * len(nums)
    waiting = []
    for i, x in enumerate(nums):
        while waiting and nums[waiting[-1]] < x:
            result[waiting.pop()] = x
        waiting.append(i)
    return result


def next_greater_brute(nums):
    result = []
    for i in range(len(nums)):
        found = -1
        for j in range(i + 1, len(nums)):
            if nums[j] > nums[i]:
                found = nums[j]
                break
        result.append(found)
    return result


def largest_rect_fast(heights):
    stack, best = [], 0
    for i, h in enumerate(heights + [0]):
        while stack and heights[stack[-1]] >= h:
            height = heights[stack.pop()]
            left = stack[-1] if stack else -1
            best = max(best, height * (i - left - 1))
        stack.append(i)
    return best


def largest_rect_brute(heights):
    best = 0
    for i in range(len(heights)):
        for j in range(i, len(heights)):
            best = max(best, min(heights[i:j + 1]) * (j - i + 1))
    return best


def balanced_fast(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif not stack or stack.pop() != pairs[ch]:
            return False
    return not stack


def balanced_brute(text):
    previous = None
    while previous != text:                       # keep deleting adjacent matching pairs
        previous = text
        for pair in ("()", "[]", "{}"):
            text = text.replace(pair, "")
    return text == ""


random.seed(8)
for case in range(3000):
    nums = [random.randint(0, 6) for _ in range(random.randint(0, 9))]
    assert next_greater_fast(nums) == next_greater_brute(nums), nums
    assert largest_rect_fast(nums) == largest_rect_brute(nums), nums
    brackets = "".join(random.choice("()[]{}") for _ in range(random.randint(0, 8)))
    assert balanced_fast(brackets) == balanced_brute(brackets), brackets
print("3000 random cases: stack solutions agree with brute force")
```

```text
3000 random cases: stack solutions agree with brute force
```

The brute force for brackets is a nice independent check: keep deleting adjacent matched pairs `()`, `[]`, `{}`; the string is balanced exactly when it vanishes completely. Two completely different algorithms agreeing on thousands of inputs is strong evidence.

---

## 10. Recognising a stack problem

Reach for a stack when you see:

- **Matching or nesting**: brackets, tags, nested structures.
- **"Most recent unresolved thing"**: the last opened, the last undone, the last visited.
- **Undo / backtrack / return to where you were**.
- **"Next greater/smaller element"**, "span", "how far until...": a monotonic stack.
- **Reversal**: reading something backwards (pushing everything then popping reverses the order).
- **Evaluating or parsing** nested expressions.
- **Replacing recursion** with iteration.

Common mistakes:

- Popping or peeking at an empty stack (always check or catch).
- Using the **front** of a Python list as the top (O(n)).
- Forgetting leftovers after the loop (`return not stack`).
- In monotonic stacks, mixing up `<` vs `<=` (strictness decides how ties behave).
- Reversed operand order when popping two operands.

---

## 11. Where this appears in the real world

- **Every programming language.** The call stack of Section 6 holds the frames of the running functions; a traceback printed on an error is a view of that stack from top to bottom.
- **Browsers and editors.** Back/forward buttons are two stacks (Section 4). The undo history of any editor, design tool or spreadsheet is a stack of commands.
- **Parsers and compilers.** Matching brackets and tags (HTML, JSON, XML, ABAP `IF`/`ENDIF` and `LOOP`/`ENDLOOP`), converting expressions, and evaluating formulas rely on stacks. When you validate a JSON payload coming from an LLM before using it, a bracket stack is exactly what the validator does.
- **SAP.** The ABAP runtime keeps a call stack (the debugger shows it as "Debugger Stack"), and a short dump (`ST22`) reports it. Formula and rule evaluation in pricing procedures and planning functions evaluate expressions via postfix-like stacks.
- **Depth-first search.** Exploring a graph or a file tree, solving a maze or a puzzle by backtracking (later lessons), keeps a stack of "places to come back to".
- **Agentic AI.** An agent that works on a task, spawns a sub-task and returns to the parent is operating a stack of tasks. Nested tool calls, a "go back one step" operation in a planner, and a depth-first search of possible actions all use it.
- **TaskDesk (Phase 6).** Moving a task through states with an "undo last change" feature is a stack of previous states.

---

## ✅ Takeaways

- A **stack** is last-in, first-out: `push`, `pop`, `peek` at **one end** only, all O(1).
- In Python use a **list**: `append` and `pop()` at the end. Never use the front.
- An array stack is amortised O(1); a linked stack is O(1) in the worst case (but slower in practice).
- Stacks solve **nesting and matching**: brackets, undo/redo (two stacks), expression evaluation (postfix with a stack; infix to postfix with the shunting-yard algorithm).
- The **call stack** is a real stack; deep recursion ends in `RecursionError`, and any recursion can be rewritten with an explicit stack.
- A **monotonic stack** (pop while the new item breaks the order) answers "next greater/smaller" and histogram questions in O(n).
- Store extra data **in** the stack entries (minimum so far, saved text, position) to get O(1) extras.
- Always handle the empty stack and the leftovers after the loop.

---

## 🎯 Checkpoint D8

**Q1**

```python
# Q1
stack = []
for ch in "abc":
    stack.append(ch)
stack.append(stack.pop() + stack.pop())
print(stack, len(stack))
word = "stack"
rev = []
for ch in word:
    rev.append(ch)
print("".join(rev.pop() for _ in range(len(rev))))
```

**Q2**

```python
# Q2
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    st = []
    for ch in text:
        if ch in "([{":
            st.append(ch)
        elif not st or st.pop() != pairs[ch]:
            return False
    return not st

print(balanced("([]{})"), balanced("([)]"), balanced("(("), balanced("())"))
```

**Q3**

```python
# Q3
def ev(tokens):
    st = []
    for t in tokens:
        if t in "+-*/":
            b, a = st.pop(), st.pop()
            st.append({"+": a + b, "-": a - b, "*": a * b, "/": a / b}[t])
        else:
            st.append(float(t))
    return st[0]

print(ev("6 2 / 3 -".split()), ev("2 3 4 * +".split()), ev("9 3 - 2 *".split()))
```

**Q4**

```python
# Q4
def spans(nums):
    result = [-1] * len(nums)
    wait = []
    for i, x in enumerate(nums):
        while wait and nums[wait[-1]] < x:
            result[wait.pop()] = x
        wait.append(i)
    return result

print(spans([4, 5, 2, 25]), spans([13, 7, 6, 12]))
```

**Q5 — explain in words:** Why can a Python list serve as an efficient stack, but not as an efficient queue (adding at one end and removing from the other)?

**Q6 — explain in words:** The monotonic-stack algorithm for "next greater element" has a `while` loop inside a `for` loop. Explain why it is still O(n) and not O(n²).

**Q7 — explain in words:** Why does the undo/redo implementation clear the redo stack when the user performs a new action after undoing? What would go wrong if it did not?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
['a', 'cb'] 2
kcats
```

After pushing `a`, `b`, `c`, the line `stack.append(stack.pop() + stack.pop())` pops `c` first, then `b`, and the sum `"c" + "b"` is pushed: the stack is `['a', 'cb']` with 2 items. Pushing the letters of `stack` and popping them all out reverses the order, giving `kcats`.

**Q2**

```text
True False False False
```

`"([]{})"` is properly nested. `"([)]"` crosses: when `)` arrives the top is `[`. `"(("` leaves two openers behind. `"())"` has a closer arriving on an empty stack.

**Q3**

```text
0.0 14.0 12.0
```

`6 2 /` is 3, then `3 -` is 0. `2 3 4 * +` is 2 + 12 = 14. `9 3 -` is 6, then `2 *` is 12. The line `b, a = st.pop(), st.pop()` takes the right operand first.

**Q4**

```text
[5, 25, 25, -1] [-1, 12, 12, -1]
```

For `[4, 5, 2, 25]`: 4's next greater is 5; 5's is 25; 2's is 25; 25 has none. For `[13, 7, 6, 12]`: 13 has none, 7 and 6 are both resolved by 12, and 12 has none.

**Q5**

A list stores items in a contiguous array. Adding and removing at the **end** touches only the last slot: O(1) (amortised for growth). A queue removes from the **front**, and removing item 0 forces every other item to shift one place left: O(n) per removal. Stack operations only ever use the cheap end; queue operations need both ends, so the list is the wrong structure for a queue. Lesson D9 introduces `collections.deque`, which is cheap at both ends.

**Q6**

Each index is pushed onto the stack exactly once and popped at most once. The `while` loop can only pop items that are on the stack, so the total number of pops over the entire run is at most n, even though one iteration of the `for` loop may pop many items. The total work is at most n pushes + n pops = 2n steps: O(n). Some iterations are expensive, but they are paid for by earlier cheap pushes (an amortised analysis).

**Q7**

The redo stack contains the "future" that was undone. Once the user types something new, the history branches: the state that redo would restore was built on top of a text that no longer exists. If the redo stack were kept, pressing redo would apply an old state that ignores the new typing (the new text would vanish or be mixed up with the old). Clearing the redo stack keeps the history a single straight line, which is how nearly every editor behaves.

</details>

**Next: Lesson D9 — Queue. The first-in, first-out structure, behind task scheduling, message brokers, buffering and breadth-first search; with the deque, the circular buffer and priority variations.**

---

# Lesson D9 — Queue

A stack serves the *newest* item first. A **queue** serves the *oldest* item first. It is the structure of fairness and of waiting: first come, first served. Wherever work arrives faster than it can be handled, or where one part of a system hands work to another, there is a queue.

> **Analogy: the line at a ticket counter.**
> People join at the back (**enqueue**) and are served from the front (**dequeue**). Nobody jumps the line. The person who has waited longest is served next: **FIFO, first in, first out**.

---

## 1. The operations

| Operation | Meaning | Target cost |
|-----------|---------|-------------|
| `enqueue(x)` (push, put, append) | join at the **back** | O(1) |
| `dequeue()` (pop, get, popleft) | remove from the **front** | O(1) |
| `peek()` / `front()` | look at the front item | O(1) |
| `is_empty()` / `len` | anything waiting? | O(1) |

The target is O(1) for *both* ends. That is exactly what a Python `list` cannot do (Lesson D2): `list.pop(0)` shifts every remaining item. We will measure that, then fix it.

---

## 2. Why a list is the wrong queue

```python
class ListQueue:
    def __init__(self):
        self.items = []
        self.moves = 0                          # how many items were shifted by dequeues

    def enqueue(self, x):
        self.items.append(x)

    def dequeue(self):
        self.moves += len(self.items) - 1       # list.pop(0) shifts all remaining items left by one
        return self.items.pop(0)


print(f"{'n':>7} {'item shifts to drain the queue':>32}")
for n in (10, 100, 1000, 4000):
    q = ListQueue()
    for i in range(n):
        q.enqueue(i)
    while q.items:
        q.dequeue()
    print(f"{n:>7} {q.moves:>32}")
```

```text
      n   item shifts to drain the queue
     10                               45
    100                             4950
   1000                           499500
   4000                          7998000
```

Draining n items costs n(n−1)/2 shifts: **O(n²)** overall. A queue that gets slower the longer it is would be unusable for a busy system.

---

## 3. `collections.deque`: the right tool

`collections.deque` ("deck", *double-ended queue*) is a structure that makes both ends O(1). It is implemented as a linked list of small blocks, so neither adding nor removing at either end ever shifts anything.

```python
from collections import deque

q = deque()
q.append("A")                      # enqueue at the back
q.append("B")
q.append("C")
print(q, "front:", q[0], "back:", q[-1])
print(q.popleft(), q.popleft())    # dequeue from the front
print(q, len(q))
q.appendleft("Z")                  # a deque also works at the front
print(q, q.pop())                  # and pop from the back (like a stack)
```

```text
deque(['A', 'B', 'C']) front: A back: C
A B
deque(['C']) 1
deque(['Z']) C
```

| Method | Meaning |
|--------|---------|
| `append(x)` / `appendleft(x)` | add at the right / left end |
| `pop()` / `popleft()` | remove from the right / left end |
| `q[0]`, `q[-1]` | peek at the front / back |
| `rotate(n)` | move items around the ring |
| `deque(maxlen=k)` | a **bounded** deque: when full, adding drops from the opposite end |

Look at the last line: `print(q, q.pop())` evaluates **all** its arguments before printing anything. `q.pop()` removes `C` first, and only then is `q` displayed, so the deque shows `['Z']` even though `C` is also printed. When you mix a mutation and a display in one `print`, this order surprises people.

> **Weakness:** indexing in the *middle* (`q[500]`) is O(n) in a deque, unlike a list. A deque is for the ends only.

Compare the work of the two on the same drain test. A deque never shifts items:

```python
from collections import deque


def drain_costs(n):
    list_shifts = n * (n - 1) // 2               # computed from the previous section
    q = deque(range(n))
    deque_ops = 0
    while q:
        q.popleft()
        deque_ops += 1                           # exactly one operation per item
    return list_shifts, deque_ops


print(f"{'n':>7} {'list shifts':>12} {'deque ops':>10}")
for n in (10, 100, 1000, 4000):
    shifts, ops = drain_costs(n)
    print(f"{n:>7} {shifts:>12} {ops:>10}")
```

```text
      n  list shifts  deque ops
     10           45         10
    100         4950        100
   1000       499500       1000
   4000      7998000       4000
```

### The bounded deque

`deque(maxlen=k)` is a ready-made "keep only the last k things" buffer, which makes the sliding-window code of Lesson D6 almost trivial:

```python
from collections import deque

last3 = deque(maxlen=3)
for x in range(1, 7):
    last3.append(x)
    print(x, list(last3))
```

```text
1 [1]
2 [1, 2]
3 [1, 2, 3]
4 [2, 3, 4]
5 [3, 4, 5]
6 [4, 5, 6]
```

---

## 4. Building a queue from scratch

### 4.1 Linked queue

Keep a pointer to both the **head** (where we dequeue) and the **tail** (where we enqueue). Both operations then touch only one end:

```python
class QueueEmptyError(Exception):
    pass


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedQueue:
    def __init__(self):
        self.head = None                 # front: dequeue here
        self.tail = None                 # back: enqueue here
        self.size = 0

    def enqueue(self, value):
        node = Node(value)
        if self.tail is None:            # empty queue: the new node is both head and tail
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def dequeue(self):
        if self.head is None:
            raise QueueEmptyError("dequeue from empty queue")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:            # we removed the last node: the tail must be cleared as well
            self.tail = None
        self.size -= 1
        return value

    def peek(self):
        if self.head is None:
            raise QueueEmptyError("peek at empty queue")
        return self.head.value

    def __len__(self):
        return self.size


q = LinkedQueue()
for name in ("Asha", "Ben", "Chen"):
    q.enqueue(name)
print(len(q), q.peek())
print(q.dequeue(), q.dequeue(), q.dequeue(), len(q))
q.enqueue("Dev")                          # works again after being emptied
print(q.peek(), q.head is q.tail)
try:
    LinkedQueue().dequeue()
except QueueEmptyError as error:
    print("error:", error)
```

```text
3 Asha
Asha Ben Chen 0
Dev True
error: dequeue from empty queue
```

The easy bug: after removing the last node, forgetting to set `tail = None`. The queue would then keep a pointer to a node that is no longer in the queue, and the next `enqueue` would append to that stale node and "lose" the new item. The test `q.enqueue("Dev")` after emptying catches it.

### 4.2 Circular buffer (ring buffer)

A queue with a **fixed capacity** can live in a fixed array with two moving indices that wrap around with the modulo operator. Nothing is ever moved or allocated:

```text
capacity 5, after enqueue A B C D, dequeue A, dequeue B, enqueue E F:

index:    0   1   2   3   4
items:   [F] [ ] [C] [D] [E]
              ^head=2         tail (next free) = 1
the queue, front to back:  C D E F
```

```python
class RingBuffer:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.head = 0                               # index of the front item
        self.size = 0

    def enqueue(self, value):
        if self.size == self.capacity:
            raise OverflowError("queue is full")
        tail = (self.head + self.size) % self.capacity    # the next free slot, wrapping around
        self.data[tail] = value
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise IndexError("dequeue from empty queue")
        value = self.data[self.head]
        self.data[self.head] = None                 # release the reference
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return value

    def items(self):
        return [self.data[(self.head + i) % self.capacity] for i in range(self.size)]


ring = RingBuffer(5)
for ch in "ABCD":
    ring.enqueue(ch)
print(ring.dequeue(), ring.dequeue())
ring.enqueue("E")
ring.enqueue("F")
print(ring.data, "head =", ring.head)
print(ring.items())
try:
    ring.enqueue("G")
    ring.enqueue("H")
except OverflowError as error:
    print("error:", error)
```

```text
A B
['F', None, 'C', 'D', 'E'] head = 2
['C', 'D', 'E', 'F']
error: queue is full
```

Notice `ring.data` is `['F', None, 'C', 'D', 'E']`: the queue's contents wrap around the end of the array. The expression `(head + size) % capacity` is the whole trick. Ring buffers are everywhere that fixed memory and speed matter: network card buffers, audio, logging, keyboard input.

### Take a moment and predict it

A ring buffer of capacity 3 (a shortened copy of the class, without the full/empty checks). What are `data`, `head` and `size` after this sequence?

```python
class RingBuffer:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.head = 0
        self.size = 0

    def enqueue(self, value):
        self.data[(self.head + self.size) % self.capacity] = value
        self.size += 1

    def dequeue(self):
        value = self.data[self.head]
        self.data[self.head] = None
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return value


r = RingBuffer(3)
for x in (1, 2, 3):
    r.enqueue(x)
r.dequeue()
r.dequeue()
r.enqueue(4)
r.enqueue(5)
print(r.data, r.head, r.size)
```

Take a moment and predict it.

```text
[4, 5, 3] 2 3
```

After the dequeues of 1 and 2, `head` is 2 and only `3` remains. Then 4 goes to index `(2+1) % 3 = 0` and 5 to index `(2+2) % 3 = 1`. The array reads `[4, 5, 3]` but the queue, front to back, is `3, 4, 5`.

### 4.3 Two stacks make a queue

A classic puzzle with a real insight: build a queue from two stacks. Push new items on an **inbox** stack. For dequeue, take from an **outbox** stack; when the outbox is empty, pour the whole inbox into it, which **reverses** the order, so the oldest item ends on top:

```python
class TwoStackQueue:
    def __init__(self):
        self.inbox = []
        self.outbox = []
        self.transfers = 0

    def enqueue(self, x):
        self.inbox.append(x)

    def dequeue(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())
                self.transfers += 1
        return self.outbox.pop()


q = TwoStackQueue()
for x in range(1, 6):
    q.enqueue(x)
print(q.dequeue(), q.dequeue())
q.enqueue(6)
print(q.dequeue(), q.dequeue(), q.dequeue(), q.dequeue())
print("items moved between stacks:", q.transfers)
```

```text
1 2
3 4 5 6
items moved between stacks: 6
```

A single `dequeue` can cost O(n) (it pours everything). But each item is moved from inbox to outbox **at most once**, so the cost over many operations averages O(1): an **amortised** analysis again, just like the dynamic array and the monotonic stack. Items moved: 5 for the first batch, and 1 for `6`, total 6, one per item.

---

## 5. Queue patterns in programs

### 5.1 Simulating a service line

A single server handles customers who arrive over time. A queue holds those who are waiting. This small simulation tracks the waiting time of each customer:

```python
from collections import deque


def simulate(arrivals, service_time):
    # arrivals: list of (arrival_minute, name); one server, each customer takes `service_time` minutes
    waiting = deque(sorted(arrivals))
    clock = 0
    report = []
    while waiting:
        arrival, name = waiting.popleft()
        start = max(clock, arrival)                  # the server may be idle until the customer arrives
        report.append((name, arrival, start, start - arrival))
        clock = start + service_time
    return report


customers = [(0, "Asha"), (1, "Ben"), (2, "Chen"), (10, "Dev"), (11, "Esha")]
print(f"{'name':<6} {'arrives':>8} {'served at':>10} {'waited':>7}")
for name, arrival, start, wait in simulate(customers, 4):
    print(f"{name:<6} {arrival:>8} {start:>10} {wait:>7}")
```

```text
name    arrives  served at  waited
Asha          0          0       0
Ben           1          4       3
Chen          2          8       6
Dev          10         12       2
Esha         11         16       5
```

Asha is served immediately. Ben and Chen wait because the server is busy; Dev arrives after the server is free again, so he waits 0. This type of modelling (queueing theory) is how call centres, servers and hospitals are sized.

### 5.2 Round robin scheduling

Operating systems share the CPU among processes by giving each a small slice of time, then moving it to the **back of the queue** if it is not finished:

```python
from collections import deque


def round_robin(jobs, quantum):
    # jobs: dict name -> remaining time units
    queue = deque(jobs.items())
    timeline = []
    clock = 0
    while queue:
        name, remaining = queue.popleft()
        run = min(quantum, remaining)
        timeline.append(f"t={clock}: {name} runs {run}")
        clock += run
        if remaining > run:
            queue.append((name, remaining - run))       # unfinished: back of the line
        else:
            timeline.append(f"t={clock}: {name} DONE")
    return timeline


for line in round_robin({"A": 5, "B": 3, "C": 1}, quantum=2):
    print(line)
```

```text
t=0: A runs 2
t=2: B runs 2
t=4: C runs 1
t=5: C DONE
t=5: A runs 2
t=7: B runs 1
t=8: B DONE
t=8: A runs 1
t=9: A DONE
```

### 5.3 Producer and consumer

One part of a program produces work, another consumes it, and a queue sits in between so neither has to wait for the other. Python's standard library has `queue.Queue`, a **thread-safe** queue with blocking `get` and an optional maximum size:

```python
import queue

q = queue.Queue(maxsize=3)
for job in ("job-1", "job-2", "job-3"):
    q.put(job)
print("full?", q.full(), "size:", q.qsize())

try:
    q.put("job-4", block=False)                    # a full queue refuses (or would block forever)
except queue.Full:
    print("queue full: back-pressure!")

print(q.get(), q.get())
print("empty?", q.empty())
q.get()
try:
    q.get(block=False)
except queue.Empty:
    print("queue empty: nothing to do")
```

```text
full? True size: 3
queue full: back-pressure!
job-1 job-2
empty? False
queue empty: nothing to do
```

The `maxsize` is called **back-pressure**: when the consumer is slower than the producer, the queue fills up and forces the producer to wait or drop work rather than eating all the memory. Without a bound, a fast producer can crash the system. Choosing the bound is a real design decision.

With threads, one `put` and one `get` run at the same time without corrupting the queue:

```python
import queue
import threading

work = queue.Queue(maxsize=2)
results = []


def producer():
    for i in range(1, 6):
        work.put(i)                                  # blocks while the queue is full
    work.put(None)                                   # sentinel: "no more work"


def consumer():
    while True:
        item = work.get()                            # blocks while the queue is empty
        if item is None:
            break
        results.append(item * item)


t1 = threading.Thread(target=producer)
t2 = threading.Thread(target=consumer)
t1.start(); t2.start()
t1.join(); t2.join()
print(results)
```

```text
[1, 4, 9, 16, 25]
```

The special value `None` that tells the consumer to stop is called a **sentinel**. Regardless of thread timing the results always come out in the order they went in. That is what FIFO guarantees.

(`asyncio.Queue` is the equivalent for `async` code and works the same way with `await`.)

---

## 6. Variations

### 6.1 Priority queue (preview)

A normal queue serves the oldest item. A **priority queue** serves the most *important* item first. (With `heapq`, ties on priority are broken by comparing the next field of the tuple, not by age; to keep first-come-first-served among equals, add an increasing counter as the second field.) It is the subject of Lesson D16 (heaps). The standard library offers it as `heapq`:

```python
import heapq

pq = []
heapq.heappush(pq, (2, "write report"))
heapq.heappush(pq, (1, "fix production bug"))
heapq.heappush(pq, (3, "tidy desk"))
while pq:
    priority, task = heapq.heappop(pq)
    print(priority, task)
```

```text
1 fix production bug
2 write report
3 tidy desk
```

### 6.2 Double-ended: the deque as both

Because a deque works at both ends it can be a stack, a queue, or both. For instance a **palindrome check** compares the front and back as it consumes them:

```python
from collections import deque


def is_palindrome(text):
    d = deque(ch.lower() for ch in text if ch.isalnum())
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True


print(is_palindrome("Never odd or even"), is_palindrome("Queue"), is_palindrome(""))
```

```text
True False True
```

### 6.3 Rotating with a deque

`rotate(n)` moves items from one end to the other in O(k):

```python
from collections import deque

d = deque([1, 2, 3, 4, 5])
d.rotate(2)                        # the last two items move to the front
print(d)
d.rotate(-2)                       # and back
print(d)
d.rotate(-1)                       # move the front item to the back
print(d)
```

```text
deque([4, 5, 1, 2, 3])
deque([1, 2, 3, 4, 5])
deque([2, 3, 4, 5, 1])
```

A common use: cycle through a list of servers in round-robin fashion for load balancing: take the first, use it, rotate by −1.

---

## 7. Queues and graphs: breadth-first search (preview)

The most important algorithmic use of a queue comes in Lesson D18: **breadth-first search (BFS)**. It explores everything one step away, then everything two steps away, and so on, because the queue processes places in the order they were discovered. Here is the smallest possible taste on a grid, finding the fewest steps from `S` to `E`:

```python
from collections import deque


def shortest_path(grid):
    rows, cols = len(grid), len(grid[0])
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        (r, c), steps = queue.popleft()
        if grid[r][c] == "E":
            return steps
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(((nr, nc), steps + 1))
    return -1


maze = [
    "S.#....",
    ".##.##.",
    "....#..",
    ".##...E",
]
print(shortest_path(maze))
print(shortest_path(["S#E"]))
```

```text
9
-1
```

Because the queue is first-in-first-out, the first time the search reaches `E` is guaranteed to be by a shortest route. Replace the `deque` by a stack and you get a very different search (depth-first), which is *not* guaranteed to find the shortest path.

---

## 8. Stress-testing

We compare our own queues with `deque` (the reference) over random sequences of operations. Testing a **data structure** means comparing a long random *sequence of operations*, not just inputs:

```python
import random
from collections import deque


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedQueue:
    def __init__(self):
        self.head = self.tail = None
        self.size = 0

    def enqueue(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def dequeue(self):
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return value


class RingBuffer:
    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.head = self.size = 0

    def enqueue(self, value):
        self.data[(self.head + self.size) % self.capacity] = value
        self.size += 1

    def dequeue(self):
        value = self.data[self.head]
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return value


class TwoStackQueue:
    def __init__(self):
        self.inbox, self.outbox = [], []

    def enqueue(self, x):
        self.inbox.append(x)

    def dequeue(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())
        return self.outbox.pop()


random.seed(13)
operations = 0
for trial in range(300):
    reference = deque()
    linked, ring, twostack = LinkedQueue(), RingBuffer(8), TwoStackQueue()
    for step in range(60):
        if reference and (random.random() < 0.45 or len(reference) == 8):
            expected = reference.popleft()
            assert linked.dequeue() == expected
            assert ring.dequeue() == expected
            assert twostack.dequeue() == expected
        else:
            value = random.randint(0, 99)
            reference.append(value)
            linked.enqueue(value)
            ring.enqueue(value)
            twostack.enqueue(value)
        operations += 1
        assert linked.size == ring.size == len(reference)
print(f"{operations} random operations: all three queues match deque")
```

```text
18000 random operations: all three queues match deque
```

---

## 9. Choosing the right structure

| Need | Use | Why |
|------|-----|-----|
| Last-in, first-out | `list` (`append` / `pop`) | cheap at the end |
| First-in, first-out | `collections.deque` (`append` / `popleft`) | cheap at both ends |
| Keep the last k items | `deque(maxlen=k)` | automatic drop |
| Thread-safe hand-off | `queue.Queue` | locking and blocking built in |
| Async hand-off | `asyncio.Queue` | `await put/get` |
| Most important first | `heapq` / `queue.PriorityQueue` | Lesson D16 |
| Fixed memory, fastest | ring buffer | no allocation |
| Random access by index | `list` | a deque is O(n) in the middle |

Common mistakes:

- `list.pop(0)` as a dequeue (O(n)). Use `deque.popleft()`.
- Forgetting to reset `tail` when the last item leaves a linked queue.
- Unbounded queues between a fast producer and slow consumer: memory grows without limit.
- Using `queue.Queue` (thread-safe, slower due to locks) for single-threaded code where a `deque` would do.
- Forgetting the sentinel/shutdown signal for consumers (they wait forever).

---

## 10. Where this appears in the real world

- **Message brokers.** Kafka, RabbitMQ, SQS and Azure Service Bus are huge, durable queues. SAP's own **qRFC** / **tRFC** queues, the application log of **IDocs** waiting to be processed, and the **SM58** list of failed transactional calls are queues of work waiting to be delivered in order.
- **Background jobs.** Web servers put slow work (sending email, generating a PDF) onto a queue for workers to handle later. TaskDesk's background tasks from Phase 6 follow exactly the producer–consumer picture of Section 5.3.
- **Operating systems.** Process schedulers, print spoolers, keyboard buffers and network packet buffers are queues, often ring buffers.
- **Web crawlers and graph search.** The frontier of unvisited pages is a queue (BFS).
- **Rate limiting and buffering.** Streaming systems buffer incoming events in bounded queues; when the queue is full they apply back-pressure or drop events.
- **Agentic AI.** An agent runtime puts incoming tasks, tool results and user messages onto queues; a planner takes the next item. Multi-agent systems exchange messages through queues so one slow agent doesn't block the others. A queue with a bound is the simplest protection against a runaway agent flooding an API.

---

## ✅ Takeaways

- A **queue** is first-in, first-out: `enqueue` at the back, `dequeue` from the front, both O(1) in a good implementation.
- **Never use `list.pop(0)`** as a dequeue: it shifts every item (O(n)); draining n items costs about n²/2.
- Use **`collections.deque`**: O(1) at both ends. `deque(maxlen=k)` keeps the latest k items automatically.
- Hand-built options: a **linked queue** (head and tail pointers; reset the tail when emptied), a **ring buffer** (fixed array, `(head + size) % capacity`), and **two stacks** (amortised O(1)).
- `queue.Queue` is the thread-safe version for producers and consumers; **bounded** queues give back-pressure; a **sentinel** tells consumers when to stop.
- A **priority queue** serves by importance, not age (Lesson D16).
- A queue is the engine of **breadth-first search**: it explores level by level and finds shortest paths in unweighted graphs.
- Test data structures by replaying long random operation sequences against a trusted reference.

---

## 🎯 Checkpoint D9

**Q1**

```python
# Q1
from collections import deque

q = deque()
q.append(1)
q.append(2)
q.appendleft(0)
q.append(3)
print(list(q), q.popleft(), q.pop(), list(q))
```

**Q2**

```python
# Q2
from collections import deque

d = deque(maxlen=3)
for x in "abcde":
    d.append(x)
print(list(d), d.maxlen)
d.appendleft("z")
print(list(d))
```

**Q3**

```python
# Q3
class Ring:
    def __init__(self, n):
        self.a = [None] * n
        self.n = n
        self.head = 0
        self.size = 0

    def put(self, x):
        self.a[(self.head + self.size) % self.n] = x
        self.size += 1

    def get(self):
        x = self.a[self.head]
        self.head = (self.head + 1) % self.n
        self.size -= 1
        return x

r = Ring(4)
for x in "wxyz":
    r.put(x)
print(r.get(), r.get())
r.put("p")
r.put("q")
print(r.a, r.head, r.size)
```

**Q4**

```python
# Q4
from collections import deque

def rr(jobs, q):
    dq = deque(jobs)
    order = []
    while dq:
        name, left = dq.popleft()
        order.append(name)
        if left > q:
            dq.append((name, left - q))
    return order

print(rr([("A", 3), ("B", 1), ("C", 2)], 1))
```

**Q5 — explain in words:** Why is `list.pop(0)` slow, and what does `deque.popleft()` do differently?

**Q6 — explain in words:** In a linked queue, why must `dequeue` set `tail = None` when the queue becomes empty? What would go wrong if it did not?

**Q7 — explain in words:** A consumer processes messages much more slowly than a producer creates them. Compare what happens with an unbounded queue and with a bounded queue, and why the bounded one is usually the safer design.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[0, 1, 2, 3] 0 3 [1, 2]
```

After the four operations the deque holds `[0, 1, 2, 3]`. The print statement evaluates its arguments from left to right: first `list(q)` shows all four; then `q.popleft()` returns 0; then `q.pop()` returns 3; the last `list(q)` shows what remains, `[1, 2]`.

**Q2**

```text
['c', 'd', 'e'] 3
['z', 'c', 'd']
```

With `maxlen=3` appending a fourth item silently drops the oldest from the left, so after `a b c d e` only `c d e` remain. `appendleft("z")` on a full deque drops from the *opposite* (right) end: `z c d`.

**Q3**

```text
w x
['p', 'q', 'y', 'z'] 2 4
```

After the four `put`s and two `get`s (returning `w` and `x`), `head` is 2 and `y`, `z` remain. `p` goes to index `(2 + 2) % 4 = 0` and `q` to `(2 + 3) % 4 = 1`. The array reads `['p', 'q', 'y', 'z']`, `head = 2`, `size = 4`; the queue front to back is `y z p q`.

**Q4**

```text
['A', 'B', 'C', 'A', 'C', 'A']
```

With a time slice of 1: A runs (2 left, goes to the back), B runs (done), C runs (1 left, back), A runs (1 left, back), C runs (done), A runs (done). Order: `A B C A C A`.

**Q5**

A list stores items contiguously, with item 0 at the start. Removing it leaves a hole, and Python moves every other item one position to the left to close it: O(n) work for one removal. `deque` stores its items in linked blocks and keeps pointers to both ends, so removing from the left just advances the left pointer (and occasionally frees a block). No other item moves: O(1).

**Q6**

The queue keeps two pointers, `head` and `tail`. When the last node is removed, `head` becomes `None` but `tail` still points to the old node, which is no longer in the queue. The next `enqueue` would see `tail is not None` and attach the new node *after the stale node*, but `head` is still `None`, so the new item is unreachable and the queue appears empty (the item is lost). Setting `tail = None` when `head` becomes `None` keeps the two pointers consistent: both `None` means empty.

**Q7**

With an **unbounded** queue the backlog grows without limit: memory use climbs, messages wait longer and longer, and eventually the process runs out of memory or the data is stale by the time it is processed. A **bounded** queue stops growing at its limit. Once full, the producer is blocked (back-pressure) or the new messages are rejected or dropped, which makes the overload visible and keeps memory predictable. The system degrades in a controlled way, instead of failing later and unexpectedly.

</details>

**Next: Lesson D10 — Linked list. Nodes that point to each other: insertion and deletion without shifting, reversal, cycle detection and the pointer-juggling skills that interviewers love.**

---

# Lesson D10 — Linked List

An array keeps its items side by side in memory, which is what makes `a[i]` instant but inserting in the middle slow (everything shifts). A **linked list** makes the opposite trade: items are scattered anywhere, and each one carries a **pointer to the next**. Inserting or removing next to a place you already hold is O(1), but reaching the i-th item means walking there.

> **Analogy: a treasure hunt.**
> Each clue (a **node**) contains a prize (the *value*) and a note saying where to find the next clue (the *pointer*). You can't jump to clue #50; you must follow clues 1 to 49. But inserting a new clue between two existing ones means only changing two notes. Nothing has to be moved.

The pointer-juggling skill in this lesson is very reusable: trees (D14), graphs (D17) and many interview problems are built from the same moves.

---

## 1. The node and the list

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next                 # the next Node, or None at the end


# Build 10 -> 20 -> 30 by hand
c = Node(30)
b = Node(20, c)
a = Node(10, b)
head = a                                 # the list is identified by its first node

node = head
while node is not None:
    print(node.value, end=" -> ")
    node = node.next
print("None")
```

```text
10 -> 20 -> 30 -> None
```

```text
head
 |
 v
[10|*]--->[20|*]--->[30|None]
```

Key facts:

- The list is *only* a reference to the first node (`head`). Lose it and the whole list is gone.
- The last node's `next` is `None`.
- Nodes can be anywhere in memory; they are connected only by the references.

### 1.1 Linked list vs array, side by side

| Operation | Array / Python `list` | Singly linked list |
|-----------|----------------------|--------------------|
| Access by index `a[i]` | O(1) | O(i): must walk |
| Insert / delete at the **front** | O(n) (shift) | **O(1)** |
| Insert / delete at the back | O(1) amortised append | O(1) if you keep a `tail`; otherwise O(n) |
| Insert / delete in the **middle**, given the position | O(n) (shift) | **O(1)** once you hold the preceding node |
| Find an item by value | O(n) | O(n) |
| Memory per item | one reference | value + next reference (a whole object) |
| Cache friendliness | excellent (contiguous) | poor (scattered) |

> **An honest caveat.** In real Python programs a `list` (or `deque`) beats a hand-made linked list almost every time, because contiguous memory is so fast and each node costs an object. Linked lists are taught because (a) the *pointer techniques* transfer to trees and graphs, (b) they are the basis of other structures (`deque`, LRU caches, hash-table chains), and (c) they are a favourite interview topic.

---

## 2. A singly linked list class

We will build the class step by step and count how many nodes each operation **visits**.

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self, values=()):
        self.head = None
        self.size = 0
        for v in values:
            self.append(v)

    # ---- adding ----
    def prepend(self, value):                       # O(1)
        self.head = Node(value, self.head)
        self.size += 1

    def append(self, value):                        # O(n): walk to the end
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node
        self.size += 1

    # ---- reading ----
    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.value
            current = current.next

    def __len__(self):
        return self.size

    def __repr__(self):
        return " -> ".join(str(v) for v in self) + " -> None"

    def get(self, index):                           # O(index)
        if not 0 <= index < self.size:
            raise IndexError("index out of range")
        current = self.head
        for _ in range(index):
            current = current.next
        return current.value


items = LinkedList([1, 2, 3])
items.prepend(0)
items.append(4)
print(items, len(items))
print(items.get(0), items.get(4), list(items))
try:
    items.get(5)
except IndexError as error:
    print("IndexError:", error)
```

```text
0 -> 1 -> 2 -> 3 -> 4 -> None 5
0 4 [0, 1, 2, 3, 4]
IndexError: index out of range
```

`__iter__` as a generator (Phase 4) gives the list the full power of a for loop, `list(...)`, `sum(...)` and so on.

Appending costs O(n) because we have to find the last node. Let us measure:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def append_visits(n):
    # Build a list of n items with append (walk to the end every time); return nodes visited
    head, visits = None, 0
    for i in range(n):
        node = Node(i)
        if head is None:
            head = node
        else:
            current = head
            visits += 1
            while current.next is not None:
                current = current.next
                visits += 1
            current.next = node
    return visits


def prepend_visits(n):
    head = None
    for i in range(n):
        head = Node(i, head)            # nothing visited: O(1) each
    return 0


print(f"{'n':>6} {'append (walk)':>14} {'prepend':>8}")
for n in (10, 100, 1000):
    print(f"{n:>6} {append_visits(n):>14} {prepend_visits(n):>8}")
```

```text
     n  append (walk)  prepend
    10             45        0
   100           4950        0
  1000         499500        0
```

Building by `append` is O(n²) overall. Fix it by keeping a `tail` reference (as in the linked queue of Lesson D9), or by prepending and reversing at the end.

---

## 3. Insertion and deletion: changing two pointers

### 3.1 The insert dance

To insert a new node **after** a known node `prev`, you must rewire in the right order:

```text
before:   prev ---> after
                ^
after:    prev ---> new ---> after

step 1:  new.next = prev.next      (new points to what prev pointed to)
step 2:  prev.next = new           (prev now points to new)
```

The order matters. If you did step 2 first you would lose the only reference to `after`:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


head = build([1, 2, 4, 5])
prev = head.next                         # the node holding 2
new = Node(3)
new.next = prev.next                     # step 1
prev.next = new                          # step 2
print(to_list(head))

# The wrong order loses the rest of the list:
head = build([1, 2, 4, 5])
prev = head.next
new = Node(3)
prev.next = new                          # step 2 first...
new.next = prev.next                     # ...now prev.next IS new, so new points to itself!
print("new points to itself:", new.next is new)       # a one-node cycle; the nodes 4 -> 5 are unreachable
```

```text
[1, 2, 3, 4, 5]
new points to itself: True
```

(In the wrong-order version, `new.next` becomes `new` itself, a one-node cycle: any code walking the list would loop forever, so we only check that fact instead of printing the list.) The `4 -> 5` part is now unreachable and lost.

### 3.2 Deleting a node

To delete the node **after** `prev`: skip over it.

```text
before:   prev ---> doomed ---> after
after:    prev -------------------> after       (doomed is unreferenced; Python garbage-collects it)

prev.next = prev.next.next
```

### 3.3 The dummy (sentinel) head trick

Deleting the **first** node is a special case because there is no `prev`. A common technique is to put a **dummy node** in front of the real head. Then every real node, including the first, has a predecessor, and the special case disappears:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


def delete_value(head, target):
    dummy = Node(None, head)                   # dummy -> head -> ...
    prev = dummy
    while prev.next is not None:
        if prev.next.value == target:
            prev.next = prev.next.next         # skip (delete) the node; do NOT advance prev
        else:
            prev = prev.next
    return dummy.next                           # the (possibly new) head


print(to_list(delete_value(build([1, 2, 3, 2, 4]), 2)))
print(to_list(delete_value(build([2, 2, 2]), 2)))            # every node removed, including the head
print(to_list(delete_value(build([5]), 7)), to_list(delete_value(None, 1)))
```

```text
[1, 3, 4]
[]
[5] []
```

Without the dummy you need an `if head.value == target:` loop first, then a second loop for the rest, and it is easy to get one of them wrong. The dummy removes the duplication. **Use a dummy head almost any time the head might change.**

### Take a moment and predict it

After deleting a node, we `prev = prev.next` only in the `else` branch. What would happen if we advanced `prev` even after a deletion? Run both:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


def delete_wrong(head, target):
    dummy = Node(None, head)
    prev = dummy
    while prev.next is not None:
        if prev.next.value == target:
            prev.next = prev.next.next
        prev = prev.next                        # BUG: advances even after a delete
    return dummy.next


print(to_list(delete_wrong(build([2, 2, 2, 1]), 2)))
```

Take a moment and predict it.

```text
[2, 1]
```

The input has three 2s in a row. After the first 2 is removed, the buggy `prev = prev.next` moves `prev` onto the next 2, which was never tested, so that 2 survives and the output is `[2, 1]` instead of `[1]`. After a deletion the new `prev.next` has not been examined yet, so `prev` must stay put.

---

## 4. Reversing a linked list

The most famous linked-list problem. Walk the list and flip each `next` arrow to point **backwards**. You need three names: the node you're on (`current`), the one behind it (`previous`), and the one ahead (`upcoming`), because as soon as you flip the arrow, you lose your way forward unless you saved it:

```text
None <- 1 <- 2    3 -> 4 -> None
              ^previous  ^current  (upcoming = 4 after saving)
```

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


def reverse(head):
    previous = None
    current = head
    while current is not None:
        upcoming = current.next          # 1. remember the way forward
        current.next = previous          # 2. flip the arrow
        previous = current               # 3. step forward
        current = upcoming
    return previous                      # the old tail is the new head


print(to_list(reverse(build([1, 2, 3, 4, 5]))))
print(to_list(reverse(build([1]))), to_list(reverse(None)))
```

```text
[5, 4, 3, 2, 1]
[1] []
```

O(n) time and O(1) space, since the arrows are changed in place. Let's trace what happens at each step:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def show(head, limit=10):
    out = []
    while head and limit:
        out.append(str(head.value))
        head = head.next
        limit -= 1
    return " -> ".join(out + ["None"])


previous, current = None, build([1, 2, 3, 4])
step = 0
while current:
    upcoming = current.next
    current.next = previous
    previous, current = current, upcoming
    step += 1
    print(f"after step {step}: reversed part = {show(previous)}   remaining = {show(current)}")
```

```text
after step 1: reversed part = 1 -> None   remaining = 2 -> 3 -> 4 -> None
after step 2: reversed part = 2 -> 1 -> None   remaining = 3 -> 4 -> None
after step 3: reversed part = 3 -> 2 -> 1 -> None   remaining = 4 -> None
after step 4: reversed part = 4 -> 3 -> 2 -> 1 -> None   remaining = None
```

### 4.1 Reversing recursively

The recursive idea: reverse the rest of the list, then make the node that followed us point back at us:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


def reverse_recursive(head):
    if head is None or head.next is None:         # base case: empty or single node
        return head
    new_head = reverse_recursive(head.next)       # reverse everything after me
    head.next.next = head                         # the node after me now points back to me
    head.next = None                              # I become the tail
    return new_head


print(to_list(reverse_recursive(build([1, 2, 3, 4, 5]))))
```

```text
[5, 4, 3, 2, 1]
```

It uses O(n) stack space (Lesson D8). The loop version is the better engineering choice; the recursive version is worth understanding because trees use the same shape.

---

## 5. Fast and slow pointers

The "tortoise and hare" of Lesson D5, now on its home ground.

### 5.1 Finding the middle

When the fast pointer (two steps at a time) reaches the end, the slow pointer (one step at a time) is at the middle. No need to count the length first:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def middle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


print(middle(build([1, 2, 3, 4, 5])).value)          # odd length: the exact middle
print(middle(build([1, 2, 3, 4, 5, 6])).value)       # even length: the second of the two middles
print(middle(build([7])).value)
```

```text
3
4
7
```

### 5.2 Detecting a cycle (Floyd)

A corrupted list can loop back on itself. Walking it naively never ends. With two pointers at different speeds, if there's a loop the fast one eventually laps the slow one:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def has_cycle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:                  # they met: there must be a loop
            return True
    return False


a, b, c, d = Node(1), Node(2), Node(3), Node(4)
a.next, b.next, c.next = b, c, d
print("straight list:", has_cycle(a))
d.next = b                                # 4 points back to 2: 1 -> 2 -> 3 -> 4 -> 2 ...
print("with a loop  :", has_cycle(a))
print("empty / single:", has_cycle(None), has_cycle(Node(1)))
```

```text
straight list: False
with a loop  : True
empty / single: False False
```

An alternative is to remember visited nodes in a `set` (O(n) memory), simpler but heavier. Floyd uses O(1) memory.

Why do they always meet? Once both are inside the loop, the gap between them changes by exactly 1 per step (fast gains one). A gap that shrinks by one each step must hit zero, never skipping over it. That is why the speeds are 1 and 2: with 1 and 3 they could jump over each other in some loop lengths.

### 5.3 Finding where the cycle starts

After the meeting point, put one pointer back at the head and move both **one step at a time**: they meet exactly at the node where the cycle begins. (The maths: the distance from the head to the cycle start equals the distance from the meeting point to the cycle start, going around, modulo the loop length.)

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def cycle_start(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            pointer = head
            while pointer is not slow:
                pointer = pointer.next
                slow = slow.next
            return pointer
    return None


nodes = [Node(i) for i in range(1, 8)]
for left, right in zip(nodes, nodes[1:]):
    left.next = right
nodes[-1].next = nodes[2]                    # 7 points back to 3: the loop starts at 3
print("cycle starts at node:", cycle_start(nodes[0]).value)
nodes[-1].next = None
print("no cycle:", cycle_start(nodes[0]))
```

```text
cycle starts at node: 3
no cycle: None
```

### 5.4 Remove the n-th node from the end (one pass)

*Delete the n-th node from the end in one pass.* Send a `fast` pointer n steps ahead; then move both together. When `fast` falls off the end, `slow` is just before the node to delete. A dummy head handles removing the first node:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


def remove_nth_from_end(head, n):
    dummy = Node(None, head)
    slow = fast = dummy
    for _ in range(n):
        fast = fast.next                   # fast is now n nodes ahead
    while fast.next is not None:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next             # slow is just before the node to remove
    return dummy.next


print(to_list(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)))
print(to_list(remove_nth_from_end(build([1, 2, 3]), 3)))          # removes the head
print(to_list(remove_nth_from_end(build([1]), 1)))
```

```text
[1, 2, 3, 5]
[2, 3]
[]
```

---

## 6. Merging and sorting

### 6.1 Merge two sorted lists

The same merge as Lesson D5, but now we rewire pointers instead of copying values. A dummy head and a `tail` pointer build the result:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


def merge_lists(a, b):
    dummy = Node(None)
    tail = dummy
    while a and b:
        if a.value <= b.value:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b                      # attach whichever list still has nodes
    return dummy.next


print(to_list(merge_lists(build([1, 4, 7]), build([2, 3, 9, 10]))))
print(to_list(merge_lists(None, build([1]))), to_list(merge_lists(build([2]), build([2]))))
```

```text
[1, 2, 3, 4, 7, 9, 10]
[1] [2, 2]
```

Notice: **no new nodes are created.** The existing nodes are relinked, so merging costs O(1) extra memory. This is one place where linked lists genuinely beat arrays; it's why merge sort is a natural fit for linked lists.

### 6.2 Add two numbers stored as digit lists

Digits are stored in reverse (least significant digit first), so `342` is `2 -> 4 -> 3`. Add them like on paper, carrying as you go. This models arbitrary-size arithmetic:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def from_number(n):
    head = tail = None
    for digit in reversed(str(n)):                  # least significant digit first
        node = Node(int(digit))
        if head is None:
            head = tail = node
        else:
            tail.next = node
            tail = node
    return head


def to_number(head):
    digits = []
    while head:
        digits.append(str(head.value))
        head = head.next
    return int("".join(reversed(digits)))


def add_lists(a, b):
    dummy = Node(None)
    tail, carry = dummy, 0
    while a or b or carry:
        total = carry + (a.value if a else 0) + (b.value if b else 0)
        carry, digit = divmod(total, 10)
        tail.next = Node(digit)
        tail = tail.next
        a = a.next if a else None
        b = b.next if b else None
    return dummy.next


print(to_number(add_lists(from_number(342), from_number(465))))
print(to_number(add_lists(from_number(999), from_number(1))))
print(to_number(add_lists(from_number(0), from_number(0))))
```

```text
807
1000
0
```

The loop condition `a or b or carry` is what handles lists of different lengths *and* a final carry (999 + 1 = 1000 needs an extra digit) with no special code.

---

## 7. Doubly linked lists

Each node keeps **two** pointers: `next` and `prev`. Now a node can remove itself in O(1) if you hold a reference to it (you don't need the node before it), and you can walk in both directions. The cost is extra memory and more pointers to keep consistent.

```python
class DNode:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        # Two dummy nodes (head and tail sentinels) remove every empty/edge special case.
        self.head = DNode(None)
        self.tail = DNode(None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def _insert_between(self, value, before, after):
        node = DNode(value)
        node.prev, node.next = before, after
        before.next = node
        after.prev = node
        self.size += 1
        return node

    def push_front(self, value):
        return self._insert_between(value, self.head, self.head.next)

    def push_back(self, value):
        return self._insert_between(value, self.tail.prev, self.tail)

    def remove(self, node):                       # O(1): no walking needed
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1
        return node.value

    def pop_front(self):
        return self.remove(self.head.next)

    def pop_back(self):
        return self.remove(self.tail.prev)

    def __iter__(self):
        node = self.head.next
        while node is not self.tail:
            yield node.value
            node = node.next

    def reversed_values(self):
        node = self.tail.prev
        while node is not self.head:
            yield node.value
            node = node.prev


dll = DoublyLinkedList()
for v in (2, 3, 4):
    dll.push_back(v)
middle_node = dll.push_back(99)
dll.push_front(1)
print(list(dll), len(list(dll)), dll.size)
dll.remove(middle_node)                           # remove from the middle by node reference
print(list(dll), list(dll.reversed_values()))
print(dll.pop_front(), dll.pop_back(), list(dll), dll.size)
```

```text
[1, 2, 3, 4, 99] 5 5
[1, 2, 3, 4] [4, 3, 2, 1]
1 4 [2, 3] 2
```

The **two sentinels** (a dummy at each end) mean `_insert_between` and `remove` never need an `if` for "is it the first/last/only node?". This is the cleanest way to write a doubly linked list.

---

## 8. A real application: the LRU cache

A **least-recently-used cache** keeps only the N most recently used entries and discards the oldest when full. Both `get` and `put` must be O(1). Neither a dict nor a list alone can do both:

- a **dict** finds an entry in O(1) but doesn't know the usage order;
- a **list** knows the order, but moving an entry to the front is O(n).

Combine them: a dict maps key → *node*; a doubly linked list keeps nodes in usage order (most recent at the front). On every access, unlink the node (O(1) with `prev`/`next`) and put it at the front:

```python
class LNode:
    def __init__(self, key=None, value=None):
        self.key, self.value = key, value
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.nodes = {}                                  # key -> node
        self.head, self.tail = LNode(), LNode()          # sentinels
        self.head.next, self.tail.prev = self.tail, self.head

    def _unlink(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _push_front(self, node):
        node.next, node.prev = self.head.next, self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.nodes:
            return None
        node = self.nodes[key]
        self._unlink(node)
        self._push_front(node)                           # now the most recently used
        return node.value

    def put(self, key, value):
        if key in self.nodes:
            node = self.nodes[key]
            node.value = value
            self._unlink(node)
        else:
            if len(self.nodes) == self.capacity:
                oldest = self.tail.prev                  # least recently used
                self._unlink(oldest)
                del self.nodes[oldest.key]
            node = self.nodes[key] = LNode(key, value)
        self._push_front(node)

    def keys_most_recent_first(self):
        out, node = [], self.head.next
        while node is not self.tail:
            out.append(node.key)
            node = node.next
        return out


cache = LRUCache(3)
for k, v in (("a", 1), ("b", 2), ("c", 3)):
    cache.put(k, v)
print(cache.keys_most_recent_first())
print(cache.get("a"), cache.keys_most_recent_first())     # touching "a" makes it the freshest
cache.put("d", 4)                                          # full: evicts the least recently used, "b"
print(cache.get("b"), cache.keys_most_recent_first())
cache.put("c", 30)                                         # updating an existing key also refreshes it
print(cache.get("c"), cache.keys_most_recent_first())
```

```text
['c', 'b', 'a']
1 ['a', 'c', 'b']
None ['d', 'a', 'c']
30 ['c', 'd', 'a']
```

Python ships this idea in `functools.lru_cache` and in `collections.OrderedDict` (which has `move_to_end` and `popitem(last=False)`). Here is the same cache in a handful of lines:

```python
from collections import OrderedDict


class LRUCacheShort:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return None
        self.data.move_to_end(key)                       # most recently used goes to the end
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)                # drop from the front: least recently used


c = LRUCacheShort(2)
c.put("x", 1)
c.put("y", 2)
c.get("x")
c.put("z", 3)
print(list(c.data), c.get("y"))
```

```text
['x', 'z'] None
```

Understanding the hand-built version tells you *why* the short one is O(1): `OrderedDict` is a hash table plus a doubly linked list inside.

---

## 9. Stress-testing pointer code

Pointer code fails in subtle ways (a stale tail, a skipped node), so a randomised comparison against Python's own `list` is very effective:

```python
import random


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values):
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head


def to_list(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


def reverse(head):
    previous = None
    while head:
        head.next, previous, head = previous, head, head.next
    return previous


def delete_value(head, target):
    dummy = Node(None, head)
    prev = dummy
    while prev.next:
        if prev.next.value == target:
            prev.next = prev.next.next
        else:
            prev = prev.next
    return dummy.next


def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    return slow


def remove_nth(head, n):
    dummy = Node(None, head)
    slow = fast = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        slow, fast = slow.next, fast.next
    slow.next = slow.next.next
    return dummy.next


def merge(a, b):
    dummy = tail = Node(None)
    while a and b:
        if a.value <= b.value:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


random.seed(17)
for case in range(3000):
    values = [random.randint(0, 4) for _ in range(random.randint(0, 8))]
    assert to_list(reverse(build(values))) == values[::-1]
    t = random.randint(0, 4)
    assert to_list(delete_value(build(values), t)) == [v for v in values if v != t]
    if values:
        assert middle(build(values)).value == values[len(values) // 2]
        n = random.randint(1, len(values))
        expected = values[:len(values) - n] + values[len(values) - n + 1:]
        assert to_list(remove_nth(build(values), n)) == expected, (values, n)
    other = sorted(random.randint(0, 4) for _ in range(random.randint(0, 6)))
    first = sorted(values)
    assert to_list(merge(build(first), build(other))) == sorted(first + other)
print("3000 random cases: linked-list functions match Python lists")
```

```text
3000 random cases: linked-list functions match Python lists
```

---

## 10. Common mistakes

1. **Losing the rest of the list** by reassigning a `next` before saving it (Section 3.1, Section 4).
2. **Forgetting the empty-list and one-node cases.** Always test `None`, one node, two nodes.
3. **Dereferencing `None`.** `node.next.next` fails if `node.next` is `None`. Guard with `while node and node.next`.
4. **Creating a cycle by accident**, then looping forever.
5. **Forgetting to update `tail`** (or `size`) in a list that stores them.
6. **Advancing after a deletion** (the skipped-node bug).
7. **No dummy head** when the head can change, leading to duplicate special-case code.
8. Comparing nodes with `==` when you mean identity. Use `is` to ask "is this the same node object?".

A debugging aid: write a `to_list(head)` helper first and print it after every step, with a loop limit (as `show` above) in case you created a cycle.

---

## 11. Where this appears in the real world

- **Inside Python itself.** `collections.deque` is a linked list of blocks; `OrderedDict` and `functools.lru_cache` use a doubly linked list; the chained buckets of the hash table in Lesson D4 are linked lists.
- **Caches everywhere.** Operating system page caches, database buffer pools, CDN and browser caches all evict the least recently used entry using the structure of Section 8. SAP's table buffers and shared memory buffers rely on similar replacement strategies.
- **Undo history, playlists, browser tabs.** Anything where you insert or remove in the middle while holding a position (a text editor's gap buffer, a music playlist) uses linked structures.
- **Memory allocators and file systems.** Free blocks are chained in lists; FAT file systems chain a file's clusters in a linked list. Blockchains chain blocks by hash.
- **Version history.** Git commits form a graph where each commit points to its parent: a singly linked list when there are no merges.
- **Agentic AI.** A conversation or a chain of reasoning steps can be stored as a linked chain (each step knows its parent), which makes it cheap to branch, to keep a "trace" back to the root, or to drop old steps. Frameworks that build "chains" of calls are literally linked lists of steps.
- **TaskDesk (Phase 6).** Task dependencies and the "history" of a task's status changes are naturally chains of records pointing to the previous one.

---

## ✅ Takeaways

- A **linked list** is nodes connected by `next` pointers; the list *is* its head reference. No random access: reaching item i costs O(i).
- **Insert / delete next to a known node = O(1)** (change two pointers, in the right order). Appending without a `tail` is O(n).
- A **dummy head** removes the special case of changing the first node. Use it whenever the head may change.
- **Reverse** with three names (`previous`, `current`, `upcoming`): save the way forward *before* flipping the arrow. O(n) time, O(1) space.
- **Fast and slow pointers** find the middle, detect a cycle (Floyd), find the cycle start, and the n-th node from the end in one pass.
- **Merging sorted linked lists** relinks existing nodes: O(1) extra memory.
- A **doubly linked list** adds `prev`: O(1) removal given the node, walking in both directions; two **sentinels** remove edge cases.
- **Dict + doubly linked list = LRU cache** with O(1) get and put.
- In everyday Python a `list` or `deque` is usually faster; learn linked lists for the pointer techniques that carry over to trees and graphs.

---

## 🎯 Checkpoint D10

**Q1**

```python
# Q1
class Node:
    def __init__(self, v, nxt=None):
        self.v, self.next = v, nxt

head = Node(1, Node(2, Node(3)))
head.next.next.next = Node(4)
node, out = head, []
while node:
    out.append(node.v)
    node = node.next
print(out)
head = Node(0, head)
print(head.v, head.next.v, head.next.next.next.next.v)
```

**Q2**

```python
# Q2
class Node:
    def __init__(self, v, nxt=None):
        self.v, self.next = v, nxt

def build(vals):
    head = None
    for v in reversed(vals):
        head = Node(v, head)
    return head

def walk(h):
    out = []
    while h:
        out.append(h.v)
        h = h.next
    return out

def rev(h):
    prev = None
    while h:
        nxt = h.next
        h.next = prev
        prev = h
        h = nxt
    return prev

print(walk(rev(build([1, 2, 3, 4]))), walk(rev(build([]))), walk(rev(build([9]))))
```

**Q3**

```python
# Q3
class Node:
    def __init__(self, v, nxt=None):
        self.v, self.next = v, nxt

def build(vals):
    head = None
    for v in reversed(vals):
        head = Node(v, head)
    return head

def mid(h):
    slow = fast = h
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    return slow.v

print(mid(build([1, 2, 3, 4, 5, 6, 7])), mid(build([1, 2, 3, 4])), mid(build([5])))
```

**Q4**

```python
# Q4
class Node:
    def __init__(self, v, nxt=None):
        self.v, self.next = v, nxt

def build(vals):
    head = None
    for v in reversed(vals):
        head = Node(v, head)
    return head

def walk(h):
    out = []
    while h:
        out.append(h.v)
        h = h.next
    return out

def drop(h, target):
    dummy = Node(None, h)
    prev = dummy
    while prev.next:
        if prev.next.v == target:
            prev.next = prev.next.next
        else:
            prev = prev.next
    return dummy.next

print(walk(drop(build([3, 3, 1, 3, 2, 3]), 3)))
```

**Q5 — explain in words:** Why is `prepend` O(1) on a linked list but `insert(0, x)` is O(n) on a Python list? And why is reading item number 500 the opposite?

**Q6 — explain in words:** When reversing a linked list, why must you store `current.next` in a variable *before* setting `current.next = previous`?

**Q7 — explain in words:** An LRU cache needs both a dictionary and a doubly linked list. What does each contribute, and why can neither do the job alone in O(1)?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[1, 2, 3, 4]
0 1 4
```

The list holds `1, 2, 3, 4`. After prepending 0 the chain is `0, 1, 2, 3, 4`. `head.v` is 0, `head.next.v` is 1 and four `next` hops from the head reach the value 4.

**Q2**

```text
[4, 3, 2, 1] [] [9]
```

Reversing `[1, 2, 3, 4]` gives `[4, 3, 2, 1]`, an empty list stays empty (`None`), and a single node stays as it is.

**Q3**

```text
4 3 5
```

For 7 nodes the slow pointer ends on the 4th (the exact middle). For 4 nodes it ends on the 3rd: with an even length this version returns the *second* of the two middle nodes. A single node is its own middle.

**Q4**

```text
[1, 2]
```

The dummy node handles the leading `3, 3` (two deletions at the head), and `prev` does not advance after a deletion, so consecutive matches and a match at the end are all removed. Result: `[1, 2]`.

**Q5**

`prepend` creates a node and points it at the old head: two assignments, regardless of the list length. `list.insert(0, x)` must move every existing item one slot to the right to make room: n moves. Reading item 500 is the opposite: in a Python list it is a direct address calculation, O(1); in a linked list there is no address calculation, so you must follow 500 `next` pointers from the head: O(500). Arrays are fast at "go to position i", linked lists are fast at "change things near here".

**Q6**

Setting `current.next = previous` overwrites the only pointer that leads to the rest of the list. If the old value was not saved first, the remaining nodes become unreachable: the loop could not continue and they would be lost. Saving `upcoming = current.next` first keeps the way forward.

**Q7**

The dictionary maps a key to its node in O(1), so `get` and `put` can find the entry immediately; but a dictionary can't efficiently tell which entry is the *least recently used* or reorder entries. The doubly linked list keeps all entries in usage order, with the oldest at one end, so eviction is O(1), and because it is doubly linked, a node found through the dictionary can be unlinked in O(1) without walking from the head to find its predecessor. A list alone would need O(n) to find the node by key; a dictionary alone has no cheap way to maintain recency order. Together they give O(1) for everything.

</details>

**Next: Lesson D11 — Recursion. Functions that call themselves: how to think recursively, base cases, the call stack, memoization, and when recursion goes wrong.**

---

# Lesson D11 — Recursion

A **recursive** function is one that solves a problem by calling *itself* on a smaller version of the same problem. It sounds circular, and the first time it feels like a magic trick. But once the pattern clicks, a whole family of problems (trees, graphs, backtracking, divide and conquer, dynamic programming) becomes natural to write. Recursion is the gateway to most of the rest of this phase.

> **Analogy: Russian nesting dolls.**
> To count the dolls, open the biggest one. If it is empty, the answer is 1 (just that doll). Otherwise the answer is *1 plus the number of dolls in the smaller doll inside*. You don't need to know how to count all of them; you only need to handle one doll and trust that the same procedure counts the rest. Each doll is a smaller copy of the same problem, and the smallest doll, which holds nothing, ends the process.

---

## 1. The two ingredients

Every correct recursive function has:

1. **A base case**: a version of the problem so small you can answer it directly, without recursing. This stops the process.
2. **A recursive case**: break the problem into a *smaller* piece, call yourself on it, and combine the result.

If either is missing, you get a bug: no base case means infinite recursion (`RecursionError`); a recursive case that does not make the problem smaller never reaches the base case.

### 1.1 The classic example: factorial

`n! = n × (n−1) × … × 1`, with `0! = 1`. Notice it is defined in terms of itself: `n! = n × (n−1)!`.

```python
def factorial(n):
    if n == 0:                       # base case
        return 1
    return n * factorial(n - 1)      # recursive case: a smaller problem


print(factorial(5), factorial(0), factorial(10))
```

```text
120 1 3628800
```

### 1.2 Watching the calls: the call stack

Lesson D8 showed that every call gets a **frame** on the call stack. Here is factorial with each call printed, indented by its depth, so you can *see* the stack grow and shrink:

```python
def factorial_traced(n, depth=0):
    indent = "  " * depth
    print(f"{indent}factorial({n}) called")
    if n == 0:
        print(f"{indent}-> base case, returns 1")
        return 1
    result = n * factorial_traced(n - 1, depth + 1)
    print(f"{indent}-> returns {n} * (answer from below) = {result}")
    return result


factorial_traced(4)
```

```text
factorial(4) called
  factorial(3) called
    factorial(2) called
      factorial(1) called
        factorial(0) called
        -> base case, returns 1
      -> returns 1 * (answer from below) = 1
    -> returns 2 * (answer from below) = 2
  -> returns 3 * (answer from below) = 6
-> returns 4 * (answer from below) = 24
```

The calls go **down** until the base case, then the answers flow **back up**, each frame multiplying its own `n` by what the frame below returned. Both halves matter: the descent breaks the problem down, the ascent combines the answers.

### Take a moment and predict it

What does this print? Note the position of the `print` relative to the recursive call.

```python
def show(n):
    if n == 0:
        return
    print("going down", n)
    show(n - 1)
    print("coming up", n)


show(3)
```

Take a moment and predict it.

```text
going down 3
going down 2
going down 1
coming up 1
coming up 2
coming up 3
```

Code placed **before** the recursive call runs on the way down (3, 2, 1); code placed **after** it runs on the way up (1, 2, 3), in reverse order, because the last call to start is the first to finish. That reversal is why recursion is naturally good at anything that needs to be "undone" in reverse order.

---

## 2. A method for writing recursive functions

When a recursive problem looks hard, do not try to trace all the calls in your head. Use this recipe:

1. **State what the function does** in one sentence, including its input and output. (*"`total(nums)` returns the sum of the list."*)
2. **Find the base case(s).** What is the smallest input and its answer? (*An empty list sums to 0.*)
3. **Assume the function already works on smaller inputs** (the "leap of faith"). Express the answer using a call on a smaller piece. (*The sum of a list is its first item plus the sum of the rest.*)
4. **Make sure each call gets strictly closer to a base case.**

```python
def total(nums):
    if not nums:                         # base case: empty list
        return 0
    return nums[0] + total(nums[1:])     # first item + sum of the rest (a smaller list)


print(total([3, 1, 4, 1, 5]), total([]), total([7]))
```

```text
14 0 7
```

This is a teaching version. `nums[1:]` copies the rest of the list on every call, so the real cost is O(n²). A better version passes an *index* instead of slicing:

```python
def total_index(nums, i=0):
    if i == len(nums):                   # base case: no items left
        return 0
    return nums[i] + total_index(nums, i + 1)


print(total_index([3, 1, 4, 1, 5]), total_index([]))
```

```text
14 0
```

Count the copying work in the two versions:

```python
def copies_slicing(n):
    # total(nums) slices n-1, n-2, ... 1, 0 items on the way down
    return sum(range(n))


def copies_index(n):
    return 0


print(f"{'n':>6} {'items copied by slicing':>24} {'by index':>9}")
for n in (10, 100, 900):
    print(f"{n:>6} {copies_slicing(n):>24} {copies_index(n):>9}")
```

```text
     n  items copied by slicing  by index
    10                       45         0
   100                     4950         0
   900                   404550         0
```

Rule: **avoid slicing inside recursion**; pass indices or boundaries instead.

---

## 3. More first examples

### 3.1 Power: from linear to logarithmic

`x ** n` as repeated multiplication takes n steps. But `x^n = (x^(n/2))²`: halve the exponent each time, and it takes only about log₂ n steps.

```python
def power_slow(x, n):
    if n == 0:
        return 1
    return x * power_slow(x, n - 1)            # n calls


def power_fast(x, n):
    if n == 0:
        return 1
    half = power_fast(x, n // 2)               # compute x^(n//2) ONCE, then reuse it
    if n % 2 == 0:
        return half * half
    return half * half * x


print(power_slow(2, 10), power_fast(2, 10), power_fast(3, 13), 3 ** 13)
```

```text
1024 1024 1594323 1594323
```

Count the number of calls:

```python
calls = {"slow": 0, "fast": 0}


def power_slow(x, n):
    calls["slow"] += 1
    return 1 if n == 0 else x * power_slow(x, n - 1)


def power_fast(x, n):
    calls["fast"] += 1
    if n == 0:
        return 1
    half = power_fast(x, n // 2)
    return half * half if n % 2 == 0 else half * half * x


print(f"{'n':>8} {'slow calls':>11} {'fast calls':>11}")
for n in (10, 100, 500):
    calls["slow"] = calls["fast"] = 0
    power_slow(2, n)
    power_fast(2, n)
    print(f"{n:>8} {calls['slow']:>11} {calls['fast']:>11}")
```

```text
       n  slow calls  fast calls
      10          11           5
     100         101           8
     500         501          10
```

(500 is close to Python's default recursion limit of 1000; the slow version cannot go much further.) A common mistake with the fast version is to write `power_fast(x, n // 2) * power_fast(x, n // 2)`, calling it **twice**; that brings the cost back to O(n). Store the result in `half` and reuse it.

### 3.2 Euclid's algorithm (greatest common divisor)

`gcd(a, b) = gcd(b, a mod b)`, with `gcd(a, 0) = a`. One of the oldest algorithms still in use:

```python
import math


def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)


print(gcd(48, 18), gcd(17, 5), gcd(0, 9), gcd(1071, 462))
print(math.gcd(48, 18), math.gcd(1071, 462))
```

```text
6 1 9 21
6 21
```

Each step reduces the numbers dramatically: after two steps the larger number at least halves, so the number of steps is O(log min(a, b)).

### 3.3 Reversing and palindromes

```python
def reverse(text):
    if len(text) <= 1:
        return text
    return reverse(text[1:]) + text[0]          # reverse the rest, then put the first character at the end


def is_palindrome(text, left=0, right=None):
    if right is None:
        right = len(text) - 1
    if left >= right:
        return True
    if text[left] != text[right]:
        return False
    return is_palindrome(text, left + 1, right - 1)


print(reverse("recursion"), reverse(""), reverse("a"))
print(is_palindrome("racecar"), is_palindrome("abca"), is_palindrome(""))
```

```text
noisrucer  a
True False True
```

### 3.4 Sum of digits

```python
def digit_sum(n):
    if n < 10:
        return n
    return n % 10 + digit_sum(n // 10)           # last digit + digit sum of the rest


print(digit_sum(2468), digit_sum(7), digit_sum(1000000))
```

```text
20 7 1
```

---

## 4. When one call becomes two: the explosion

Most of the examples above make a single recursive call. When a function calls itself **twice**, the number of calls can explode. The Fibonacci numbers are the standard example: `fib(n) = fib(n−1) + fib(n−2)`, with `fib(0) = 0`, `fib(1) = 1`.

```python
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


print([fib(i) for i in range(12)])
```

```text
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
```

It is correct and beautiful, and terribly slow. Let us count the calls:

```python
calls = 0


def fib(n):
    global calls
    calls += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


print(f"{'n':>4} {'fib(n)':>10} {'calls':>10}")
for n in (5, 10, 15, 20, 25):
    calls = 0
    value = fib(n)
    print(f"{n:>4} {value:>10} {calls:>10}")
```

```text
   n     fib(n)      calls
   5          5         15
  10         55        177
  15        610       1973
  20       6765      21891
  25      75025     242785
```

Each time `n` grows by 5, the calls grow about **11 times**. This is **exponential growth** (roughly 1.6ⁿ). The reason is *repeated work*. Here is the tree of calls for `fib(5)`:

```text
                        fib(5)
                  /               \
             fib(4)               fib(3)
            /      \              /     \
        fib(3)    fib(2)      fib(2)   fib(1)
        /   \     /   \       /   \
    fib(2) fib(1) fib(1) fib(0) fib(1) fib(0)
    /   \
fib(1) fib(0)
```

`fib(3)` is calculated twice, `fib(2)` three times. The program keeps solving the *same sub-problems* from scratch. We can count exactly how many times each is computed:

```python
from collections import Counter

seen = Counter()


def fib(n):
    seen[n] += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


fib(10)
for n in sorted(seen, reverse=True):
    print(f"fib({n}) computed {seen[n]} times")
```

```text
fib(10) computed 1 times
fib(9) computed 1 times
fib(8) computed 2 times
fib(7) computed 3 times
fib(6) computed 5 times
fib(5) computed 8 times
fib(4) computed 13 times
fib(3) computed 21 times
fib(2) computed 34 times
fib(1) computed 55 times
fib(0) computed 34 times
```

---

## 5. The cure: memoization

**Memoization** means: remember the answer to each sub-problem the first time you compute it, and look it up the next time. A dictionary does it:

```python
calls = 0


def fib_memo(n, memo=None):
    global calls
    calls += 1
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]                         # already known: no recursion
    if n < 2:
        return n
    memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


print(f"{'n':>4} {'calls':>8}")
for n in (10, 20, 50, 90):
    calls = 0
    value = fib_memo(n)
    print(f"{n:>4} {calls:>8}   fib = {value}")
```

```text
   n    calls
  10       19   fib = 55
  20       39   fib = 6765
  50       99   fib = 12586269025
  90      179   fib = 2880067194370816120
```

Instead of 2.7 million calls for n = 30, we need about 2n. The key line is `if n in memo: return memo[n]`. Each distinct sub-problem is computed once; every repeat is an O(1) lookup. The algorithm went from exponential to **O(n)**.

Python can do the bookkeeping for you with a decorator, `functools.cache` (or `lru_cache`), which memoizes by argument values:

```python
from functools import cache


@cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(80))
print(fib.cache_info())
fib.cache_clear()
```

```text
23416728348467685
CacheInfo(hits=78, misses=81, maxsize=None, currsize=81)
```

`cache_info()` shows `misses=81` (each of the 81 distinct values from 0 to 80 computed once) and a number of `hits` (the repeats that were answered from memory). This idea, **solving each overlapping sub-problem only once**, is the foundation of dynamic programming (Lesson D21).

> **Memoization is only valid for "pure" functions:** the answer must depend only on the arguments, with no hidden state or side effects. Also, the arguments must be hashable.

### 5.1 Iteration alternative

Memoization still uses recursion (with its depth limit). For Fibonacci we can compute bottom-up with a loop and just two variables: O(n) time, O(1) memory:

```python
def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


print(fib_loop(10), fib_loop(90), fib_loop(0))
```

```text
55 2880067194370816120 0
```

---

## 6. Limits of recursion in Python

### 6.1 The recursion limit

Python protects you from runaway recursion: by default, about 1000 nested calls are allowed.

```python
import sys


def depth_of(n):
    return 0 if n == 0 else 1 + depth_of(n - 1)


print("limit:", sys.getrecursionlimit())
print(depth_of(500))
try:
    depth_of(5000)
except RecursionError as error:
    print("RecursionError:", error)
```

```text
limit: 1000
500
RecursionError: maximum recursion depth exceeded
```

You *can* raise the limit with `sys.setrecursionlimit(...)`, but be careful: each frame uses memory, and a very deep recursion can crash the interpreter itself. A better answer is usually to use a loop with an explicit stack (Lesson D8).

### 6.2 No tail-call optimisation

Some languages optimise "tail calls" (where the recursive call is the last thing done), turning them into a loop. **Python does not.** A tail-recursive function still uses one frame per call and still hits the limit:

```python
def count_down(n, acc=0):
    if n == 0:
        return acc
    return count_down(n - 1, acc + 1)          # a tail call: still no optimisation in Python


try:
    print(count_down(900))
    print(count_down(100000))
except RecursionError:
    print("RecursionError: Python does not optimise tail calls")
```

```text
900
RecursionError: Python does not optimise tail calls
```

### 6.3 Turning recursion into a loop

Any recursion can be converted. For a simple tail-recursive function, the arguments simply become loop variables:

```python
def count_down_loop(n):
    acc = 0
    while n > 0:
        n, acc = n - 1, acc + 1
    return acc


print(count_down_loop(100000))
```

```text
100000
```

When the recursion has pending work after the call (like `n * factorial(n - 1)`), you keep your own stack of pending work. Here is an iterative factorial in the style that mirrors what the call stack does:

```python
def factorial_with_stack(n):
    pending = []                                  # the "calls" waiting for an answer
    while n > 0:
        pending.append(n)                         # go down: remember we owe a multiplication by n
        n -= 1
    result = 1                                    # base case
    while pending:
        result *= pending.pop()                   # come up: pay the debts in reverse order
    return result


print(factorial_with_stack(5), factorial_with_stack(0), factorial_with_stack(20))
```

```text
120 1 2432902008176640000
```

Choose recursion when the problem is *naturally* recursive (trees, nested data, backtracking), and the depth is modest. Choose a loop for plain repetition or very deep processes.

---

## 7. Recursion on nested data

Recursion shines when the data itself is nested: a folder inside a folder, a list inside a list, JSON containing JSON.

### 7.1 Flattening and measuring nesting

```python
def flatten(nested):
    flat = []
    for item in nested:
        if isinstance(item, list):
            flat.extend(flatten(item))             # the item is a smaller version of the same problem
        else:
            flat.append(item)
    return flat


def depth(nested):
    if not isinstance(nested, list):
        return 0
    return 1 + max((depth(item) for item in nested), default=0)


data = [1, [2, [3, 4], 5], [[6]], 7]
print(flatten(data))
print(depth(data), depth([]), depth(5), depth([[[]]]))
```

```text
[1, 2, 3, 4, 5, 6, 7]
3 1 0 3
```

### 7.2 Walking a directory tree

A folder holds files and further folders. Representing it as nested dictionaries (a folder maps names to either a size in bytes for a file, or another dict for a sub-folder), we can compute the total size recursively:

```python
tree = {
    "src": {
        "main.py": 1200,
        "utils": {"helpers.py": 800, "config.py": 450},
    },
    "docs": {"readme.md": 300, "guide": {"intro.md": 900, "api.md": 1500}},
    "LICENSE": 100,
}


def total_size(node):
    if not isinstance(node, dict):
        return node                                  # base case: a file, its size
    return sum(total_size(child) for child in node.values())


def list_files(node, prefix=""):
    if not isinstance(node, dict):
        return [prefix.rstrip("/")]
    paths = []
    for name, child in node.items():
        paths.extend(list_files(child, prefix + name + ("/" if isinstance(child, dict) else "")))
    return paths


print(total_size(tree))
for path in list_files(tree):
    print(path)
```

```text
5250
src/main.py
src/utils/helpers.py
src/utils/config.py
docs/readme.md
docs/guide/intro.md
docs/guide/api.md
LICENSE
```

An indented printer shows the structure:

```python
def show_tree(node, depth=0):
    for name, child in node.items():
        if isinstance(child, dict):
            print("  " * depth + name + "/")
            show_tree(child, depth + 1)
        else:
            print("  " * depth + f"{name} ({child} bytes)")


tree = {"src": {"main.py": 1200, "utils": {"helpers.py": 800}}, "LICENSE": 100}
show_tree(tree)
```

```text
src/
  main.py (1200 bytes)
  utils/
    helpers.py (800 bytes)
LICENSE (100 bytes)
```

This shape (handle one item, recurse on each child, combine) is exactly how tree algorithms work in Lesson D14.

### 7.3 Recursion on JSON: the SAP and agent flavour

API payloads from SAP OData services and from LLM tool calls are nested JSON. A recursive function can search or transform every level:

```python
payload = {
    "order": {
        "id": "4500012345",
        "items": [
            {"material": "M-01", "price": 12.5, "details": {"price": 1}},
            {"material": "M-02", "price": 7.0},
        ],
        "partner": {"name": "ACME", "address": {"city": "Chennai", "price": None}},
    }
}


def find_all(node, key):
    found = []
    if isinstance(node, dict):
        for k, v in node.items():
            if k == key:
                found.append(v)
            found.extend(find_all(v, key))
    elif isinstance(node, list):
        for item in node:
            found.extend(find_all(item, key))
    return found


def mask_keys(node, secret_keys):
    if isinstance(node, dict):
        return {k: ("***" if k in secret_keys else mask_keys(v, secret_keys)) for k, v in node.items()}
    if isinstance(node, list):
        return [mask_keys(item, secret_keys) for item in node]
    return node


print(find_all(payload, "price"))
print(mask_keys(payload["order"]["partner"], {"name"}))
```

```text
[12.5, 1, 7.0, None]
{'name': '***', 'address': {'city': 'Chennai', 'price': None}}
```

---

## 8. Divide and conquer

A powerful use of recursion: **split** the problem into smaller independent pieces, solve each recursively, and **combine** the answers.

```text
solve(problem):
    if problem is small:  return the direct answer
    split the problem into parts
    answers = [solve(part) for each part]
    return combine(answers)
```

### 8.1 Maximum of a list by halving

```python
def max_dc(nums, lo=0, hi=None):
    if hi is None:
        hi = len(nums) - 1
    if lo == hi:
        return nums[lo]                            # base case: a single item
    mid = (lo + hi) // 2
    return max(max_dc(nums, lo, mid), max_dc(nums, mid + 1, hi))


print(max_dc([3, 9, 2, 7, 5, 11, 4]), max_dc([5]))
```

```text
11 5
```

Splitting into two halves means the recursion is only about log₂ n levels deep, and there are about 2n calls in total, so it is O(n) overall, like a loop, but it is the *template* for merge sort, quicksort and the maximum-subarray divide-and-conquer.

### 8.2 How to estimate the cost of a recursion

Count **how many calls** there are and **how much work each does**. Three common shapes:

| Recurrence | Meaning | Example | Total cost |
|-----------|---------|---------|-----------|
| `T(n) = T(n−1) + O(1)` | one call, size reduced by 1 | factorial, sum by index | O(n) |
| `T(n) = T(n/2) + O(1)` | one call, size halved | fast power, binary search | O(log n) |
| `T(n) = 2·T(n/2) + O(1)` | two half-size calls, constant combine | max by halving | O(n) |
| `T(n) = 2·T(n/2) + O(n)` | two half-size calls, linear combine | merge sort | O(n log n) |
| `T(n) = T(n−1) + T(n−2)` | two calls, almost no reduction | naive Fibonacci | O(1.6ⁿ) exponential |
| `T(n) = 2·T(n−1)` | two calls, size reduced by 1 | Tower of Hanoi, subsets | O(2ⁿ) |

Let's verify two of the rows by counting calls:

```python
def count_calls_halving_one(n):
    # T(n) = T(n/2) + 1
    return 1 if n <= 1 else 1 + count_calls_halving_one(n // 2)


def count_calls_two_halves(n):
    # T(n) = 2 T(n/2) + 1
    return 1 if n <= 1 else 1 + count_calls_two_halves(n // 2) + count_calls_two_halves(n - n // 2)


print(f"{'n':>8} {'one half-size call':>20} {'two half-size calls':>21}")
for n in (8, 64, 1024, 1_000_000):
    one = count_calls_halving_one(n)
    two = count_calls_two_halves(n) if n <= 1024 else "-"
    print(f"{n:>8} {one:>20} {two:>21}")
```

```text
       n   one half-size call   two half-size calls
       8                    4                    15
      64                    7                   127
    1024                   11                  2047
 1000000                   20                     -
```

One half-size call per step: about log₂ n calls. Two half-size calls: about 2n.

---

## 9. Generating possibilities (a preview of backtracking)

Recursion also *enumerates*: it can list every subset, every arrangement, every path. At each step we make a choice, recurse on the rest, then undo the choice. Lesson D19 develops this fully.

### 9.1 All subsets

For each item there are two choices: leave it out, or take it. That is 2ⁿ subsets:

```python
def subsets(items):
    if not items:
        return [[]]                                # exactly one subset of nothing: the empty set
    first, rest = items[0], items[1:]
    without_first = subsets(rest)
    with_first = [[first] + s for s in without_first]
    return without_first + with_first


print(subsets([1, 2, 3]))
print(len(subsets(list(range(10)))), len(subsets([])))
```

```text
[[], [3], [2], [2, 3], [1], [1, 3], [1, 2], [1, 2, 3]]
1024 1
```

### 9.2 Tower of Hanoi

Move n disks from peg A to peg C, using B as a spare, one disk at a time, never putting a larger disk on a smaller one. The recursive thought is almost a sentence: *move n−1 disks out of the way (to B), move the biggest disk (to C), then move the n−1 disks onto it.*

```python
def hanoi(n, source, target, spare, moves):
    if n == 0:
        return
    hanoi(n - 1, source, spare, target, moves)       # clear the way
    moves.append((n, source, target))                # move the largest of these disks
    hanoi(n - 1, spare, target, source, moves)       # put the others back on top


moves = []
hanoi(3, "A", "C", "B", moves)
for disk, src, dst in moves:
    print(f"move disk {disk}: {src} -> {dst}")
print(len(moves), "moves")

for n in (1, 2, 5, 10, 20):
    m = []
    hanoi(n, "A", "C", "B", m)
    print(f"n={n:>2}: {len(m):>8} moves = 2^{n} - 1 = {2 ** n - 1}")
```

```text
move disk 1: A -> C
move disk 2: A -> B
move disk 1: C -> B
move disk 3: A -> C
move disk 1: B -> A
move disk 2: B -> C
move disk 1: A -> C
7 moves
n= 1:        1 moves = 2^1 - 1 = 1
n= 2:        3 moves = 2^2 - 1 = 3
n= 5:       31 moves = 2^5 - 1 = 31
n=10:     1023 moves = 2^10 - 1 = 1023
n=20:  1048575 moves = 2^20 - 1 = 1048575
```

The number of moves is 2ⁿ − 1: a recursion that calls itself twice on size n−1 is exponential. A tower of 64 disks would need 2⁶⁴ − 1 moves, more than 18 quintillion; no recursion can speed that up, because the *output itself* is that long.

### 9.3 Permutations

All orderings of the items. Pick each item in turn as the first and permute the rest:

```python
def permutations(items):
    if len(items) <= 1:
        return [items[:]]
    result = []
    for i in range(len(items)):
        rest = items[:i] + items[i + 1:]
        for p in permutations(rest):
            result.append([items[i]] + p)
    return result


print(permutations([1, 2, 3]))
print(len(permutations([1, 2, 3, 4])), len(permutations([1, 2, 3, 4, 5, 6])))
```

```text
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
24 720
```

n items have n! orderings, which grows even faster than 2ⁿ.

---

## 10. Mutual recursion

Two functions can call each other. This arises naturally when a structure alternates between two forms:

```python
def is_even(n):
    return True if n == 0 else is_odd(n - 1)


def is_odd(n):
    return False if n == 0 else is_even(n - 1)


print(is_even(10), is_odd(10), is_even(7), is_odd(7))
```

```text
True False False True
```

(A silly use for numbers, but the pattern matters: a recursive-descent parser has one function per grammar rule, such as *expression → term → factor → expression-in-brackets*, all calling one another.)

---

## 11. Stress-testing recursive code

```python
import math
import random
from functools import cache


def power_fast(x, n):
    if n == 0:
        return 1
    half = power_fast(x, n // 2)
    return half * half if n % 2 == 0 else half * half * x


def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)


def reverse(s):
    return s if len(s) <= 1 else reverse(s[1:]) + s[0]


@cache
def fib_memo(n):
    return n if n < 2 else fib_memo(n - 1) + fib_memo(n - 2)


def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def subsets(items):
    if not items:
        return [[]]
    rest = subsets(items[1:])
    return rest + [[items[0]] + s for s in rest]


def flatten(nested):
    flat = []
    for item in nested:
        flat.extend(flatten(item) if isinstance(item, list) else [item])
    return flat


def random_nested(depth):
    if depth == 0 or random.random() < 0.3:
        return random.randint(0, 9)
    return [random_nested(depth - 1) for _ in range(random.randint(0, 3))]


random.seed(31)
for case in range(1500):
    x, n = random.randint(-5, 5), random.randint(0, 30)
    assert power_fast(x, n) == x ** n
    a, b = random.randint(0, 500), random.randint(0, 500)
    assert gcd(a, b) == math.gcd(a, b)
    s = "".join(random.choice("abc") for _ in range(random.randint(0, 12)))
    assert reverse(s) == s[::-1]
    k = random.randint(0, 60)
    assert fib_memo(k) == fib_loop(k)
    items = list(range(random.randint(0, 6)))
    subs = subsets(items)
    assert len(subs) == 2 ** len(items) and len({tuple(s) for s in subs}) == len(subs)
    tree = random_nested(4)
    flat = flatten(tree if isinstance(tree, list) else [tree])
    assert str(tree).replace("[", "").replace("]", "").replace(" ", "").replace(",", "") == "".join(map(str, flat))
print("1500 random cases: recursive functions match the built-ins")
```

```text
1500 random cases: recursive functions match the built-ins
```

---

## 12. Recursion checklist

Before running any recursive function, answer these questions:

1. **What is the base case**, and does every path reach it?
2. **Does each call make the problem strictly smaller?** (smaller list, smaller number, narrower range)
3. **Do I combine the results correctly** on the way back up?
4. **How many calls will there be?** (one per level? two per level? Does it repeat sub-problems?)
5. **How deep can it go?** (Python's limit is about 1000)
6. **Do I copy data on each call** (slicing)? Use indices.
7. **Are there repeated sub-problems?** Add memoization.

Common mistakes:

- A missing or unreachable base case → `RecursionError`.
- A "smaller" step that is not smaller (`f(n)` calling `f(n)`).
- Calling the recursive function twice where once and a stored result would do (power).
- Mutating a shared list and forgetting to undo it (Lesson D19).
- Using a mutable default argument such as `memo={}` (the same dictionary is shared across all calls; it can be intentional but is usually a surprise).
- Recursing on huge inputs without considering the limit.

---

## 13. Where this appears in the real world

- **Trees everywhere.** File systems, HTML/XML documents, organisation charts, SAP's bill of materials (BOM) explosion (a finished product made of assemblies made of components) and hierarchies of cost centres are all recursive structures; the code that walks them is recursive.
- **Parsers and interpreters.** Every programming language's compiler, a JSON parser, a spreadsheet formula engine and a SQL parser use recursive descent.
- **Divide-and-conquer algorithms.** Merge sort, quicksort, binary search, the fast Fourier transform and many parallel computations (split, process halves in parallel, combine) are recursive.
- **Search and planning.** Chess engines, route planners, constraint solvers and puzzle solvers try a choice, recurse, undo (backtracking). An AI agent exploring a tree of possible tool-call sequences does the same.
- **Agentic AI.** An agent that decomposes a goal into sub-goals, solves each (possibly by decomposing further) and combines the results is a recursive process. Recursive summarisation (summarise chunks, then summarise the summaries) is divide and conquer applied to text that is too long for a model's context window.
- **Data processing.** Walking and cleaning nested JSON from APIs, resolving transitive dependencies of packages, and computing totals on a hierarchy all use recursion (Section 7).
- **TaskDesk (Phase 6).** Sub-tasks within tasks, or comment threads with replies to replies, are recursive data; computing "total estimated hours including all sub-tasks" is a recursive sum.

---

## ✅ Takeaways

- **Recursion** = a function calling itself on a smaller problem. You need a **base case** and a **recursive case** that moves towards it.
- Think with the **leap of faith**: assume the function works for smaller inputs; define the answer for this one in terms of that.
- Code **before** the recursive call runs going down; code **after** runs coming up (in reverse order).
- Each call uses a **stack frame**; Python allows about 1000 nested calls and **does not optimise tail calls**. For deep problems use a loop or an explicit stack.
- **Avoid slicing** inside recursion; pass indices.
- A function that calls itself **twice** can be exponential if sub-problems overlap (naive Fibonacci: 1.6ⁿ calls). **Memoization** (a dict, or `functools.cache`) makes each distinct sub-problem run once.
- Estimate cost by counting calls × work per call: one call with n−1 is O(n); halving gives O(log n); two halves with linear combine gives O(n log n); two calls with n−1 is O(2ⁿ).
- Recursion is the natural fit for **nested data** (folders, JSON, trees) and for **divide and conquer** and **enumeration** (subsets, permutations, Hanoi).
- Test recursive functions against a built-in or an iterative version on random inputs.

---

## 🎯 Checkpoint D11

**Q1**

```python
# Q1
def f(n):
    if n <= 1:
        return n
    return n + f(n - 1)

def g(n):
    if n == 0:
        return
    print("down", n)
    g(n - 1)
    print("up", n)

print(f(5), f(1))
g(2)
```

**Q2**

```python
# Q2
def fast_pow(x, n):
    if n == 0:
        return 1
    half = fast_pow(x, n // 2)
    return half * half if n % 2 == 0 else half * half * x

print(fast_pow(2, 10), fast_pow(3, 5), fast_pow(5, 0))
```

**Q3**

```python
# Q3
calls = 0

def fib(n):
    global calls
    calls += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(6), calls)
```

**Q4**

```python
# Q4
def subsets(items):
    if not items:
        return [[]]
    rest = subsets(items[1:])
    return rest + [[items[0]] + s for s in rest]

print(subsets(["a", "b"]))
print(len(subsets([1, 2, 3, 4])))
```

**Q5 — explain in words:** What are the two ingredients every correct recursive function needs? What happens if the base case is missing, and how does Python react?

**Q6 — explain in words:** Naive recursive Fibonacci takes over a million calls for `fib(30)`, yet each individual call is trivial. Where does the cost come from, and how does memoization remove it?

**Q7 — explain in words:** You need to total the sizes of all files in a folder tree whose nesting could be 5,000 folders deep. Why is simple recursion risky here in Python, and what could you use instead?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
15 1
down 2
down 1
up 1
up 2
```

`f(5)` is 5 + 4 + 3 + 2 + 1 = 15, and `f(1)` hits the base case directly and returns 1. `g(2)` prints `down 2`, then `down 1`, then the calls unwind and print `up 1`, `up 2`: the "up" lines come in reverse order.

**Q2**

```text
1024 243 1
```

2¹⁰ = 1024, 3⁵ = 243, and anything to the power 0 is 1. For `fast_pow(3, 5)`, `half = fast_pow(3, 2) = 9`, and because 5 is odd the result is 9 × 9 × 3 = 243.

**Q3**

```text
8 25
```

`fib(6)` is 8. The function was called 25 times to compute it, although only seven different arguments (0 to 6) exist. That gap between 25 calls and 7 distinct inputs is the repeated work that memoization removes.

**Q4**

```text
[[], ['b'], ['a'], ['a', 'b']]
16
```

For `["a", "b"]` the subsets of the rest `["b"]` are `[]` and `["b"]`; adding `"a"` to each gives `["a"]` and `["a", "b"]`, so all four are `[], [b], [a], [a, b]`. There are 2⁴ = 16 subsets of a four-element list.

**Q5**

Every correct recursive function needs (1) a **base case**: an input small enough to answer directly without recursing, and (2) a **recursive case** that reduces the problem to a smaller one and combines the result. Without a base case the function calls itself forever; each call adds a stack frame, and when the depth passes the interpreter's limit (about 1000 by default) Python raises `RecursionError` rather than crashing. A recursive case that does not shrink the problem has the same effect.

**Q6**

The cost is not in each call but in their **number**: `fib(n)` makes two calls, each of which makes two more, and so on, and these overlap heavily. `fib(30)` recomputes `fib(28)`, `fib(27)`, … a huge number of times, so the number of calls grows like 1.6ⁿ. Memoization stores the answer to each distinct argument the first time it is computed. Any later call with the same argument returns from the dictionary in O(1) without recursing, so only n + 1 distinct sub-problems are actually computed: the total drops from exponential to linear.

**Q7**

Python's default limit is about 1000 nested calls, so a tree 5,000 levels deep would raise `RecursionError` (and raising the limit risks exhausting memory or crashing the interpreter). Use an **explicit stack** (or queue): push the root; repeatedly pop a node, add its file sizes, and push its sub-folders. The depth is then limited by memory for the stack, not the interpreter's call-depth limit. `os.walk` works this way.

</details>

**Next: Lesson D12 — Binary search. Halving the search space at every step: finding things in sorted data in O(log n), and the much bigger idea of searching on the answer itself.**

---

# Lesson D12 — Binary Search

If a list is **sorted**, you never need to look at every item to find something. Look at the middle: if it's too big, the answer must be in the left half; if too small, in the right half. Either way, you have just thrown away *half* of what is left. Repeat, and a million items need only about 20 looks, a billion only about 30. That is **binary search**, the O(log n) algorithm that quietly underlies databases, version-control tools, and a huge range of "find the smallest value such that…" problems.

> **Analogy: the number-guessing game.**
> "I'm thinking of a number from 1 to 100." Guess 50: "higher". Guess 75: "lower". Guess 62: "higher"… Within seven guesses you can pin down any number, because each answer removes half of the remaining possibilities. You would never start at 1 and count up.

This lesson has two halves: first the classic search in a sorted list (and its many off-by-one traps), then the more powerful idea of **binary searching on the answer** to optimisation problems.

---

## 1. The idea in numbers

```python
import math

print(f"{'items':>16} {'linear (worst)':>15} {'binary (worst)':>15}")
for n in (10, 1_000, 1_000_000, 1_000_000_000):
    print(f"{n:>16,} {n:>15,} {math.floor(math.log2(n)) + 1:>15}")
```

```text
           items  linear (worst)  binary (worst)
              10              10               4
           1,000           1,000              10
       1,000,000       1,000,000              20
   1,000,000,000   1,000,000,000              30
```

Doubling the data adds **one** more step. That's what logarithmic growth means (Lesson D1).

> **Precondition: the data must be sorted** (or, in the second half of the lesson, "monotonic": a yes/no question whose answer flips from *no* to *yes* exactly once). If the data is not sorted, binary search silently gives wrong answers.

---

## 2. The classic algorithm

Keep two boundaries, `lo` and `hi`, that bracket every position where the target could still be. Look at the middle, and discard half:

```text
nums   = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]      target = 23
index      0  1  2   3   4   5   6   7   8   9

lo=0 hi=9 mid=4 -> 16 < 23  -> target is to the right:  lo = 5
lo=5 hi=9 mid=7 -> 56 > 23  -> target is to the left:   hi = 6
lo=5 hi=6 mid=5 -> 23 == 23 -> found at index 5
```

```python
def binary_search(nums, target):
    lo, hi = 0, len(nums) - 1                 # both ends are candidates (inclusive range)
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1                      # discard mid and everything left of it
        else:
            hi = mid - 1                      # discard mid and everything right of it
    return -1                                 # the range became empty: not present


nums = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(binary_search(nums, 23), binary_search(nums, 2), binary_search(nums, 91))
print(binary_search(nums, 7), binary_search(nums, 100), binary_search([], 1), binary_search([5], 5))
```

```text
5 0 9
-1 -1 -1 0
```

Let us watch the boundaries shrink and count the comparisons against a linear scan:

```python
def binary_search_traced(nums, target):
    lo, hi, steps = 0, len(nums) - 1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        steps += 1
        print(f"step {steps}: lo={lo} hi={hi} mid={mid} nums[mid]={nums[mid]}")
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


nums = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print("found at", binary_search_traced(nums, 23))
print("found at", binary_search_traced(nums, 50))
```

```text
step 1: lo=0 hi=9 mid=4 nums[mid]=16
step 2: lo=5 hi=9 mid=7 nums[mid]=56
step 3: lo=5 hi=6 mid=5 nums[mid]=23
found at 5
step 1: lo=0 hi=9 mid=4 nums[mid]=16
step 2: lo=5 hi=9 mid=7 nums[mid]=56
step 3: lo=5 hi=6 mid=5 nums[mid]=23
step 4: lo=6 hi=6 mid=6 nums[mid]=38
found at -1
```

The second search, for an absent value, ends when `lo` passes `hi`: the range is empty.

```python
def comparisons_binary(nums, target):
    lo, hi, count = 0, len(nums) - 1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        count += 1
        if nums[mid] == target:
            return count
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return count


def comparisons_linear(nums, target):
    for i, x in enumerate(nums):
        if x == target:
            return i + 1
    return len(nums)


print(f"{'n':>9} {'linear':>9} {'binary':>7}")
for n in (10, 1000, 100_000, 1_000_000):
    data = list(range(0, 2 * n, 2))                  # even numbers: 0, 2, ..., the last item is 2n-2
    target = data[-1]                                # worst case for the linear scan
    print(f"{n:>9} {comparisons_linear(data, target):>9} {comparisons_binary(data, target):>7}")
```

```text
        n    linear  binary
       10        10       4
     1000      1000      10
   100000    100000      17
  1000000   1000000      20
```

### Take a moment and predict it

Searching a list of 1,000 items, what is the **largest** number of comparisons binary search can ever need? (Each step halves 1000 → 500 → 250 → …)

```python
import math

n = 1000
steps, remaining = 0, n
while remaining > 0:
    remaining //= 2
    steps += 1
print(steps, math.floor(math.log2(n)) + 1)
```

Take a moment and predict it.

```text
10 10
```

Ten comparisons, which is why binary search over a thousand records feels instant. A million records need 20. That ratio, 1000 versus 10, becomes 1,000,000 versus 20.

---

## 3. The traps (this algorithm is famous for off-by-one bugs)

Jon Bentley reported that when professional programmers were asked to write binary search from the specification, only about 10% got it right. The bugs live in three decisions. Settle them once, deliberately.

### 3.1 The three decisions

| Decision | Choice in Section 2 | What goes wrong otherwise |
|----------|--------------------|---------------------------|
| What does `hi` mean? | inclusive: `hi = len - 1` | if `hi = len` is used with `while lo <= hi`, `nums[mid]` can index past the end |
| Loop condition | `lo <= hi` (a one-item range still gets examined) | with `lo < hi` the last candidate is never checked |
| How to move | `lo = mid + 1` / `hi = mid - 1` | `lo = mid` or `hi = mid` can loop forever |

Here are the infinite loop and the skipped candidate, so you recognise them:

```python
def search_skips_last(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo < hi:                           # BUG: the final one-element range is never examined
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def search_can_hang(nums, target, limit=20):
    lo, hi = 0, len(nums) - 1
    steps = 0
    while lo <= hi:
        steps += 1
        if steps > limit:
            return "gave up: infinite loop"
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid                         # BUG: should be mid + 1
        else:
            hi = mid - 1
    return -1


nums = [1, 3, 5, 7, 9]
print("buggy loop, index found for each value:", [search_skips_last(nums, t) for t in nums])
print(search_can_hang([1, 3], 3))
```

```text
buggy loop, index found for each value: [0, -1, 2, 3, -1]
gave up: infinite loop
```

Searching for each value of `[1, 3, 5, 7, 9]` shows that two existing values (3 and 9) are wrongly reported as missing (`-1`). The second function never finishes: with `lo = 0`, `hi = 1`, `mid = 0` and `lo = mid` the range never shrinks.

### 3.2 About `mid = (lo + hi) // 2`

In languages with fixed-size integers, `lo + hi` can overflow, which was a real bug that lurked in the Java standard library for years; the safe form is `lo + (hi - lo) // 2`. Python integers never overflow, so `(lo + hi) // 2` is fine, but you will see the safe form in other people's code and in every other language.

### 3.3 Think in invariants

The cleanest way to avoid bugs: write down what must be **true at the start of every iteration**, then make sure each step keeps it true. For the classic search:

> *If the target is in the list, it is located in `nums[lo..hi]` (inclusive).*

Initially true (the range is the whole list). Each step keeps it true: if `nums[mid] < target`, the target (if present) can't be at `mid` or anywhere left of it, so `lo = mid + 1` is safe. When `lo > hi` the range is empty, so the target can't be present. Because the range shrinks by at least one item every iteration, the loop must end. **Correctness and termination both come from this one sentence.**

---

## 4. Leftmost and rightmost: the version you will use most

The classic search returns *any* match. With duplicates (`[1, 2, 2, 2, 3]`), you often need the **first** position of a value, the **last**, or the **insertion point** (where it would go to keep the list sorted). A single powerful variant answers all of them: *find the first index whose value is `>= target`*, the **lower bound**.

```python
def lower_bound(nums, target):
    # first index i where nums[i] >= target  (len(nums) if every item is smaller)
    lo, hi = 0, len(nums)                      # NOTE: hi = len, a half-open range [lo, hi)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1                       # mid is too small: the answer is to its right
        else:
            hi = mid                           # mid might be the answer: keep it in the range
    return lo


def upper_bound(nums, target):
    # first index i where nums[i] > target
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


nums = [1, 2, 2, 2, 3, 5, 5]
print("lower_bound(2) =", lower_bound(nums, 2), " upper_bound(2) =", upper_bound(nums, 2))
print("count of 2s    =", upper_bound(nums, 2) - lower_bound(nums, 2))
print("lower_bound(4) =", lower_bound(nums, 4), "  (4 is missing; this is where it would be inserted)")
print("lower_bound(0) =", lower_bound(nums, 0), " lower_bound(9) =", lower_bound(nums, 9))
```

```text
lower_bound(2) = 1  upper_bound(2) = 4
count of 2s    = 3
lower_bound(4) = 5   (4 is missing; this is where it would be inserted)
lower_bound(0) = 0  lower_bound(9) = 7
```

Note the style change: `hi = len(nums)` (one past the end), loop `while lo < hi`, and `hi = mid` (not `mid - 1`). This is the **half-open** convention `[lo, hi)`. It is the style that Python's standard library uses, and in practice it makes the "find the first position where something becomes true" problems much easier to write correctly. Rule of thumb for this style:

- the answer lies in `[lo, hi]` (it can equal `len`);
- if `mid` fails the test, the answer is to the right: `lo = mid + 1`;
- if `mid` passes, it might be the answer: `hi = mid`;
- the loop ends when `lo == hi`, which is the answer.

From these two functions everything else follows:

```python
def lower_bound(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper_bound(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def first_last(nums, target):
    left = lower_bound(nums, target)
    if left == len(nums) or nums[left] != target:
        return (-1, -1)
    return (left, upper_bound(nums, target) - 1)


def count_in_range(nums, low, high):
    # how many values v with low <= v <= high
    return upper_bound(nums, high) - lower_bound(nums, low)


nums = [1, 2, 2, 2, 3, 5, 5, 8, 9]
print(first_last(nums, 2), first_last(nums, 5), first_last(nums, 4), first_last([], 1))
print(count_in_range(nums, 2, 5), count_in_range(nums, 6, 7), count_in_range(nums, 0, 100))
```

```text
(1, 3) (5, 6) (-1, -1) (-1, -1)
6 0 9
```

`count_in_range` answers "how many records fall between two values" in O(log n), the operation behind range queries in databases.

---

## 5. The standard library: `bisect`

You rarely write these by hand in real code. The `bisect` module provides them in C-speed:

| Function | Equivalent | Meaning |
|----------|-----------|---------|
| `bisect.bisect_left(a, x)` | `lower_bound` | first index where `a[i] >= x` |
| `bisect.bisect_right(a, x)` / `bisect.bisect(a, x)` | `upper_bound` | first index where `a[i] > x` |
| `bisect.insort(a, x)` | insert keeping order | O(log n) search + O(n) shift |
| `key=` (Python 3.10+) | search by a computed key | e.g. `key=lambda r: r.date` |

```python
import bisect

nums = [1, 2, 2, 2, 3, 5, 5, 8, 9]
print(bisect.bisect_left(nums, 2), bisect.bisect_right(nums, 2), bisect.bisect_left(nums, 4))

sorted_list = []
for x in (5, 1, 4, 1, 3):
    bisect.insort(sorted_list, x)                # insert while keeping the list sorted
print(sorted_list)

def contains(a, x):
    i = bisect.bisect_left(a, x)
    return i < len(a) and a[i] == x

print(contains(sorted_list, 4), contains(sorted_list, 2), contains([], 1))
```

```text
1 4 5
[1, 1, 3, 4, 5]
True False False
```

A classic use: **grade boundaries** or any "which band does this value fall in?" table:

```python
import bisect

breakpoints = [60, 70, 80, 90]
grades = "FDCBA"


def grade(score):
    return grades[bisect.bisect_right(breakpoints, score)]


print([grade(s) for s in (30, 59, 60, 69, 70, 85, 90, 100)])
```

```text
['F', 'F', 'D', 'D', 'C', 'B', 'A', 'A']
```

Sorted-order search with `key=` (Python 3.10 and later), for records:

```python
import bisect
from dataclasses import dataclass


@dataclass
class Posting:
    day: int
    amount: float


postings = [Posting(1, 10.0), Posting(3, 25.5), Posting(3, 7.0), Posting(8, 100.0), Posting(12, 3.5)]
first_after_day_3 = bisect.bisect_right(postings, 3, key=lambda p: p.day)
first_from_day_3 = bisect.bisect_left(postings, 3, key=lambda p: p.day)
print(first_from_day_3, first_after_day_3)
print([p.amount for p in postings[first_from_day_3:first_after_day_3]], "<- postings on day 3")
print(sum(p.amount for p in postings[bisect.bisect_left(postings, 5, key=lambda p: p.day):]), "<- postings on day 5 or later")
```

```text
1 3
[25.5, 7.0] <- postings on day 3
103.5 <- postings on day 5 or later
```

> **Caution:** `insort` into a Python `list` is O(n) because items shift (Lesson D2). To keep a large sorted collection with fast inserts you need a tree-based structure (Lesson D15).

---

## 6. Variations on a sorted array

### 6.1 Rotated sorted array

A sorted array that has been rotated: `[4, 5, 6, 7, 0, 1, 2]`. It is not fully sorted, but it is two sorted pieces. At least **one half around `mid` is always sorted**. Decide which, and check whether the target lies in it:

```python
def search_rotated(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:                       # the left half [lo..mid] is sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                                           # the right half [mid..hi] is sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


rotated = [4, 5, 6, 7, 0, 1, 2]
print([search_rotated(rotated, t) for t in (0, 4, 7, 2, 3)])
print(search_rotated([1], 1), search_rotated([1], 0), search_rotated([3, 1], 1), search_rotated([], 5))
```

```text
[4, 0, 3, 6, -1]
0 -1 1 -1
```

And the rotation point itself, the minimum element:

```python
def find_min_rotated(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:         # the minimum is to the right of mid
            lo = mid + 1
        else:                            # mid could be the minimum
            hi = mid
    return lo


for arr in ([4, 5, 6, 7, 0, 1, 2], [1, 2, 3], [2, 1], [5]):
    i = find_min_rotated(arr)
    print(arr, "-> min", arr[i], "at index", i)
```

```text
[4, 5, 6, 7, 0, 1, 2] -> min 0 at index 4
[1, 2, 3] -> min 1 at index 0
[2, 1] -> min 1 at index 1
[5] -> min 5 at index 0
```

### 6.2 A peak element

*Find any index whose value is greater than its neighbours (the list is not sorted, adjacent values differ).* Binary search still works. Look at `mid` and `mid + 1`: if the list is rising there, a peak lies to the right; otherwise one lies at `mid` or to the left:

```python
def find_peak(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1                 # rising: climb right
        else:
            hi = mid                     # falling (or at a peak): a peak is at mid or to the left
    return lo


for arr in ([1, 2, 3, 1], [1, 3, 2, 5, 4, 2], [5, 4, 3], [1, 2, 3], [7]):
    i = find_peak(arr)
    print(arr, "-> peak", arr[i], "at", i)
```

```text
[1, 2, 3, 1] -> peak 3 at 2
[1, 3, 2, 5, 4, 2] -> peak 5 at 3
[5, 4, 3] -> peak 5 at 0
[1, 2, 3] -> peak 3 at 2
[7] -> peak 7 at 0
```

Notice that **the array does not need to be sorted** for binary search to work: we need a way to decide, from the middle, which half *must* contain what we want.

### 6.3 Search in a sorted 2D matrix

*Each row is sorted left to right and the first number of each row is larger than the last of the row above.* Treat the matrix as one long sorted list of `rows × cols` items and convert the flat index back into a row and column with `divmod`:

```python
def search_matrix(matrix, target):
    if not matrix or not matrix[0]:
        return False
    rows, cols = len(matrix), len(matrix[0])
    lo, hi = 0, rows * cols - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        r, c = divmod(mid, cols)
        value = matrix[r][c]
        if value == target:
            return True
        if value < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
print(search_matrix(m, 16), search_matrix(m, 13), search_matrix(m, 60), search_matrix([], 1))
```

```text
True False True False
```

---

## 7. Binary search on the answer

This is the most valuable idea in the lesson, and it works on data that doesn't exist as a list at all.

Many optimisation problems ask for **the smallest (or largest) value that satisfies a condition**, for instance "the minimum capacity such that all packages ship within D days". If the condition is **monotonic** (once a value works, every larger value also works; once it fails, every smaller value fails too), the answers form a sequence like:

```text
value:    1    2    3    4    5    6    7    8 ...
works?    no   no   no   no   YES  YES  YES  YES ...
                              ^ the boundary we want
```

That is exactly "find the first `True`" which binary search can do: don't test every value; test the middle, and discard half the candidates.

The recipe:

1. Define `feasible(x)`: can we achieve the goal with answer `x`? (Usually a simple greedy loop, O(n).)
2. Choose the range `[lo, hi]` that surely contains the answer.
3. Binary search for the first `x` where `feasible(x)` is true.

```python
def first_true(lo, hi, feasible):
    # smallest x in [lo, hi] with feasible(x) True, assuming feasible is monotonic (False...False True...True)
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid                    # mid works: it might be the smallest, so keep it
        else:
            lo = mid + 1                # mid fails: the answer is larger
    return lo
```

### 7.1 Integer square root

*Find ⌊√n⌋ without using `sqrt`.* The question "is `x*x <= n`?" is true for small `x` and false for large `x`. We want the **last** `True`. A trick: search for the first `x` where `x*x > n`, then subtract 1:

```python
import math


def isqrt(n):
    lo, hi = 0, n + 1                   # the first x with x*x > n is somewhere in [0, n+1]
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * mid > n:
            hi = mid
        else:
            lo = mid + 1
    return lo - 1


print([isqrt(n) for n in (0, 1, 2, 3, 4, 8, 9, 15, 16, 99, 100)])
print(isqrt(10 ** 18), math.isqrt(10 ** 18))
```

```text
[0, 1, 1, 1, 2, 2, 3, 3, 4, 9, 10]
1000000000 1000000000
```

Even for n = 10¹⁸ the loop runs only about 60 times.

### 7.2 Koko eats bananas

*There are piles of bananas, a guard returns in `h` hours, and Koko eats at `k` bananas per hour from one pile at a time (finishing a small pile wastes the rest of that hour). Find the smallest `k` that lets her finish all piles within `h` hours.*

- `feasible(k)`: total hours needed at speed `k` is `sum(ceil(pile / k))`; feasible if that's `<= h`.
- Monotonic: eating faster can never take longer.
- The answer lies between 1 and the biggest pile.

```python
import math


def min_eating_speed(piles, h):
    def feasible(k):
        return sum(math.ceil(pile / k) for pile in piles) <= h

    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


print(min_eating_speed([3, 6, 7, 11], 8))
print(min_eating_speed([30, 11, 23, 4, 20], 5), min_eating_speed([30, 11, 23, 4, 20], 6))
```

```text
4
30 23
```

Check the working for `[3, 6, 7, 11]` with `h = 8`:

```python
import math

piles = [3, 6, 7, 11]
for k in range(1, 8):
    hours = sum(math.ceil(p / k) for p in piles)
    print(f"k={k}: hours needed = {hours:>2}  {'<= 8: feasible' if hours <= 8 else ''}")
```

```text
k=1: hours needed = 27
k=2: hours needed = 15
k=3: hours needed = 10
k=4: hours needed =  8  <= 8: feasible
k=5: hours needed =  8  <= 8: feasible
k=6: hours needed =  6  <= 8: feasible
k=7: hours needed =  5  <= 8: feasible
```

The table shows the yes/no pattern: `no, no, no, YES, YES…`. Binary search finds the first YES (k = 4) in about log₂(11) ≈ 4 evaluations. With piles of up to a billion bananas that is 30 evaluations rather than a billion.

### 7.3 Shipping packages within D days

*Packages with weights must be shipped in the given order on a ship with a fixed capacity, within `days` days. What is the smallest capacity that works?*

- `feasible(cap)`: simulate loading greedily; start a new day when the next package doesn't fit.
- The capacity is at least the heaviest package (or it can never ship), and at most the total weight (all in one day).

```python
def ship_capacity(weights, days):
    def feasible(capacity):
        needed, load = 1, 0
        for w in weights:
            if load + w > capacity:
                needed += 1                 # start a new day
                load = 0
            load += w
        return needed <= days

    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


print(ship_capacity([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5))
print(ship_capacity([3, 2, 2, 4, 1, 4], 3), ship_capacity([1, 2, 3, 1, 1], 4), ship_capacity([7], 1))
```

```text
15
6 3 7
```

Count the work compared with trying every capacity from the lowest bound:

```python
def feasible_count(weights, days, capacity):
    needed, load = 1, 0
    for w in weights:
        if load + w > capacity:
            needed += 1
            load = 0
        load += w
    return needed <= days


weights = list(range(1, 201))
days = 7
lo, hi = max(weights), sum(weights)

linear_checks = 0
for capacity in range(lo, hi + 1):
    linear_checks += 1
    if feasible_count(weights, days, capacity):
        break

binary_checks = 0
a, b = lo, hi
while a < b:
    mid = (a + b) // 2
    binary_checks += 1
    if feasible_count(weights, days, mid):
        b = mid
    else:
        a = mid + 1

print("answer (linear):", capacity, " feasibility checks:", linear_checks)
print("answer (binary):", a, " feasibility checks:", binary_checks)
```

```text
answer (linear): 2926  feasibility checks: 2727
answer (binary): 2926  feasibility checks: 14
```

Each feasibility check scans all 200 packages, so the saving is in the **number of checks**: from thousands to about a dozen.

### 7.4 Searching real numbers

Binary search also works on continuous values: halve the interval until it is small enough. *Find the cube root of 50.*

```python
def cube_root(x, tolerance=1e-9):
    lo, hi = 0.0, max(1.0, x)
    steps = 0
    while hi - lo > tolerance:
        mid = (lo + hi) / 2
        steps += 1
        if mid ** 3 < x:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2, steps


root, steps = cube_root(50)
print(round(root, 6), steps, round(root ** 3, 6))
print(round(cube_root(27)[0], 6), round(cube_root(0.001)[0], 6))
```

```text
3.684031 36 50.0
3.0 0.1
```

For floating-point answers, loop a fixed number of times (say 100) or until the interval is below a tolerance; never test `lo == hi`, since floats may never become exactly equal.

---

## 8. When binary search does not apply

| Situation | Why not | Instead |
|-----------|---------|---------|
| Unsorted data, no monotonic property | no way to discard half | sort first (O(n log n)) if you'll search many times, or use a hash table |
| A linked list | no O(1) access to the middle: each step costs O(n) | convert to an array, or use a tree / skip list |
| One-time search in a small list | the setup (sorting) outweighs the gain | `x in list` |
| Data that changes constantly | keeping it sorted costs O(n) per insert | balanced BST or heap (Lessons D15, D16) |
| Condition not monotonic | the yes/no flips more than once | check every candidate, or think differently |

A quick check of the monotonic requirement: binary search on a condition that flips twice finds *a* boundary, but not necessarily the one you wanted.

```python
def first_true(lo, hi, feasible):
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def not_monotonic(x):
    return x in (3, 4, 9, 10)               # False False False True True False ... True True


print([x for x in range(12) if not_monotonic(x)])
print("true boundary is 3, binary search says:", first_true(0, 11, not_monotonic))
```

```text
[3, 4, 9, 10]
true boundary is 3, binary search says: 9
```

---

## 9. Stress-testing binary search

Binary search is the poster child for off-by-one bugs, which makes randomised comparison against the obvious linear version especially valuable:

```python
import bisect
import math
import random


def lower_bound(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper_bound(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def classic(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def search_rotated(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


def min_speed(piles, h):
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum(math.ceil(p / mid) for p in piles) <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo


def min_speed_brute(piles, h):
    k = 1
    while sum(math.ceil(p / k) for p in piles) > h:
        k += 1
    return k


random.seed(41)
for case in range(4000):
    nums = sorted(random.randint(0, 12) for _ in range(random.randint(0, 10)))
    t = random.randint(-1, 13)
    assert lower_bound(nums, t) == bisect.bisect_left(nums, t), (nums, t)
    assert upper_bound(nums, t) == bisect.bisect_right(nums, t), (nums, t)
    found = classic(nums, t)
    assert (found != -1) == (t in nums), (nums, t)
    assert found == -1 or nums[found] == t

    distinct = sorted(set(nums))
    if distinct:
        k = random.randrange(len(distinct))
        rotated = distinct[k:] + distinct[:k]
        for value in range(-1, 14):
            got = search_rotated(rotated, value)
            assert (got != -1) == (value in rotated), (rotated, value)

    piles = [random.randint(1, 30) for _ in range(random.randint(1, 6))]
    h = random.randint(len(piles), len(piles) + 20)
    assert min_speed(piles, h) == min_speed_brute(piles, h), (piles, h)
print("4000 random cases: binary searches agree with bisect and brute force")
```

```text
4000 random cases: binary searches agree with bisect and brute force
```

---

## 10. Choosing the form

```text
Looking for an exact value in sorted data?      -> classic (or `x in set` if unsorted)
Need first/last position, count, insertion?     -> lower_bound / upper_bound (bisect)
Is there a yes/no question about an answer X
   that flips once from No to Yes?               -> binary search on the answer (first_true)
Partly sorted (rotated, bitonic, peak)?          -> decide from `mid` which half must hold the answer
```

Checklist before writing the loop:

1. Is the property **monotonic** or the data sorted?
2. Is the range closed `[lo, hi]` or half-open `[lo, hi)`? Pick one and stay consistent.
3. What is the **invariant**, and does each branch preserve it?
4. Does each iteration shrink the range (no `lo = mid` loops with `mid` rounding down)?
5. What does the loop return when nothing matches (`lo == len`)? Is that handled?
6. Test: empty, one item, two items, target smaller than all, larger than all, duplicates.

---

## 11. Where this appears in the real world

- **Databases and indexes.** A B-tree index (or a sorted index on a key) is binary search generalised: finding a row among billions takes a handful of steps. In SAP, reading an internal table with `READ TABLE ... BINARY SEARCH` (after a `SORT`) or using a sorted table is exactly this algorithm. Forgetting the `SORT` first is the classic ABAP bug of Section 1's precondition.
- **`git bisect`.** To find which commit introduced a bug, Git binary-searches the history: test the middle commit, discard half. A thousand commits need about 10 tests.
- **Log and time-series lookup.** Finding the first log line after a timestamp in a sorted file, or the record that applied on a given date, is a `bisect` call. Looking up which pricing band, tax slab or rate applies to a value uses `bisect_right` on the breakpoints (Section 5).
- **Tuning and thresholds.** Searching on the answer finds the smallest batch size, timeout, capacity or rate limit that still meets a target, with each "test" being a simulation or load run. This is how autoscalers and capacity planners are often reasoned about.
- **Agentic AI.** To find the longest prompt (or most documents) that still fits a model's context limit, binary-search on the number of items, since "fits within the limit" is monotonic. Evaluating which step of a long agent trace first went wrong is again `git bisect`-style: check the middle, discard half.
- **Numerical methods.** Root finding (the bisection method), computing square roots and inverse functions, and finding break-even points by halving an interval.
- **TaskDesk (Phase 6).** Finding all tasks created after a given time in a list sorted by `created_at`, or paginating by a cursor value, uses `bisect` rather than scanning.

---

## ✅ Takeaways

- **Binary search** finds a value in **sorted** data in O(log n) by discarding half the candidates each step: a million items → 20 steps, a billion → 30.
- It is easy to get wrong. Decide: inclusive `[lo, hi]` with `while lo <= hi` and `mid ± 1`, or half-open `[lo, hi)` with `while lo < hi` and `hi = mid`. Reason with an **invariant**.
- **`lower_bound` / `upper_bound`** (`bisect_left` / `bisect_right`) give the first position `>= x` / `> x`. From them you get first/last occurrence, counts in a range, and insertion points. Use the `bisect` module.
- `insort` finds in O(log n) but still shifts in O(n) for a list.
- Binary search needs only a **rule to discard half**: rotated arrays, peaks and 2D matrices all work without being sorted outright.
- **Binary search on the answer** works whenever a feasibility question is **monotonic**; the check is typically an O(n) greedy loop; the total is O(n log range).
- For real numbers, iterate a fixed number of times or until a tolerance; don't test equality.
- If you must search many times, **sorting once** (O(n log n)) plus binary search beats repeated linear scans; for one search a linear scan is fine.
- Test with empty, one, two items, duplicates, and absent values at both extremes, and compare against `bisect`/brute force.

---

## 🎯 Checkpoint D12

**Q1**

```python
# Q1
def bs(nums, t):
    lo, hi = 0, len(nums) - 1
    steps = 0
    while lo <= hi:
        steps += 1
        mid = (lo + hi) // 2
        if nums[mid] == t:
            return mid, steps
        if nums[mid] < t:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, steps

data = [1, 3, 5, 7, 9, 11, 13, 15]
print(bs(data, 13), bs(data, 1), bs(data, 6))
```

**Q2**

```python
# Q2
import bisect

a = [10, 20, 20, 20, 30, 40]
print(bisect.bisect_left(a, 20), bisect.bisect_right(a, 20))
print(bisect.bisect_left(a, 25), bisect.bisect_right(a, 5), bisect.bisect_left(a, 99))
```

**Q3**

```python
# Q3
def first_true(lo, hi, ok):
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo

print(first_true(0, 100, lambda x: x * x >= 50), first_true(1, 10, lambda x: x >= 1))
```

**Q4**

```python
# Q4
def find_min(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]

print(find_min([6, 7, 8, 1, 2, 3, 4, 5]), find_min([2, 3, 4, 1]), find_min([1, 2, 3]))
```

**Q5 — explain in words:** State the invariant for the classic `lo <= hi` binary search, and use it to explain why the loop terminates and why returning `-1` after the loop is correct.

**Q6 — explain in words:** What does it mean for a question to be *monotonic*, and why is that exactly the property that lets you "binary search on the answer"? Give an example from this lesson.

**Q7 — explain in words:** You have 10 million customer records that you will search many times by customer number, and the list is currently unsorted. Compare (a) a linear scan each time, (b) sort once and binary search, (c) build a dictionary. When would you choose each?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
(6, 3) (0, 3) (-1, 3)
```

For `13` the search visits `mid = 3` (value 7), `mid = 5` (11), `mid = 6` (13): three steps, index 6. For `1` it goes left every time, visiting indices 3, 1, 0: three steps, found at index 0. For `6` (absent) it visits indices 3, 1, 2, then the range is empty: three steps and a result of −1.

**Q2**

```text
1 4
4 0 6
```

`bisect_left(a, 20)` is the first position holding 20 (index 1), `bisect_right` is one past the last 20 (index 4): the difference 3 is the count of 20s. 25 would be inserted at index 4. 5 is smaller than everything (index 0). 99 is larger than everything (index 6 = `len(a)`).

**Q3**

```text
8 1
```

The smallest `x` with `x * x >= 50` is 8 (7 × 7 = 49 fails, 8 × 8 = 64 works). In the second call every candidate in `[1, 10]` is feasible, so the first `True` is the lower end, 1.

**Q4**

```text
1 1 1
```

`[6, 7, 8, 1, 2, 3, 4, 5]` has its rotation point at the 1, `[2, 3, 4, 1]` at the 1, and an unrotated `[1, 2, 3]` has its minimum at the front. The test `nums[mid] > nums[hi]` says "the drop is to the right of mid".

**Q5**

Invariant: *if the target is in the list at all, it is in `nums[lo..hi]`.* It holds at the start (the range is the whole list). Each iteration compares `nums[mid]`: if it is equal we return; if smaller, the target (sorted list) cannot be at or left of `mid`, so `lo = mid + 1` preserves the invariant; if larger, `hi = mid - 1` does. Each step removes at least the item at `mid`, so `hi - lo` strictly decreases and the loop must end. It ends only when `lo > hi`, an empty range, and by the invariant a target could only be in an empty range if it wasn't present, so returning −1 is correct.

**Q6**

A yes/no question about a candidate answer `x` is monotonic if its answers look like `no, no, ..., no, yes, yes, ..., yes` (or the reverse): once it becomes true it stays true as `x` increases. That structure means that testing a middle candidate tells you which half the boundary lies in, so half the candidates can be discarded each time, exactly like searching a sorted list. Example: "can Koko finish at speed k within h hours?" If speed 5 works, then 6, 7, … also work; if 3 fails, 2 and 1 fail. The smallest working speed is the boundary between the no-region and the yes-region.

**Q7**

(a) A linear scan is O(n) per search: 10 million comparisons each time. It's the right choice only for a one-off lookup, where sorting would cost more than it saves. (b) Sorting costs O(n log n) once, then each search takes ~24 steps; it uses no extra memory beyond the list, supports range queries ("customers between 1000 and 2000") and finds the nearest value, but inserting new customers into a sorted `list` costs O(n). (c) A dictionary costs O(n) to build and O(1) per exact lookup but uses much more memory, can't answer range or nearest-value queries and gives no ordering. Choose (c) for many exact lookups; (b) when you also need ranges, ordering or low memory and the data rarely changes; (a) for a single lookup.

</details>

**Next: Lesson D13 — Sorting algorithms. How data gets ordered: bubble, selection and insertion sort for intuition, then merge sort, quicksort and heap sort for speed, plus Python's own Timsort and when stability matters.**

---

# Lesson D13 — Sorting Algorithms

Sorting is the most studied problem in computer science, and for good reason: sorted data makes searching fast (Lesson D12), makes duplicates adjacent, makes merging trivial (Lesson D5), and makes ranges easy to read. In everyday Python you will call `sorted()` and be done. So why learn the algorithms? Because each one teaches a different **design idea** (repeated selection, insertion, divide and conquer, partitioning, heaps, counting), because they show exactly what "O(n²) versus O(n log n)" costs in practice, and because the properties of sorting (*stability*, *in-place*, *adaptivity*) affect the code you write every day.

> **Analogy: sorting a hand of playing cards.**
> *Selection*: find the lowest card, put it first; find the next lowest, and so on. *Insertion*: pick up cards one at a time and slide each into its right place among the cards already in your hand. *Merge*: split the pile in two, sort each half, then interleave the two sorted halves. *Quicksort*: pick one card as a pivot, throw lower cards to one side and higher ones to the other, then sort each side. Same cards, same goal, very different amounts of effort.

---

## 1. Vocabulary

| Term | Meaning |
|------|---------|
| **Comparison sort** | decides order only by comparing two items (`a < b`). Cannot beat O(n log n) in the worst case (see 1.1). |
| **Stable** | items that compare equal keep their original relative order. Matters when sorting records by one field after another. |
| **In-place** | uses O(1) extra memory beyond the input (apart from the recursion stack). |
| **Adaptive** | gets faster if the input is already nearly sorted. |
| **Internal vs external** | external sorting handles data too big for memory (merge-based). |

### 1.1 Why n log n is a floor for comparison sorts

There are n! possible orderings of n items. Each comparison has two outcomes, so k comparisons can distinguish at most 2ᵏ orderings. To tell all n! orderings apart you need 2ᵏ ≥ n!, i.e. k ≥ log₂(n!) ≈ n log₂ n. Let's see the number:

```python
import math

print(f"{'n':>6} {'n!':>12} {'min comparisons':>16} {'n log2 n':>10}")
for n in (4, 8, 16, 32, 64):
    ordering_count = math.factorial(n)
    bound = math.ceil(math.log2(ordering_count))
    print(f"{n:>6} {ordering_count:>12.3e} {bound:>16} {n * math.log2(n):>10.0f}")
```

```text
     n           n!  min comparisons   n log2 n
     4    2.400e+01                5          8
     8    4.032e+04               16         24
    16    2.092e+13               45         64
    32    2.631e+35              118        160
    64    1.269e+89              296        384
```

So no algorithm that only compares can sort 64 items in fewer than 296 comparisons in the worst case. The algorithms below that beat this (section 8) do so by **not** comparing: they use the item's value as an index.

---

## 2. A harness to count the work

We will compare the algorithms by **counting comparisons and moves**, never by timing (counts are exact and repeatable). Every sort below takes a list and a `stats` dictionary and updates `stats["compare"]` and `stats["move"]`:

```python
import random


def make_inputs(n, seed=7):
    rng = random.Random(seed)
    return {
        "random": [rng.randint(0, n * 3) for _ in range(n)],
        "sorted": list(range(n)),
        "reversed": list(range(n, 0, -1)),
        "few unique": [rng.randint(0, 3) for _ in range(n)],
    }


inputs = make_inputs(12)
for name, data in inputs.items():
    print(f"{name:<11} {data}")
```

```text
random      [20, 9, 25, 3, 4, 34, 6, 23, 3, 32, 13, 2]
sorted      [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
reversed    [12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
few unique  [0, 3, 3, 0, 1, 0, 3, 0, 0, 1, 0, 3]
```

---

## 3. The three simple O(n²) sorts

### 3.1 Bubble sort

Sweep through the list swapping neighbouring items that are out of order. After the first sweep the largest item has "bubbled" to the end; after the second, the second largest, and so on:

```text
[5, 1, 4, 2]
sweep 1:  5>1 swap -> [1,5,4,2]; 5>4 swap -> [1,4,5,2]; 5>2 swap -> [1,4,2,5]
sweep 2:  1<4 ok;   4>2 swap -> [1,2,4,5]; (5 already in place)
sweep 3:  no swaps -> done
```

```python
def bubble_sort(a, stats):
    a = a[:]
    n = len(a)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            stats["compare"] += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                stats["move"] += 1
                swapped = True
        if not swapped:                       # a clean sweep means it's sorted: stop early
            break
    return a


stats = {"compare": 0, "move": 0}
print(bubble_sort([5, 1, 4, 2, 8, 0], stats), stats)
```

```text
[0, 1, 2, 4, 5, 8] {'compare': 15, 'move': 9}
```

The `swapped` flag makes it **adaptive**: on already-sorted input it finishes after one sweep (n − 1 comparisons).

### 3.2 Selection sort

Repeatedly find the smallest item in the unsorted part and swap it to the front of that part. It always does the same number of comparisons whatever the input, but only n − 1 swaps at most:

```python
def selection_sort(a, stats):
    a = a[:]
    n = len(a)
    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            stats["compare"] += 1
            if a[j] < a[smallest]:
                smallest = j
        if smallest != i:
            a[i], a[smallest] = a[smallest], a[i]
            stats["move"] += 1
    return a


stats = {"compare": 0, "move": 0}
print(selection_sort([5, 1, 4, 2, 8, 0], stats), stats)
```

```text
[0, 1, 2, 4, 5, 8] {'compare': 15, 'move': 3}
```

It is not stable: swapping the minimum to the front can jump an item over an equal one. Here is the proof with labelled equal values:

```python
def selection_sort_pairs(a):
    a = a[:]
    for i in range(len(a) - 1):
        smallest = i
        for j in range(i + 1, len(a)):
            if a[j][0] < a[smallest][0]:             # compare only the number
                smallest = j
        a[i], a[smallest] = a[smallest], a[i]
    return a


records = [(3, "first 3"), (3, "second 3"), (1, "one")]
print(selection_sort_pairs(records))
```

```text
[(1, 'one'), (3, 'second 3'), (3, 'first 3')]
```

The two 3s came out in the opposite order from the way they went in: *unstable*.

### 3.3 Insertion sort

Grow a sorted region at the front. Take the next item and slide it left past every larger item until it fits. This is how most people sort cards:

```text
[3, 5, 8 | 4, 1]          the bar marks the sorted part
take 4: shift 8, shift 5 right, drop 4 -> [3, 4, 5, 8 | 1]
take 1: shift 8, 5, 4, 3 right, drop 1 -> [1, 3, 4, 5, 8]
```

```python
def insertion_sort(a, stats):
    a = a[:]
    for i in range(1, len(a)):
        item = a[i]
        j = i - 1
        while j >= 0:
            stats["compare"] += 1
            if a[j] > item:
                a[j + 1] = a[j]                 # shift the larger item one place right
                stats["move"] += 1
                j -= 1
            else:
                break
        a[j + 1] = item
    return a


stats = {"compare": 0, "move": 0}
print(insertion_sort([5, 1, 4, 2, 8, 0], stats), stats)
```

```text
[0, 1, 2, 4, 5, 8] {'compare': 12, 'move': 9}
```

Insertion sort is **stable** (it stops at an equal item, never jumps over it), **in-place**, and very **adaptive**: on nearly sorted data it is close to O(n). That is why professional sorting routines use it for small pieces.

### 3.4 Comparing the three

```python
import random


def make_inputs(n, seed=7):
    rng = random.Random(seed)
    return {
        "random": [rng.randint(0, n * 3) for _ in range(n)],
        "sorted": list(range(n)),
        "reversed": list(range(n, 0, -1)),
        "few unique": [rng.randint(0, 3) for _ in range(n)],
    }


def bubble_sort(a, stats):
    a = a[:]
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(end):
            stats["compare"] += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                stats["move"] += 1
                swapped = True
        if not swapped:
            break
    return a


def selection_sort(a, stats):
    a = a[:]
    for i in range(len(a) - 1):
        smallest = i
        for j in range(i + 1, len(a)):
            stats["compare"] += 1
            if a[j] < a[smallest]:
                smallest = j
        if smallest != i:
            a[i], a[smallest] = a[smallest], a[i]
            stats["move"] += 1
    return a


def insertion_sort(a, stats):
    a = a[:]
    for i in range(1, len(a)):
        item, j = a[i], i - 1
        while j >= 0:
            stats["compare"] += 1
            if a[j] > item:
                a[j + 1] = a[j]
                stats["move"] += 1
                j -= 1
            else:
                break
        a[j + 1] = item
    return a


n = 200
print(f"n = {n}: comparisons / moves")
print(f"{'input':<12} {'bubble':>16} {'selection':>16} {'insertion':>16}")
for name, data in make_inputs(n).items():
    cells = []
    for algorithm in (bubble_sort, selection_sort, insertion_sort):
        stats = {"compare": 0, "move": 0}
        assert algorithm(data, stats) == sorted(data)
        cells.append(f"{stats['compare']:>7}/{stats['move']:<7}")
    print(f"{name:<12} {cells[0]:>16} {cells[1]:>16} {cells[2]:>16}")
```

```text
n = 200: comparisons / moves
input                  bubble        selection        insertion
random          19647/10460      19900/194        10652/10460
sorted            199/0          19900/0            199/0
reversed        19900/19900      19900/100        19900/19900
few unique      18724/7613       19900/150         7810/7613
```

Read the table row by row: selection sort does ~n²/2 comparisons *always* (19,900 for n = 200) but few moves; bubble and insertion collapse to n − 1 comparisons on sorted input; reversed input is the worst case for both (about n²/2 moves). Insertion sort makes the fewest comparisons on every input and is the best all-rounder of the three (selection sort wins only on the number of moves), which is why it's the only one of them anyone uses in practice.

### Take a moment and predict it

How many comparisons does insertion sort need on an **already sorted** list of 1,000 items, and on a **reversed** list of 1,000 items?

```python
def insertion_compares(a):
    a, count = a[:], 0
    for i in range(1, len(a)):
        item, j = a[i], i - 1
        while j >= 0:
            count += 1
            if a[j] > item:
                a[j + 1] = a[j]
                j -= 1
            else:
                break
        a[j + 1] = item
    return count


print(insertion_compares(list(range(1000))), insertion_compares(list(range(1000, 0, -1))))
```

Take a moment and predict it.

```text
999 499500
```

Sorted: each item needs one comparison to learn it's already in place: n − 1 = 999. Reversed: each item must be compared with everything before it: 1 + 2 + … + 999 = 499,500. The same algorithm differs by a factor of 500 depending on the input order.

---

## 4. Merge sort: divide and conquer

Split the list in half, sort each half **recursively** (Lesson D11), then merge the two sorted halves with the two-pointer merge of Lesson D5. The base case is a list of 0 or 1 items.

```text
[38, 27, 43, 3, 9, 82, 10]
          split
[38, 27, 43]     [3, 9, 82, 10]
  split              split
[38] [27, 43]    [3, 9] [82, 10]
       split       ...     ...
     [27] [43]
          merge up
[27, 38, 43]     [3, 9, 10, 82]
          merge
[3, 9, 10, 27, 38, 43, 82]
```

```python
def merge_sort(a, stats):
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
    left = merge_sort(a[:mid], stats)
    right = merge_sort(a[mid:], stats)
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        stats["compare"] += 1
        if left[i] <= right[j]:                  # <= keeps the sort stable (the left item wins ties)
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
        stats["move"] += 1
    rest = left[i:] + right[j:]
    merged.extend(rest)
    stats["move"] += len(rest)
    return merged


stats = {"compare": 0, "move": 0}
print(merge_sort([38, 27, 43, 3, 9, 82, 10], stats), stats)
```

```text
[3, 9, 10, 27, 38, 43, 82] {'compare': 13, 'move': 20}
```

**Cost:** the list is halved about log₂ n times, and each level of the recursion does a total of about n work in merging, so **O(n log n)** in every case (best, average and worst). It is **stable**. The price: **O(n) extra memory** for the merged lists.

Let us measure it against insertion sort as n grows:

```python
import random


def merge_sort(a, stats):
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
    left, right = merge_sort(a[:mid], stats), merge_sort(a[mid:], stats)
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        stats["compare"] += 1
        if left[i] <= right[j]:
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:]); merged.extend(right[j:])
    return merged


def insertion_compares(a):
    a, count = a[:], 0
    for i in range(1, len(a)):
        item, j = a[i], i - 1
        while j >= 0:
            count += 1
            if a[j] > item:
                a[j + 1] = a[j]; j -= 1
            else:
                break
        a[j + 1] = item
    return count


rng = random.Random(1)
print(f"{'n':>7} {'insertion':>12} {'merge sort':>11}")
for n in (100, 1000, 5000):
    data = [rng.random() for _ in range(n)]
    stats = {"compare": 0, "move": 0}
    merge_sort(data, stats)
    print(f"{n:>7} {insertion_compares(data):>12} {stats['compare']:>11}")
```

```text
      n    insertion  merge sort
    100         2268         549
   1000       246604        8679
   5000      6234908       55236
```

For 5,000 random items insertion sort needs about 6 million comparisons and merge sort about 55 thousand.

### 4.1 A merge sort that sorts in place of copies: bottom-up

The recursive version slices lists (copies). A **bottom-up** version avoids recursion altogether: merge runs of length 1 into runs of 2, then 2 into 4, and so on, using one reusable buffer:

```python
def merge_sort_bottom_up(a):
    a = a[:]
    n = len(a)
    buffer = [None] * n
    width = 1
    while width < n:
        for start in range(0, n, 2 * width):
            mid = min(start + width, n)
            end = min(start + 2 * width, n)
            i, j, k = start, mid, start
            while i < mid and j < end:
                if a[i] <= a[j]:
                    buffer[k] = a[i]; i += 1
                else:
                    buffer[k] = a[j]; j += 1
                k += 1
            while i < mid:
                buffer[k] = a[i]; i += 1; k += 1
            while j < end:
                buffer[k] = a[j]; j += 1; k += 1
        a, buffer = buffer, a                     # swap the roles of the two arrays
        width *= 2
    return a


print(merge_sort_bottom_up([38, 27, 43, 3, 9, 82, 10]))
print(merge_sort_bottom_up([]), merge_sort_bottom_up([1]), merge_sort_bottom_up([2, 1]))
```

```text
[3, 9, 10, 27, 38, 43, 82]
[] [1] [1, 2]
```

### 4.2 Merge sort for linked lists and huge files

Merge sort is the algorithm of choice when you can't index into the data randomly: it needs only sequential access. That makes it ideal for **linked lists** (merging relinks nodes with no extra memory, Lesson D10) and for **external sorting**: sort chunks that fit in memory, write them out, and merge the sorted chunk files. Python's `heapq.merge` does a lazy k-way merge:

```python
import heapq

chunk1 = [1, 4, 9, 20]
chunk2 = [2, 3, 10, 11]
chunk3 = [0, 5, 6]
merged = heapq.merge(chunk1, chunk2, chunk3)            # lazy: nothing is computed yet
print(type(merged).__name__)
print(list(merged))
```

```text
generator
[0, 1, 2, 3, 4, 5, 6, 9, 10, 11, 20]
```

---

## 5. Quicksort: partitioning

Choose a **pivot**. Rearrange the list so that everything smaller comes before the pivot and everything larger after it (**partition**). The pivot is then in its final position. Recursively sort the two sides. Unlike merge sort, the work happens *before* the recursion, and there is no merge step.

### 5.1 The partition step

The Lomuto partition scheme: use the last item as the pivot, keep a boundary `i` between "smaller than pivot" and "not yet known":

```python
def partition(a, lo, hi, stats):
    pivot = a[hi]
    boundary = lo                               # a[lo:boundary] holds items < pivot
    for j in range(lo, hi):
        stats["compare"] += 1
        if a[j] < pivot:
            a[boundary], a[j] = a[j], a[boundary]
            boundary += 1
    a[boundary], a[hi] = a[hi], a[boundary]     # put the pivot between the two groups
    return boundary


data = [8, 3, 9, 1, 7, 2, 5]
stats = {"compare": 0}
p = partition(data, 0, len(data) - 1, stats)
print(data, "pivot index:", p, "pivot:", data[p])
print("left of pivot:", data[:p], " right of pivot:", data[p + 1:])
```

```text
[3, 1, 2, 5, 7, 9, 8] pivot index: 3 pivot: 5
left of pivot: [3, 1, 2]  right of pivot: [7, 9, 8]
```

The pivot `5` is in its final sorted position, everything left of it is smaller, everything right larger. The two sides are not sorted themselves yet.

### 5.2 Quicksort with a last-item pivot

```python
def quicksort(a, lo, hi, stats):
    stats["depth"] = max(stats.get("depth", 0), stats.get("current", 0))
    if lo >= hi:
        return
    pivot = a[hi]
    boundary = lo
    for j in range(lo, hi):
        stats["compare"] += 1
        if a[j] < pivot:
            a[boundary], a[j] = a[j], a[boundary]
            boundary += 1
    a[boundary], a[hi] = a[hi], a[boundary]
    stats["current"] = stats.get("current", 0) + 1
    quicksort(a, lo, boundary - 1, stats)
    quicksort(a, boundary + 1, hi, stats)
    stats["current"] -= 1


data = [8, 3, 9, 1, 7, 2, 5, 6, 4]
stats = {"compare": 0}
quicksort(data, 0, len(data) - 1, stats)
print(data, "comparisons:", stats["compare"], "max depth:", stats["depth"])
```

```text
[1, 2, 3, 4, 5, 6, 7, 8, 9] comparisons: 16 max depth: 3
```

### 5.3 The danger: bad pivots

If the pivot is always the smallest or largest item, one side is empty and the other has n − 1 items. The recursion depth becomes n and the cost O(n²). With "last item as pivot", that happens on **already sorted input**, the most common input of all:

```python
import sys


def quicksort_last(a, lo, hi, stats):
    if lo >= hi:
        return
    pivot, boundary = a[hi], lo
    for j in range(lo, hi):
        stats["compare"] += 1
        if a[j] < pivot:
            a[boundary], a[j] = a[j], a[boundary]
            boundary += 1
    a[boundary], a[hi] = a[hi], a[boundary]
    quicksort_last(a, lo, boundary - 1, stats)
    quicksort_last(a, boundary + 1, hi, stats)


sys.setrecursionlimit(10000)
import random

rng = random.Random(3)
print(f"{'n':>6} {'random input':>13} {'sorted input':>13}")
for n in (100, 500, 900):
    shuffled = [rng.random() for _ in range(n)]
    s1, s2 = {"compare": 0}, {"compare": 0}
    quicksort_last(shuffled[:], 0, n - 1, s1)
    quicksort_last(sorted(shuffled), 0, n - 1, s2)
    print(f"{n:>6} {s1['compare']:>13} {s2['compare']:>13}")
```

```text
     n  random input  sorted input
   100           675          4950
   500          5113        124750
   900          9742        404550
```

On sorted input the count is exactly n(n−1)/2: quadratic. With real data that is "mostly sorted", a naive quicksort turns catastrophic. The fixes:

1. **Random pivot**: pick a random item as the pivot, so no particular input can reliably trigger the worst case.
2. **Median of three**: use the median of the first, middle and last items.
3. **Three-way partition** to handle many duplicates (below).

```python
import random


def quicksort_random(a, lo, hi, stats, rng):
    if lo >= hi:
        return
    r = rng.randint(lo, hi)
    a[r], a[hi] = a[hi], a[r]                     # move a random item to the pivot slot
    pivot, boundary = a[hi], lo
    for j in range(lo, hi):
        stats["compare"] += 1
        if a[j] < pivot:
            a[boundary], a[j] = a[j], a[boundary]
            boundary += 1
    a[boundary], a[hi] = a[hi], a[boundary]
    quicksort_random(a, lo, boundary - 1, stats, rng)
    quicksort_random(a, boundary + 1, hi, stats, rng)


rng = random.Random(5)
print(f"{'n':>6} {'sorted input, random pivot':>28}")
for n in (100, 1000, 5000):
    data = list(range(n))
    stats = {"compare": 0}
    quicksort_random(data, 0, n - 1, stats, rng)
    print(f"{n:>6} {stats['compare']:>28}")
```

```text
     n   sorted input, random pivot
   100                          597
  1000                        10499
  5000                        74611
```

With a random pivot, the same sorted input now grows like n log n: 597, 10,499 and 74,611 comparisons for n = 100, 1,000 and 5,000, compared with 4,950, 499,500 and about 12.5 million for the fixed pivot.

### 5.4 Many duplicates: three-way partition

If the list has many equal items, the simple partition performs badly (equal items all fall on one side). The **Dutch national flag** partition from Lesson D5 splits into three zones: less than, equal to, greater than the pivot. Equal items are done and never revisited:

```python
import random


def quicksort3(a, lo, hi, stats, rng):
    if lo >= hi:
        return
    pivot = a[rng.randint(lo, hi)]
    lt, i, gt = lo, lo, hi                       # a[lo:lt] < pivot, a[lt:i] == pivot, a[gt+1:hi+1] > pivot
    while i <= gt:
        stats["compare"] += 1
        if a[i] < pivot:
            a[lt], a[i] = a[i], a[lt]
            lt += 1
            i += 1
        elif a[i] > pivot:
            a[i], a[gt] = a[gt], a[i]
            gt -= 1
        else:
            i += 1
    quicksort3(a, lo, lt - 1, stats, rng)
    quicksort3(a, gt + 1, hi, stats, rng)


def quicksort_two_way(a, lo, hi, stats, rng):
    if lo >= hi:
        return
    r = rng.randint(lo, hi)
    a[r], a[hi] = a[hi], a[r]
    pivot, boundary = a[hi], lo
    for j in range(lo, hi):
        stats["compare"] += 1
        if a[j] < pivot:
            a[boundary], a[j] = a[j], a[boundary]
            boundary += 1
    a[boundary], a[hi] = a[hi], a[boundary]
    quicksort_two_way(a, lo, boundary - 1, stats, rng)
    quicksort_two_way(a, boundary + 1, hi, stats, rng)


import sys
sys.setrecursionlimit(10000)
rng = random.Random(9)
n = 800
for name, data in (("random distinct", [rng.random() for _ in range(n)]), ("only 3 distinct values", [rng.randint(0, 2) for _ in range(n)])):
    s2, s3 = {"compare": 0}, {"compare": 0}
    a, b = data[:], data[:]
    quicksort_two_way(a, 0, n - 1, s2, random.Random(1))
    quicksort3(b, 0, n - 1, s3, random.Random(1))
    assert a == b == sorted(data)
    print(f"{name:<24} two-way: {s2['compare']:>7}   three-way: {s3['compare']:>7}")
```

```text
random distinct          two-way:    8054   three-way:    9164
only 3 distinct values   two-way:  108096   three-way:    1579
```

With only three distinct values, the three-way version needs about 2 comparisons per item and finishes; the two-way version degrades towards O(n²) (here 68 times more comparisons). On distinct values the two are about the same (the three-way one even does slightly more work), so the three-way partition is a safeguard for repetitive data rather than a speed-up for all data.

### 5.5 Quickselect: the k-th smallest without sorting everything

Partitioning places one item in its final position. To find the k-th smallest you need to recurse into only **one** side. Average cost: O(n). Median-finding, percentiles and "top k" all use it:

```python
import random


def quickselect(nums, k, rng=random.Random(2)):
    # k-th smallest, 0-based: k = 0 is the minimum
    a = nums[:]
    lo, hi = 0, len(a) - 1
    while True:
        if lo == hi:
            return a[lo]
        r = rng.randint(lo, hi)
        a[r], a[hi] = a[hi], a[r]
        pivot, boundary = a[hi], lo
        for j in range(lo, hi):
            if a[j] < pivot:
                a[boundary], a[j] = a[j], a[boundary]
                boundary += 1
        a[boundary], a[hi] = a[hi], a[boundary]
        if k == boundary:
            return a[boundary]
        if k < boundary:
            hi = boundary - 1
        else:
            lo = boundary + 1


data = [7, 10, 4, 3, 20, 15, 1, 8]
print(sorted(data))
print([quickselect(data, k) for k in range(len(data))])
print("median:", quickselect(data, len(data) // 2))
```

```text
[1, 3, 4, 7, 8, 10, 15, 20]
[1, 3, 4, 7, 8, 10, 15, 20]
median: 8
```

---

## 6. Heap sort (preview of Lesson D16)

A **heap** is a tree stored in an array where every parent is larger than its children (a max-heap), so the largest item is always at index 0. Heap sort first arranges the list into a max-heap (O(n)), then repeatedly swaps the maximum to the end of the list and repairs the heap for the rest (O(log n) each). Result: **O(n log n) in the worst case, in place**, though it is not stable and its memory access pattern is unfriendly to CPU caches. The heap structure itself is the subject of Lesson D16; here is the complete algorithm as a preview:

```python
def heap_sort(a):
    a = a[:]
    n = len(a)

    def sift_down(root, end):
        # push a[root] down until both children are no larger (within a[:end])
        while True:
            child = 2 * root + 1
            if child >= end:
                return
            if child + 1 < end and a[child + 1] > a[child]:
                child += 1                              # the larger of the two children
            if a[root] >= a[child]:
                return
            a[root], a[child] = a[child], a[root]
            root = child

    for start in range(n // 2 - 1, -1, -1):             # build the max-heap bottom-up
        sift_down(start, n)
    for end in range(n - 1, 0, -1):                     # move the max to its final place, shrink the heap
        a[0], a[end] = a[end], a[0]
        sift_down(0, end)
    return a


print(heap_sort([38, 27, 43, 3, 9, 82, 10]))
print(heap_sort([]), heap_sort([1]), heap_sort([2, 2, 1]))
```

```text
[3, 9, 10, 27, 38, 43, 82]
[] [1] [1, 2, 2]
```

---

## 7. Choosing among the comparison sorts

| Algorithm | Best | Average | Worst | Extra memory | Stable | Notes |
|-----------|------|---------|-------|--------------|--------|-------|
| Bubble | O(n)* | O(n²) | O(n²) | O(1) | yes | *with the early-exit flag; teaching only |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | no | fewest swaps (≤ n−1) |
| Insertion | O(n) | O(n²) | O(n²) | O(1) | yes | excellent for small or nearly sorted data |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | yes | guaranteed; sequential access |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) stack | no | usually fastest in practice; needs a good pivot |
| Heap | O(n log n) | O(n log n) | O(n log n) | O(1) | no | guaranteed and in place |
| **Timsort** (Python) | **O(n)** | O(n log n) | O(n log n) | O(n) | **yes** | hybrid; section 9 |

---

## 8. Beating n log n: sorts that don't compare

If the items are **integers in a known small range**, you can sort without ever comparing two items.

### 8.1 Counting sort

Count how many times each value appears, then write the values out in order. O(n + k) where k is the range of values:

```python
def counting_sort(nums, max_value):
    counts = [0] * (max_value + 1)
    for x in nums:
        counts[x] += 1                            # one pass to count
    result = []
    for value, count in enumerate(counts):
        result.extend([value] * count)            # one pass over the range to write
    return result


ratings = [4, 1, 5, 3, 4, 4, 2, 5, 1, 3, 5, 5]      # ratings from 1 to 5
print(counting_sort(ratings, 5))
print(counting_sort([], 5), counting_sort([0, 0], 3))
```

```text
[1, 1, 2, 3, 3, 4, 4, 4, 5, 5, 5, 5]
[] [0, 0]
```

Counting sort is great for ratings, ages, ASCII characters and scores. It breaks down when the range is huge compared to n (sorting ten numbers between 0 and a billion would allocate a billion counters).

### 8.2 Radix sort

Sort multi-digit integers by processing one digit at a time, from the least significant to the most. Each pass must be **stable** (this is where stability earns its keep), so earlier passes' order is preserved among equal digits:

```python
def radix_sort(nums):
    if not nums:
        return []
    result = nums[:]
    place = 1
    while max(result) // place > 0:
        buckets = [[] for _ in range(10)]
        for x in result:
            buckets[(x // place) % 10].append(x)      # stable: items keep their order inside a bucket
        result = [x for bucket in buckets for x in bucket]
        place *= 10
    return result


print(radix_sort([170, 45, 75, 90, 802, 24, 2, 66]))
print(radix_sort([]), radix_sort([5]), radix_sort([100, 10, 1]))
```

```text
[2, 24, 45, 66, 75, 90, 170, 802]
[] [5] [1, 10, 100]
```

Trace the passes for `[170, 45, 75, 90, 802, 24, 2, 66]`:

```python
result = [170, 45, 75, 90, 802, 24, 2, 66]
place = 1
while max(result) // place > 0:
    buckets = [[] for _ in range(10)]
    for x in result:
        buckets[(x // place) % 10].append(x)
    result = [x for bucket in buckets for x in bucket]
    print(f"after sorting by the {place:>3}s digit: {result}")
    place *= 10
```

```text
after sorting by the   1s digit: [170, 90, 802, 2, 24, 45, 75, 66]
after sorting by the  10s digit: [802, 2, 24, 45, 66, 170, 75, 90]
after sorting by the 100s digit: [2, 24, 45, 66, 75, 90, 170, 802]
```

With d digits per number the cost is O(d · (n + 10)), which is linear in n for fixed d.

### 8.3 Bucket sort

For values spread evenly over a range (say floating-point numbers between 0 and 1), distribute them into buckets by value, sort each tiny bucket, and concatenate:

```python
import random


def bucket_sort(values, buckets=10):
    # values are floats in [0, 1)
    groups = [[] for _ in range(buckets)]
    for v in values:
        groups[int(v * buckets)].append(v)
    result = []
    for group in groups:
        result.extend(sorted(group))              # each bucket is tiny
    return result


rng = random.Random(4)
values = [round(rng.random(), 3) for _ in range(12)]
print(values)
print(bucket_sort(values))
print(bucket_sort(values) == sorted(values))
```

```text
[0.236, 0.103, 0.396, 0.155, 0.067, 0.402, 0.918, 0.8, 0.765, 0.222, 0.537, 0.277]
[0.067, 0.103, 0.155, 0.222, 0.236, 0.277, 0.396, 0.402, 0.537, 0.765, 0.8, 0.918]
True
```

---

## 9. Python's own sort: Timsort

Python's `list.sort()` and `sorted()` use **Timsort**, designed by Tim Peters for Python in 2002 and since adopted by Java, Android and others. It combines the ideas of this lesson: it finds natural **runs** (stretches already ascending or descending), extends short runs with **insertion sort**, then combines runs with a stable **merge**. Result:

- **O(n)** on already sorted (or reverse sorted) input,
- **O(n log n)** worst case,
- **stable**, which is guaranteed by the language.

We can count its comparisons using a wrapper class:

```python
import random


class Counted:
    comparisons = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):                      # sort() only ever uses <
        Counted.comparisons += 1
        return self.value < other.value


def count_sort_comparisons(values):
    items = [Counted(v) for v in values]
    Counted.comparisons = 0
    items.sort()
    return Counted.comparisons


rng = random.Random(6)
n = 5000
base = [rng.random() for _ in range(n)]
almost = sorted(base)
for i in range(0, n, 250):                        # nudge 20 items out of place
    almost[i], almost[(i + 7) % n] = almost[(i + 7) % n], almost[i]

print(f"n = {n}")
print(f"{'input':<22} {'comparisons':>12}")
print(f"{'random':<22} {count_sort_comparisons(base):>12}")
print(f"{'already sorted':<22} {count_sort_comparisons(sorted(base)):>12}")
print(f"{'reverse sorted':<22} {count_sort_comparisons(sorted(base, reverse=True)):>12}")
print(f"{'nearly sorted':<22} {count_sort_comparisons(almost):>12}")
```

```text
n = 5000
input                   comparisons
random                        55090
already sorted                 4999
reverse sorted                 4999
nearly sorted                  7850
```

The theoretical floor for random data of 5,000 items is about 54,200 comparisons (log₂ 5000! ≈ 54,200), so Timsort's 55,090 is within 2% of the best any comparison sort could do. For sorted or reversed input it takes just n − 1 comparisons because it spots the single run. Real-world data is often partly ordered (logs by time, records by id), and that's where Timsort shines.

### 9.1 `sorted` vs `.sort()`, `key`, `reverse`

```python
words = ["banana", "Apple", "cherry", "apple", "Banana"]

print(sorted(words))                                  # uppercase letters sort before lowercase
print(sorted(words, key=str.casefold))                # compare case-insensitively
print(sorted(words, key=len))                         # by length; ties keep input order (stable)
print(sorted(words, key=len, reverse=True))           # reverse=True also keeps ties in original order
words.sort()                                          # in place: returns None
print(words)
```

```text
['Apple', 'Banana', 'apple', 'banana', 'cherry']
['Apple', 'apple', 'banana', 'Banana', 'cherry']
['Apple', 'apple', 'banana', 'cherry', 'Banana']
['banana', 'cherry', 'Banana', 'Apple', 'apple']
['Apple', 'Banana', 'apple', 'banana', 'cherry']
```

`key` is called **once per item**, not on each comparison: Python computes `key(x)` for every element up front (the "decorate" step), sorts by those values, and returns the original items.

### 9.2 Stability and multi-key sorts

Because the sort is **stable**, you can sort by several criteria by sorting in several passes: first by the *least* important field, then by the most important:

```python
orders = [
    {"customer": "Meera", "amount": 250, "day": 3},
    {"customer": "Arun", "amount": 400, "day": 1},
    {"customer": "Meera", "amount": 100, "day": 1},
    {"customer": "Arun", "amount": 400, "day": 2},
    {"customer": "Chitra", "amount": 250, "day": 2},
]

# Goal: by amount (high to low); ties by customer name (A to Z); remaining ties by day.
by_passes = sorted(orders, key=lambda o: o["day"])
by_passes = sorted(by_passes, key=lambda o: o["customer"])
by_passes = sorted(by_passes, key=lambda o: o["amount"], reverse=True)

# The same in one pass using a tuple key (negate numbers to reverse just that field).
by_tuple = sorted(orders, key=lambda o: (-o["amount"], o["customer"], o["day"]))

for o in by_tuple:
    print(o)
print(by_passes == by_tuple)
```

```text
{'customer': 'Arun', 'amount': 400, 'day': 1}
{'customer': 'Arun', 'amount': 400, 'day': 2}
{'customer': 'Chitra', 'amount': 250, 'day': 2}
{'customer': 'Meera', 'amount': 250, 'day': 3}
{'customer': 'Meera', 'amount': 100, 'day': 1}
True
```

A tuple key is compared element by element (Phase 2), so `(-400, "Arun", 1)` sorts before `(-400, "Arun", 2)`. You can only negate *numbers*; for a descending **string** field combine with multiple passes, or `functools.cmp_to_key`.

### 9.3 Sorting with a comparison function

When ordering depends on both items, `cmp_to_key` adapts an old-style comparison (negative / zero / positive result). Classic example: arrange numbers to form the **largest** possible number when concatenated:

```python
from functools import cmp_to_key


def bigger_first(a, b):
    # a should come before b if a+b is bigger than b+a (as text)
    if a + b > b + a:
        return -1
    if a + b < b + a:
        return 1
    return 0


nums = [3, 30, 34, 5, 9]
ordered = sorted(map(str, nums), key=cmp_to_key(bigger_first))
print(ordered, "".join(ordered))
print("plain string sort:", "".join(sorted(map(str, nums), reverse=True)))
```

```text
['9', '5', '34', '3', '30'] 9534330
plain string sort: 9534303
```

### 9.4 Sorting mixed or tricky data

```python
values = [10, 2, 33, 4]
print(sorted(values), sorted(map(str, values)))       # numbers vs the same numbers as text

try:
    sorted([3, "a", 1])
except TypeError as error:
    print("TypeError:", error)

print(sorted([3, None, 1], key=lambda x: (x is None, x if x is not None else 0)))     # None last
print(sorted(["résumé", "resume", "Resume", "zebra"]))
```

```text
[2, 4, 10, 33] ['10', '2', '33', '4']
TypeError: '<' not supported between instances of 'str' and 'int'
[1, 3, None]
['Resume', 'resume', 'résumé', 'zebra']
```

Python compares strings by code point, so `"é"` (233) is larger than `"z"` (122): a word starting with é would sort after `zebra`, and `résumé` lands after `resume` because `é` is larger than `e`. For language-correct ordering, use `locale.strxfrm` as a key or a library like ICU. Sorting `"10"` and `"2"` as text puts `"10"` first: **always convert to the right type before sorting**.

---

## 10. Related tools

`heapq.nsmallest` / `nlargest` find the top k without sorting everything (O(n log k)), and `min`/`max` are O(n):

```python
import heapq

scores = [88, 92, 79, 95, 60, 71, 99, 85]
print(heapq.nlargest(3, scores), heapq.nsmallest(2, scores))
print(sorted(scores, reverse=True)[:3])

records = [("Meera", 88), ("Arun", 95), ("Chitra", 92)]
print(heapq.nlargest(2, records, key=lambda r: r[1]))
print(max(records, key=lambda r: r[1]), min(scores))
```

```text
[99, 95, 92] [60, 71]
[99, 95, 92]
[('Arun', 95), ('Chitra', 92)]
('Arun', 95) 60
```

Rule of thumb: for k ≪ n use `nlargest`/`nsmallest`; for k close to n, just sort.

---

## 11. Stress-testing the sorts

Sorting has the best possible test oracle: Python's own `sorted`. Also check **stability** and the number of changes:

```python
import random


def insertion_sort(a):
    a = a[:]
    for i in range(1, len(a)):
        item, j = a[i], i - 1
        while j >= 0 and a[j] > item:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = item
    return a


def merge_sort(a):
    if len(a) <= 1:
        return a[:]
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]


def quicksort3(a, rng):
    if len(a) <= 1:
        return a[:]
    pivot = a[rng.randrange(len(a))]
    return quicksort3([x for x in a if x < pivot], rng) + [x for x in a if x == pivot] + quicksort3([x for x in a if x > pivot], rng)


def heap_sort(a):
    a = a[:]
    n = len(a)

    def sift(root, end):
        while True:
            child = 2 * root + 1
            if child >= end:
                return
            if child + 1 < end and a[child + 1] > a[child]:
                child += 1
            if a[root] >= a[child]:
                return
            a[root], a[child] = a[child], a[root]
            root = child

    for s in range(n // 2 - 1, -1, -1):
        sift(s, n)
    for e in range(n - 1, 0, -1):
        a[0], a[e] = a[e], a[0]
        sift(0, e)
    return a


def counting_sort(a, m):
    c = [0] * (m + 1)
    for x in a:
        c[x] += 1
    return [v for v in range(m + 1) for _ in range(c[v])]


def radix_sort(a):
    if not a:
        return []
    r, place = a[:], 1
    while max(r) // place > 0:
        buckets = [[] for _ in range(10)]
        for x in r:
            buckets[(x // place) % 10].append(x)
        r = [x for b in buckets for x in b]
        place *= 10
    return r


def stable_merge_by_key(records):
    if len(records) <= 1:
        return records[:]
    mid = len(records) // 2
    left, right = stable_merge_by_key(records[:mid]), stable_merge_by_key(records[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i][0] <= right[j][0]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]


rng = random.Random(77)
for case in range(1500):
    data = [rng.randint(0, 9) for _ in range(rng.randint(0, 25))]
    expected = sorted(data)
    assert insertion_sort(data) == expected, data
    assert merge_sort(data) == expected, data
    assert quicksort3(data, rng) == expected, data
    assert heap_sort(data) == expected, data
    assert counting_sort(data, 9) == expected, data
    assert radix_sort(data) == expected, data
    tagged = [(x, index) for index, x in enumerate(data)]
    assert stable_merge_by_key(tagged) == sorted(tagged, key=lambda t: t[0]), data     # stability: tags stay in order
print("1500 random cases: every sort matches sorted(), and merge sort is stable")
```

```text
1500 random cases: every sort matches sorted(), and merge sort is stable
```

---

## 12. Where this appears in the real world

- **Every database and report.** `ORDER BY`, `GROUP BY`, sort-merge joins and index creation sort data; for tables larger than memory they use **external merge sort**. In ABAP, `SORT itab BY field` (stable if `STABLE` is specified) is the step that must precede `READ TABLE ... BINARY SEARCH` and `DELETE ADJACENT DUPLICATES`.
- **Search, ranking and recommendation.** Results are scored and sorted; "top 10" uses a partial sort or heap, not a full sort.
- **Scheduling and prioritisation.** Sorting tasks by priority, deadline, or cost. TaskDesk lists sorted by due date and priority use the multi-key stable sort of Section 9.2.
- **Data cleaning and deduplication.** Sorting puts duplicates next to each other (`DELETE ADJACENT DUPLICATES`, `itertools.groupby` both need sorted input).
- **Computer graphics and games.** Sorting objects by depth to draw them in the right order; radix sort on keys is used heavily on GPUs.
- **Agentic AI.** Retrieval pipelines rank candidate passages by score and keep the top k (`heapq.nlargest`); an agent with a limited context window sorts and truncates candidate documents by relevance; ordering tool calls by dependency is a topological sort (Lesson D18).
- **Why Timsort matters in practice.** Real data (logs, appended records, time series) usually has long ordered stretches; Timsort exploits them, which is why `sorted()` is so fast on real data and why you should not write your own sort in Python.

---

## ✅ Takeaways

- **Comparison sorts** cannot beat O(n log n) in the worst case (n! orderings need log₂ n! comparisons).
- **Bubble, selection, insertion** are O(n²). Insertion sort is stable, in place, and O(n) on nearly sorted data: it's the one still used, for small pieces. Selection sort makes the fewest swaps; none of them scales.
- **Merge sort** (divide, sort halves, merge) is O(n log n) always, stable, but needs O(n) extra space; ideal for linked lists and external files.
- **Quicksort** (partition around a pivot) is O(n log n) on average and fastest in practice, but O(n²) with bad pivots (sorted input with a first/last pivot). Use a **random** or median-of-three pivot and a **three-way partition** for many duplicates. **Quickselect** finds the k-th smallest in O(n) on average.
- **Heap sort** is O(n log n) worst case and in place, but not stable.
- **Counting, radix and bucket sort** beat n log n by using values as indices, when the key range is small.
- Python's **Timsort** is stable, O(n) on sorted or reversed input, O(n log n) otherwise. Use `sorted(...)` / `.sort()`, with `key=` (called once per item), `reverse=`, tuple keys for multi-field sorts, and `cmp_to_key` for pairwise rules.
- **Stability** lets you sort by several keys in successive passes (least important first).
- Test every sorting routine against `sorted()` on random inputs with many duplicates, including empty and one-item lists.

---

## 🎯 Checkpoint D13

**Q1**

```python
# Q1
def insertion(a):
    a = a[:]
    shifts = 0
    for i in range(1, len(a)):
        item, j = a[i], i - 1
        while j >= 0 and a[j] > item:
            a[j + 1] = a[j]
            j -= 1
            shifts += 1
        a[j + 1] = item
    return a, shifts

print(insertion([3, 1, 2]), insertion([1, 2, 3]), insertion([3, 2, 1]))
```

**Q2**

```python
# Q2
def merge(left, right):
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

def msort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    return merge(msort(a[:mid]), msort(a[mid:]))

print(msort([5, 2, 4, 7, 1, 3, 2, 6]))
```

**Q3**

```python
# Q3
def partition(a, lo, hi):
    pivot, b = a[hi], lo
    for j in range(lo, hi):
        if a[j] < pivot:
            a[b], a[j] = a[j], a[b]
            b += 1
    a[b], a[hi] = a[hi], a[b]
    return b

data = [6, 2, 8, 1, 9, 3, 5]
p = partition(data, 0, len(data) - 1)
print(p, data[p], data)
```

**Q4**

```python
# Q4
people = [("Ravi", 30), ("Asha", 25), ("Meena", 30), ("Dev", 25)]
print(sorted(people, key=lambda p: p[1]))
print(sorted(people, key=lambda p: (-p[1], p[0])))
```

**Q5 — explain in words:** What does it mean for a sort to be *stable*, and give a situation where that matters in practice.

**Q6 — explain in words:** Quicksort has O(n log n) average cost but O(n²) worst case. What input makes the worst case happen when the pivot is always the last element, and how does choosing a random pivot protect against it?

**Q7 — explain in words:** Counting sort sorts in O(n + k), faster than the n log n lower bound for comparison sorts. Why does that not contradict the lower bound, and when would counting sort be a bad choice?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
([1, 2, 3], 2) ([1, 2, 3], 0) ([1, 2, 3], 3)
```

Each tuple is the sorted list and the number of shifts. `[3, 1, 2]` needs 2 shifts: the 1 moves past the 3, then the 2 moves past the 3. Already sorted needs 0 shifts. Fully reversed `[3, 2, 1]` needs the maximum, 1 + 2 = 3 shifts (n(n−1)/2).

**Q2**

```text
[1, 2, 2, 3, 4, 5, 6, 7]
```

Merge sort on 8 items splits them into halves down to single items and merges back up: the result is the fully sorted list `[1, 2, 2, 3, 4, 5, 6, 7]`; the two 2s keep their original order because of `<=`.

**Q3**

```text
3 5 [2, 1, 3, 5, 9, 8, 6]
```

The pivot is the last item, 5. Items smaller than 5 (2, 1, 3) are collected on the left, and the pivot lands at index 3, its final sorted position. The left part holds the smaller items and the right part the larger ones (not yet sorted among themselves).

**Q4**

```text
[('Asha', 25), ('Dev', 25), ('Ravi', 30), ('Meena', 30)]
[('Meena', 30), ('Ravi', 30), ('Asha', 25), ('Dev', 25)]
```

The first sort is by age only; since the sort is stable, people with equal ages keep their original order (Asha before Dev; Ravi before Meena). The second uses a tuple key: descending age (by negating) and then name A to Z for ties, which gives Meena, Ravi, then Asha, Dev.

**Q5**

A sort is *stable* if elements that compare equal keep the order they had in the input. It matters whenever you sort records by more than one field: for instance, sort a list of orders by date, then stably by customer; the result is ordered by customer, and within each customer by date, because the second pass doesn't scramble the first one's order. It is also what makes sorting-by-successive-keys and radix sort work, and Python guarantees it for `sorted` and `list.sort`.

**Q6**

With the last element as the pivot, an already sorted (or reverse sorted) list is the worst case: the pivot is always the smallest or largest item, so the partition puts everything on one side and leaves the other empty. The sub-problem only shrinks by one each time, so the recursion is n levels deep with n, n−1, … comparisons: n(n−1)/2 in total. A random pivot means no fixed input can reliably produce bad splits: the chance of repeatedly picking an extreme item is tiny, so the expected cost is O(n log n) for every input order.

**Q7**

The n log n lower bound is for algorithms that learn about the order *only by comparing two items*. Counting sort never compares items; it uses each value directly as an index into a count array, which gives it much more information per step, so the bound doesn't apply. The price is that it needs integer-like keys within a known range k, and O(k) memory. It's a bad choice when the range is huge compared to n (ten numbers between 0 and a billion would need a billion counters), or when keys are not small integers (arbitrary strings, floats, records compared by custom rules).

</details>

**Next: Lesson D14 — Trees. Hierarchical data: nodes with children, traversal in every order, height and depth, and the recursive thinking that makes tree problems short.**

---

# Lesson D14 — Trees

Arrays, stacks, queues and linked lists are all **linear**: every item has one item before it and one after. A great deal of real data is not a line. It is **hierarchical**: a folder holds folders, a company has departments with sub-departments, a product is made of assemblies made of parts, an HTML page has elements inside elements. The structure for this is the **tree**.

> **Analogy: a family tree, drawn upside-down like a company org chart.**
> There is one person at the top (the CEO, the *root*). Each person has people reporting to them (their *children*). A person with nobody reporting to them is a *leaf*. Every person except the CEO has exactly one manager (their *parent*). There are no loops: you can follow the chain of managers from anyone to the root, and there is exactly one path.

Trees are where Lesson D11 (recursion) pays off. A tree is a **recursive structure**: every node is the root of a smaller tree. So most tree algorithms are a few lines of recursion.

---

## 1. Vocabulary

```text
                 A            <- root (level 0, depth 0)
               /   \
              B     C         <- B and C are siblings; children of A (level 1)
             / \     \
            D   E     F       <- D, E, F (level 2). D, E, F are leaves (no children)
               /
              G               <- G (level 3)
```

| Term | Meaning | In the picture |
|------|---------|----------------|
| **Node** | one item in the tree | A, B, C, … |
| **Edge** | a link from parent to child | A–B, B–D, … |
| **Root** | the single top node (no parent) | A |
| **Parent / child** | the node above / below via an edge | B is the parent of D and E |
| **Siblings** | nodes sharing a parent | D and E |
| **Leaf** | a node with no children | D, G, F |
| **Internal node** | a node with at least one child | A, B, C, E |
| **Subtree** | a node together with all its descendants | the subtree rooted at B is {B, D, E, G} |
| **Depth** of a node | number of edges from the root to it | depth(G) = 3 |
| **Height** of a node | number of edges on the longest path *down* to a leaf | height(A) = 3, height(C) = 1 |
| **Height of the tree** | height of the root | 3 |
| **Level** | all nodes at the same depth | level 2 = {D, E, F} |
| **Degree** | number of children of a node | degree(B) = 2 |

A tree with n nodes always has exactly **n − 1 edges**. (Every node except the root has exactly one edge up to its parent.)

A **binary tree** is a tree in which each node has **at most two children**, called *left* and *right*. Binary trees are the focus of this lesson and the next.

---

## 2. Building a binary tree

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


#         A
#       /   \
#      B     C
#     / \     \
#    D   E     F
#       /
#      G
root = TreeNode("A",
                TreeNode("B",
                         TreeNode("D"),
                         TreeNode("E", TreeNode("G"))),
                TreeNode("C",
                         None,
                         TreeNode("F")))

print(root.value, root.left.value, root.right.value)
print(root.left.right.left.value)                      # A -> B -> E -> G
print(root.right.left)                                 # C has no left child
```

```text
A B C
G
None
```

A tree is identified by its **root node** (just as a linked list is identified by its head). An empty tree is `None`. Every function below takes a node and treats `None` as "empty tree", which makes the base case simple.

A helper to draw trees makes everything else easier to follow. It prints sideways: the right subtree on top, the left subtree below, rotated so the root is at the left:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def show(node, depth=0):
    if node is None:
        return
    show(node.right, depth + 1)
    print("    " * depth + str(node.value))
    show(node.left, depth + 1)


root = TreeNode("A",
                TreeNode("B", TreeNode("D"), TreeNode("E", TreeNode("G"))),
                TreeNode("C", None, TreeNode("F")))
show(root)
```

```text
        F
    C
A
        E
            G
    B
        D
```

Turn your head 90° to the left to see the tree: A is the root at the left edge; its right child C is above and its left child B below.

---

## 3. Measuring a tree: the recursive pattern

Almost every tree function has this shape:

```text
def f(node):
    if node is None:           # base case: the empty tree
        return <answer for empty>
    left_answer  = f(node.left)
    right_answer = f(node.right)
    return <combine node.value, left_answer, right_answer>
```

You trust that `f` works for the two smaller trees below, and only decide how to combine. Three first examples:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def size(node):                                   # how many nodes?
    if node is None:
        return 0
    return 1 + size(node.left) + size(node.right)


def height(node):                                 # edges on the longest root-to-leaf path (empty tree: -1)
    if node is None:
        return -1
    return 1 + max(height(node.left), height(node.right))


def count_leaves(node):
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1
    return count_leaves(node.left) + count_leaves(node.right)


root = TreeNode("A",
                TreeNode("B", TreeNode("D"), TreeNode("E", TreeNode("G"))),
                TreeNode("C", None, TreeNode("F")))
print("size:", size(root), " height:", height(root), " leaves:", count_leaves(root))
print("empty tree:", size(None), height(None), count_leaves(None))
print("single node:", size(TreeNode(1)), height(TreeNode(1)), count_leaves(TreeNode(1)))
```

```text
size: 7  height: 3  leaves: 3
empty tree: 0 -1 0
single node: 1 0 1
```

Why does the empty tree have height −1? So that a single node (a leaf) comes out as `1 + max(-1, -1) = 0`: a leaf has height 0 because there are zero edges below it. (Some books define height in nodes instead of edges, in which case an empty tree is 0 and a leaf is 1. Always check which convention a problem uses.)

### Take a moment and predict it

For this tree what do `size`, `height`, `count_leaves` return?

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def size(node):
    return 0 if node is None else 1 + size(node.left) + size(node.right)


def height(node):
    return -1 if node is None else 1 + max(height(node.left), height(node.right))


def count_leaves(node):
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1
    return count_leaves(node.left) + count_leaves(node.right)


# a lopsided tree: a "chain" leaning right
chain = TreeNode(1, None, TreeNode(2, None, TreeNode(3, None, TreeNode(4))))
print(size(chain), height(chain), count_leaves(chain))
```

Take a moment and predict it.

```text
4 3 1
```

Four nodes, height 3, one leaf. A tree can degenerate into a linked list (this "chain"). A balanced tree with the same four nodes would have height 2. **The height decides the speed** of most tree operations, which is why the next lesson cares so much about keeping trees balanced.

---

## 4. Traversals: visiting every node

A **traversal** visits each node exactly once in a systematic order. There are four classic orders, and which one you need depends on *when* you want to handle a node relative to its children.

| Order | Visit order | Typical use |
|-------|-------------|-------------|
| **Pre-order** | node, left, right | copying a tree; printing a hierarchy top-down; serialising |
| **In-order** | left, node, right | reading a binary *search* tree in sorted order (next lesson) |
| **Post-order** | left, right, node | deleting a tree; computing sizes/totals that need the children first |
| **Level-order** | level by level, left to right | shortest-path ideas; printing by layers |

### 4.1 The three depth-first traversals (recursive)

The only difference between them is *where* the line that handles the node sits:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def preorder(node, out):
    if node:
        out.append(node.value)            # node FIRST
        preorder(node.left, out)
        preorder(node.right, out)


def inorder(node, out):
    if node:
        inorder(node.left, out)
        out.append(node.value)            # node IN THE MIDDLE
        inorder(node.right, out)


def postorder(node, out):
    if node:
        postorder(node.left, out)
        postorder(node.right, out)
        out.append(node.value)            # node LAST


root = TreeNode("A",
                TreeNode("B", TreeNode("D"), TreeNode("E", TreeNode("G"))),
                TreeNode("C", None, TreeNode("F")))
for name, walk in (("pre-order ", preorder), ("in-order  ", inorder), ("post-order", postorder)):
    result = []
    walk(root, result)
    print(name, result)
```

```text
pre-order  ['A', 'B', 'D', 'E', 'G', 'C', 'F']
in-order   ['D', 'B', 'G', 'E', 'A', 'C', 'F']
post-order ['D', 'G', 'E', 'B', 'F', 'C', 'A']
```

This is the "code before the recursive call runs going down; code after runs coming up" idea from Lesson D11, applied to a tree. A tip to read them off a drawing: imagine walking around the outside of the tree, keeping it on your left. Pre-order records a node the first time you pass it (on its left side), in-order when you pass beneath it, and post-order the last time you pass it (on its right side).

### 4.2 Level-order (breadth-first) with a queue

Visit all nodes at depth 0, then depth 1, then depth 2, and so on. Use the queue of Lesson D9: take a node from the front, visit it, and put its children at the back:

```python
from collections import deque


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def level_order(root):
    if root is None:
        return []
    levels = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):               # exactly the nodes currently in the queue = one level
            node = queue.popleft()
            level.append(node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        levels.append(level)
    return levels


root = TreeNode("A",
                TreeNode("B", TreeNode("D"), TreeNode("E", TreeNode("G"))),
                TreeNode("C", None, TreeNode("F")))
print(level_order(root))
print(level_order(None), level_order(TreeNode(1)))
```

```text
[['A'], ['B', 'C'], ['D', 'E', 'F'], ['G']]
[] [[1]]
```

The `for _ in range(len(queue))` line is the trick to get **level separation**: capture the size of the queue first, because that is precisely the number of nodes on the current level. It is the same pattern you will use for breadth-first search on graphs (Lesson D18).

### 4.3 The same traversals without recursion

Deep trees can overflow Python's recursion limit (Lesson D11); an explicit stack (Lesson D8) fixes that. The depth-first traversals use a stack where the call stack used to be:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def preorder_iterative(root):
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.value)
        if node.right:                            # push right first so left is popped first
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out


def inorder_iterative(root):
    out, stack, node = [], [], root
    while stack or node:
        while node:                               # go as far left as possible, remembering the path
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.value)                    # visit
        node = node.right                         # then do the right subtree
    return out


def postorder_iterative(root):
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.value)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return out[::-1]                              # "node, right, left" reversed is "left, right, node"


root = TreeNode("A",
                TreeNode("B", TreeNode("D"), TreeNode("E", TreeNode("G"))),
                TreeNode("C", None, TreeNode("F")))
print(preorder_iterative(root))
print(inorder_iterative(root))
print(postorder_iterative(root))
print(preorder_iterative(None), inorder_iterative(None), postorder_iterative(None))
```

```text
['A', 'B', 'D', 'E', 'G', 'C', 'F']
['D', 'B', 'G', 'E', 'A', 'C', 'F']
['D', 'G', 'E', 'B', 'F', 'C', 'A']
[] [] []
```

The post-order trick: a traversal in the order *node, right, left* reversed is exactly *left, right, node*. The results match the recursive versions above.

A deep tree demonstrates why this matters:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def inorder_recursive(node, out):
    if node:
        inorder_recursive(node.left, out)
        out.append(node.value)
        inorder_recursive(node.right, out)


def inorder_iterative(root):
    out, stack, node = [], [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.value)
        node = node.right
    return out


root = None
for v in range(5000):                               # a chain leaning left, 5000 deep
    root = TreeNode(v, left=root)

print("iterative:", len(inorder_iterative(root)))
try:
    inorder_recursive(root, [])
except RecursionError:
    print("recursive: RecursionError")
```

```text
iterative: 5000
recursive: RecursionError
```

---

## 5. Classic recursive problems

Each is the template of Section 3 with a different "combine" step.

### 5.1 Sum, maximum, and "does it contain?"

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def tree_sum(node):
    if node is None:
        return 0
    return node.value + tree_sum(node.left) + tree_sum(node.right)


def tree_max(node):
    if node is None:
        return float("-inf")
    return max(node.value, tree_max(node.left), tree_max(node.right))


def contains(node, target):
    if node is None:
        return False
    return node.value == target or contains(node.left, target) or contains(node.right, target)


t = TreeNode(5, TreeNode(3, TreeNode(2), TreeNode(4)), TreeNode(8, None, TreeNode(9)))
print(tree_sum(t), tree_max(t), contains(t, 4), contains(t, 7), tree_sum(None), tree_max(None))
```

```text
31 9 True False 0 -inf
```

Note that `contains` uses short-circuit evaluation: as soon as one branch says `True`, the `or` stops. On an *unordered* tree, searching still visits up to every node (O(n)). The next lesson shows how ordering makes it O(height).

### 5.2 Inverting (mirroring) a tree

Swap the left and right child at every node:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def invert(node):
    if node is None:
        return None
    node.left, node.right = invert(node.right), invert(node.left)
    return node


def inorder(node):
    return inorder(node.left) + [node.value] + inorder(node.right) if node else []


t = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(inorder(t))
invert(t)
print(inorder(t))
```

```text
[4, 2, 5, 1, 3]
[3, 1, 5, 2, 4]
```

### 5.3 Same tree? Symmetric tree?

Two trees are the same if their roots hold equal values and their left and right subtrees are the same. A tree is **symmetric** (a mirror image of itself) if its left and right subtrees mirror each other:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def same_tree(a, b):
    if a is None and b is None:
        return True
    if a is None or b is None:
        return False
    return a.value == b.value and same_tree(a.left, b.left) and same_tree(a.right, b.right)


def is_mirror(a, b):
    if a is None and b is None:
        return True
    if a is None or b is None:
        return False
    return a.value == b.value and is_mirror(a.left, b.right) and is_mirror(a.right, b.left)


def is_symmetric(root):
    return root is None or is_mirror(root.left, root.right)


t1 = TreeNode(1, TreeNode(2), TreeNode(3))
t2 = TreeNode(1, TreeNode(2), TreeNode(3))
t3 = TreeNode(1, TreeNode(2), TreeNode(4))
sym = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(2, TreeNode(4), TreeNode(3)))
asym = TreeNode(1, TreeNode(2, None, TreeNode(3)), TreeNode(2, None, TreeNode(3)))
print(same_tree(t1, t2), same_tree(t1, t3), same_tree(None, None), same_tree(t1, None))
print(is_symmetric(sym), is_symmetric(asym), is_symmetric(None), is_symmetric(TreeNode(1)))
```

```text
True False True False
True False True True
```

The structure of these functions is "check the current pair, then recurse on the matching pairs of children". Comparing two trees node by node is exactly how test frameworks compare nested JSON.

### 5.4 Root-to-leaf paths and path sums

Carry information **down** as you recurse: pass the path so far as an argument. When you reach a leaf, the path is complete:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def all_paths(root):
    paths = []

    def walk(node, path):
        if node is None:
            return
        path = path + [node.value]                 # a NEW list: no undoing needed (copy on extend)
        if node.left is None and node.right is None:
            paths.append("->".join(map(str, path)))
            return
        walk(node.left, path)
        walk(node.right, path)

    walk(root, [])
    return paths


def has_path_sum(node, target):
    if node is None:
        return False
    remaining = target - node.value
    if node.left is None and node.right is None:
        return remaining == 0
    return has_path_sum(node.left, remaining) or has_path_sum(node.right, remaining)


t = TreeNode(5,
             TreeNode(4, TreeNode(11, TreeNode(7), TreeNode(2))),
             TreeNode(8, TreeNode(13), TreeNode(4, None, TreeNode(1))))
print(all_paths(t))
print([has_path_sum(t, s) for s in (22, 26, 18, 5, 27)])
print(all_paths(None), has_path_sum(None, 0))
```

```text
['5->4->11->7', '5->4->11->2', '5->8->13', '5->8->4->1']
[True, True, True, False, True]
[] False
```

Here is the other direction, passing the answer **up**: the **diameter** (the longest path between any two nodes, measured in edges). At each node the best path *through it* is `left_height + right_height + 2` (counting edges to the two children), and the best overall is the maximum over all nodes. We compute the heights and the diameter in one pass:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def diameter(root):
    best = 0

    def height(node):                              # returns the height; updates `best` as a side effect
        nonlocal best
        if node is None:
            return -1
        left, right = height(node.left), height(node.right)
        best = max(best, left + right + 2)         # the longest path through this node
        return 1 + max(left, right)

    height(root)
    return best


#       1
#      / \
#     2   3        longest path: 4 -> 2 -> 1 -> 3 (3 edges; 4 -> 2 -> 5 has only 2)
#    / \
#   4   5
t = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print(diameter(t), diameter(TreeNode(1)), diameter(None))

chain = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4))))
print(diameter(chain))
```

```text
3 0 0
3
```

Many tree problems fit one of two moods: *information flows down* (path so far, remaining sum, depth) or *information flows up* (heights, counts, sums, validity), and some combine both.

### 5.5 Lowest common ancestor

The **lowest common ancestor (LCA)** of two nodes is the deepest node that has both as descendants. In an organisation chart: the nearest manager who is above both of two employees.

- If the current node is one of the two targets, it is the answer for this subtree.
- Otherwise look in the left and right subtrees. If both find something, the current node is the LCA; if only one does, pass that answer up.

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def lca(node, a, b):
    if node is None:
        return None
    if node.value == a or node.value == b:
        return node
    left = lca(node.left, a, b)
    right = lca(node.right, a, b)
    if left and right:
        return node                                # a and b are on different sides: this is the split point
    return left or right


#           3
#         /   \
#        5     1
#       / \   / \
#      6   2 0   8
#         / \
#        7   4
t = TreeNode(3,
             TreeNode(5, TreeNode(6), TreeNode(2, TreeNode(7), TreeNode(4))),
             TreeNode(1, TreeNode(0), TreeNode(8)))
print(lca(t, 5, 1).value, lca(t, 6, 4).value, lca(t, 5, 4).value, lca(t, 7, 8).value)
```

```text
3 5 5 3
```

`lca(t, 5, 4)` returns 5: a node can be an ancestor of the other target (a node counts as its own descendant here).

---

## 6. Level-based problems

Level-order with the "size of the queue" trick answers any question about layers:

```python
from collections import deque


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def level_stats(root):
    stats = []
    queue = deque([root] if root else [])
    while queue:
        count = len(queue)
        total = 0
        last = None
        first = None
        for i in range(count):
            node = queue.popleft()
            total += node.value
            first = node.value if i == 0 else first
            last = node.value
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        stats.append({"nodes": count, "sum": total, "avg": round(total / count, 2), "leftmost": first, "rightmost": last})
    return stats


t = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
for depth, s in enumerate(level_stats(t)):
    print(depth, s)
```

```text
0 {'nodes': 1, 'sum': 3, 'avg': 3.0, 'leftmost': 3, 'rightmost': 3}
1 {'nodes': 2, 'sum': 29, 'avg': 14.5, 'leftmost': 9, 'rightmost': 20}
2 {'nodes': 2, 'sum': 22, 'avg': 11.0, 'leftmost': 15, 'rightmost': 7}
```

The right-side view of a tree (what you would see standing to its right) is the rightmost node per level; a zigzag level order alternates direction: both are small tweaks on this loop.

---

## 7. Building and rebuilding trees

### 7.1 From a list in "heap order"

Trees are often stored as flat lists where the node at index `i` has its children at `2i + 1` and `2i + 2` (this is how heaps work in Lesson D16). `None` marks a missing node:

```python
from collections import deque


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def from_list(values):
    # level-order list with None for gaps, e.g. [1, 2, 3, None, 4]
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def to_list(root):
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
        else:
            out.append(node.value)
            queue.append(node.left)
            queue.append(node.right)
    while out and out[-1] is None:                 # trim trailing Nones
        out.pop()
    return out


data = [3, 9, 20, None, None, 15, 7]
t = from_list(data)
print(to_list(t) == data, to_list(t))
print(to_list(from_list([1, None, 2, None, 3])), to_list(from_list([])), to_list(from_list([5])))
```

```text
True [3, 9, 20, None, None, 15, 7]
[1, None, 2, None, 3] [] [5]
```

This level-order encoding is how coding platforms and many APIs represent trees. It is also a way to **serialise** a tree to a file or a message and rebuild it later.

### 7.2 Serialising with pre-order and markers

An alternative: pre-order with a marker for empty children. Rebuilding consumes the tokens in the same order as they were produced:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def serialize(node):
    if node is None:
        return "#"
    return f"{node.value},{serialize(node.left)},{serialize(node.right)}"


def deserialize(text):
    tokens = iter(text.split(","))

    def build():
        token = next(tokens)
        if token == "#":
            return None
        node = TreeNode(int(token))
        node.left = build()
        node.right = build()
        return node

    return build()


t = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
text = serialize(t)
print(text)
print(serialize(deserialize(text)) == text, serialize(None), serialize(deserialize("#")))
```

```text
1,2,#,#,3,4,#,#,5,#,#
True # #
```

The marker `#` is what makes the encoding unambiguous. Without markers, a pre-order list alone does **not** identify a unique tree.

### 7.3 From two traversals

Pre-order alone is ambiguous, but **pre-order + in-order** together determine the tree: the first pre-order item is the root; its position in the in-order list splits the left and right subtrees:

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def build_tree(preorder, inorder):
    position = {value: i for i, value in enumerate(inorder)}      # hash table: value -> index in inorder
    index = 0

    def build(lo, hi):                                            # builds from inorder[lo:hi]
        nonlocal index
        if lo >= hi:
            return None
        value = preorder[index]
        index += 1
        mid = position[value]
        node = TreeNode(value)
        node.left = build(lo, mid)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(inorder))


def postorder(node):
    return postorder(node.left) + postorder(node.right) + [node.value] if node else []


pre = ["A", "B", "D", "E", "G", "C", "F"]
ino = ["D", "B", "G", "E", "A", "C", "F"]
rebuilt = build_tree(pre, ino)
print(rebuilt.value, rebuilt.left.value, rebuilt.right.value)
print(postorder(rebuilt))
```

```text
A B C
['D', 'G', 'E', 'B', 'F', 'C', 'A']
```

The dictionary lookup (Lesson D4) makes finding the root's position O(1), so the rebuild is O(n); searching the in-order list each time would make it O(n²).

---

## 8. Trees with any number of children

A **general tree** (an "n-ary tree") lets each node have a list of children. File systems, org charts, and bills of materials look like this:

```python
class Node:
    def __init__(self, name, size=0):
        self.name = name
        self.size = size                    # bytes for files, 0 for folders
        self.children = []

    def add(self, child):
        self.children.append(child)
        return child


root = Node("project")
src = root.add(Node("src"))
src.add(Node("main.py", 1200))
utils = src.add(Node("utils"))
utils.add(Node("helpers.py", 800))
utils.add(Node("config.py", 450))
docs = root.add(Node("docs"))
docs.add(Node("readme.md", 300))
root.add(Node("LICENSE", 100))


def total_size(node):
    return node.size + sum(total_size(child) for child in node.children)


def count_files(node):
    if not node.children and node.size > 0:
        return 1
    return sum(count_files(child) for child in node.children)


def show(node, indent=0):
    label = f"{node.name} ({node.size})" if node.size else node.name + "/"
    print("  " * indent + label)
    for child in node.children:
        show(child, indent + 1)


def depth_of(node):
    return 0 if not node.children else 1 + max(depth_of(c) for c in node.children)


def find_path(node, name, path=()):
    path = path + (node.name,)
    if node.name == name:
        return "/".join(path)
    for child in node.children:
        found = find_path(child, name, path)
        if found:
            return found
    return None


show(root)
print("total bytes:", total_size(root), " files:", count_files(root), " depth:", depth_of(root))
print(find_path(root, "config.py"), find_path(root, "missing.txt"))
```

```text
project/
  src/
    main.py (1200)
    utils/
      helpers.py (800)
      config.py (450)
  docs/
    readme.md (300)
  LICENSE (100)
total bytes: 2850  files: 5  depth: 3
project/src/utils/config.py None
```

Same recipe: handle this node, recurse on every child, combine. The binary tree is simply the special case with two child slots.

Python's `dict` of lists is also a common representation:

```python
org = {
    "CEO": ["CTO", "CFO"],
    "CTO": ["Eng Manager", "Data Lead"],
    "CFO": ["Controller"],
    "Eng Manager": [],
    "Data Lead": [],
    "Controller": [],
}


def headcount(person):
    return 1 + sum(headcount(report) for report in org[person])


def chain_of_command(person, boss_of):
    chain = [person]
    while person in boss_of:
        person = boss_of[person]
        chain.append(person)
    return chain


boss_of = {report: boss for boss, reports in org.items() for report in reports}
print({p: headcount(p) for p in org})
print(chain_of_command("Data Lead", boss_of))
```

```text
{'CEO': 6, 'CTO': 3, 'CFO': 2, 'Eng Manager': 1, 'Data Lead': 1, 'Controller': 1}
['Data Lead', 'CTO', 'CEO']
```

Notice `boss_of`, the **parent pointer** table (the inverse of the children table). Storing each node's parent makes "walk up to the root" easy, which is how you find ancestors, or the path from a leaf to the top.

---

## 9. Facts and shapes worth knowing

A binary tree with `n` nodes and height `h` obeys:

- `h + 1 ≤ n ≤ 2^(h+1) − 1`. The first extreme is a chain, the second a **perfect** tree (every level full).
- A perfect tree of height `h` has `2^h` leaves and `2^(h+1) − 1` nodes in total.
- Therefore the *minimum* possible height of an n-node binary tree is about `log₂ n`. Balanced trees achieve it; chains reach `n − 1`.

```python
import math

print(f"{'height':>7} {'nodes in a perfect tree':>25} {'min height for n nodes':>24}")
for h in (1, 3, 5, 10, 20):
    nodes = 2 ** (h + 1) - 1
    print(f"{h:>7} {nodes:>25,} {math.floor(math.log2(nodes)):>24}")
```

```text
 height   nodes in a perfect tree   min height for n nodes
      1                         3                        1
      3                        15                        3
      5                        63                        5
     10                     2,047                       10
     20                 2,097,151                       20
```

A tree with a million nodes can be only 19 levels deep, which is exactly why searching a balanced tree is so fast. A chain of the same million nodes would be 999,999 levels deep.

### Complete trees in an array

A **complete** binary tree (every level full except possibly the last, which is filled from the left) can be stored in a plain list **without any pointers**. The node at index `i` has:

- left child at `2i + 1`, right child at `2i + 2`
- parent at `(i − 1) // 2`

```python
tree = ["A", "B", "C", "D", "E", "F", "G"]          # a perfect tree of 7 nodes, level by level


def children(i):
    return [j for j in (2 * i + 1, 2 * i + 2) if j < len(tree)]


for i, label in enumerate(tree):
    kids = [tree[j] for j in children(i)]
    parent = tree[(i - 1) // 2] if i > 0 else None
    print(f"index {i} = {label}: parent {parent}, children {kids}")
```

```text
index 0 = A: parent None, children ['B', 'C']
index 1 = B: parent A, children ['D', 'E']
index 2 = C: parent A, children ['F', 'G']
index 3 = D: parent B, children []
index 4 = E: parent B, children []
index 5 = F: parent C, children []
index 6 = G: parent C, children []
```

This array layout is the foundation of the heap in Lesson D16 and is far more memory- and cache-friendly than node objects.

---

## 10. Stress-testing tree code

For trees, a convenient oracle is to compare against the same quantity computed from a **flat description**. We generate random trees, then check size, height, traversals and serialisation round-trips:

```python
import random
from collections import deque


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def random_tree(rng, max_nodes):
    if max_nodes == 0 or rng.random() < 0.15:
        return None
    node = TreeNode(rng.randint(0, 9))
    left_share = rng.randint(0, max_nodes - 1)
    node.left = random_tree(rng, left_share)
    node.right = random_tree(rng, max_nodes - 1 - left_share)
    return node


def size(n):
    return 0 if n is None else 1 + size(n.left) + size(n.right)


def height(n):
    return -1 if n is None else 1 + max(height(n.left), height(n.right))


def inorder(n):
    return inorder(n.left) + [n.value] + inorder(n.right) if n else []


def preorder(n):
    return [n.value] + preorder(n.left) + preorder(n.right) if n else []


def postorder(n):
    return postorder(n.left) + postorder(n.right) + [n.value] if n else []


def inorder_it(root):
    out, stack, node = [], [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.value)
        node = node.right
    return out


def preorder_it(root):
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.value)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out


def postorder_it(root):
    out, stack = [], [root] if root else []
    while stack:
        node = stack.pop()
        out.append(node.value)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return out[::-1]


def levels(root):
    out, queue = [], deque([root] if root else [])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
        out.append(level)
    return out


def serialize(n):
    return "#" if n is None else f"{n.value},{serialize(n.left)},{serialize(n.right)}"


def deserialize(text):
    tokens = iter(text.split(","))

    def build():
        token = next(tokens)
        if token == "#":
            return None
        node = TreeNode(int(token))
        node.left = build()
        node.right = build()
        return node

    return build()


rng = random.Random(55)
total_nodes = 0
for case in range(1500):
    t = random_tree(rng, rng.randint(0, 14))
    n = size(t)
    total_nodes += n
    assert len(inorder(t)) == len(preorder(t)) == len(postorder(t)) == n
    assert sorted(inorder(t)) == sorted(preorder(t)) == sorted(postorder(t))
    assert inorder_it(t) == inorder(t) and preorder_it(t) == preorder(t) and postorder_it(t) == postorder(t)
    assert sum(len(level) for level in levels(t)) == n
    assert len(levels(t)) == height(t) + 1                         # number of levels = height + 1 (0 for empty: -1 + 1)
    assert serialize(deserialize(serialize(t))) == serialize(t)
    assert n <= 2 ** (height(t) + 1) - 1 and height(t) + 1 <= n    # the facts of Section 9
print(f"1500 random trees ({total_nodes} nodes in total): traversals, levels and serialisation agree")
```

```text
1500 random trees (6407 nodes in total): traversals, levels and serialisation agree
```

---

## 11. Recognising tree problems

You are probably dealing with a tree when:

- the data is **hierarchical** (parent/child, "contains", "reports to", "depends on" with one parent);
- there is **recursive structure** (each part looks like the whole);
- the question is about **paths from the top**, **levels**, **ancestors**, **subtrees**;
- decisions branch repeatedly (game trees, decision trees: even if never stored, the *search* is a tree).

Checklist when writing tree code:

1. What does `f(None)` return? (the base case)
2. Does information flow **down** (arguments) or **up** (return values), or both?
3. Do you need to visit every node (O(n)) or can ordering let you skip (Lesson D15)?
4. Could the tree be very deep? Use an iterative traversal.
5. Test: empty tree, single node, a chain (left and right), a perfect tree.

Common mistakes:

- Forgetting `None` checks (`node.left.value` on a missing child → `AttributeError`).
- Mixing up height (edges) and depth/number of levels (nodes).
- Using a list that is shared between branches without copying or undoing (Lesson D19).
- Confusing "leaf" (no children) with "has no left child".
- Believing a pre-order list alone identifies a tree.

---

## 12. Where this appears in the real world

- **File systems and project structures.** Directories contain files and directories; `os.walk` and `pathlib.rglob` are tree traversals, and disk-usage tools use post-order (to total children before the parent).
- **HTML and XML (the DOM).** A web page is a tree of elements; CSS selectors and XPath queries are tree searches; React and other front-end frameworks compare two trees (the "virtual DOM") to decide what changed.
- **Organisations and hierarchies in SAP.** Org structures, cost-centre and profit-centre hierarchies, chart-of-accounts groupings, product hierarchies and the bill of materials (BOM) are trees; "roll up costs through the hierarchy" is a post-order sum, and "explode a BOM" is a pre-order walk with quantities multiplied downwards (information flowing down).
- **Parsers and compilers.** Source code becomes an *abstract syntax tree*; evaluating an expression is a post-order walk (the postfix idea of Lesson D8). Python's own `ast` module shows these trees.
- **Databases.** B-trees, which index nearly every database table, are wide, shallow, balanced trees (Lesson D15 builds the intuition).
- **Machine learning.** Decision trees and random forests are trees; gradient-boosted trees power most tabular predictions.
- **Agentic AI.** A plan broken into sub-goals is a tree; a tree-of-thought or Monte Carlo tree search explores a tree of possible actions; the JSON an LLM returns for structured output is a tree you must validate; and a call graph of agents delegating to sub-agents is a tree too.
- **TaskDesk (Phase 6).** Projects → tasks → sub-tasks → comments-with-replies form a tree, and "total hours including all sub-tasks" or "completion percentage of a project" is a post-order computation.

---

## ✅ Takeaways

- A **tree** is hierarchical data: one root, each other node has exactly one parent, no cycles; n nodes have n − 1 edges. Vocabulary: parent, child, sibling, leaf, subtree, depth (from the root), height (down to a leaf), level.
- A **binary tree** node has `value`, `left`, `right`. The tree is its root; an empty tree is `None`.
- Tree functions follow one recursive pattern: handle `None`, recurse on left and right, **combine**. Information can flow **down** (arguments) or **up** (return values).
- **Traversals:** pre-order (node, L, R), in-order (L, node, R), post-order (L, R, node) use a stack/recursion; **level-order** uses a **queue**, with the `len(queue)` trick to separate levels.
- Any recursive traversal can be written iteratively with an explicit stack, avoiding `RecursionError` on deep trees.
- Classic problems: size, height, leaves, sum, invert, same/symmetric, root-to-leaf paths, path sums, diameter, lowest common ancestor.
- A tree can be rebuilt from **level-order with gaps**, from **pre-order with null markers**, or from **pre-order + in-order**.
- **General trees** hold a list of children; a parent table (child → parent) helps walk upward.
- Balanced shape matters: height is between log₂ n and n − 1. A **complete** tree can be stored in an array (children at `2i+1` and `2i+2`).

---

## 🎯 Checkpoint D14

**Q1**

```python
# Q1
class T:
    def __init__(self, v, l=None, r=None):
        self.v, self.l, self.r = v, l, r

t = T(1, T(2, T(4), T(5)), T(3, None, T(6)))

def pre(n):
    return [n.v] + pre(n.l) + pre(n.r) if n else []

def ino(n):
    return ino(n.l) + [n.v] + ino(n.r) if n else []

def post(n):
    return post(n.l) + post(n.r) + [n.v] if n else []

print(pre(t))
print(ino(t))
print(post(t))
```

**Q2**

```python
# Q2
class T:
    def __init__(self, v, l=None, r=None):
        self.v, self.l, self.r = v, l, r

def height(n):
    return -1 if n is None else 1 + max(height(n.l), height(n.r))

def leaves(n):
    if n is None:
        return 0
    if n.l is None and n.r is None:
        return 1
    return leaves(n.l) + leaves(n.r)

t = T(1, T(2, T(4, T(7))), T(3))
print(height(t), leaves(t), height(None), height(T(9)))
```

**Q3**

```python
# Q3
from collections import deque

class T:
    def __init__(self, v, l=None, r=None):
        self.v, self.l, self.r = v, l, r

def levels(root):
    out, q = [], deque([root] if root else [])
    while q:
        out.append([])
        for _ in range(len(q)):
            n = q.popleft()
            out[-1].append(n.v)
            for c in (n.l, n.r):
                if c:
                    q.append(c)
    return out

print(levels(T(1, T(2, T(4), T(5)), T(3, None, T(6)))))
```

**Q4**

```python
# Q4
class T:
    def __init__(self, v, l=None, r=None):
        self.v, self.l, self.r = v, l, r

def path_sums(n, so_far=0):
    if n is None:
        return []
    so_far += n.v
    if n.l is None and n.r is None:
        return [so_far]
    return path_sums(n.l, so_far) + path_sums(n.r, so_far)

t = T(10, T(5, T(3), T(7)), T(15, None, T(20)))
print(path_sums(t))
```

**Q5 — explain in words:** Explain the difference between the *height* and the *depth* of a node, and say why the height of a tree matters for how fast operations on it are.

**Q6 — explain in words:** Level-order traversal uses a queue while the other three traversals use a stack (or recursion). Why does that difference in data structure produce a level-by-level order instead of a down-the-branches order?

**Q7 — explain in words:** A colleague stores the pre-order list `[1, 2, 3]` of a binary tree and claims it is enough to rebuild the tree. Show with two different trees why that isn't true, and name two ways to make the encoding unambiguous.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[1, 2, 4, 5, 3, 6]
[4, 2, 5, 1, 3, 6]
[4, 5, 2, 6, 3, 1]
```

The tree is `1` with left child `2` (children `4`, `5`) and right child `3` (right child `6`). Pre-order visits the node first: 1, 2, 4, 5, 3, 6. In-order visits left, node, right: 4, 2, 5, 1, 3, 6. Post-order visits the node last: 4, 5, 2, 6, 3, 1.

**Q2**

```text
3 2 -1 0
```

The longest path is 1 → 2 → 4 → 7, which has 3 edges. The leaves are 7 and 3. The empty tree has height −1 and a single node has height 0 by the edge-counting convention.

**Q3**

```text
[[1], [2, 3], [4, 5, 6]]
```

Level 0 is `[1]`, level 1 is `[2, 3]`, level 2 is `[4, 5, 6]`. Capturing `len(q)` at the start of each round processes exactly one level before the next one begins.

**Q4**

```text
[18, 22, 45]
```

The root-to-leaf sums are 10 + 5 + 3 = 18, 10 + 5 + 7 = 22, and 10 + 15 + 20 = 45. The running total is passed *down* as an argument; the leaf returns it.

**Q5**

The **depth** of a node is how far it is from the root (the number of edges on the path from the root down to it). The **height** of a node is how far it is from the deepest leaf *below* it (the number of edges on the longest downward path). The root has depth 0 and the greatest height; leaves have height 0 and the greatest depths. The height of the whole tree is the height of the root, which is also the maximum depth. Most tree operations (searching, inserting, deleting in a search tree) follow one root-to-leaf path, so their cost is proportional to the height: about log₂ n for a balanced tree but up to n − 1 for a chain.

**Q6**

A stack gives last-in, first-out: after visiting a node, its children are pushed on top and are therefore handled before anything that was waiting underneath, so the traversal dives down one branch before returning to the others (depth-first). A queue gives first-in, first-out: a node's children go to the *back* of the line, behind all the nodes already waiting (the rest of the current level), so every node of a level is processed before any of the next level's nodes (breadth-first). The traversal order is a direct consequence of which waiting node comes out next.

**Q7**

Take `1` with a left child `2` whose own left child is `3`, and the tree `1` whose left child is `2` and right child is `3`; both have pre-order `[1, 2, 3]`, but they are different trees (a chain versus a root with two children). Ways to make it unambiguous: (1) record **null markers** for missing children in the pre-order (`1,2,3,#,#,...`), or (2) store **two traversals**, such as pre-order together with in-order (all values distinct), or (3) store a **level-order list with gaps** (`None` for missing nodes).

</details>

**Next: Lesson D15 — Binary search tree. Ordering the nodes so that searching, inserting and deleting take O(height): the data structure behind sorted maps, indexes and autocomplete.**

---

# Lesson D15 — Binary Search Tree

Lesson D12 showed that a **sorted array** can be searched in O(log n), but inserting into it costs O(n) because items shift. Lesson D14 showed trees, where changing the structure near a known place is cheap, but an *unordered* tree still needs O(n) to search. The **binary search tree (BST)** combines the best of both: it organises a tree so that every comparison throws away an entire subtree, giving **search, insert and delete in O(height)**.

> **Analogy: a decision signpost at every junction.**
> At each junction a sign says "smaller values go left, larger values go right". To find 42 you start at the root: 42 is bigger than 30, go right; smaller than 50, go left; and so on. You never need to explore both directions, so a path from the root down is all it takes, just like the guessing game of binary search, but on a structure that also accepts new items easily.

---

## 1. The BST property

For **every** node in the tree:

- all values in its **left** subtree are **smaller** than the node's value;
- all values in its **right** subtree are **larger** than the node's value.

(For now, no duplicates. We'll discuss them later.)

```text
          8
        /   \
       3     10
      / \      \
     1   6      14
        / \    /
       4   7  13
```

Check node 8: left subtree {3, 1, 6, 4, 7} all < 8; right subtree {10, 14, 13} all > 8. Check node 6: left {4} < 6, right {7} > 6. And so on at every node.

> **The property is about the whole subtree, not just the direct children.** In the tree above, 13 is the left child of 14, and 13 > 10 as well: 13 must be bigger than every ancestor for which it lies in the right subtree. A tree where a deep node violates a distant ancestor is *not* a BST, which Section 5 shows how to test.

A beautiful consequence: an **in-order traversal** (Lesson D14: left, node, right) of a BST visits the values in **sorted order**.

---

## 2. Search

```python
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert_simple(root, key):
    # We'll improve this in Section 3; it's here to build a sample tree quickly.
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert_simple(root.left, key)
    elif key > root.key:
        root.right = insert_simple(root.right, key)
    return root


root = None
for k in (8, 3, 10, 1, 6, 14, 4, 7, 13):
    root = insert_simple(root, k)


def search(node, key):
    steps = 0
    while node is not None:
        steps += 1
        if key == node.key:
            return True, steps
        node = node.left if key < node.key else node.right
    return False, steps


print(search(root, 6), search(root, 13), search(root, 8), search(root, 5), search(root, 99))
```

```text
(True, 3) (True, 4) (True, 1) (False, 4) (False, 3)
```

Each step compares once and moves down one level, so the cost is at most the **height of the tree + 1** comparisons. The failed searches end when they fall off the bottom (`None`).

The recursive form reads like the definition:

```python
def search_recursive(node, key):
    if node is None:
        return False
    if key == node.key:
        return True
    if key < node.key:
        return search_recursive(node.left, key)
    return search_recursive(node.right, key)
```

Both versions are fine; the loop avoids recursion limits and is usually preferred for search.

---

## 3. Insert

Searching for a key that is not there ends at a `None` pointer, exactly the place where the key belongs. Insert means: search, and attach a new node at that spot.

```python
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, key):
        # iterative insert; returns False if the key was already present
        if self.root is None:
            self.root = Node(key)
            self.size = 1
            return True
        node = self.root
        while True:
            if key == node.key:
                return False                           # no duplicates
            if key < node.key:
                if node.left is None:
                    node.left = Node(key)
                    break
                node = node.left
            else:
                if node.right is None:
                    node.right = Node(key)
                    break
                node = node.right
        self.size += 1
        return True

    def __contains__(self, key):
        node = self.root
        while node:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def inorder(self):
        out = []

        def walk(node):
            if node:
                walk(node.left)
                out.append(node.key)
                walk(node.right)

        walk(self.root)
        return out

    def height(self):
        def h(node):
            return -1 if node is None else 1 + max(h(node.left), h(node.right))
        return h(self.root)


tree = BST()
results = [tree.insert(k) for k in (8, 3, 10, 1, 6, 14, 4, 7, 13, 6)]
print(results)
print(tree.inorder(), tree.size, tree.height())
print(5 in tree, 13 in tree)
```

```text
[True, True, True, True, True, True, True, True, True, False]
[1, 3, 4, 6, 7, 8, 10, 13, 14] 9 3
False True
```

The in-order output is sorted even though we inserted in a jumbled order. The duplicate `6` returned `False` and was ignored.

### Take a moment and predict it

What shape results if you insert `[5, 3, 8, 1, 4, 7, 9]` one at a time, and what shape if you insert `[1, 3, 4, 5, 7, 8, 9]` (the same numbers, already sorted)? Compare the heights:

```python
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root


def height(node):
    return -1 if node is None else 1 + max(height(node.left), height(node.right))


def build(keys):
    root = None
    for k in keys:
        root = insert(root, k)
    return root


print(height(build([5, 3, 8, 1, 4, 7, 9])), height(build([1, 3, 4, 5, 7, 8, 9])))
```

Take a moment and predict it.

```text
2 6
```

The same seven numbers give a perfect tree of height 2 in the first order and a **chain** of height 6 in the sorted order (every new key is larger than all previous ones and goes right again and again). This is the BST's weakness, and it is the reason for Section 8.

### How much does the order matter? Counting comparisons

```python
import random


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert_counting(root, key):
    # returns (root, number of key comparisons made)
    if root is None:
        return Node(key), 0
    node, comparisons = root, 0
    while True:
        comparisons += 1
        if key < node.key:
            if node.left is None:
                node.left = Node(key)
                return root, comparisons
            node = node.left
        else:
            if node.right is None:
                node.right = Node(key)
                return root, comparisons
            node = node.right


def total_insert_cost(keys):
    root, total = None, 0
    for k in keys:
        root, c = insert_counting(root, k)
        total += c
    return total


n = 1000
keys = list(range(n))
rng = random.Random(10)
shuffled = keys[:]
rng.shuffle(shuffled)
print(f"{n} keys, total comparisons while inserting:")
print(f"  sorted order   : {total_insert_cost(keys):>8}   (about n^2/2)")
print(f"  shuffled order : {total_insert_cost(shuffled):>8}   (about n log n)")
```

```text
1000 keys, total comparisons while inserting:
  sorted order   :   499500   (about n^2/2)
  shuffled order :    10633   (about n log n)
```

For random insertion orders, a BST tends to be well-balanced with height about 2·log₂ n; for sorted input it collapses into a linked list and everything becomes O(n). **Never feed sorted data into a plain BST.** Shuffle it first, or use a self-balancing tree.

---

## 4. Min, max, successor, predecessor

- The **minimum** is found by going left as far as possible; the **maximum** by going right.
- The **in-order successor** of a key is the next larger key. If the node has a right subtree, it's the minimum of that subtree; otherwise it is the nearest ancestor for which we are in the left subtree.

```python
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root


def build(keys):
    root = None
    for k in keys:
        root = insert(root, k)
    return root


def minimum(node):
    while node.left:
        node = node.left
    return node.key


def maximum(node):
    while node.right:
        node = node.right
    return node.key


def successor(root, key):
    # smallest key strictly greater than `key` (works even if `key` is not in the tree)
    best = None
    node = root
    while node:
        if key < node.key:
            best = node.key                  # a candidate; look for something smaller on the left
            node = node.left
        else:
            node = node.right
    return best


def predecessor(root, key):
    best = None
    node = root
    while node:
        if key > node.key:
            best = node.key
            node = node.right
        else:
            node = node.left
    return best


root = build([8, 3, 10, 1, 6, 14, 4, 7, 13])
print(minimum(root), maximum(root))
print([successor(root, k) for k in (1, 4, 7, 8, 14, 5)])
print([predecessor(root, k) for k in (1, 4, 7, 8, 14, 5)])
```

```text
1 14
[3, 6, 8, 10, None, 6]
[None, 3, 6, 7, 13, 4]
```

Notice `successor(root, 5)` works although 5 is not in the tree: it answers "what is the smallest key greater than 5?" (6). With floor and ceiling variations, this is the BST's superpower over a hash table: **it can answer ordered questions** (nearest, next, previous, range) in O(height).

### Range query: all keys between `low` and `high`

Using the BST property to **skip subtrees** that cannot contain answers:

```python
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root


def build(keys):
    root = None
    for k in keys:
        root = insert(root, k)
    return root


def range_query(node, low, high, visited):
    if node is None:
        return []
    visited.append(node.key)                         # count the nodes we touch
    found = []
    if low < node.key:                               # the left subtree may hold keys >= low
        found += range_query(node.left, low, high, visited)
    if low <= node.key <= high:
        found.append(node.key)
    if node.key < high:                              # the right subtree may hold keys <= high
        found += range_query(node.right, low, high, visited)
    return found


root = build([50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65, 75, 90])
visited = []
print(range_query(root, 33, 62, visited))
print("nodes touched:", len(visited), "of 14:", visited)
```

```text
[35, 40, 45, 50, 60]
nodes touched: 8 of 14: [50, 30, 40, 35, 45, 70, 60, 65]
```

Only the nodes along the boundary paths are visited, not the whole tree. A database's `WHERE value BETWEEN a AND b` on an indexed column works exactly like this.

---

## 5. Is this tree really a BST?

A common bug (and interview question): checking only each node against its direct children is **not enough**.

```text
        5
       / \
      3   8
         / \
        4   9        <- 4 is a child of 8 and 4 < 8: looks fine locally,
                        but 4 is in the RIGHT subtree of 5 and 4 < 5: this is NOT a BST
```

The correct check carries an **allowed range** `(low, high)` down the tree. Each node must lie strictly between the bounds, and going left tightens the upper bound, going right tightens the lower bound:

```python
class Node:
    def __init__(self, key, left=None, right=None):
        self.key = key
        self.left = left
        self.right = right


def is_bst_wrong(node):
    # checks only direct children: INCORRECT
    if node is None:
        return True
    if node.left and node.left.key >= node.key:
        return False
    if node.right and node.right.key <= node.key:
        return False
    return is_bst_wrong(node.left) and is_bst_wrong(node.right)


def is_bst(node, low=float("-inf"), high=float("inf")):
    if node is None:
        return True
    if not (low < node.key < high):
        return False
    return is_bst(node.left, low, node.key) and is_bst(node.right, node.key, high)


bad = Node(5, Node(3), Node(8, Node(4), Node(9)))
good = Node(5, Node(3), Node(8, Node(6), Node(9)))
print("wrong check says bad is a BST :", is_bst_wrong(bad))
print("correct check on bad          :", is_bst(bad))
print("correct check on good         :", is_bst(good), is_bst(None), is_bst(Node(1)))
```

```text
wrong check says bad is a BST : True
correct check on bad          : False
correct check on good         : True True True
```

An equivalent check that is often easier to remember: the **in-order traversal must be strictly increasing**.

```python
class Node:
    def __init__(self, key, left=None, right=None):
        self.key = key
        self.left = left
        self.right = right


def is_bst_inorder(root):
    previous = float("-inf")
    stack, node = [], root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        if node.key <= previous:
            return False
        previous = node.key
        node = node.right
    return True


bad = Node(5, Node(3), Node(8, Node(4), Node(9)))
good = Node(5, Node(3), Node(8, Node(6), Node(9)))
print(is_bst_inorder(bad), is_bst_inorder(good), is_bst_inorder(None))
```

```text
False True True
```

---

## 6. Delete: three cases

Deleting is the trickiest operation, because removing a node must leave the BST property intact.

| Case | The node to delete has… | What to do |
|------|------------------------|-----------|
| 1 | **no children** (a leaf) | just remove it (replace with `None`) |
| 2 | **one child** | replace the node with that child |
| 3 | **two children** | replace its key with its **in-order successor** (the minimum of the right subtree), then delete that successor from the right subtree |

Why case 3 works: the successor is the smallest key larger than the deleted one. Putting it in the node's place keeps everything on the left smaller and everything on the right larger. And the successor, being the leftmost node of the right subtree, has no left child, so removing it falls back to case 1 or 2.

```python
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root


def delete(root, key):
    if root is None:
        return None                                   # key not found: nothing to do
    if key < root.key:
        root.left = delete(root.left, key)
    elif key > root.key:
        root.right = delete(root.right, key)
    else:
        if root.left is None:                         # cases 1 and 2: no left child
            return root.right
        if root.right is None:                        # case 2: no right child
            return root.left
        successor = root.right                        # case 3: two children
        while successor.left:
            successor = successor.left
        root.key = successor.key                      # copy the successor's key here...
        root.right = delete(root.right, successor.key)   # ...and remove the original successor
    return root


def inorder(node):
    return inorder(node.left) + [node.key] + inorder(node.right) if node else []


def shape(node):
    # a compact nested description, e.g. 8(3(1,6),10)
    if node is None:
        return "."
    if node.left is None and node.right is None:
        return str(node.key)
    return f"{node.key}({shape(node.left)},{shape(node.right)})"


root = None
for k in (8, 3, 10, 1, 6, 14, 4, 7, 13):
    root = insert(root, k)
print("start           :", shape(root))
root = delete(root, 1)
print("delete leaf 1   :", shape(root))
root = delete(root, 14)
print("delete 14 (one child, 13):", shape(root))
root = delete(root, 3)
print("delete 3 (one child left):", shape(root))
root = delete(root, 8)
print("delete root 8   :", shape(root))
print("in-order        :", inorder(root))
root = delete(root, 99)
print("delete missing  :", inorder(root))
```

```text
start           : 8(3(1,6(4,7)),10(.,14(13,.)))
delete leaf 1   : 8(3(.,6(4,7)),10(.,14(13,.)))
delete 14 (one child, 13): 8(3(.,6(4,7)),10(.,13))
delete 3 (one child left): 8(6(4,7),10(.,13))
delete root 8   : 10(6(4,7),13)
in-order        : [4, 6, 7, 10, 13]
delete missing  : [4, 6, 7, 10, 13]
```

Trace the steps. Deleting the leaf `1` is case 1. Deleting `14` is case 2: its only child `13` takes its place. By the time we delete `3`, its left child `1` is already gone, so it has only the right child `6(4,7)`, which is again case 2: that subtree simply takes its place. Finally the root `8` has two children (`6(4,7)` and `10(.,13)`), which is case 3: the successor (the minimum of the right subtree, `10`) is copied into the root, and the old `10` node is removed by case 2 (its right child `13` moves up).

---

## 7. A complete, tested BST class

Now we put the operations in one class, with **rank** features that need an extra field. Each node stores the **size of its subtree** so we can answer "what is the k-th smallest key?" and "how many keys are smaller than x?" in O(height):

```python
import random


class Node:
    __slots__ = ("key", "left", "right", "count")

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.count = 1                                 # size of the subtree rooted here


def count(node):
    return node.count if node else 0


class OrderedSet:
    def __init__(self, keys=()):
        self.root = None
        for k in keys:
            self.add(k)

    def __len__(self):
        return count(self.root)

    def add(self, key):
        self.root = self._add(self.root, key)

    def _add(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._add(node.left, key)
        elif key > node.key:
            node.right = self._add(node.right, key)
        else:
            return node                                # duplicate: no change
        node.count = 1 + count(node.left) + count(node.right)
        return node

    def __contains__(self, key):
        node = self.root
        while node:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def discard(self, key):
        self.root = self._discard(self.root, key)

    def _discard(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._discard(node.left, key)
        elif key > node.key:
            node.right = self._discard(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            smallest = node.right
            while smallest.left:
                smallest = smallest.left
            node.key = smallest.key
            node.right = self._discard(node.right, smallest.key)
        node.count = 1 + count(node.left) + count(node.right)
        return node

    def kth_smallest(self, k):
        # 0-based: k = 0 is the minimum
        if not 0 <= k < len(self):
            raise IndexError("k out of range")
        node = self.root
        while True:
            left_size = count(node.left)
            if k < left_size:
                node = node.left
            elif k == left_size:
                return node.key
            else:
                k -= left_size + 1
                node = node.right

    def rank(self, key):
        # how many stored keys are strictly smaller than `key`
        node, smaller = self.root, 0
        while node:
            if key <= node.key:
                node = node.left
            else:
                smaller += count(node.left) + 1
                node = node.right
        return smaller

    def __iter__(self):
        stack, node = [], self.root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            yield node.key
            node = node.right


s = OrderedSet([50, 30, 70, 20, 40, 60, 80, 30])
print(list(s), len(s))
print([s.kth_smallest(k) for k in range(len(s))])
print([s.rank(x) for x in (10, 20, 45, 80, 100)])
s.discard(50)
s.discard(999)
print(list(s), len(s), 50 in s, 60 in s)
```

```text
[20, 30, 40, 50, 60, 70, 80] 7
[20, 30, 40, 50, 60, 70, 80]
[0, 0, 3, 6, 7]
[20, 30, 40, 60, 70, 80] 6 False True
```

The `__iter__` method is a generator version of the in-order traversal: it produces the keys in sorted order lazily, using O(height) memory for the stack.

### Using the tree as a map

Store a value beside each key, and you have an **ordered dictionary**: lookups by key plus ordered operations that a normal `dict` cannot offer:

```python
class Node:
    def __init__(self, key, value):
        self.key, self.value = key, value
        self.left = self.right = None


class OrderedMap:
    def __init__(self):
        self.root = None

    def put(self, key, value):
        if self.root is None:
            self.root = Node(key, value)
            return
        node = self.root
        while True:
            if key == node.key:
                node.value = value                     # update an existing key
                return
            side = "left" if key < node.key else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, Node(key, value))
                return
            node = child

    def get(self, key, default=None):
        node = self.root
        while node:
            if key == node.key:
                return node.value
            node = node.left if key < node.key else node.right
        return default

    def floor(self, key):
        # largest stored key <= `key`, with its value (or None)
        node, best = self.root, None
        while node:
            if node.key == key:
                return node.key, node.value
            if node.key < key:
                best = (node.key, node.value)
                node = node.right
            else:
                node = node.left
        return best

    def ceiling(self, key):
        node, best = self.root, None
        while node:
            if node.key == key:
                return node.key, node.value
            if node.key > key:
                best = (node.key, node.value)
                node = node.left
            else:
                node = node.right
        return best


# A tax-slab table keyed by the lower bound of each slab
slabs = OrderedMap()
for lower_bound, rate in ((0, 0.0), (250000, 0.05), (500000, 0.10), (1000000, 0.30)):
    slabs.put(lower_bound, rate)

for income in (100000, 250000, 740000, 5000000):
    slab_start, rate = slabs.floor(income)
    print(f"income {income:>8}: slab starts at {slab_start:>7}, rate {rate:.0%}")
print(slabs.ceiling(300000), slabs.ceiling(2000000), slabs.get(500000), slabs.get(1, "none"))
```

```text
income   100000: slab starts at       0, rate 0%
income   250000: slab starts at  250000, rate 5%
income   740000: slab starts at  500000, rate 10%
income  5000000: slab starts at 1000000, rate 30%
(500000, 0.1) None 0.1 none
```

`floor` answers "which band does this value fall in?" without scanning, the same use that `bisect` served in Lesson D12. The advantage over a sorted list: **new bands can be added in O(height)** without shifting.

---

## 8. Keeping the tree balanced

We saw that sorted input turns a BST into a chain. The remedy is a **self-balancing** tree that rearranges itself after every insert and delete to keep its height close to log₂ n. The best-known are **AVL trees** and **red-black trees**. The basic repair tool is the **rotation**.

### 8.1 Rotations

A rotation changes the shape of a small part of the tree **without breaking the BST property**: the in-order sequence stays exactly the same.

```text
Right rotation at y                   Left rotation at x
      y                x                 x                  y
     / \             /   \              / \                / \
    x   C    --->   A     y            A   y     --->     x   C
   / \                   / \              / \            / \
  A   B                 B   C            B   C          A   B
```

```python
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def rotate_right(y):
    x = y.left
    y.left = x.right                  # B moves from x's right to y's left
    x.right = y
    return x                          # x is the new root of this subtree


def rotate_left(x):
    y = x.right
    x.right = y.left
    y.left = x
    return y


def inorder(n):
    return inorder(n.left) + [n.key] + inorder(n.right) if n else []


def shape(n):
    if n is None:
        return "."
    if n.left is None and n.right is None:
        return str(n.key)
    return f"{n.key}({shape(n.left)},{shape(n.right)})"


# A left-leaning chain 3 -> 2 -> 1 is "unbalanced"
chain = Node(3)
chain.left = Node(2)
chain.left.left = Node(1)
print("before:", shape(chain), inorder(chain))
balanced = rotate_right(chain)
print("after :", shape(balanced), inorder(balanced))
```

```text
before: 3(2(1,.),.) [1, 2, 3]
after : 2(1,3) [1, 2, 3]
```

One rotation turned the chain into a balanced tree and the in-order sequence is unchanged.

### 8.2 An AVL tree

An **AVL tree** stores a height in each node and keeps the **balance factor** (`height(left) − height(right)`) of every node in `{−1, 0, 1}`. After an insertion, walk back up; wherever a node's balance factor becomes ±2, repair with one or two rotations. This guarantees height ≤ about 1.44 · log₂ n.

The four cases:

| Imbalance | Cause | Repair |
|-----------|-------|--------|
| left-left | inserted into the left child's left subtree | one **right** rotation |
| right-right | inserted into the right child's right subtree | one **left** rotation |
| left-right | inserted into the left child's right subtree | left-rotate the child, then right-rotate |
| right-left | inserted into the right child's left subtree | right-rotate the child, then left-rotate |

```python
class Node:
    __slots__ = ("key", "left", "right", "height")

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 0                                  # a leaf has height 0


def h(node):
    return node.height if node else -1


def update(node):
    node.height = 1 + max(h(node.left), h(node.right))


def balance_factor(node):
    return h(node.left) - h(node.right)


def rotate_right(y):
    x = y.left
    y.left, x.right = x.right, y
    update(y)
    update(x)
    return x


def rotate_left(x):
    y = x.right
    x.right, y.left = y.left, x
    update(x)
    update(y)
    return y


def rebalance(node):
    update(node)
    bf = balance_factor(node)
    if bf > 1:                                           # left-heavy
        if balance_factor(node.left) < 0:                # left-right case
            node.left = rotate_left(node.left)
        return rotate_right(node)
    if bf < -1:                                          # right-heavy
        if balance_factor(node.right) > 0:               # right-left case
            node.right = rotate_right(node.right)
        return rotate_left(node)
    return node


def avl_insert(node, key):
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = avl_insert(node.left, key)
    elif key > node.key:
        node.right = avl_insert(node.right, key)
    else:
        return node
    return rebalance(node)


def inorder(n):
    return inorder(n.left) + [n.key] + inorder(n.right) if n else []


def plain_insert(node, key):
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = plain_insert(node.left, key)
    elif key > node.key:
        node.right = plain_insert(node.right, key)
    update(node)
    return node


avl = plain = None
n = 1023
for k in range(1, n + 1):                                # sorted input: worst case for a plain BST
    avl = avl_insert(avl, k)
    if k <= 500:                                         # (limited so recursion stays shallow)
        plain = plain_insert(plain, k)

print("AVL height after", n, "sorted inserts:", avl.height)
print("plain BST height after 500 sorted inserts:", plain.height)
print("still sorted:", inorder(avl) == list(range(1, n + 1)))
```

```text
AVL height after 1023 sorted inserts: 9
plain BST height after 500 sorted inserts: 499
still sorted: True
```

A plain BST fed sorted keys becomes a chain of height 499 after 500 inserts, while the AVL tree stays at height 9 for 1,023 keys (a perfect tree would be 9 as well, since 2¹⁰ − 1 = 1023). This is the difference between a structure that degrades to a linked list and one that is **always** O(log n).

AVL deletion also uses the same `rebalance` on the way back up. The code is the delete from Section 6 with the final line replaced by `return rebalance(node)`.

### 8.3 Building a balanced tree from sorted data

If you already have sorted data, you don't need rotations at all: make the **middle** element the root and build each half recursively:

```python
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def build_balanced(sorted_keys, lo=0, hi=None):
    if hi is None:
        hi = len(sorted_keys)
    if lo >= hi:
        return None
    mid = (lo + hi) // 2
    node = Node(sorted_keys[mid])
    node.left = build_balanced(sorted_keys, lo, mid)
    node.right = build_balanced(sorted_keys, mid + 1, hi)
    return node


def height(n):
    return -1 if n is None else 1 + max(height(n.left), height(n.right))


def shape(n):
    if n is None:
        return "."
    if n.left is None and n.right is None:
        return str(n.key)
    return f"{n.key}({shape(n.left)},{shape(n.right)})"


t = build_balanced(list(range(1, 8)))
print(shape(t), height(t))
print(height(build_balanced(list(range(100000)))), height(build_balanced([])), height(build_balanced([1])))
```

```text
4(2(1,3),6(5,7)) 2
16 -1 0
```

This is "binary search written as a tree": the middle element is exactly where Lesson D12's search looked first.

---

## 9. In practice: what to use in Python

Python's standard library has **no** built-in balanced tree. The options are:

| Need | Tool |
|------|------|
| Fast lookup by key, no ordering | `dict` (hash table) |
| Sorted order, **rare** inserts | a `list` kept sorted with `bisect` |
| Sorted order, **frequent** inserts and removals | the `sortedcontainers` package (`SortedList`, `SortedDict`), widely used and very fast, or a database |
| Learning, interviews, understanding indexes | build a BST/AVL as in this lesson |

Let's compare the work of "sorted list with `bisect.insort`" and a BST for building a sorted collection incrementally, counting item *moves* in the list and *node visits* in the (balanced) tree:

```python
import bisect
import random


def list_insort_moves(keys):
    data, moves = [], 0
    for k in keys:
        i = bisect.bisect_left(data, k)
        moves += len(data) - i                     # items shifted right to make room
        data.insert(i, k)
    return moves


def avl_visits(keys):
    class N:
        __slots__ = ("key", "left", "right", "height")

        def __init__(self, key):
            self.key, self.left, self.right, self.height = key, None, None, 0

    def h(n): return n.height if n else -1
    def upd(n): n.height = 1 + max(h(n.left), h(n.right))

    def rot_r(y):
        x = y.left; y.left, x.right = x.right, y; upd(y); upd(x); return x

    def rot_l(x):
        y = x.right; x.right, y.left = y.left, x; upd(x); upd(y); return y

    visits = 0

    def ins(n, key):
        nonlocal visits
        if n is None:
            return N(key)
        visits += 1
        if key < n.key:
            n.left = ins(n.left, key)
        elif key > n.key:
            n.right = ins(n.right, key)
        else:
            return n
        upd(n)
        bf = h(n.left) - h(n.right)
        if bf > 1:
            if h(n.left.left) < h(n.left.right):
                n.left = rot_l(n.left)
            return rot_r(n)
        if bf < -1:
            if h(n.right.right) < h(n.right.left):
                n.right = rot_r(n.right)
            return rot_l(n)
        return n

    root = None
    for k in keys:
        root = ins(root, k)
    return visits


rng = random.Random(12)
print(f"{'n':>7} {'list: items shifted':>20} {'AVL: nodes visited':>19}")
for n in (1000, 5000, 20000):
    keys = rng.sample(range(10 * n), n)
    print(f"{n:>7} {list_insort_moves(keys):>20} {avl_visits(keys):>19}")
```

```text
      n  list: items shifted  AVL: nodes visited
   1000               258842                8661
   5000              6242684               55394
  20000            100580170              261426
```

The list needs about n²/4 shifts for random keys (each insert shifts half of what's there on average), while the tree's work grows like n log n. (In practice shifting a list is a very fast machine-level copy, so a plain sorted list wins for modest sizes; the tree wins as n grows large.)

---

## 10. Duplicates

A BST with the strict property above stores each key once. If duplicates matter, you can:

1. **Keep a count** in each node (a multiset), the simplest option;
2. store a **list of values** under the key (a multimap), perfect for "all orders of customer 42";
3. allow equal keys to go consistently to one side (say, right) and treat the property as `left < node <= right`. This makes search for *all* matches and deletion more delicate.

```python
class Node:
    def __init__(self, key):
        self.key = key
        self.count = 1
        self.left = None
        self.right = None


def add(root, key):
    if root is None:
        return Node(key)
    if key == root.key:
        root.count += 1
    elif key < root.key:
        root.left = add(root.left, key)
    else:
        root.right = add(root.right, key)
    return root


def as_sorted_list(node):
    if node is None:
        return []
    return as_sorted_list(node.left) + [node.key] * node.count + as_sorted_list(node.right)


root = None
for k in (5, 3, 8, 3, 5, 5, 1):
    root = add(root, k)
print(as_sorted_list(root))
print(root.key, root.count)
```

```text
[1, 3, 3, 5, 5, 5, 8]
5 3
```

---

## 11. Stress-testing the BST

The oracle is a plain sorted Python list: after any sequence of random adds and removals, the tree's in-order output must equal the list, and every invariant must hold:

```python
import bisect
import random


class Node:
    __slots__ = ("key", "left", "right", "height")

    def __init__(self, key):
        self.key, self.left, self.right, self.height = key, None, None, 0


def h(n):
    return n.height if n else -1


def upd(n):
    n.height = 1 + max(h(n.left), h(n.right))


def rot_r(y):
    x = y.left
    y.left, x.right = x.right, y
    upd(y); upd(x)
    return x


def rot_l(x):
    y = x.right
    x.right, y.left = y.left, x
    upd(x); upd(y)
    return y


def rebalance(n):
    upd(n)
    bf = h(n.left) - h(n.right)
    if bf > 1:
        if h(n.left.left) < h(n.left.right):
            n.left = rot_l(n.left)
        return rot_r(n)
    if bf < -1:
        if h(n.right.right) < h(n.right.left):
            n.right = rot_r(n.right)
        return rot_l(n)
    return n


def insert(n, key):
    if n is None:
        return Node(key)
    if key < n.key:
        n.left = insert(n.left, key)
    elif key > n.key:
        n.right = insert(n.right, key)
    else:
        return n
    return rebalance(n)


def delete(n, key):
    if n is None:
        return None
    if key < n.key:
        n.left = delete(n.left, key)
    elif key > n.key:
        n.right = delete(n.right, key)
    else:
        if n.left is None:
            return n.right
        if n.right is None:
            return n.left
        s = n.right
        while s.left:
            s = s.left
        n.key = s.key
        n.right = delete(n.right, s.key)
    return rebalance(n)


def inorder(n):
    return inorder(n.left) + [n.key] + inorder(n.right) if n else []


def check(n):
    # returns (is_valid_bst_range, true_height); verifies AVL balance and stored heights
    def walk(node, low, high):
        if node is None:
            return -1
        assert low < node.key < high, "BST property broken"
        lh = walk(node.left, low, node.key)
        rh = walk(node.right, node.key, high)
        assert abs(lh - rh) <= 1, "AVL balance broken"
        assert node.height == 1 + max(lh, rh), "stored height wrong"
        return 1 + max(lh, rh)
    return walk(n, float("-inf"), float("inf"))


rng = random.Random(99)
operations = 0
for trial in range(200):
    root, model = None, []
    for step in range(120):
        key = rng.randint(0, 40)
        if rng.random() < 0.6:
            root = insert(root, key)
            i = bisect.bisect_left(model, key)
            if i == len(model) or model[i] != key:
                model.insert(i, key)
        else:
            root = delete(root, key)
            i = bisect.bisect_left(model, key)
            if i < len(model) and model[i] == key:
                model.pop(i)
        operations += 1
        assert inorder(root) == model, (trial, step)
        check(root)
print(f"{operations} random inserts/deletes: AVL tree matches a sorted list and stays balanced")
```

```text
24000 random inserts/deletes: AVL tree matches a sorted list and stays balanced
```

This test checks four invariants after **every** operation: the contents (against the model), the BST ordering, the AVL balance rule, and the stored heights. If a rotation or a delete is slightly wrong, a failure appears within a few steps and the failing `(trial, step)` pinpoints it.

---

## 12. Where this appears in the real world

- **Database indexes.** The B-tree and B+ tree (cousins of the BST with many keys per node, to match disk pages) index nearly every table in every relational database. In SAP, secondary indexes on database tables and the sorted-table access of ABAP internal tables (`SORTED TABLE`) rely on such ordered structures. A lookup in a table of a hundred million rows touches only 4 or 5 index pages.
- **Ordered maps and sets in languages.** Java's `TreeMap`, C++'s `std::map`, and Rust's `BTreeMap` are balanced trees (red-black or B-tree). Linux's scheduler used a red-black tree to pick the next process to run.
- **Range and nearest queries.** "Orders between two dates", "the next appointment slot after 3 pm", "the price band for this quantity" are floor/ceiling/range queries; they are what a tree gives you and a hash table does not.
- **Autocomplete and sorted leaderboards.** A tree keyed by score with subtree counts (Section 7) gives rank and k-th place in O(log n) as scores change.
- **Agentic AI.** Vector databases and retrieval systems use tree-like and graph-like indexes to find nearest neighbours quickly; scheduling an agent's timed tasks by "next due time" uses an ordered structure (or a heap, next lesson); and keeping a sliding timeline of events sorted by timestamp with fast insertion is a balanced-tree job.
- **TaskDesk (Phase 6).** If you needed "the next task due after now" while tasks are constantly being created and completed, an ordered structure keyed by due date answers it in O(log n) per change.

---

## ✅ Takeaways

- A **binary search tree** keeps, for every node, **all left-subtree keys smaller and all right-subtree keys larger**; its **in-order traversal is sorted**.
- **Search, insert, delete** each follow one root-to-leaf path: **O(height)**. Min is leftmost, max is rightmost; successor/predecessor and **floor/ceiling** use the same descent.
- **Range queries** skip whole subtrees using the ordering.
- **Validate a BST** with allowed bounds `(low, high)` carried down, or by checking that the in-order sequence is strictly increasing; checking only direct children is wrong.
- **Delete** has three cases: leaf (remove), one child (replace by the child), two children (copy in the in-order successor's key, then delete the successor).
- Storing a **subtree size** per node gives **rank** and **k-th smallest** in O(height).
- The height depends on insertion order: random → about 2 log₂ n; **sorted → a chain (O(n))**. Never insert sorted data into a plain BST.
- **Self-balancing trees** (AVL: rotations keep every balance factor in {−1, 0, 1}; red-black; B-trees) guarantee O(log n). **Rotations** preserve the in-order sequence.
- Given sorted data, build a balanced tree by making the **middle** element the root recursively.
- In Python: `dict` for unordered lookup; a sorted list with `bisect` for rare changes; `sortedcontainers` or a database for heavy ordered workloads.
- Test with random adds and deletes against a sorted-list model, checking the invariants after every step.

---

## 🎯 Checkpoint D15

**Q1**

```python
# Q1
class N:
    def __init__(self, k):
        self.k, self.l, self.r = k, None, None

def ins(n, k):
    if n is None:
        return N(k)
    if k < n.k:
        n.l = ins(n.l, k)
    elif k > n.k:
        n.r = ins(n.r, k)
    return n

def ino(n):
    return ino(n.l) + [n.k] + ino(n.r) if n else []

def ht(n):
    return -1 if n is None else 1 + max(ht(n.l), ht(n.r))

root = None
for k in (50, 30, 70, 20, 40, 60, 80):
    root = ins(root, k)
print(ino(root), ht(root))
chain = None
for k in (1, 2, 3, 4, 5):
    chain = ins(chain, k)
print(ino(chain), ht(chain))
```

**Q2**

```python
# Q2
class N:
    def __init__(self, k, l=None, r=None):
        self.k, self.l, self.r = k, l, r

def valid(n, lo=float("-inf"), hi=float("inf")):
    if n is None:
        return True
    return lo < n.k < hi and valid(n.l, lo, n.k) and valid(n.r, n.k, hi)

good = N(10, N(5, N(2), N(7)), N(15, None, N(20)))
bad = N(10, N(5, N(2), N(12)), N(15))
print(valid(good), valid(bad))
```

**Q3**

```python
# Q3
class N:
    def __init__(self, k):
        self.k, self.l, self.r = k, None, None

def ins(n, k):
    if n is None:
        return N(k)
    if k < n.k:
        n.l = ins(n.l, k)
    else:
        n.r = ins(n.r, k)
    return n

def ceiling(n, x):
    best = None
    while n:
        if n.k >= x:
            best = n.k
            n = n.l
        else:
            n = n.r
    return best

root = None
for k in (40, 20, 60, 10, 30, 50, 70):
    root = ins(root, k)
print(ceiling(root, 25), ceiling(root, 60), ceiling(root, 71), ceiling(root, 1))
```

**Q4**

```python
# Q4
class N:
    def __init__(self, k):
        self.k, self.l, self.r = k, None, None

def ins(n, k):
    if n is None:
        return N(k)
    if k < n.k:
        n.l = ins(n.l, k)
    else:
        n.r = ins(n.r, k)
    return n

def delete(n, k):
    if n is None:
        return None
    if k < n.k:
        n.l = delete(n.l, k)
    elif k > n.k:
        n.r = delete(n.r, k)
    else:
        if n.l is None:
            return n.r
        if n.r is None:
            return n.l
        s = n.r
        while s.l:
            s = s.l
        n.k = s.k
        n.r = delete(n.r, s.k)
    return n

def ino(n):
    return ino(n.l) + [n.k] + ino(n.r) if n else []

root = None
for k in (50, 30, 70, 20, 40, 60, 80):
    root = ins(root, k)
root = delete(root, 30)
root = delete(root, 50)
print(ino(root), root.k)
```

**Q5 — explain in words:** Why does the in-order traversal of a BST come out sorted? Use the BST property in your explanation.

**Q6 — explain in words:** Searching a BST is O(height). Explain why inserting the keys 1, 2, 3, … n in that order is a disaster, and name two ways to avoid the problem.

**Q7 — explain in words:** When deleting a node with two children we replace its key by the in-order successor and then delete the successor. Why is the successor a safe replacement, and why is deleting it afterwards simple?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[20, 30, 40, 50, 60, 70, 80] 2
[1, 2, 3, 4, 5] 4
```

Inserting `50, 30, 70, 20, 40, 60, 80` produces a perfect tree of height 2; its in-order output is sorted. Inserting `1, 2, 3, 4, 5` in increasing order sends every key to the right, giving a chain of height 4, though the in-order output is still sorted.

**Q2**

```text
True False
```

`good` satisfies the bounds everywhere. In `bad`, the node 12 is the right child of 5 (12 > 5), which looks fine locally, but it lies in the **left** subtree of 10 and so must be below 10: the bounds `(5, 10)` reject it.

**Q3**

```text
30 60 None 10
```

The ceiling is the smallest stored key greater than or equal to `x`. For 25 that is 30; for 60 itself it is 60; for 71 nothing is large enough (None); for 1 the smallest key, 10, is the ceiling.

**Q4**

```text
[20, 40, 60, 70, 80] 60
```

Deleting 30 (two children, 20 and 40) copies the successor 40 into its place and removes the old 40; deleting the root 50 (two children) copies its successor 60 into the root. The remaining keys are `20, 40, 60, 70, 80`, and the new root is 60.

**Q5**

For any node, all keys in its left subtree are smaller and all keys in its right subtree are larger. In-order traversal visits the left subtree first, then the node, then the right subtree. So everything smaller than the node is output before it, and everything larger after it. Applying the same argument recursively inside each subtree shows that the entire output is in increasing order.

**Q6**

Each new key is larger than every key already in the tree, so it always goes right, and the tree becomes a chain of height n − 1. Each search or insert then walks along the whole chain: O(n), and building the tree costs about n²/2 comparisons, which is as slow as a linked list. To avoid it: (1) **shuffle** the keys before inserting (random order gives expected height around 2 log₂ n), (2) use a **self-balancing** tree (AVL, red-black, B-tree) that rotates to keep height O(log n) whatever the order, or (3) if all the keys are known up front, build a balanced tree directly from the sorted list by choosing the middle element as the root.

**Q7**

The in-order successor is the smallest key larger than the deleted key. Placing it in the node keeps the BST property: everything in the left subtree is smaller than the deleted key and therefore smaller than the successor; everything remaining in the right subtree is at least as large as the successor. And the successor, being the leftmost node of the right subtree, has no left child, so removing it is one of the easy cases (a leaf, or a node with only a right child) and does not require another two-child deletion.

</details>

**Next: Lesson D16 — Heap / priority queue. A tree stored in an array that always keeps the smallest (or largest) item at the top: the engine behind schedulers, top-k queries, and Dijkstra's shortest paths.**

---

# Lesson D16 — Heap / Priority Queue

A queue (Lesson D9) serves items in the order they arrived. But much real work isn't served by arrival order. The hospital treats the most urgent patient first; the scheduler runs the highest-priority job; the router forwards the packet with the earliest deadline; the pathfinding algorithm expands the cheapest route so far. All of these need a collection with one operation above all: **give me the item with the smallest (or largest) key, fast, even while items keep arriving**.

That structure is a **priority queue**, and the standard way to build one is a **heap**.

> **Analogy: an emergency room waiting area.**
> Patients arrive at random times. Nurses do not keep the patients in arrival order, and they do not re-sort the whole room every time someone walks in. They just make sure the *most urgent* patient is known and ready. When that patient is taken, the next most urgent becomes known. A heap does exactly that: it doesn't keep everything sorted (that would be expensive), only enough order to always know the top item.

---

## 1. What the options cost

How would you build a priority queue from structures you already know?

| Structure | `push` | `pop_min` | Notes |
|-----------|--------|-----------|-------|
| Unsorted list | O(1) | O(n) (scan for the minimum) | cheap to add, slow to take |
| Sorted list (`bisect.insort`) | O(n) (shift) | O(1) from the end (or O(n) from the front) | cheap to take, slow to add |
| Balanced BST (D15) | O(log n) | O(log n) | works, but heavy machinery |
| **Binary heap** | **O(log n)** | **O(log n)**, `peek` is **O(1)** | simple array, minimal memory |

Let us count the work for a mixed workload of n pushes followed by n pops:

```python
def unsorted_list_cost(n):
    pushes = n                                   # one append each
    pops = sum(range(1, n + 1))                  # scanning 1, 2, ..., n items to find the min
    return pushes + pops


def sorted_list_cost(n):
    pushes = n * (n - 1) // 2 // 2               # about half the list shifts on average
    pops = n                                     # pop from the end is O(1)
    return pushes + pops


def heap_cost(n):
    import math
    return int(2 * n * math.log2(n))             # about log2(n) per push and per pop


print(f"{'n':>8} {'unsorted list':>15} {'sorted list':>13} {'heap':>10}")
for n in (100, 1000, 10000, 100000):
    print(f"{n:>8} {unsorted_list_cost(n):>15} {sorted_list_cost(n):>13} {heap_cost(n):>10}")
```

```text
       n   unsorted list   sorted list       heap
     100            5150          2575       1328
    1000          501500        250750      19931
   10000        50015000      25007500     265754
  100000      5000150000    2500075000    3321928
```

Both list-based approaches are quadratic in the long run; the heap stays near n log n.

---

## 2. The heap idea

A **binary min-heap** is a **complete binary tree** (every level full except possibly the last, filled left to right) that obeys the **heap property**:

> Every node's key is **less than or equal to** the keys of its children.

Therefore the **smallest key is always at the root**. That's all the order a heap keeps: there is *no* relationship between siblings, or between a node and its cousins. (A max-heap is the mirror image, with ≥.)

```text
              2                     array index:  0  1  2  3  4  5  6  7
            /   \                   array value: [2, 5, 3, 9, 6, 8, 4, 12]
           5     3
          / \   / \                 parent of i      = (i - 1) // 2
         9   6 8   4                left child of i  = 2*i + 1
        /                           right child of i = 2*i + 2
       12
```

Because the tree is *complete*, Lesson D14's trick applies: no pointers are needed. The tree is stored in a **plain list** and the index arithmetic above walks the tree.

```python
heap = [2, 5, 3, 9, 6, 8, 4, 12]


def is_min_heap(a):
    return all(a[(i - 1) // 2] <= a[i] for i in range(1, len(a)))


for i, value in enumerate(heap):
    parent = heap[(i - 1) // 2] if i else None
    children = [heap[j] for j in (2 * i + 1, 2 * i + 2) if j < len(heap)]
    print(f"index {i}: value {value:>2}  parent {parent}  children {children}")
print("valid min-heap:", is_min_heap(heap))
print("valid min-heap:", is_min_heap([2, 5, 3, 1]))
```

```text
index 0: value  2  parent None  children [5, 3]
index 1: value  5  parent 2  children [9, 6]
index 2: value  3  parent 2  children [8, 4]
index 3: value  9  parent 5  children [12]
index 4: value  6  parent 5  children []
index 5: value  8  parent 3  children []
index 6: value  4  parent 3  children []
index 7: value 12  parent 9  children []
valid min-heap: True
valid min-heap: False
```

The height of a complete tree with n nodes is ⌊log₂ n⌋, which is why every heap operation that walks one root-to-leaf path costs O(log n).

---

## 3. The two repair operations

Every heap operation is "make a small change, then repair the heap property along one path". There are only two repairs.

### 3.1 Sift up (after adding an item)

Push the new item at the **end** of the list (the next free spot in the complete tree). It might be smaller than its parent, which would break the property, so **swap it upwards** while it is smaller than its parent.

```text
push 1 into [2, 5, 3, 9, 6, 8, 4, 12]:

append at the end:    [2, 5, 3, 9, 6, 8, 4, 12, 1]       1 is at index 8; parent index 3 (value 9)
1 < 9 -> swap:        [2, 5, 3, 1, 6, 8, 4, 12, 9]       now at index 3; parent index 1 (value 5)
1 < 5 -> swap:        [2, 1, 3, 5, 6, 8, 4, 12, 9]       now at index 1; parent index 0 (value 2)
1 < 2 -> swap:        [1, 2, 3, 5, 6, 8, 4, 12, 9]       now at the root. done.
```

### 3.2 Sift down (after removing the root)

To remove the minimum (the root): take the **last** item of the list and put it at the root (so the tree stays complete). It may be larger than its children, so **swap it downwards** with the *smaller* child while it is larger than that child.

```text
pop from [1, 2, 3, 5, 6, 8, 4, 12, 9]:

return 1; move the last item (9) to the root:  [9, 2, 3, 5, 6, 8, 4, 12]
children of index 0: 2 and 3; smaller is 2 (index 1). 9 > 2 -> swap:  [2, 9, 3, 5, 6, 8, 4, 12]
children of index 1: 5 and 6; smaller is 5 (index 3). 9 > 5 -> swap:  [2, 5, 3, 9, 6, 8, 4, 12]
children of index 3: 12 (index 7). 9 < 12 -> stop.
```

Why the *smaller* child? If we swapped with the larger child, the smaller child would then be a child of a bigger item, violating the property.

### 3.3 A heap from scratch

```python
class MinHeap:
    def __init__(self):
        self.a = []
        self.swaps = 0                                 # counted so we can measure the work

    def __len__(self):
        return len(self.a)

    def peek(self):
        return self.a[0]                               # O(1): the minimum is always at the root

    def push(self, value):
        self.a.append(value)
        self._sift_up(len(self.a) - 1)

    def pop(self):
        top = self.a[0]
        last = self.a.pop()
        if self.a:                                     # not the only item
            self.a[0] = last
            self._sift_down(0)
        return top

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.a[i] < self.a[parent]:
                self.a[i], self.a[parent] = self.a[parent], self.a[i]
                self.swaps += 1
                i = parent
            else:
                break

    def _sift_down(self, i):
        n = len(self.a)
        while True:
            smallest = i
            left, right = 2 * i + 1, 2 * i + 2
            if left < n and self.a[left] < self.a[smallest]:
                smallest = left
            if right < n and self.a[right] < self.a[smallest]:
                smallest = right
            if smallest == i:
                break
            self.a[i], self.a[smallest] = self.a[smallest], self.a[i]
            self.swaps += 1
            i = smallest


h = MinHeap()
for x in (2, 5, 3, 9, 6, 8, 4, 12):
    h.push(x)
print(h.a)
h.push(1)
print(h.a, "<- after pushing 1 (it sifted all the way up)")
print(h.pop(), h.a)
print([h.pop() for _ in range(len(h))])
```

```text
[2, 5, 3, 9, 6, 8, 4, 12]
[1, 2, 3, 5, 6, 8, 4, 12, 9] <- after pushing 1 (it sifted all the way up)
1 [2, 5, 3, 9, 6, 8, 4, 12]
[2, 3, 4, 5, 6, 8, 9, 12]
```

The final line drains the heap: the items come out in **sorted order**. Pushing everything and popping everything is a sort (heap sort, Lesson D13), in O(n log n).

### Take a moment and predict it

What does the heap array look like after pushing `5, 4, 3, 2, 1` in that order (descending)? And after pushing `1, 2, 3, 4, 5` (ascending)?

```python
class MinHeap:
    def __init__(self):
        self.a = []

    def push(self, value):
        self.a.append(value)
        i = len(self.a) - 1
        while i > 0 and self.a[i] < self.a[(i - 1) // 2]:
            parent = (i - 1) // 2
            self.a[i], self.a[parent] = self.a[parent], self.a[i]
            i = parent


descending, ascending = MinHeap(), MinHeap()
for x in (5, 4, 3, 2, 1):
    descending.push(x)
for x in (1, 2, 3, 4, 5):
    ascending.push(x)
print(descending.a)
print(ascending.a)
```

Take a moment and predict it.

```text
[1, 2, 4, 5, 3]
[1, 2, 3, 4, 5]
```

Ascending input needs **no** swaps (every new item is bigger than its parent), so `[1, 2, 3, 4, 5]` stays as is. Descending input is the worst case: each new smallest item rises all the way to the root. The heap is not sorted, only "heap-ordered": `[1, 2, 4, 5, 3]` is a valid heap (1 ≤ 2, 4; 2 ≤ 5, 3) but 5 comes before 3.

### 3.4 How much work does it do?

A push sifts up at most the height of the tree (⌊log₂ n⌋ swaps); a pop sifts down at most that many. We can measure the average swaps for random data:

```python
import math
import random


class MinHeap:
    def __init__(self):
        self.a = []
        self.swaps = 0

    def push(self, value):
        self.a.append(value)
        i = len(self.a) - 1
        while i > 0:
            parent = (i - 1) // 2
            if self.a[i] < self.a[parent]:
                self.a[i], self.a[parent] = self.a[parent], self.a[i]
                self.swaps += 1
                i = parent
            else:
                break

    def pop(self):
        top, last = self.a[0], self.a.pop()
        if self.a:
            self.a[0] = last
            i, n = 0, len(self.a)
            while True:
                smallest, left, right = i, 2 * i + 1, 2 * i + 2
                if left < n and self.a[left] < self.a[smallest]:
                    smallest = left
                if right < n and self.a[right] < self.a[smallest]:
                    smallest = right
                if smallest == i:
                    break
                self.a[i], self.a[smallest] = self.a[smallest], self.a[i]
                self.swaps += 1
                i = smallest
        return top


rng = random.Random(21)
print(f"{'n':>8} {'swaps/push':>11} {'swaps/pop':>10} {'log2(n)':>8}")
for n in (1000, 10000, 100000):
    h = MinHeap()
    for _ in range(n):
        h.push(rng.random())
    push_swaps = h.swaps
    h.swaps = 0
    for _ in range(n):
        h.pop()
    print(f"{n:>8} {push_swaps / n:>11.2f} {h.swaps / n:>10.2f} {math.log2(n):>8.2f}")
```

```text
       n  swaps/push  swaps/pop  log2(n)
    1000        1.18       7.36     9.97
   10000        1.28      10.68    13.29
  100000        1.28      14.01    16.61
```

Interesting: pushing a random item averages only about **1.3 swaps** regardless of n (most new items are large and stay near the bottom), but a pop averages within a few swaps of the full log₂ n (the item moved to the root came from the bottom, so it is big and sinks almost all the way back down). Both are O(log n) in the worst case.

---

## 4. Building a heap in O(n)

Given n items already in a list, you could push them one by one: O(n log n). But there's a faster way, **heapify**: treat the list as a complete tree and sift down every non-leaf node, starting from the last one and working back to the root. Leaves (half the nodes) are already valid one-node heaps and need nothing.

```python
def heapify(a):
    n = len(a)
    swaps = 0
    for start in range(n // 2 - 1, -1, -1):         # the last non-leaf node, back to the root
        i = start
        while True:
            smallest, left, right = i, 2 * i + 1, 2 * i + 2
            if left < n and a[left] < a[smallest]:
                smallest = left
            if right < n and a[right] < a[smallest]:
                smallest = right
            if smallest == i:
                break
            a[i], a[smallest] = a[smallest], a[i]
            swaps += 1
            i = smallest
    return swaps


data = [9, 4, 7, 1, 8, 2, 6, 3, 5]
swaps = heapify(data)
print(data, "swaps:", swaps)
print(all(data[(i - 1) // 2] <= data[i] for i in range(1, len(data))))
```

```text
[1, 3, 2, 4, 8, 7, 6, 9, 5] swaps: 6
True
```

Why is it O(n) and not O(n log n)? Because most nodes are near the bottom and sink only a short way. Half the nodes are leaves (0 swaps), a quarter can sink at most 1 level, an eighth at most 2, and so on: the sum n/4·1 + n/8·2 + n/16·3 + … converges to about n. Let us compare the swaps of heapify against one-by-one pushing:

```python
import random


def heapify_swaps(a):
    a, n, swaps = a[:], len(a), 0
    for start in range(n // 2 - 1, -1, -1):
        i = start
        while True:
            smallest, left, right = i, 2 * i + 1, 2 * i + 2
            if left < n and a[left] < a[smallest]:
                smallest = left
            if right < n and a[right] < a[smallest]:
                smallest = right
            if smallest == i:
                break
            a[i], a[smallest] = a[smallest], a[i]
            swaps += 1
            i = smallest
    return swaps


def push_all_swaps(values):
    a, swaps = [], 0
    for v in values:
        a.append(v)
        i = len(a) - 1
        while i > 0 and a[i] < a[(i - 1) // 2]:
            p = (i - 1) // 2
            a[i], a[p] = a[p], a[i]
            swaps += 1
            i = p
    return swaps


rng = random.Random(8)
print(f"{'n':>8} {'heapify swaps':>14} {'push-all swaps':>15}   (worst-case input: descending)")
for n in (1000, 10000, 100000):
    descending = list(range(n, 0, -1))
    print(f"{n:>8} {heapify_swaps(descending):>14} {push_all_swaps(descending):>15}")
```

```text
       n  heapify swaps  push-all swaps   (worst-case input: descending)
    1000            992            7987
   10000           9992          113631
  100000          99990         1468946
```

On the worst-case input (descending, so every item must sink or rise as far as possible), heapify stays under n swaps, while pushing one by one needs roughly n log₂ n (about 1.5 million swaps for n = 100,000, compared with about 100 thousand for heapify).

---

## 5. Python's `heapq`

Python's standard library provides the algorithms above, in C, working on an ordinary list. It is a **min-heap only**.

| Function | Meaning | Cost |
|----------|---------|------|
| `heapq.heappush(h, x)` | add an item | O(log n) |
| `heapq.heappop(h)` | remove and return the smallest | O(log n) |
| `h[0]` | peek at the smallest | O(1) |
| `heapq.heapify(h)` | turn a list into a heap in place | O(n) |
| `heapq.heappushpop(h, x)` | push then pop in one step (faster) | O(log n) |
| `heapq.heapreplace(h, x)` | pop then push in one step | O(log n) |
| `heapq.nsmallest(k, it)` / `nlargest(k, it)` | k smallest / largest | O(n log k) |
| `heapq.merge(*sorted_iterables)` | merge sorted inputs lazily | O(total · log #inputs) |

```python
import heapq

h = []
for x in (7, 2, 9, 4, 1, 8):
    heapq.heappush(h, x)
print(h, "<- a heap-ordered list; only h[0] is guaranteed to be the minimum")
print(h[0], heapq.heappop(h), heapq.heappop(h), h)

nums = [9, 4, 7, 1, 8, 2]
heapq.heapify(nums)
print(nums)
print(heapq.heappushpop(nums, 0), nums[0])       # pushes 0 then pops the smallest: returns 0 immediately
print(heapq.heapreplace(nums, 10), nums[0])      # pops the smallest (1) first, then pushes 10
```

```text
[1, 2, 8, 7, 4, 9] <- a heap-ordered list; only h[0] is guaranteed to be the minimum
1 1 2 [4, 7, 8, 9]
[1, 4, 2, 9, 8, 7]
0 1
1 2
```

> **Important:** a heap list is **not sorted**. Printing it or iterating over it shows heap order, not sorted order. To get sorted output, repeatedly `heappop` (or just call `sorted`).

### 5.1 Max-heap: negate the keys

Since `heapq` is min-only, store negated numbers for a max-heap:

```python
import heapq

scores = [88, 92, 79, 95, 60]
max_heap = [-s for s in scores]
heapq.heapify(max_heap)
print(-heapq.heappop(max_heap), -heapq.heappop(max_heap))       # the two highest scores
print(-max_heap[0])
```

```text
95 92
88
```

### 5.2 Priorities with payloads: tuples and a tie-breaker

To store tasks with priorities, push tuples `(priority, task)`. Tuples compare element by element, so priority decides first. If two priorities are equal, Python compares the **tasks**, and that fails if tasks aren't comparable (like dictionaries). The standard fix is a unique, increasing **counter** as the second element, which also makes equal priorities come out in first-in-first-out order:

```python
import heapq
import itertools

tasks = []
try:
    heapq.heappush(tasks, (1, {"name": "backup"}))
    heapq.heappush(tasks, (1, {"name": "report"}))
except TypeError as error:
    print("TypeError:", error)

counter = itertools.count()                       # 0, 1, 2, ... never repeats
queue = []
for priority, name in ((2, "write report"), (1, "fix prod bug"), (2, "send invoice"), (3, "tidy desk"), (1, "restart job")):
    heapq.heappush(queue, (priority, next(counter), {"name": name}))

while queue:
    priority, order, task = heapq.heappop(queue)
    print(priority, order, task["name"])
```

```text
TypeError: '<' not supported between instances of 'dict' and 'dict'
1 1 fix prod bug
1 4 restart job
2 0 write report
2 2 send invoice
3 3 tidy desk
```

Equal priorities come out in the order they were added (`fix prod bug` before `restart job`; `write report` before `send invoice`): a **stable** priority queue.

Alternatively `dataclass(order=True)` with `field(compare=False)` for the payload, or `queue.PriorityQueue` (a thread-safe wrapper around the same idea):

```python
import queue

pq = queue.PriorityQueue()
for item in ((3, "low"), (1, "urgent"), (2, "normal")):
    pq.put(item)
print([pq.get() for _ in range(pq.qsize())])
```

```text
[(1, 'urgent'), (2, 'normal'), (3, 'low')]
```

---

## 6. Patterns

### 6.1 Top-k: keep a heap of size k

*Find the k largest items in a large stream, without storing or sorting it all.* Keep a **min-heap of the k best seen so far**. Its root is the smallest of the winners, i.e. the one to beat. For each new item, if it beats the root, replace the root:

```python
import heapq


def top_k(stream, k):
    heap = []
    for x in stream:
        if len(heap) < k:
            heapq.heappush(heap, x)
        elif x > heap[0]:
            heapq.heapreplace(heap, x)              # drop the smallest of the winners, add x
    return sorted(heap, reverse=True)


print(top_k([5, 12, 3, 99, 41, 7, 56, 23], 3))
print(top_k([1, 2], 5), top_k([], 3), top_k([4, 4, 4], 2))
print(heapq.nlargest(3, [5, 12, 3, 99, 41, 7, 56, 23]))
```

```text
[99, 56, 41]
[2, 1] [] [4, 4]
[99, 56, 41]
```

Memory is O(k) however long the stream, and the time is O(n log k). Count the comparisons-as-heap-operations compared with sorting:

```python
import heapq
import math
import random

rng = random.Random(14)
n, k = 100000, 10
data = [rng.random() for _ in range(n)]

heap, replacements = [], 0
for x in data:
    if len(heap) < k:
        heapq.heappush(heap, x)
    elif x > heap[0]:
        heapq.heapreplace(heap, x)
        replacements += 1

print(f"items: {n}, k = {k}")
print(f"heap replacements needed: {replacements} (only {replacements / n:.2%} of the items beat the current top-{k})")
print(f"expected for random data  : about {k * math.log(n / k):.0f}  (k * ln(n/k))")
print("same answer as sorting   :", sorted(heap) == sorted(data)[-k:])
```

```text
items: 100000, k = 10
heap replacements needed: 85 (only 0.08% of the items beat the current top-10)
expected for random data  : about 92  (k * ln(n/k))
same answer as sorting   : True
```

For random data, almost every item loses immediately to the root (one comparison and done), so top-k is practically a single pass.

### 6.2 K-th largest element in a stream

```python
import heapq


class KthLargest:
    def __init__(self, k, initial=()):
        self.k = k
        self.heap = []
        for x in initial:
            self.add(x)

    def add(self, x):
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, x)
        elif x > self.heap[0]:
            heapq.heapreplace(self.heap, x)
        return self.heap[0] if len(self.heap) == self.k else None


stream = KthLargest(3, [4, 5, 8, 2])
print([stream.add(x) for x in (3, 5, 10, 9, 4)])
```

```text
[4, 5, 5, 8, 8]
```

After the initial `[4, 5, 8, 2]` the 3rd largest is 4. Adding 3 changes nothing (4), adding 5 gives 5, adding 10 gives 5, then 9 gives 8, and 4 doesn't change anything.

### 6.3 Merge k sorted lists

Keep a min-heap of *the current front item of each list*. Pop the smallest, then push the next item from the same list:

```python
import heapq


def merge_k(lists):
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]      # (value, which list, position)
    heapq.heapify(heap)
    merged = []
    while heap:
        value, which, position = heapq.heappop(heap)
        merged.append(value)
        if position + 1 < len(lists[which]):
            heapq.heappush(heap, (lists[which][position + 1], which, position + 1))
    return merged


lists = [[1, 4, 9], [2, 3, 10, 12], [], [0, 5, 6]]
print(merge_k(lists))
print(list(heapq.merge(*lists)))
```

```text
[0, 1, 2, 3, 4, 5, 6, 9, 10, 12]
[0, 1, 2, 3, 4, 5, 6, 9, 10, 12]
```

With k lists and N items in total the heap never has more than k entries, so the cost is O(N log k). This is how an external merge sort combines sorted chunk files from disk, and how a database merges sorted partitions.

### 6.4 The running median: two heaps

*Maintain the median of a stream of numbers as new ones arrive.* Split the data into a **lower half** (a max-heap, so its top is the largest of the small numbers) and an **upper half** (a min-heap, whose top is the smallest of the large numbers). Keep their sizes equal (or the lower half one bigger). The median is then at the top of one heap or the average of the two tops:

```python
import heapq


class RunningMedian:
    def __init__(self):
        self.low = []                              # max-heap (stored negated): the smaller half
        self.high = []                             # min-heap: the larger half

    def add(self, x):
        heapq.heappush(self.low, -x)
        heapq.heappush(self.high, -heapq.heappop(self.low))      # the largest of the low half moves up
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))  # rebalance: low may have one extra

    def median(self):
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2


rm = RunningMedian()
for x in (5, 15, 1, 3, 8, 7, 9, 10):
    rm.add(x)
    print(f"added {x:>2}: median = {rm.median()}")
```

```text
added  5: median = 5
added 15: median = 10.0
added  1: median = 5
added  3: median = 4.0
added  8: median = 5
added  7: median = 6.0
added  9: median = 7
added 10: median = 7.5
```

Each `add` is O(log n) and `median` is O(1); recomputing the median by sorting each time would be O(n log n) per step.

### 6.5 Meeting rooms: how many do we need?

*Given meeting time intervals, what is the minimum number of rooms?* Sort the meetings by start time. Keep a min-heap of the **end times** of the rooms currently in use. If the earliest-ending meeting is over before this one starts, reuse that room (pop its end time); otherwise open a new room. Either way push the new end time:

```python
import heapq


def min_rooms(meetings):
    rooms = []                                    # min-heap of end times of occupied rooms
    peak = 0
    for start, end in sorted(meetings):
        if rooms and rooms[0] <= start:
            heapq.heapreplace(rooms, end)         # the earliest-finishing room is free: reuse it
        else:
            heapq.heappush(rooms, end)            # all rooms busy: open a new one
        peak = max(peak, len(rooms))
    return peak


print(min_rooms([(0, 30), (5, 10), (15, 20)]))
print(min_rooms([(7, 10), (2, 4)]), min_rooms([(1, 5), (2, 6), (3, 7), (4, 8)]), min_rooms([]))
```

```text
2
1 4 0
```

For `[(0, 30), (5, 10), (15, 20)]`: the first meeting uses room 1 until 30; the second (5 to 10) needs room 2; the third (15 to 20) can reuse room 2 (free since 10). Peak: 2 rooms.

### 6.6 Task scheduling with a cooldown

*Tasks labelled by letter; the same letter cannot run again until `n` time slots have passed. Find the minimum number of slots needed.* Always run the task type with the most remaining copies that is not cooling down:

```python
import heapq
from collections import Counter, deque


def least_intervals(tasks, cooldown):
    counts = [-c for c in Counter(tasks).values()]        # max-heap of remaining counts
    heapq.heapify(counts)
    time = 0
    cooling = deque()                                      # (time when the task becomes available, remaining count)
    while counts or cooling:
        time += 1
        if counts:
            remaining = 1 + heapq.heappop(counts)          # run one copy (counts are negative)
            if remaining:
                cooling.append((time + cooldown, remaining))
        if cooling and cooling[0][0] == time:
            heapq.heappush(counts, cooling.popleft()[1])   # cooled down: eligible again
    return time


print(least_intervals(list("AAABBB"), 2))
print(least_intervals(list("AAABBB"), 0), least_intervals(list("AAAAAABCDEFG"), 2), least_intervals([], 3))
```

```text
8
6 16 0
```

For `"AAABBB"` with a cooldown of 2, the schedule is `A B idle A B idle A B`, which takes 8 slots; with no cooldown, the six tasks need exactly 6.

### 6.7 Lazy deletion

A heap supports `pop_min` but not "remove this particular item" or "change its priority" in O(log n). The pragmatic technique is **lazy deletion**: mark the old entry as invalid and skip it when it eventually reaches the top:

```python
import heapq
import itertools


class UpdatablePriorityQueue:
    REMOVED = "<removed>"

    def __init__(self):
        self.heap = []
        self.entries = {}                               # task -> its current heap entry
        self.counter = itertools.count()

    def add(self, task, priority):
        if task in self.entries:
            self.remove(task)                           # invalidate the old entry
        entry = [priority, next(self.counter), task]
        self.entries[task] = entry
        heapq.heappush(self.heap, entry)

    def remove(self, task):
        entry = self.entries.pop(task)
        entry[2] = self.REMOVED                         # leave it in the heap, but mark it dead

    def pop(self):
        while self.heap:
            priority, _, task = heapq.heappop(self.heap)
            if task is not self.REMOVED:
                del self.entries[task]
                return task, priority
        raise KeyError("pop from an empty priority queue")


pq = UpdatablePriorityQueue()
pq.add("deploy", 5)
pq.add("fix bug", 3)
pq.add("write docs", 8)
pq.add("deploy", 1)                                     # "deploy" is now urgent: its old entry is invalidated
pq.remove("write docs")
print(pq.pop(), pq.pop())
try:
    pq.pop()
except KeyError as error:
    print("KeyError:", error)
```

```text
('deploy', 1) ('fix bug', 3)
KeyError: 'pop from an empty priority queue'
```

This pattern ("push again and ignore stale entries") also appears in Dijkstra's algorithm (Lesson D18's graph material).

---

## 7. Heaps vs other structures

| Question | Best tool |
|----------|-----------|
| Smallest/largest item, with many inserts | **heap** |
| The k best of a stream | heap of size k |
| The whole thing in sorted order | `sorted` |
| Sorted order with inserts **and** arbitrary lookups/ranges | balanced BST (D15) / sorted container |
| Look up by key | dict |
| Remove an arbitrary item or update a priority | heap + lazy deletion, or an indexed heap |
| Both the minimum **and** the maximum | two heaps, or a min-max heap or a BST |

Remember what a heap *cannot* do quickly: find an arbitrary item (O(n)), and give the 2nd smallest cheaply (it's one of the root's two children, but the full sorted order needs repeated pops).

---

## 8. Stress-testing

Use a plain sorted list (or `sorted`) as the model. Check the heap invariant after every operation, and check that popping returns the same as the model's minimum:

```python
import heapq
import random


class MinHeap:
    def __init__(self, items=()):
        self.a = list(items)
        for start in range(len(self.a) // 2 - 1, -1, -1):
            self._down(start)

    def push(self, x):
        self.a.append(x)
        i = len(self.a) - 1
        while i > 0 and self.a[i] < self.a[(i - 1) // 2]:
            p = (i - 1) // 2
            self.a[i], self.a[p] = self.a[p], self.a[i]
            i = p

    def pop(self):
        top, last = self.a[0], self.a.pop()
        if self.a:
            self.a[0] = last
            self._down(0)
        return top

    def _down(self, i):
        n = len(self.a)
        while True:
            s, l, r = i, 2 * i + 1, 2 * i + 2
            if l < n and self.a[l] < self.a[s]:
                s = l
            if r < n and self.a[r] < self.a[s]:
                s = r
            if s == i:
                return
            self.a[i], self.a[s] = self.a[s], self.a[i]
            i = s


def valid(a):
    return all(a[(i - 1) // 2] <= a[i] for i in range(1, len(a)))


rng = random.Random(123)
operations = 0
for trial in range(300):
    start = [rng.randint(0, 20) for _ in range(rng.randint(0, 10))]
    heap, model, reference = MinHeap(start), sorted(start), start[:]
    heapq.heapify(reference)
    assert valid(heap.a)
    for step in range(80):
        if model and rng.random() < 0.45:
            expected = model.pop(0)
            assert heap.pop() == expected == heapq.heappop(reference)
        else:
            x = rng.randint(0, 20)
            heap.push(x)
            heapq.heappush(reference, x)
            model.append(x)
            model.sort()
        operations += 1
        assert valid(heap.a), (trial, step)
        assert len(heap.a) == len(model)
        if model:
            assert heap.a[0] == model[0]
print(f"{operations} random heap operations: invariant holds, matches a sorted model and heapq")
```

```text
24000 random heap operations: invariant holds, matches a sorted model and heapq
```

The test of top-k and the running median against brute force:

```python
import heapq
import random
import statistics


class RunningMedian:
    def __init__(self):
        self.low, self.high = [], []

    def add(self, x):
        heapq.heappush(self.low, -x)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def median(self):
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2


def top_k(stream, k):
    heap = []
    for x in stream:
        if len(heap) < k:
            heapq.heappush(heap, x)
        elif x > heap[0]:
            heapq.heapreplace(heap, x)
    return sorted(heap, reverse=True)


rng = random.Random(5)
for trial in range(500):
    values = [rng.randint(-20, 20) for _ in range(rng.randint(1, 25))]
    rm, seen = RunningMedian(), []
    for x in values:
        rm.add(x)
        seen.append(x)
        assert rm.median() == statistics.median(seen), (values, x)
    k = rng.randint(1, 6)
    assert top_k(values, k) == sorted(values, reverse=True)[:k], (values, k)
print("500 random streams: running median and top-k agree with brute force")
```

```text
500 random streams: running median and top-k agree with brute force
```

---

## 9. Where this appears in the real world

- **Schedulers.** Operating systems, job runners and event loops keep a heap of *what to do next*. Python's own `asyncio` keeps scheduled callbacks (`call_later`) in a heap ordered by due time. SAP's background job scheduler and workflow engines pick the next due or most urgent item.
- **Shortest paths and spanning trees.** Dijkstra's shortest-path and Prim's minimum-spanning-tree algorithms repeatedly take the cheapest frontier item: the heap is what makes them fast. Navigation apps and network routers use exactly this.
- **Top-k and leaderboards.** Trending topics, highest-value customers, "the 10 slowest requests": a bounded heap (Section 6.1).
- **Data merging.** Merging sorted logs or partitions from many servers (Section 6.3), external sorting, and the k-way merge in database engines.
- **Streaming statistics.** Running median and percentile monitors (Section 6.4) for latency dashboards.
- **Event simulation.** A discrete-event simulator (a bank, a network, a warehouse) keeps a heap of future events ordered by time and repeatedly processes the earliest.
- **Compression.** Huffman coding builds its optimal prefix code by repeatedly merging the two least-frequent symbols from a min-heap.
- **Agentic AI.** A planner that expands the most promising next action first (best-first search, A*), an agent runtime that prioritises urgent tool calls or user messages above background work, and retrieval pipelines that keep the top-k highest-scoring passages are all priority queues.
- **TaskDesk (Phase 6).** "What should I work on next?" ordered by priority and due date, with new tasks arriving continuously, is the textbook use. The tie-breaker counter of Section 5.2 keeps equally urgent tasks in creation order.

---

## ✅ Takeaways

- A **priority queue** gives fast access to the item with the smallest (or largest) key while items keep arriving. The standard implementation is a **binary heap**.
- A **min-heap** is a **complete binary tree** stored in a **list**, where each parent ≤ its children. The minimum is at index 0. Children of `i` are `2i+1` and `2i+2`; its parent is `(i-1)//2`.
- **Push** = append at the end, then **sift up**. **Pop** = take the root, move the last item to the root, then **sift down** (swap with the *smaller* child). Both are O(log n); **peek** is O(1).
- **Heapify** builds a heap from a list in **O(n)**, better than n pushes (O(n log n)).
- A heap is **not sorted**, only heap-ordered. Repeated pops give sorted order (heap sort).
- `heapq` is a min-heap: negate numbers for a max-heap; use `(priority, counter, task)` tuples for payloads with a tie-breaker (this also gives FIFO among equal priorities).
- Patterns: **top-k** with a heap of size k (O(n log k)); k-th largest of a stream; **merge k sorted lists**; **running median** with a max-heap and a min-heap; **meeting rooms** (heap of end times); **scheduling with cooldown**; **lazy deletion** for removals and priority updates.
- A heap can't search for arbitrary items quickly or provide full ordering cheaply: pick a BST or sorted list for those.
- Test with random operations against a sorted model, asserting the heap invariant at every step.

---

## 🎯 Checkpoint D16

**Q1**

```python
# Q1
import heapq

h = []
for x in (6, 2, 9, 1, 7):
    heapq.heappush(h, x)
print(h)
print(heapq.heappop(h), heapq.heappop(h), h)
```

**Q2**

```python
# Q2
a = [8, 3, 5, 1, 9, 2]
n = len(a)
for start in range(n // 2 - 1, -1, -1):
    i = start
    while True:
        s, l, r = i, 2 * i + 1, 2 * i + 2
        if l < n and a[l] < a[s]:
            s = l
        if r < n and a[r] < a[s]:
            s = r
        if s == i:
            break
        a[i], a[s] = a[s], a[i]
        i = s
print(a, a[0])
```

**Q3**

```python
# Q3
import heapq

def top_k(stream, k):
    heap = []
    for x in stream:
        if len(heap) < k:
            heapq.heappush(heap, x)
        elif x > heap[0]:
            heapq.heapreplace(heap, x)
    return sorted(heap, reverse=True)

print(top_k([4, 1, 9, 7, 3, 9, 8], 3), top_k([2], 2))
```

**Q4**

```python
# Q4
import heapq
import itertools

c = itertools.count()
q = []
for pri, name in ((2, "b"), (1, "a"), (2, "c"), (1, "d")):
    heapq.heappush(q, (pri, next(c), name))
print([heapq.heappop(q)[2] for _ in range(4)])
```

**Q5 — explain in words:** A heap is "not sorted", yet it can give you the minimum instantly and hand you the items in sorted order. Explain how both statements can be true, and what the heap property does and does not guarantee.

**Q6 — explain in words:** Why can `heapify` build a heap from n items in O(n) when n separate pushes cost O(n log n)?

**Q7 — explain in words:** You want the 100 slowest requests from a stream of 50 million response times, without storing the stream. Describe the heap you would keep, what its root represents, and what happens when a new response time arrives.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[1, 2, 9, 6, 7]
1 2 [6, 7, 9]
```

The pushes build the heap array `[1, 2, 9, 6, 7]`: the smallest value is at index 0 but the rest is only heap-ordered (each parent ≤ its children). The two pops return 1 and 2, the two smallest, and the remaining heap `[6, 7, 9]` is again valid.

**Q2**

```text
[1, 3, 2, 8, 9, 5] 1
```

Heapify sifts down the non-leaf nodes from the last one up to the root and produces `[1, 3, 2, 8, 9, 5]`. The minimum, 1, is at the root, and every parent is ≤ its children (1 ≤ 3, 2; 3 ≤ 8, 9; 2 ≤ 5).

**Q3**

```text
[9, 9, 8] [2]
```

The three largest of `[4, 1, 9, 7, 3, 9, 8]` are 9, 9 and 8. With fewer than `k` items in the stream, all of them are returned.

**Q4**

```text
['a', 'd', 'b', 'c']
```

Items pop in priority order, and the counter breaks ties by insertion order: the two priority-1 items come first in the order they were added (`a`, then `d`), then the priority-2 items (`b`, then `c`).

**Q5**

The heap property says only that every parent is ≤ its children. That guarantees the smallest value is at the root (anything below the root is ≥ its ancestors, so nothing can be smaller), so the minimum is available instantly. It does *not* order siblings or cousins (the list `[1, 5, 2, 6, 7]` is valid but 5 comes before 2), so the array isn't sorted. To read the items in sorted order, you repeatedly remove the root and let the heap repair itself: each `pop` restores the property so the next smallest rises to the root. So you pay only for the amount of order you actually need.

**Q6**

In `heapify`, the sift-down for a node costs at most the height of that node, not the height of the whole tree. Half the nodes are leaves and cost nothing; a quarter have height 1 (at most 1 swap); an eighth have height 2, and so on. The total work is n/4·1 + n/8·2 + n/16·3 + … which adds up to about n. With n separate pushes, each new item can sift up through the whole height of the tree, log n levels, and half of the items are inserted at the bottom where that distance is longest, giving n log n in the worst case.

**Q7**

Keep a **min-heap of size 100** holding the 100 largest (slowest) times seen so far. Its root is the *smallest of those 100*, i.e. the threshold a new time must exceed to enter the top 100. For each incoming time: if the heap has fewer than 100 items, push it; otherwise compare with the root: if it is not larger, ignore it (one comparison, O(1)); if it is larger, replace the root with it (`heapreplace`, O(log 100)). Memory is 100 numbers regardless of the stream length, and the time is about O(n log k) with k = 100, with most items rejected by the single comparison.

</details>

**Next: Lesson D17 — Graphs. Items connected in any pattern, not just a hierarchy: how to represent them with adjacency lists and matrices, the vocabulary, and the data modelling that lets you reason about networks, dependencies and relationships.**

---

# Lesson D17 — Graphs

A tree (Lesson D14) is a very orderly structure: one root, one parent per node, no loops. But much of the world is not that tidy. Cities are joined by roads in all directions; people follow each other on social networks; software modules depend on each other; web pages link to other pages; SAP programs include other programs, which include others, sometimes in circles. The structure for anything that is "things connected to things" is the **graph**.

> **Analogy: a metro map.**
> Stations are the **vertices** (dots). The track sections between stations are **edges** (lines). Some lines run one way only (a one-way street is a *directed* edge); some edges have a cost (travel time, a *weight*). You can go round in circles (a *cycle*) or find two stations that can't reach each other at all (a *disconnected* graph). A tree is simply a graph with no cycles, in which everything is connected.

This lesson is about **representing** graphs and the vocabulary to talk about them. The next lesson teaches the two fundamental ways to *explore* them (BFS and DFS).

---

## 1. Vocabulary

| Term | Meaning |
|------|---------|
| **Vertex / node** | one item (a city, a person, a program) |
| **Edge** | a connection between two vertices |
| **Undirected** | an edge works both ways (friendship, a two-way road) |
| **Directed (digraph)** | an edge goes from one vertex to another (follows, depends on, one-way street) |
| **Weighted** | each edge carries a number (distance, cost, capacity) |
| **Neighbours / adjacent** | vertices joined by an edge |
| **Degree** | number of edges at a vertex. For directed graphs: **in-degree** (edges arriving) and **out-degree** (edges leaving) |
| **Path** | a sequence of vertices where each consecutive pair is joined by an edge |
| **Cycle** | a path that starts and ends at the same vertex |
| **Connected** | (undirected) every vertex can reach every other |
| **Component** | a maximal connected piece of an undirected graph |
| **DAG** | **d**irected **a**cyclic **g**raph: directed edges, no directed cycles (dependencies, schedules) |
| **Sparse / dense** | few edges (about the number of vertices) / many edges (close to V²) |
| **Self-loop** | an edge from a vertex to itself |

A graph is formally G = (V, E): a set of vertices and a set of edges. The size of a problem is described with **V** (number of vertices) and **E** (number of edges); you will see costs like O(V + E) all the time.

Two facts to remember (and which we will verify by running code):

- **Handshaking lemma:** in an undirected graph the sum of all degrees is exactly **2E** (each edge adds 1 to the degree of both ends).
- An undirected graph without self-loops or repeated edges has at most **V(V − 1)/2** edges; a directed one at most **V(V − 1)**.

---

## 2. Three ways to store a graph

Take this small undirected graph (`0–1`, `0–2`, `1–2`, `2–3`, and `4` is isolated):

```text
   0 --- 1
    \   /
     \ /
      2 --- 3          4  (alone)
```

### 2.1 Edge list

Just a list of pairs:

```python
V = 5
edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
print(edges)
print("is there an edge 1-2?", (1, 2) in edges or (2, 1) in edges)
print("neighbours of 2:", [a if b == 2 else b for a, b in edges if 2 in (a, b)])
```

```text
[(0, 1), (0, 2), (1, 2), (2, 3)]
is there an edge 1-2? True
neighbours of 2: [0, 1, 3]
```

Compact and easy to read from a file, but every question needs a scan of the whole list: O(E).

### 2.2 Adjacency matrix

A V × V table where cell `[u][v]` is 1 (or the weight) if there is an edge from `u` to `v`, otherwise 0:

```python
V = 5
edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
matrix = [[0] * V for _ in range(V)]
for a, b in edges:
    matrix[a][b] = 1
    matrix[b][a] = 1                     # undirected: mirror image

for row in matrix:
    print(row)
print("edge 1-2?", bool(matrix[1][2]))                     # O(1)
print("neighbours of 2:", [v for v in range(V) if matrix[2][v]])      # O(V): scan one row
print("degrees:", [sum(row) for row in matrix])
```

```text
[0, 1, 1, 0, 0]
[1, 0, 1, 0, 0]
[1, 1, 0, 1, 0]
[0, 0, 1, 0, 0]
[0, 0, 0, 0, 0]
edge 1-2? True
neighbours of 2: [0, 1, 3]
degrees: [2, 2, 3, 1, 0]
```

A lookup "is there an edge between u and v?" is **O(1)**. But the matrix always uses **V² cells**, even for a graph with few edges, and finding a vertex's neighbours means scanning a whole row, O(V). For an undirected graph the matrix is symmetric (the mirror across the diagonal).

### 2.3 Adjacency list

For each vertex, the list (or set) of its neighbours. In Python, a `dict` mapping a vertex to a list is natural, and it works for any hashable vertex (strings, tuples), not just numbers:

```python
from collections import defaultdict

edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
adjacency = defaultdict(list)
for a, b in edges:
    adjacency[a].append(b)
    adjacency[b].append(a)              # undirected: record both directions
adjacency[4]                            # make sure the isolated vertex exists (defaultdict creates it)

print(dict(adjacency))
print("neighbours of 2:", adjacency[2])                  # O(degree)
print("edge 1-2?", 2 in adjacency[1])                    # O(degree) with a list, O(1) if sets are used
print("degrees:", {v: len(n) for v, n in sorted(adjacency.items())})
```

```text
{0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2], 4: []}
neighbours of 2: [0, 1, 3]
edge 1-2? True
degrees: {0: 2, 1: 2, 2: 3, 3: 1, 4: 0}
```

Neighbours of a vertex are right there: O(degree). The total memory is O(V + E). This is the default choice for almost every real graph, because real graphs are **sparse**.

### 2.4 Comparing the three

| | Edge list | Adjacency matrix | Adjacency list |
|---|---|---|---|
| Memory | O(E) | O(V²) | O(V + E) |
| Is `u–v` an edge? | O(E) | **O(1)** | O(deg u) (O(1) with sets) |
| List neighbours of `u` | O(E) | O(V) | **O(deg u)** |
| Iterate over all edges | **O(E)** | O(V²) | O(V + E) |
| Add an edge | **O(1)** | **O(1)** | **O(1)** |
| Remove an edge | O(E) | **O(1)** | O(deg u) |
| Best for | input/output, sorting edges (Kruskal) | dense graphs, quick edge checks | sparse graphs, traversals |

Let us measure that difference in memory and work for a realistic sparse graph. A road network where each of V junctions connects to about 3 others:

```python
V = 10_000
E = 15_000                                      # about 3 connections per junction (each edge counted at both ends)

matrix_cells = V * V
list_entries = V + 2 * E                         # one slot per vertex plus both directions of every edge
print(f"vertices: {V}, edges: {E}")
print(f"adjacency matrix cells : {matrix_cells:>12,}")
print(f"adjacency list entries : {list_entries:>12,}")
print(f"the matrix needs about {matrix_cells // list_entries}x more space")
print(f"density: {E / (V * (V - 1) / 2):.4%} of all possible edges are present")
```

```text
vertices: 10000, edges: 15000
adjacency matrix cells :  100,000,000
adjacency list entries :       40,000
the matrix needs about 2500x more space
density: 0.0300% of all possible edges are present
```

For a sparse graph, a matrix wastes more than 99.9% of its cells on zeros. Conversely, a *dense* graph (a complete network where nearly everyone connects to everyone) makes the matrix efficient.

### Take a moment and predict it

For the graph with edges `(0,1), (0,2), (1,2), (2,3)` the sum of all degrees is… ? Compare it with the number of edges.

```python
edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
degree = {}
for a, b in edges:
    degree[a] = degree.get(a, 0) + 1
    degree[b] = degree.get(b, 0) + 1
print(degree)
print(sum(degree.values()), "=", 2 * len(edges))
```

Take a moment and predict it.

```text
{0: 2, 1: 2, 2: 3, 3: 1}
8 = 8
```

Each edge contributes 1 to the degree of each of its two ends, so the degrees always add up to twice the number of edges. This is a good sanity check on a graph you built: if the sum is odd, an edge was recorded in only one direction.

---

## 3. A Graph class

Let us wrap the adjacency-list representation in a class that supports both undirected and directed graphs, with optional weights. Weights are stored in a dict of dicts: `adj[u][v] = weight`. That gives O(1) edge lookup *and* O(degree) neighbour listing:

```python
class Graph:
    def __init__(self, directed=False):
        self.directed = directed
        self.adj = {}                                  # vertex -> {neighbour: weight}

    def add_vertex(self, v):
        self.adj.setdefault(v, {})

    def add_edge(self, u, v, weight=1):
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u][v] = weight
        if not self.directed:
            self.adj[v][u] = weight

    def remove_edge(self, u, v):
        self.adj[u].pop(v, None)
        if not self.directed:
            self.adj[v].pop(u, None)

    def remove_vertex(self, v):
        for u in list(self.adj):
            self.adj[u].pop(v, None)                   # remove every edge pointing to v
        self.adj.pop(v, None)

    def has_edge(self, u, v):
        return u in self.adj and v in self.adj[u]

    def neighbours(self, v):
        return list(self.adj[v])

    def vertices(self):
        return list(self.adj)

    def edges(self):
        seen = set()
        for u in self.adj:
            for v, w in self.adj[u].items():
                if self.directed or (v, u) not in seen:
                    seen.add((u, v))
                    yield (u, v, w)

    def degree(self, v):
        return len(self.adj[v])

    def in_degree(self, v):
        return sum(1 for u in self.adj if v in self.adj[u])

    def __repr__(self):
        kind = "directed" if self.directed else "undirected"
        return f"Graph({kind}, V={len(self.adj)}, E={sum(1 for _ in self.edges())})"


g = Graph()
for a, b in ((0, 1), (0, 2), (1, 2), (2, 3)):
    g.add_edge(a, b)
g.add_vertex(4)
print(g)
print(g.neighbours(2), g.has_edge(1, 2), g.has_edge(1, 3), g.degree(2), g.degree(4))
g.remove_edge(1, 2)
print(sorted((u, v) for u, v, _ in g.edges()))
g.remove_vertex(2)
print(g.vertices(), g)
```

```text
Graph(undirected, V=5, E=4)
[0, 1, 3] True False 3 0
[(0, 1), (0, 2), (2, 3)]
[0, 1, 3, 4] Graph(undirected, V=4, E=1)
```

Notice that the vertices can be anything hashable. Here is a road map with **weights** (distances) and **strings** for vertex names:

```python
class Graph:
    def __init__(self, directed=False):
        self.directed = directed
        self.adj = {}

    def add_edge(self, u, v, weight=1):
        self.adj.setdefault(u, {})
        self.adj.setdefault(v, {})
        self.adj[u][v] = weight
        if not self.directed:
            self.adj[v][u] = weight

    def edges(self):
        seen = set()
        for u in self.adj:
            for v, w in self.adj[u].items():
                if self.directed or (v, u) not in seen:
                    seen.add((u, v))
                    yield (u, v, w)


roads = Graph()
for a, b, km in (("Chennai", "Bengaluru", 346), ("Chennai", "Hyderabad", 627), ("Bengaluru", "Hyderabad", 569),
                 ("Bengaluru", "Mumbai", 984), ("Hyderabad", "Mumbai", 711)):
    roads.add_edge(a, b, km)

print(roads.adj["Bengaluru"])
print(sum(w for _, _, w in roads.edges()), "km of road in total")
print(max(roads.edges(), key=lambda e: e[2]))
```

```text
{'Chennai': 346, 'Hyderabad': 569, 'Mumbai': 984}
3237 km of road in total
('Bengaluru', 'Mumbai', 984)
```

---

## 4. Directed graphs

In a directed graph, edge `u → v` does not imply `v → u`. A **dependency** graph (A depends on B means an edge `A → B`) is the classic example:

```python
dependencies = {
    "app":     ["web", "db", "utils"],
    "web":     ["utils", "http"],
    "db":      ["utils"],
    "http":    [],
    "utils":   [],
}

out_degree = {m: len(deps) for m, deps in dependencies.items()}

in_degree = {m: 0 for m in dependencies}
for module, deps in dependencies.items():
    for dep in deps:
        in_degree[dep] += 1

print("out-degree (what I need):", out_degree)
print("in-degree  (who needs me):", in_degree)
print("roots (nobody needs them):", [m for m, d in in_degree.items() if d == 0])
print("leaves (need nothing):", [m for m, d in out_degree.items() if d == 0])
```

```text
out-degree (what I need): {'app': 3, 'web': 2, 'db': 1, 'http': 0, 'utils': 0}
in-degree  (who needs me): {'app': 0, 'web': 1, 'db': 1, 'http': 1, 'utils': 3}
roots (nobody needs them): ['app']
leaves (need nothing): ['http', 'utils']
```

`utils` has in-degree 3: three modules need it, so it is the most critical to keep correct. In-degree and out-degree answer different business questions (impact versus exposure).

### 4.1 Reversing the graph

Sometimes you need the opposite question ("who depends on me?") often. Build the **transpose**, with every edge reversed:

```python
def reverse_graph(adj):
    reversed_adj = {v: [] for v in adj}
    for u, targets in adj.items():
        for v in targets:
            reversed_adj[v].append(u)
    return reversed_adj


dependencies = {
    "app": ["web", "db", "utils"],
    "web": ["utils", "http"],
    "db": ["utils"],
    "http": [],
    "utils": [],
}
dependents = reverse_graph(dependencies)
print(dependents["utils"])
print(dependents["http"], dependents["app"])
```

```text
['app', 'web', 'db']
['web'] []
```

If `utils` changes, then `app`, `web` and `db` are directly affected. (Finding *all* affected modules, directly and indirectly, takes a traversal: the next lesson.)

---

## 5. Implicit graphs: grids and state spaces

Not every graph is stored. Often the graph is *implied* by a rule, and you generate the neighbours on demand:

- **A grid** (maze, map, game board): each cell is a vertex; its neighbours are the cells above, below, left and right.
- **A puzzle**: each arrangement of the pieces is a vertex; one legal move leads to a neighbouring arrangement.
- **Words**: each word is a vertex; two words are adjacent if they differ by one letter.

```python
def grid_neighbours(grid, r, c, diagonals=False):
    rows, cols = len(grid), len(grid[0])
    steps = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    if diagonals:
        steps += [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    for dr, dc in steps:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
            yield (nr, nc)


maze = [
    "S.#.",
    "..#.",
    "...E",
]
print(list(grid_neighbours(maze, 0, 0)))                # corner: only 2 neighbours
print(list(grid_neighbours(maze, 1, 1)))                # centre: 3 (the wall at right is skipped)
print(len(list(grid_neighbours(maze, 2, 1, diagonals=True))))
```

```text
[(1, 0), (0, 1)]
[(0, 1), (2, 1), (1, 0)]
4
```

A 1000 × 1000 grid is a graph with a million vertices that we never store explicitly. We just compute the neighbours when needed.

Word ladders show an implicit graph defined by a *relation*:

```python
from collections import defaultdict


def word_graph(words):
    # group words by "wildcard patterns": hot -> *ot, h*t, ho*   (words sharing a pattern differ by one letter)
    buckets = defaultdict(list)
    for w in words:
        for i in range(len(w)):
            buckets[w[:i] + "*" + w[i + 1:]].append(w)
    graph = defaultdict(set)
    for group in buckets.values():
        for a in group:
            for b in group:
                if a != b:
                    graph[a].add(b)
    return graph


g = word_graph(["hot", "dot", "dog", "lot", "log", "cog", "hit"])
for w in ("hot", "dog", "hit", "cog"):
    print(w, "->", sorted(g[w]))
```

```text
hot -> ['dot', 'hit', 'lot']
dog -> ['cog', 'dot', 'log']
hit -> ['hot']
cog -> ['dog', 'log']
```

The wildcard trick groups words that differ in exactly one position, avoiding the O(n²) comparison of every pair. Each word of length L goes into L buckets.

---

## 6. Converting between representations

Being able to move between forms is a useful skill (and a good test of understanding):

```python
def edges_to_adjacency_list(V, edges, directed=False):
    adj = [[] for _ in range(V)]
    for u, v in edges:
        adj[u].append(v)
        if not directed:
            adj[v].append(u)
    return adj


def adjacency_list_to_matrix(adj):
    V = len(adj)
    matrix = [[0] * V for _ in range(V)]
    for u in range(V):
        for v in adj[u]:
            matrix[u][v] = 1
    return matrix


def matrix_to_edges(matrix, directed=False):
    V = len(matrix)
    return [(u, v) for u in range(V) for v in range(V) if matrix[u][v] and (directed or u < v)]


edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
adj = edges_to_adjacency_list(5, edges)
matrix = adjacency_list_to_matrix(adj)
print(adj)
print(matrix)
print(matrix_to_edges(matrix) == sorted(edges))

# directed version
d_adj = edges_to_adjacency_list(4, [(0, 1), (1, 2), (2, 0), (2, 3)], directed=True)
print(d_adj)
print(matrix_to_edges(adjacency_list_to_matrix(d_adj), directed=True))
```

```text
[[1, 2], [0, 2], [0, 1, 3], [2], []]
[[0, 1, 1, 0, 0], [1, 0, 1, 0, 0], [1, 1, 0, 1, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, 0]]
True
[[1], [2], [0, 3], []]
[(0, 1), (1, 2), (2, 0), (2, 3)]
```

---

## 7. Connected components with Union-Find

*How many separate groups does a graph split into? Are these two vertices connected?* The next lesson answers this by traversal. Another approach is the **Union-Find** structure (also called **Disjoint Set Union**, DSU), which handles an *evolving* graph where edges keep being added.

It maintains a set of groups with two operations:

- `find(x)`: which group does `x` belong to? (returns a representative "leader")
- `union(a, b)`: merge the groups of `a` and `b`.

Each group is stored as a tree: every element points to a parent, and the root is the leader. Two optimisations make it nearly O(1):

1. **Path compression**: during `find`, make every visited node point straight to the root.
2. **Union by size**: attach the smaller tree under the larger.

```python
class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}
        self.size = {x: 1 for x in items}
        self.groups = len(self.parent)

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:                  # path compression
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False                               # already in the same group
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra                           # attach the smaller tree under the larger
        self.size[ra] += self.size[rb]
        self.groups -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


uf = UnionFind(range(8))
for a, b in ((0, 1), (2, 3), (1, 3), (4, 5), (6, 6)):
    merged = uf.union(a, b)
    print(f"union({a},{b}) -> {'merged' if merged else 'already together'}; groups left: {uf.groups}")
print(uf.connected(0, 2), uf.connected(0, 4), uf.connected(7, 7))
```

```text
union(0,1) -> merged; groups left: 7
union(2,3) -> merged; groups left: 6
union(1,3) -> merged; groups left: 5
union(4,5) -> merged; groups left: 4
union(6,6) -> already together; groups left: 4
True False True
```

Because `union` reports whether two vertices were *already* connected, it detects **cycles** in an undirected graph: an edge whose endpoints are already in the same group closes a cycle.

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]       # path halving, a lighter form of compression
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


def has_cycle(n, edges):
    uf = UnionFind(n)
    for a, b in edges:
        if not uf.union(a, b):
            return True
    return False


print(has_cycle(4, [(0, 1), (1, 2), (2, 3)]))              # a path: no cycle
print(has_cycle(4, [(0, 1), (1, 2), (2, 0), (2, 3)]))      # 0-1-2-0 is a cycle
print(has_cycle(3, [(0, 1), (0, 1)]))                      # a repeated edge counts as a cycle here
```

```text
False
True
True
```

How much do those two optimisations matter? Count the parent-pointer hops needed to run many `find` operations on a chain-shaped worst case:

```python
def run(n, use_compression, use_union_by_size):
    parent = list(range(n))
    size = [1] * n
    hops = 0

    def find(x):
        nonlocal hops
        root = x
        while parent[root] != root:
            root = parent[root]
            hops += 1
        if use_compression:
            while parent[x] != root:
                parent[x], x = root, parent[x]
        return root

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb:
            return
        if use_union_by_size and size[ra] < size[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        size[ra] += size[rb]

    for i in range(n - 1):
        union(i + 1, i)                          # hang the old tree under each new element: a long chain without help
    for x in range(n):
        find(x)                                  # ask every element for its leader
    return hops


n = 3000
print(f"{'compression':<12} {'by size':<8} {'pointer hops':>13}")
for compression in (False, True):
    for by_size in (False, True):
        print(f"{str(compression):<12} {str(by_size):<8} {run(n, compression, by_size):>13}")
```

```text
compression  by size   pointer hops
False        False          4498500
False        True              5996
True         False             5997
True         True              5996
```

Without any optimisation the chain makes finds extremely expensive (4.5 million hops for just 3,000 items, which is n(n−1)/2). Either optimisation alone cuts that to about 6,000, roughly two hops per element, and together they make each operation almost constant time (technically O(α(n)), the inverse Ackermann function, which is below 5 for any input that can exist in the universe).

---

## 8. Minimum spanning tree with Kruskal (using Union-Find)

A **spanning tree** connects all vertices using V − 1 edges with no cycles. A **minimum** spanning tree (MST) does so with the lowest total weight: the cheapest way to cable up all offices, lay pipes to all villages, or connect all data centres.

**Kruskal's algorithm:** sort the edges by weight; go through them from cheapest to costliest; take an edge if it connects two different groups (Union-Find says so) and skip it if it would form a cycle.

```python
class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}
        self.size = {x: 1 for x in items}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True


def kruskal(vertices, weighted_edges):
    uf = UnionFind(vertices)
    chosen, total = [], 0
    for u, v, w in sorted(weighted_edges, key=lambda e: e[2]):
        if uf.union(u, v):
            chosen.append((u, v, w))
            total += w
    return chosen, total


offices = ["Chennai", "Bengaluru", "Hyderabad", "Mumbai", "Pune"]
links = [
    ("Chennai", "Bengaluru", 346), ("Chennai", "Hyderabad", 627), ("Bengaluru", "Hyderabad", 569),
    ("Bengaluru", "Mumbai", 984), ("Hyderabad", "Mumbai", 711), ("Mumbai", "Pune", 149),
    ("Hyderabad", "Pune", 560), ("Bengaluru", "Pune", 840),
]
tree, cost = kruskal(offices, links)
for u, v, w in tree:
    print(f"{u} - {v}: {w}")
print("total:", cost, "| edges used:", len(tree), "= V - 1 =", len(offices) - 1)
print("cost of all links:", sum(w for _, _, w in links))
```

```text
Mumbai - Pune: 149
Chennai - Bengaluru: 346
Hyderabad - Pune: 560
Bengaluru - Hyderabad: 569
total: 1624 | edges used: 4 = V - 1 = 4
cost of all links: 4786
```

Sorting dominates the cost: O(E log E). If the input graph is disconnected the result is a spanning *forest* with fewer than V − 1 edges.

---

## 9. Special kinds of graph

| Kind | Description | Example |
|------|-------------|---------|
| **Tree** | connected, no cycles, V − 1 edges | file system |
| **Forest** | several trees (a graph with no cycles) | disconnected org charts |
| **DAG** | directed, no directed cycles | build dependencies, course prerequisites, task plans |
| **Complete graph** | an edge between every pair; V(V−1)/2 edges | fully meshed network |
| **Bipartite** | vertices split into two sides; edges only go across | students ↔ courses, jobs ↔ workers |
| **Weighted** | numbers on edges | roads, costs, capacities |
| **Grid graph** | vertices on a lattice | maps, images, game boards |

A useful identity: a connected undirected graph is a tree **exactly when** E = V − 1.

```python
def is_tree(V, edges):
    if len(edges) != V - 1:
        return False
    parent = list(range(V))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra == rb:
            return False                       # a cycle
        parent[ra] = rb
    return True                                # V-1 edges and no cycle => connected too


print(is_tree(4, [(0, 1), (1, 2), (1, 3)]))                 # a tree
print(is_tree(4, [(0, 1), (1, 2), (2, 0)]))                 # a triangle plus an isolated vertex
print(is_tree(4, [(0, 1), (2, 3)]))                         # too few edges: disconnected
print(is_tree(1, []), is_tree(2, []))
```

```text
True
False
False
True False
```

---

## 10. Stress-testing graph code

For graphs, equivalence of representations is a rich test: whatever way we store the graph, we must get the same answers. We check the handshaking lemma, matrix symmetry, conversions, and Union-Find against a simple traversal:

```python
import random


def random_graph(rng, V):
    all_pairs = [(a, b) for a in range(V) for b in range(a + 1, V)]
    edges = rng.sample(all_pairs, rng.randint(0, len(all_pairs)))
    return edges


def to_adj_list(V, edges):
    adj = [[] for _ in range(V)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    return adj


def to_matrix(V, edges):
    m = [[0] * V for _ in range(V)]
    for a, b in edges:
        m[a][b] = m[b][a] = 1
    return m


def components_by_traversal(V, adj):
    seen, count = set(), 0
    for start in range(V):
        if start in seen:
            continue
        count += 1
        stack = [start]
        seen.add(start)
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
    return count


def components_by_union_find(V, edges):
    parent = list(range(V))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    groups = V
    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
            groups -= 1
    return groups


rng = random.Random(2024)
for case in range(1500):
    V = rng.randint(1, 9)
    edges = random_graph(rng, V)
    adj = to_adj_list(V, edges)
    matrix = to_matrix(V, edges)

    assert sum(len(n) for n in adj) == 2 * len(edges)                          # handshaking lemma
    assert all(matrix[a][b] == matrix[b][a] for a in range(V) for b in range(V))   # symmetric
    assert all(sum(matrix[v]) == len(adj[v]) for v in range(V))                # the two agree on degrees
    assert len(edges) <= V * (V - 1) // 2
    from_matrix = sorted((a, b) for a in range(V) for b in range(a + 1, V) if matrix[a][b])
    assert from_matrix == sorted(edges)                                       # round trip
    assert components_by_traversal(V, adj) == components_by_union_find(V, edges)
print("1500 random graphs: representations agree; union-find matches a traversal")
```

```text
1500 random graphs: representations agree; union-find matches a traversal
```

---

## 11. Choosing a representation

```text
Reading edges from a file, or sorting edges by weight (Kruskal)?   -> edge list
Need frequent "is there an edge u-v?" on a small or dense graph?    -> adjacency matrix (or dict of sets)
Traversing, large and sparse (nearly all real cases)?               -> adjacency list (dict of lists/sets)
Weights needed?                                                     -> dict of dicts, or list of (neighbour, weight)
Graph is implied by a rule (grid, puzzle, words)?                   -> a neighbours(v) function
Edges keep arriving and you only ask "connected?"                   -> Union-Find
```

Common mistakes:

- Forgetting to add **both directions** for an undirected edge (the handshaking check catches it).
- Forgetting **isolated vertices**: a vertex with no edges never appears if you build the graph only from edge pairs.
- Treating a **directed** graph as undirected, or vice versa.
- Using a matrix for a huge sparse graph (running out of memory).
- Using a list for neighbours and checking membership repeatedly (use a set or dict for O(1)).
- Mixing 0-based and 1-based vertex numbers when reading data.
- Mutating a graph while iterating over its adjacency.

---

## 12. Where this appears in the real world

- **Social networks and recommendations.** "People you may know" is friends-of-friends on a graph; influence, communities and fraud rings are found with graph algorithms.
- **Maps and logistics.** Intersections are vertices, roads are weighted edges; routing, delivery planning and flight networks are graph problems. Cabling and pipeline layouts use minimum spanning trees.
- **Dependencies and build systems.** Packages that depend on packages (`pip`), tasks that must run before other tasks (workflow engines, CI pipelines), and spreadsheet cell formulas referencing other cells are directed graphs; they must be **acyclic** to be runnable.
- **SAP landscapes.** Program includes, function-module calls, BOM (a *DAG*, since a component can be used in many assemblies, unlike a pure tree), workflow steps, table relationships (foreign keys) and the system landscape (which system talks to which) are graphs. Impact analysis ("what breaks if I change this table or include?") is a reverse-graph traversal: Section 4.1 and the next lesson.
- **The web.** Pages are vertices and links are directed edges; PageRank is an algorithm on this graph.
- **Knowledge graphs and agents.** Entities and relationships form a graph that retrieval-augmented systems query; a multi-agent workflow is a graph of agents and message flows; LangGraph-style frameworks literally model an agent as nodes and edges with conditional routing, and the graph must be checked for loops that never end.
- **Networks and infrastructure.** Routers, data centres, microservices and their calls (a service mesh) form graphs; failure analysis asks which components become unreachable.
- **TaskDesk (Phase 6).** Task dependencies ("task B can't start until A is done") form a DAG. Detecting a cycle there is a validation rule, and ordering the tasks is exactly the topological sort of the next lesson.

---

## ✅ Takeaways

- A **graph** has **vertices** and **edges**; edges may be **directed**, **weighted**; the structure may have **cycles** and can be **disconnected**. A tree is a connected graph with no cycles (E = V − 1).
- Costs are expressed in **V** and **E**. For undirected graphs the **degrees sum to 2E**; at most V(V−1)/2 edges exist.
- Three representations: **edge list** (compact, good for sorting edges), **adjacency matrix** (O(1) edge check, O(V²) memory, good for dense graphs), **adjacency list** (O(V + E) memory, fast neighbour iteration; the default for sparse graphs). Use a `dict` of dicts for weights.
- **Directed** graphs have separate in- and out-degree. Build the **transpose** (reversed edges) to ask "who depends on me?".
- Many graphs are **implicit**: neighbours are computed by a rule (grid, puzzle moves, one-letter word changes).
- **Union-Find** (path compression + union by size) maintains connected groups in near-constant time and detects cycles in undirected graphs.
- **Kruskal's MST**: sort edges by weight, take each edge that joins two different groups.
- Always check: both directions added? isolated vertices included? directed or not? 0- or 1-based?
- Test representations against each other (handshaking lemma, matrix symmetry, round-trip conversion).

---

## 🎯 Checkpoint D17

**Q1**

```python
# Q1
edges = [(0, 1), (1, 2), (2, 0), (2, 3)]
adj = {i: [] for i in range(4)}
for a, b in edges:
    adj[a].append(b)
    adj[b].append(a)
print(adj)
print({v: len(n) for v, n in adj.items()}, sum(len(n) for n in adj.values()))
```

**Q2**

```python
# Q2
deps = {"A": ["B", "C"], "B": ["C"], "C": [], "D": ["A"]}
indeg = {k: 0 for k in deps}
for k, vs in deps.items():
    for v in vs:
        indeg[v] += 1
print(indeg)
rev = {k: [] for k in deps}
for k, vs in deps.items():
    for v in vs:
        rev[v].append(k)
print(rev)
```

**Q3**

```python
# Q3
parent = list(range(6))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(a, b):
    ra, rb = find(a), find(b)
    if ra == rb:
        return False
    parent[ra] = rb
    return True

print([union(a, b) for a, b in ((0, 1), (1, 2), (0, 2), (3, 4), (2, 1))])
print(len({find(x) for x in range(6)}))
```

**Q4**

```python
# Q4
edges = [("a", "b", 4), ("b", "c", 1), ("a", "c", 2), ("c", "d", 7), ("b", "d", 5)]
parent = {v: v for v in "abcd"}

def find(x):
    while parent[x] != x:
        x = parent[x]
    return x

total = 0
used = []
for u, v, w in sorted(edges, key=lambda e: e[2]):
    ru, rv = find(u), find(v)
    if ru != rv:
        parent[ru] = rv
        total += w
        used.append((u, v))
print(used, total)
```

**Q5 — explain in words:** Why is an adjacency list usually preferred over an adjacency matrix for real-world graphs? When would the matrix be the better choice?

**Q6 — explain in words:** What is the difference between the in-degree and the out-degree of a vertex in a dependency graph, and what does each tell you for impact analysis?

**Q7 — explain in words:** How does Union-Find detect that adding an edge would create a cycle in an undirected graph? Why does the same trick not work directly for directed graphs?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{0: [1, 2], 1: [0, 2], 2: [1, 0, 3], 3: [2]}
{0: 2, 1: 2, 2: 3, 3: 1} 8
```

Each edge is recorded at both ends, so the neighbour lists are `0: [1, 2]`, `1: [0, 2]`, `2: [1, 0, 3]`, `3: [2]`. The degrees are 2, 2, 3, 1, which add up to 8 = 2 × 4 edges (the handshaking lemma).

**Q2**

```text
{'A': 1, 'B': 1, 'C': 2, 'D': 0}
{'A': ['D'], 'B': ['A'], 'C': ['A', 'B'], 'D': []}
```

In-degree counts how many modules depend on each one: `B` is needed by `A`, `C` by both `A` and `B`, `A` by `D`, and nobody needs `D`. The reversed graph answers "who depends on me?": `C` is used by `A` and `B`.

**Q3**

```text
[True, True, False, True, False]
3
```

The first two unions merge (True, True); `union(0, 2)` finds 0 and 2 already in the same group (False), `union(3, 4)` merges (True), and `union(2, 1)` is again redundant (False). The six elements end in 3 groups: `{0,1,2}`, `{3,4}`, `{5}`.

**Q4**

```text
[('b', 'c'), ('a', 'c'), ('b', 'd')] 8
```

Kruskal sorts the edges by weight (1, 2, 4, 5, 7): it takes `b–c` (1), `a–c` (2), skips `a–b` (4) because `a` and `b` are already connected through `c`, takes `b–d` (5), and skips `c–d` (7). Total 8 with three edges for four vertices.

**Q5**

Real graphs are sparse: each vertex is connected to a tiny fraction of the others. An adjacency list uses memory proportional to V + E and lets you walk a vertex's neighbours in time proportional to its degree, while a matrix always needs V² cells (wasted on zeros) and O(V) work to scan a row. The matrix is better when the graph is **dense** (E close to V²), when the graph is small, or when the dominant operation is "is there an edge between these two particular vertices?", which is O(1) in a matrix. It also suits algorithms that treat the whole graph as a table, like Floyd–Warshall all-pairs shortest paths.

**Q6**

The out-degree of a vertex counts what it depends on (its direct requirements); the in-degree counts who depends on it (its direct users). For impact analysis, in-degree tells you the blast radius: a module with high in-degree (like `utils`) affects many others if it changes or fails, and finding everything affected means following the edges *backwards*. Out-degree tells you the exposure: how many things can break this module. A vertex with in-degree 0 is a top-level entry point; a vertex with out-degree 0 is a leaf with no requirements.

**Q7**

Union-Find keeps the vertices grouped by which are already connected. When we process an edge `u–v`, `find(u)` and `find(v)` give the group leaders. If they are the same, `u` and `v` are already joined by some path, so adding the edge would create a second path between them, i.e. a cycle. If they differ, the edge merges two groups. The trick fails for directed graphs because direction matters: `u` and `v` being in one group means only that they are connected ignoring direction. An edge from `u` to `v` closes a directed cycle only if `v` can already reach `u` following arrows. For directed graphs we use depth-first search with a "currently on the path" marker, or topological sorting, which the next lesson covers.

</details>

**Next: Lesson D18 — BFS and DFS. The two fundamental ways of exploring a graph: breadth-first (shortest paths in unweighted graphs, levels) and depth-first (paths, cycles, components, topological order), plus Dijkstra's algorithm for weighted shortest paths.**

---

# Lesson D18 — BFS and DFS

A graph stored in memory is just data. The interesting questions come from **exploring** it: Can I get from A to B? What is the shortest route? Which things are affected if this one fails? Is there a loop? In what order should these dependent tasks run? Almost all of those questions are answered by one of two traversal strategies: **breadth-first search (BFS)** and **depth-first search (DFS)**. They are the same algorithm with one difference: the data structure that holds the places still to visit.

> **Analogy: exploring a building with many rooms.**
> *BFS* is like sending out a team that checks every room one door away, then every room two doors away, then three, in widening rings. The first time the team reaches the exit, it did so by the fewest doors. *DFS* is like one explorer who always takes the first unexplored door, keeps going until a dead end, then backs up to the last junction and tries the next door. It dives deep, and it's good at answering "is there a path?" and "what lies down this branch?" but not at finding the shortest one.

---

## 1. The one skeleton behind both

```text
frontier = [start]            # places we know about but haven't processed
visited  = {start}            # places we've already put in the frontier (never add twice!)
while frontier:
    node = take one from the frontier
    process(node)
    for each neighbour of node:
        if neighbour not in visited:
            visited.add(neighbour)
            put neighbour in the frontier
```

- If "take one" means **take the oldest** (a **queue**, first in first out, Lesson D9) → **BFS**.
- If "take one" means **take the newest** (a **stack**, last in first out, Lesson D8) → **DFS**.

The `visited` set is what stops the algorithm from walking in circles forever on a graph with cycles. (Trees don't have cycles, which is why the tree traversals of Lesson D14 needed no visited set.)

We will use this small graph throughout:

```text
        A --- B --- E
        |     |     |
        C --- D --- F       G --- H        (G-H is a separate component)
```

```python
graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "D"],
    "D": ["B", "C", "F"],
    "E": ["B", "F"],
    "F": ["D", "E"],
    "G": ["H"],
    "H": ["G"],
}
print(len(graph), "vertices;", sum(len(v) for v in graph.values()) // 2, "edges")
```

```text
8 vertices; 8 edges
```

---

## 2. Breadth-first search

### 2.1 The basic traversal

```python
from collections import deque

graph = {
    "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "D"], "D": ["B", "C", "F"],
    "E": ["B", "F"], "F": ["D", "E"], "G": ["H"], "H": ["G"],
}


def bfs_order(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()                 # the OLDEST waiting node
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)         # mark when ADDING to the queue, not when removing
                queue.append(neighbour)
    return order


print(bfs_order(graph, "A"))
print(bfs_order(graph, "G"))
```

```text
['A', 'B', 'C', 'D', 'E', 'F']
['G', 'H']
```

From `A`: first `A`, then its neighbours `B`, `C`, then *their* new neighbours `D`, `E`, then `F`. The vertices `G` and `H` are never reached because they aren't connected to `A`.

**Why mark vertices visited when they are added to the queue, not when they are removed?** If you wait until removal, the same vertex can be added several times by different neighbours before its turn comes. The result is still correct but wastes memory and time (and on big graphs can blow up). Marking at insertion guarantees each vertex enters the queue **at most once**.

### 2.2 Distances: the shortest path in an unweighted graph

Because BFS explores in rings, the first time it reaches a vertex is by a path with the fewest edges. Record the distance when you discover a vertex, and the `parent` to rebuild the path:

```python
from collections import deque

graph = {
    "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "D"], "D": ["B", "C", "F"],
    "E": ["B", "F"], "F": ["D", "E"], "G": ["H"], "H": ["G"],
}


def bfs_distances(graph, start):
    distance = {start: 0}
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph[node]:
            if neighbour not in distance:               # `distance` doubles as the visited set
                distance[neighbour] = distance[node] + 1
                parent[neighbour] = node
                queue.append(neighbour)
    return distance, parent


def path_to(parent, target):
    if target not in parent:
        return None                                      # unreachable
    path = []
    while target is not None:
        path.append(target)
        target = parent[target]
    return path[::-1]


distance, parent = bfs_distances(graph, "A")
print(distance)
print(path_to(parent, "F"))
print(path_to(parent, "G"))
```

```text
{'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2, 'F': 3}
['A', 'B', 'D', 'F']
None
```

`F` is 3 steps from `A` (via `B` then `E`, or `B` then `D`: equally short; BFS reports the one it met first). `G` is unreachable, so it never appears in `distance`.

### Take a moment and predict it

What does BFS from `E` give for the distance to every vertex, and what is the `parent` chain from `A` back to `E`?

```python
from collections import deque

graph = {
    "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "D"], "D": ["B", "C", "F"],
    "E": ["B", "F"], "F": ["D", "E"],
}

distance = {"E": 0}
parent = {"E": None}
queue = deque(["E"])
while queue:
    node = queue.popleft()
    for neighbour in graph[node]:
        if neighbour not in distance:
            distance[neighbour] = distance[node] + 1
            parent[neighbour] = node
            queue.append(neighbour)

print(distance)
node, chain = "A", []
while node is not None:
    chain.append(node)
    node = parent[node]
print(" -> ".join(chain))
```

Take a moment and predict it.

```text
{'E': 0, 'B': 1, 'F': 1, 'A': 2, 'D': 2, 'C': 3}
A -> B -> E
```

`E`'s neighbours `B` and `F` are at distance 1; their new neighbours `A`, `D` at 2; and `C` at 3 (through `A` or `D`). The `parent` links lead from `A` to `B` to `E`.

### 2.3 What BFS costs

Each vertex enters the queue once, and each edge is examined once from each end: **O(V + E)** time, O(V) memory. We can count this exactly:

```python
from collections import deque
import random


def bfs_count(graph, start):
    visited = {start}
    queue = deque([start])
    vertex_visits = edge_checks = 0
    while queue:
        node = queue.popleft()
        vertex_visits += 1
        for neighbour in graph[node]:
            edge_checks += 1
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return vertex_visits, edge_checks


def random_connected_graph(n, extra_edges, rng):
    adj = {i: set() for i in range(n)}
    for i in range(1, n):                                # a random tree guarantees connectivity
        j = rng.randrange(i)
        adj[i].add(j)
        adj[j].add(i)
    for _ in range(extra_edges):
        a, b = rng.randrange(n), rng.randrange(n)
        if a != b:
            adj[a].add(b)
            adj[b].add(a)
    return {k: list(v) for k, v in adj.items()}


rng = random.Random(1)
print(f"{'V':>7} {'E':>7} {'vertex visits':>14} {'edge checks':>12} {'2E':>8}")
for n, extra in ((100, 100), (1000, 2000), (10000, 20000)):
    g = random_connected_graph(n, extra, rng)
    E = sum(len(v) for v in g.values()) // 2
    visits, checks = bfs_count(g, 0)
    print(f"{n:>7} {E:>7} {visits:>14} {checks:>12} {2 * E:>8}")
```

```text
      V       E  vertex visits  edge checks       2E
    100     193            100          386      386
   1000    2992           1000         5984     5984
  10000   29989          10000        59978    59978
```

Vertex visits equal V and edge checks equal 2E exactly: BFS touches everything reachable once, nothing more.

### 2.4 BFS levels

To process the graph **layer by layer** (like the tree level-order of Lesson D14), take the queue's length at the start of each round:

```python
from collections import deque

graph = {
    "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "D"], "D": ["B", "C", "F"],
    "E": ["B", "F"], "F": ["D", "E"],
}


def bfs_levels(graph, start):
    visited = {start}
    level = [start]
    levels = []
    while level:
        levels.append(level)
        next_level = []
        for node in level:
            for neighbour in graph[node]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    next_level.append(neighbour)
        level = next_level
    return levels


for depth, nodes in enumerate(bfs_levels(graph, "A")):
    print(f"distance {depth}: {nodes}")
```

```text
distance 0: ['A']
distance 1: ['B', 'C']
distance 2: ['D', 'E']
distance 3: ['F']
```

This answers "everyone within k steps" (friends of friends, services within 2 hops) by taking the first k+1 levels.

### 2.5 BFS on a grid: the shortest path through a maze

A grid is an implicit graph (Lesson D17): the neighbours are the four adjacent cells. BFS finds the fewest steps, and parents let us **draw the route**:

```python
from collections import deque

maze = [
    "S.#.....",
    ".##.###.",
    "....#...",
    ".####.#.",
    "......#E",
]


def solve_maze(maze):
    rows, cols = len(maze), len(maze[0])
    start = end = None
    for r in range(rows):
        for c in range(cols):
            if maze[r][c] == "S":
                start = (r, c)
            elif maze[r][c] == "E":
                end = (r, c)
    parent = {start: None}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        if (r, c) == end:
            break
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] != "#" and (nr, nc) not in parent:
                parent[(nr, nc)] = (r, c)
                queue.append((nr, nc))
    if end not in parent:
        return None
    path, cell = [], end
    while cell is not None:
        path.append(cell)
        cell = parent[cell]
    return path[::-1]


path = solve_maze(maze)
print("steps:", len(path) - 1)
drawing = [list(row) for row in maze]
for r, c in path[1:-1]:
    drawing[r][c] = "*"
print("\n".join("".join(row) for row in drawing))
print(solve_maze(["S#E"]))
```

```text
steps: 15
S.#.....
*##.###.
*...#***
*####*#*
******#E
None
```

### 2.6 Multi-source BFS

Start BFS from **several** vertices at once (put them all in the queue at distance 0). The distance to each vertex then becomes "the distance to the *nearest* source". *For every cell, find the distance to the nearest 0:*

```python
from collections import deque


def nearest_zero(matrix):
    rows, cols = len(matrix), len(matrix[0])
    distance = [[-1] * cols for _ in range(rows)]
    queue = deque()
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == 0:
                distance[r][c] = 0
                queue.append((r, c))                  # every zero is a source
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and distance[nr][nc] == -1:
                distance[nr][nc] = distance[r][c] + 1
                queue.append((nr, nc))
    return distance


for row in nearest_zero([[0, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 0]]):
    print(row)
```

```text
[0, 1, 2, 2]
[1, 2, 2, 1]
[2, 2, 1, 0]
```

One BFS from all sources costs O(cells). Running a separate BFS from every cell would cost O(cells²).

### 2.7 Word ladder

*Change one letter at a time, each step giving a valid word, to get from "hit" to "cog". What is the fewest steps?* The implicit word graph of Lesson D17, solved by BFS:

```python
from collections import defaultdict, deque


def ladder_length(begin, end, words):
    words = set(words)
    if end not in words:
        return 0
    buckets = defaultdict(list)
    for w in words | {begin}:
        for i in range(len(w)):
            buckets[w[:i] + "*" + w[i + 1:]].append(w)
    queue = deque([(begin, 1)])
    visited = {begin}
    while queue:
        word, steps = queue.popleft()
        if word == end:
            return steps
        for i in range(len(word)):
            for neighbour in buckets[word[:i] + "*" + word[i + 1:]]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append((neighbour, steps + 1))
    return 0


words = ["hot", "dot", "dog", "lot", "log", "cog"]
print(ladder_length("hit", "cog", words))             # hit -> hot -> dot -> dog -> cog (5 words)
print(ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log"]))   # "cog" not allowed
```

```text
5
0
```

### 2.8 Is the graph two-colourable? (bipartite check)

*Can the vertices be split into two groups such that every edge joins the two groups?* BFS colours the start red, its neighbours blue, their neighbours red, … and a conflict means an edge joins two vertices of the same colour (an odd cycle exists):

```python
from collections import deque


def is_bipartite(graph):
    colour = {}
    for start in graph:
        if start in colour:
            continue
        colour[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for neighbour in graph[node]:
                if neighbour not in colour:
                    colour[neighbour] = 1 - colour[node]
                    queue.append(neighbour)
                elif colour[neighbour] == colour[node]:
                    return False, None
    return True, colour


square = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}                  # a 4-cycle: even, fine
triangle = {0: [1, 2], 1: [0, 2], 2: [0, 1]}                           # an odd cycle: impossible
print(is_bipartite(square))
print(is_bipartite(triangle))

# A real use: can the students be split into two exam rooms so that no pair of known friends share a room?
friends = {"Asha": ["Ben"], "Ben": ["Asha", "Chen"], "Chen": ["Ben", "Dev"], "Dev": ["Chen"]}
ok, rooms = is_bipartite(friends)
print(ok, {name: "room " + "AB"[c] for name, c in rooms.items()})
```

```text
(True, {0: 0, 1: 1, 3: 1, 2: 0})
(False, None)
True {'Asha': 'room A', 'Ben': 'room B', 'Chen': 'room A', 'Dev': 'room B'}
```

---

## 3. Depth-first search

### 3.1 Recursive DFS

Visit a vertex, then immediately dive into the first unvisited neighbour, and so on. When there are no new neighbours, return to the previous vertex (the recursion unwinds) and try its next neighbour:

```python
graph = {
    "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "D"], "D": ["B", "C", "F"],
    "E": ["B", "F"], "F": ["D", "E"], "G": ["H"], "H": ["G"],
}


def dfs_order(graph, start):
    visited = set()
    order = []

    def visit(node):
        visited.add(node)
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visit(neighbour)

    visit(start)
    return order


print(dfs_order(graph, "A"))
print(dfs_order(graph, "G"))
```

```text
['A', 'B', 'D', 'C', 'F', 'E']
['G', 'H']
```

Compare with BFS from `A` (`A B C D E F`): DFS goes `A → B → D → C`, hits a dead end (C's other neighbours are visited), backs up to `D`, goes on to `F → E`. It followed one deep branch before trying the alternatives.

### 3.2 Iterative DFS (explicit stack)

The call stack can overflow on a deep graph (a million-vertex chain). With an explicit stack (Lesson D8) the code is the BFS code with the queue swapped for a stack:

```python
graph = {
    "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "D"], "D": ["B", "C", "F"],
    "E": ["B", "F"], "F": ["D", "E"], "G": ["H"], "H": ["G"],
}


def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    order = []
    while stack:
        node = stack.pop()                         # the NEWEST waiting node
        if node in visited:
            continue
        visited.add(node)                          # mark when REMOVING (a node may be pushed several times)
        order.append(node)
        for neighbour in reversed(graph[node]):    # reversed so the first neighbour is popped first
            if neighbour not in visited:
                stack.append(neighbour)
    return order


print(dfs_iterative(graph, "A"))
```

```text
['A', 'B', 'D', 'C', 'F', 'E']
```

Notice the subtle difference from BFS: here a vertex is marked visited when it is **popped**, because the same vertex may sit in the stack several times (pushed by different neighbours). The `reversed(...)` makes the order match the recursive version.

### 3.3 Reachability and path finding

*Is there any path from `u` to `v`? What is one such path?* DFS answers by remembering the path so far:

```python
graph = {
    "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "D"], "D": ["B", "C", "F"],
    "E": ["B", "F"], "F": ["D", "E"], "G": ["H"], "H": ["G"],
}


def find_path(graph, start, goal):
    visited = set()

    def visit(node, path):
        if node == goal:
            return path
        visited.add(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                found = visit(neighbour, path + [neighbour])
                if found:
                    return found
        return None

    return visit(start, [start])


print(find_path(graph, "A", "F"))                   # a path, but not necessarily the shortest
print(find_path(graph, "A", "G"))
```

```text
['A', 'B', 'D', 'F']
None
```

DFS found `A → B → D → F` here, but in general its first path can be long and winding, while BFS always returns a shortest one.

### 3.4 Connected components

Run a traversal from each vertex not yet visited; each run discovers one whole component:

```python
graph = {
    "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "D"], "D": ["B", "C", "F"],
    "E": ["B", "F"], "F": ["D", "E"], "G": ["H"], "H": ["G"], "I": [],
}


def components(graph):
    seen = set()
    result = []
    for start in graph:
        if start in seen:
            continue
        group, stack = [], [start]
        seen.add(start)
        while stack:
            node = stack.pop()
            group.append(node)
            for neighbour in graph[node]:
                if neighbour not in seen:
                    seen.add(neighbour)
                    stack.append(neighbour)
        result.append(sorted(group))
    return result


print(components(graph))
```

```text
[['A', 'B', 'C', 'D', 'E', 'F'], ['G', 'H'], ['I']]
```

### 3.5 Flood fill and counting islands

On a grid, "connected regions of land" are components of the implicit grid graph. *Count the islands (groups of `1`s connected up/down/left/right):*

```python
def count_islands(grid):
    rows, cols = len(grid), len(grid[0]) if grid else 0
    seen = set()
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                islands += 1
                stack = [(r, c)]
                seen.add((r, c))
                while stack:                              # flood fill this island
                    cr, cc = stack.pop()
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1" and (nr, nc) not in seen:
                            seen.add((nr, nc))
                            stack.append((nr, nc))
    return islands


grid = [
    "11000",
    "11000",
    "00100",
    "00011",
]
print(count_islands(grid), count_islands(["000"]), count_islands(["111", "111"]), count_islands([]))
```

```text
3 0 1 0
```

The same code is the "paint bucket" tool in a drawing program, and counts clusters in an image.

### 3.6 Detecting cycles

**Undirected graph:** a cycle exists if DFS meets a visited vertex that is *not the one we came from* (the parent):

```python
def has_cycle_undirected(graph):
    visited = set()

    def visit(node, parent):
        visited.add(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                if visit(neighbour, node):
                    return True
            elif neighbour != parent:                  # an already visited vertex that isn't where we came from
                return True
        return False

    return any(visit(v, None) for v in graph if v not in visited)


path = {0: [1], 1: [0, 2], 2: [1]}
triangle = {0: [1, 2], 1: [0, 2], 2: [0, 1]}
print(has_cycle_undirected(path), has_cycle_undirected(triangle), has_cycle_undirected({}))
```

```text
False True False
```

**Directed graph:** here "visited" isn't enough, because reaching an already-visited vertex via a different branch (a diamond) is perfectly fine. A cycle exists only if we reach a vertex that is **still on the current path** (an ancestor). The standard three-colour scheme: *white* = unvisited, *grey* = on the current path, *black* = finished.

```python
def has_cycle_directed(graph):
    WHITE, GREY, BLACK = 0, 1, 2
    colour = {v: WHITE for v in graph}

    def visit(node):
        colour[node] = GREY                            # entering: we are on the current path
        for neighbour in graph[node]:
            if colour[neighbour] == GREY:
                return True                            # back edge: an ancestor => a cycle
            if colour[neighbour] == WHITE and visit(neighbour):
                return True
        colour[node] = BLACK                           # leaving: fully explored
        return False

    return any(colour[v] == WHITE and visit(v) for v in graph)


diamond = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}          # two paths to D: NOT a cycle
loop = {"A": ["B"], "B": ["C"], "C": ["A"]}
self_loop = {"A": ["A"]}
print(has_cycle_directed(diamond), has_cycle_directed(loop), has_cycle_directed(self_loop), has_cycle_directed({}))
```

```text
False True True False
```

The diamond is the trap: a naive "have I seen this vertex before?" test would wrongly flag it. Only a vertex that is *grey* (still being explored) closes a loop.

---

## 4. Topological sort: ordering a DAG

Given tasks with dependencies ("A must finish before B"), a **topological order** lists every task after all of its prerequisites. It exists exactly when the graph has **no directed cycle** (it is a DAG). It is how build tools, package managers, spreadsheets and course planners decide what to do first.

### 4.1 Kahn's algorithm (BFS style)

Repeatedly take a vertex with **in-degree 0** (nothing left that it needs), output it, and remove its outgoing edges (lowering its neighbours' in-degrees):

```python
from collections import deque


def topological_sort(graph):
    # graph[u] lists the tasks that must come AFTER u
    in_degree = {v: 0 for v in graph}
    for u in graph:
        for v in graph[u]:
            in_degree[v] += 1
    ready = deque(v for v in graph if in_degree[v] == 0)
    order = []
    while ready:
        u = ready.popleft()
        order.append(u)
        for v in graph[u]:
            in_degree[v] -= 1
            if in_degree[v] == 0:
                ready.append(v)
    if len(order) != len(graph):
        return None                                    # some vertices never became ready: a cycle exists
    return order


build = {
    "compile": ["test", "package"],
    "fetch deps": ["compile"],
    "test": ["deploy"],
    "package": ["deploy"],
    "deploy": [],
    "lint": ["test"],
}
print(topological_sort(build))
print(topological_sort({"a": ["b"], "b": ["c"], "c": ["a"]}))
print(topological_sort({}), topological_sort({"solo": []}))
```

```text
['fetch deps', 'lint', 'compile', 'test', 'package', 'deploy']
None
[] ['solo']
```

If any vertices are left over, they are on (or behind) a cycle. So the same algorithm is also a **cycle detector** and tells you *how many* tasks are blocked.

### 4.2 DFS style

Do a DFS; when a vertex is *finished* (all its descendants done), add it to a list. Reverse the list:

```python
def topological_sort_dfs(graph):
    WHITE, GREY, BLACK = 0, 1, 2
    colour = {v: WHITE for v in graph}
    finished = []

    def visit(u):
        colour[u] = GREY
        for v in graph[u]:
            if colour[v] == GREY:
                raise ValueError(f"cycle detected through {u!r} -> {v!r}")
            if colour[v] == WHITE:
                visit(v)
        colour[u] = BLACK
        finished.append(u)                             # u is done after everything it points to

    for u in graph:
        if colour[u] == WHITE:
            visit(u)
    return finished[::-1]


build = {
    "compile": ["test", "package"],
    "fetch deps": ["compile"],
    "test": ["deploy"],
    "package": ["deploy"],
    "deploy": [],
    "lint": ["test"],
}
print(topological_sort_dfs(build))
try:
    topological_sort_dfs({"a": ["b"], "b": ["c"], "c": ["a"]})
except ValueError as error:
    print("ValueError:", error)
```

```text
['lint', 'fetch deps', 'compile', 'package', 'test', 'deploy']
ValueError: cycle detected through 'c' -> 'a'
```

Both give a valid order (there are usually many valid orders; the two algorithms may pick different ones). Python even includes this in the standard library:

```python
from graphlib import TopologicalSorter, CycleError

# graphlib wants "node: its prerequisites" (the opposite direction)
prerequisites = {
    "compile": {"fetch deps"},
    "test": {"compile", "lint"},
    "package": {"compile"},
    "deploy": {"test", "package"},
}
ts = TopologicalSorter(prerequisites)
print(list(ts.static_order()))

try:
    list(TopologicalSorter({"a": {"b"}, "b": {"a"}}).static_order())
except CycleError as error:
    print("CycleError:", error.args[0])
```

```text
['fetch deps', 'lint', 'compile', 'test', 'package', 'deploy']
CycleError: nodes are in a cycle
```

`TopologicalSorter` can also release tasks in "waves" for parallel execution (`prepare()`, `get_ready()`, `done()`), which is how you would schedule independent jobs concurrently.

### 4.3 Parallel waves: the longest dependency chain

Kahn's algorithm, processing one **level** at a time, gives the groups of tasks that can run in parallel. The number of waves is the length of the longest chain, i.e. the minimum time with unlimited workers:

```python
def parallel_waves(graph):
    in_degree = {v: 0 for v in graph}
    for u in graph:
        for v in graph[u]:
            in_degree[v] += 1
    wave = [v for v in graph if in_degree[v] == 0]
    waves = []
    while wave:
        waves.append(sorted(wave))
        next_wave = []
        for u in wave:
            for v in graph[u]:
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    next_wave.append(v)
        wave = next_wave
    return waves


build = {
    "compile": ["test", "package"],
    "fetch deps": ["compile"],
    "test": ["deploy"],
    "package": ["deploy"],
    "deploy": [],
    "lint": ["test"],
}
for i, wave in enumerate(parallel_waves(build), start=1):
    print(f"step {i}: {wave}")
```

```text
step 1: ['fetch deps', 'lint']
step 2: ['compile']
step 3: ['package', 'test']
step 4: ['deploy']
```

Six tasks, but only four steps: `fetch deps` and `lint` can run together, then `compile`, then `test` and `package` together, then `deploy`.

---

## 5. Choosing BFS or DFS

| Question | BFS | DFS |
|----------|-----|-----|
| Shortest path (fewest edges) | **yes** | no |
| Is there a path / reachable? | yes | yes |
| Connected components, flood fill | yes | yes |
| Cycle detection | possible | **natural** (three colours / parent) |
| Topological order | Kahn's algorithm | finish-time order |
| Explore everything within k steps | **yes** (levels) | awkward |
| Memory | the widest level (can be large) | the deepest path |
| Implementation | queue | stack / recursion |

Space differs a lot with shape. On a wide, shallow graph BFS holds a huge frontier; on a long, thin one DFS holds a deep stack. We can measure the **peak frontier size** on a complete binary tree of 2²⁰ − 1 nodes and on a chain:

```python
from collections import deque


def peak_frontier(graph, start, use_queue):
    visited = {start}
    frontier = deque([start])
    peak = 1
    while frontier:
        node = frontier.popleft() if use_queue else frontier.pop()
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                frontier.append(neighbour)
        peak = max(peak, len(frontier))
    return peak


def binary_tree_graph(levels):
    n = 2 ** levels - 1
    return {i: [c for c in (2 * i + 1, 2 * i + 2) if c < n] for i in range(n)}


def chain_graph(n):
    return {i: [i + 1] if i + 1 < n else [] for i in range(n)}


tree = binary_tree_graph(15)                   # 32767 nodes
chain = chain_graph(32767)
print(f"{'shape':<26} {'BFS peak frontier':>18} {'DFS peak frontier':>18}")
print(f"{'complete binary tree':<26} {peak_frontier(tree, 0, True):>18} {peak_frontier(tree, 0, False):>18}")
print(f"{'chain':<26} {peak_frontier(chain, 0, True):>18} {peak_frontier(chain, 0, False):>18}")
```

```text
shape                       BFS peak frontier  DFS peak frontier
complete binary tree                    16384                 15
chain                                       1                  1
```

On the bushy tree BFS must hold a whole level (about half of all nodes) while DFS holds only a path-width (~15). On the chain both hold 1 item at a time. Choose accordingly if memory is tight.

---

## 6. Weighted shortest paths: Dijkstra's algorithm

BFS finds fewest **edges**. When edges have **weights** (distance, cost, time), the fewest-edge path is not necessarily the cheapest. **Dijkstra's algorithm** is BFS with a **priority queue** (Lesson D16) in place of the plain queue: always expand the vertex that currently has the smallest known total distance.

```text
dist[start] = 0
heap = [(0, start)]
while heap:
    d, u = pop the smallest
    if d is stale (a better distance to u is already known): skip
    for each neighbour v with edge weight w:
        if d + w < dist[v]:  dist[v] = d + w;  parent[v] = u;  push (d + w, v)
```

```python
import heapq


def dijkstra(graph, start):
    # graph[u] = {v: weight}; weights must be non-negative
    dist = {start: 0}
    parent = {start: None}
    heap = [(0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist.get(u, float("inf")):
            continue                                   # a stale heap entry: we already found a better way
        for v, w in graph[u].items():
            candidate = d + w
            if candidate < dist.get(v, float("inf")):
                dist[v] = candidate
                parent[v] = u
                heapq.heappush(heap, (candidate, v))
    return dist, parent


def path_to(parent, target):
    if target not in parent:
        return None
    path = []
    while target is not None:
        path.append(target)
        target = parent[target]
    return path[::-1]


roads = {
    "Chennai": {"Bengaluru": 346, "Hyderabad": 627},
    "Bengaluru": {"Chennai": 346, "Hyderabad": 569, "Mumbai": 984},
    "Hyderabad": {"Chennai": 627, "Bengaluru": 569, "Mumbai": 711, "Pune": 560},
    "Mumbai": {"Bengaluru": 984, "Hyderabad": 711, "Pune": 149},
    "Pune": {"Hyderabad": 560, "Mumbai": 149},
    "Island": {},
}
dist, parent = dijkstra(roads, "Chennai")
print(dist)
print(" -> ".join(path_to(parent, "Mumbai")), "=", dist["Mumbai"], "km")
print(path_to(parent, "Island"))
```

```text
{'Chennai': 0, 'Bengaluru': 346, 'Hyderabad': 627, 'Mumbai': 1330, 'Pune': 1187}
Chennai -> Bengaluru -> Mumbai = 1330 km
None
```

Why does it work? When the smallest-distance vertex `u` is taken from the heap, no later path can improve its distance, since every other route to it must first pass through vertices with distance at least `d`, and weights are non-negative. So each vertex is settled once, in increasing distance order. The cost is **O((V + E) log V)**.

> **Dijkstra requires non-negative weights.** A negative edge could make a later, longer-looking path cheaper, which breaks the settle-once logic. For graphs with negative weights use the **Bellman–Ford** algorithm (relax every edge V − 1 times, O(V·E)), which also detects negative cycles.

Fewest edges versus cheapest, side by side:

```python
import heapq
from collections import deque

graph = {
    "A": {"B": 1, "C": 10},
    "B": {"C": 1, "D": 10},
    "C": {"D": 1},
    "D": {},
}


def bfs_path(graph, start, goal):
    parent = {start: None}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in parent:
                parent[v] = u
                queue.append(v)
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]


def dijkstra_path(graph, start, goal):
    dist, parent, heap = {start: 0}, {start: None}, [(0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph[u].items():
            if d + w < dist.get(v, float("inf")):
                dist[v], parent[v] = d + w, u
                heapq.heappush(heap, (d + w, v))
    path, node = [], goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1], dist[goal]


print("fewest edges :", bfs_path(graph, "A", "D"))
print("cheapest     :", dijkstra_path(graph, "A", "D"))
```

```text
fewest edges : ['A', 'B', 'D']
cheapest     : (['A', 'B', 'C', 'D'], 3)
```

BFS goes `A → B → D` (2 edges, cost 11); Dijkstra goes `A → B → C → D` (3 edges but cost only 3).

A weighted comparison also shows what a wrong algorithm gives when weights are negative:

```python
import heapq


def dijkstra_settle_once(graph, start):
    # the textbook rule: once a vertex is taken from the heap, its distance is FINAL
    dist, heap, settled = {start: 0}, [(0, start)], set()
    while heap:
        d, u = heapq.heappop(heap)
        if u in settled:
            continue
        settled.add(u)
        for v, w in graph[u].items():
            if v not in settled and d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                heapq.heappush(heap, (d + w, v))
    return dist


def bellman_ford(graph, start):
    dist = {v: float("inf") for v in graph}
    dist[start] = 0
    for _ in range(len(graph) - 1):
        for u in graph:
            for v, w in graph[u].items():
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
    return dist


negative = {"S": {"A": 4, "B": 5}, "A": {"C": 1}, "B": {"A": -3}, "C": {}}
print("Dijkstra    :", dijkstra_settle_once(negative, "S"))
print("Bellman-Ford:", bellman_ford(negative, "S"))
```

```text
Dijkstra    : {'S': 0, 'A': 4, 'B': 5, 'C': 5}
Bellman-Ford: {'S': 0, 'A': 2, 'B': 5, 'C': 3}
```

With the negative edge `B → A` (−3), the true cheapest way to `A` is `S → B → A` for 2, but Dijkstra had already settled `A` at 4 (and so `C` at 5 instead of 3). Bellman–Ford repeats relaxations and gets it right.

(The compact `d > dist[u]` version used earlier never marks anything final, so on this tiny graph it would happen to re-relax `A` and recover. But it can then re-process vertices many times, and its running time on graphs with negative edges is no longer bounded by O((V + E) log V). The guarantee only holds when weights are non-negative.)

---

## 7. Stress-testing graph algorithms

The cleanest oracle for shortest paths is the Floyd–Warshall algorithm (three nested loops: try every vertex as a stop-over): trivially simple and therefore easy to trust. We also check topological orders by their *definition*:

```python
import heapq
import random
from collections import deque


def random_digraph(rng, V, p, max_w=9):
    return {u: {v: rng.randint(1, max_w) for v in range(V) if v != u and rng.random() < p} for u in range(V)}


def floyd_warshall(graph, weighted):
    V = len(graph)
    INF = float("inf")
    d = [[0 if i == j else INF for j in range(V)] for i in range(V)]
    for u in graph:
        for v, w in graph[u].items():
            d[u][v] = min(d[u][v], w if weighted else 1)
    for k in range(V):
        for i in range(V):
            for j in range(V):
                if d[i][k] + d[k][j] < d[i][j]:
                    d[i][j] = d[i][k] + d[k][j]
    return d


def bfs_dist(graph, s):
    dist, queue = {s: 0}, deque([s])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def dijkstra_dist(graph, s):
    dist, heap = {s: 0}, [(0, s)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph[u].items():
            if d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                heapq.heappush(heap, (d + w, v))
    return dist


def kahn(graph):
    indeg = {v: 0 for v in graph}
    for u in graph:
        for v in graph[u]:
            indeg[v] += 1
    ready, order = deque(v for v in graph if indeg[v] == 0), []
    while ready:
        u = ready.popleft()
        order.append(u)
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                ready.append(v)
    return order if len(order) == len(graph) else None


def has_cycle(graph):
    colour = {v: 0 for v in graph}

    def visit(u):
        colour[u] = 1
        for v in graph[u]:
            if colour[v] == 1 or (colour[v] == 0 and visit(v)):
                return True
        colour[u] = 2
        return False

    return any(colour[v] == 0 and visit(v) for v in graph)


rng = random.Random(6)
for case in range(800):
    V = rng.randint(1, 7)
    g = random_digraph(rng, V, rng.choice([0.15, 0.3, 0.5]))
    unweighted = {u: list(vs) for u, vs in g.items()}
    fw_hops, fw_cost = floyd_warshall(g, False), floyd_warshall(g, True)
    for s in range(V):
        hops, cost = bfs_dist(unweighted, s), dijkstra_dist(g, s)
        for t in range(V):
            assert hops.get(t, float("inf")) == fw_hops[s][t], ("bfs", g, s, t)
            assert cost.get(t, float("inf")) == fw_cost[s][t], ("dijkstra", g, s, t)
    order = kahn(unweighted)
    assert (order is None) == has_cycle(unweighted), g                    # two methods agree about cycles
    if order is not None:
        position = {v: i for i, v in enumerate(order)}
        assert all(position[u] < position[v] for u in unweighted for v in unweighted[u]), g   # definition of a topological order
print("800 random digraphs: BFS and Dijkstra match Floyd-Warshall; topological orders are valid")
```

```text
800 random digraphs: BFS and Dijkstra match Floyd-Warshall; topological orders are valid
```

---

## 8. A tiny dependency analyser (a taste of the capstone)

We now have everything needed to analyse something like the include/call structure of a code base. Given "module → modules it uses", answer: (1) the build order, (2) what is affected if a module changes (all direct **and indirect** dependents), and (3) whether there is a cycle:

```python
from collections import deque

uses = {
    "ZREPORT":  ["ZLIB_PRICING", "ZLIB_DB"],
    "ZPRICE_UI": ["ZLIB_PRICING"],
    "ZLIB_PRICING": ["ZLIB_UTIL"],
    "ZLIB_DB": ["ZLIB_UTIL"],
    "ZLIB_UTIL": [],
    "ZSTANDALONE": [],
}


def build_order(uses):
    # dependencies first: reverse of "who depends on whom" ordering
    in_degree = {m: len(deps) for m, deps in uses.items()}
    dependents = {m: [] for m in uses}
    for m, deps in uses.items():
        for d in deps:
            dependents[d].append(m)
    ready = deque(sorted(m for m, n in in_degree.items() if n == 0))
    order = []
    while ready:
        m = ready.popleft()
        order.append(m)
        for user in dependents[m]:
            in_degree[user] -= 1
            if in_degree[user] == 0:
                ready.append(user)
    return order if len(order) == len(uses) else None


def impacted_by(uses, changed):
    dependents = {m: [] for m in uses}
    for m, deps in uses.items():
        for d in deps:
            dependents[d].append(m)
    seen, queue = set(), deque([changed])
    while queue:
        m = queue.popleft()
        for user in dependents[m]:
            if user not in seen:
                seen.add(user)
                queue.append(user)
    return sorted(seen)


print("build order :", build_order(uses))
print("change ZLIB_UTIL    ->", impacted_by(uses, "ZLIB_UTIL"))
print("change ZLIB_PRICING ->", impacted_by(uses, "ZLIB_PRICING"))
print("change ZREPORT      ->", impacted_by(uses, "ZREPORT"))

uses["ZLIB_UTIL"] = ["ZREPORT"]                               # introduce a cycle on purpose
print("with a cycle:", build_order(uses))
```

```text
build order : ['ZLIB_UTIL', 'ZSTANDALONE', 'ZLIB_PRICING', 'ZLIB_DB', 'ZPRICE_UI', 'ZREPORT']
change ZLIB_UTIL    -> ['ZLIB_DB', 'ZLIB_PRICING', 'ZPRICE_UI', 'ZREPORT']
change ZLIB_PRICING -> ['ZPRICE_UI', 'ZREPORT']
change ZREPORT      -> []
with a cycle: None
```

Impact analysis is a BFS on the *reversed* dependency graph (Lesson D17, Section 4.1); the build order is a topological sort; and the cycle shows up as "no valid order". The phase capstone grows this into a complete tool.

---

## 9. Common mistakes and how to avoid them

1. **No `visited` set** → infinite loops on a cycle. (Trees are the only safe exception.)
2. **Marking visited at the wrong time**: for BFS mark on *insertion*; for iterative DFS with a stack either mark on pop (and skip duplicates) or mark on push with care.
3. **Using DFS to find a shortest path** (it finds *a* path); use BFS (unweighted) or Dijkstra (weighted).
4. **Dijkstra with negative weights** → wrong answers; use Bellman–Ford.
5. **Forgetting disconnected graphs**: loop over all vertices when you need to cover everything.
6. **Cycle detection in directed graphs using only a visited set**: a diamond isn't a cycle. Use the three colours or Kahn's algorithm.
7. **Recursion limit** on deep graphs: use the iterative version.
8. **`list.pop(0)` for the BFS queue** (O(n) per pop): use `deque`.
9. **Changing a graph while traversing it.**
10. Treating an **undirected** edge as one-way, or the reverse.

---

## 10. Where this appears in the real world

- **Navigation and logistics.** Route planning is Dijkstra (and its A* cousin) on a weighted road graph; "fewest transfers" on a metro map is BFS; delivery planning builds on shortest paths.
- **Social networks.** "Degrees of separation" and friends-of-friends are BFS levels; community detection and fraud-ring discovery find connected components.
- **Build systems and workflow engines.** `make`, `npm`, `pip`, Airflow, CI pipelines and SAP workflow definitions run tasks in topological order, in parallel waves, and refuse to run when a dependency cycle exists. Python's `graphlib` is in the standard library for this reason.
- **Impact analysis.** "Which programs call this function module?", "which reports use this table?", "which downstream services break if this one fails?" are reverse-graph BFS/DFS questions: the standard way to scope a change in a large SAP or microservice landscape.
- **Web crawlers and search.** A crawler is BFS over the link graph with a visited set (so it doesn't fetch the same page twice) and a politeness delay.
- **Image processing and games.** Flood fill (the paint bucket), connected-component labelling, pathfinding for characters on a grid, solving puzzles by searching their state graph (BFS gives the fewest moves).
- **Networks and operations.** Finding the cheapest route for packets, detecting unreachable machines after a failure, spanning-tree protocols.
- **Agentic AI.** An agent exploring possible action sequences is searching a state graph: BFS (try all one-step plans first), DFS (follow one plan deeply, then backtrack) or best-first (Dijkstra/A* with a heuristic). Multi-agent or LangGraph-style workflows are DAGs that must be topologically ordered and checked for cycles; a "dependency-aware tool planner" decides which tool calls can run in parallel waves (Section 4.3).
- **TaskDesk (Phase 6).** Validating that task dependencies contain no cycle (Section 3.6), computing the order and the parallel waves (Section 4), and finding every task blocked by an unfinished one (Section 8).

---

## ✅ Takeaways

- Graph traversal = a **frontier** plus a **visited set**. A **queue** gives **BFS**; a **stack** (or recursion) gives **DFS**. Both cost **O(V + E)**.
- **BFS** explores in rings: the first time it reaches a vertex is by the **fewest edges**. Use `distance`/`parent` to get shortest paths and rebuild the route; take level-sized rounds for "within k steps"; start from many sources at once for "nearest X" questions; use it on grids, word ladders, bipartite checks.
- Mark BFS vertices visited when **adding** them to the queue.
- **DFS** dives deep and backs up: ideal for reachability, components, flood fill, enumerating paths, and **cycle detection**. Recursive DFS is short but limited by the recursion depth; use an explicit stack for deep graphs.
- **Directed cycle detection** needs three states (unvisited / on the current path / done); a diamond is not a cycle.
- **Topological sort** orders a DAG so prerequisites come first: **Kahn's** (repeatedly remove in-degree-0 vertices; leftovers mean a cycle) or **DFS finish order reversed**. `graphlib.TopologicalSorter` is built in. The number of Kahn **waves** is the longest chain.
- **Dijkstra** = BFS with a **min-heap**: cheapest weighted paths in O((V + E) log V), **non-negative weights only**; use Bellman–Ford for negative edges.
- Test traversals against a simple oracle (Floyd–Warshall for distances; the definition for topological orders).

---

## 🎯 Checkpoint D18

**Q1**

```python
# Q1
from collections import deque

g = {1: [2, 3], 2: [4], 3: [4], 4: [5], 5: []}
dist = {1: 0}
q = deque([1])
while q:
    u = q.popleft()
    for v in g[u]:
        if v not in dist:
            dist[v] = dist[u] + 1
            q.append(v)
print(dist)
print(sorted(dist, key=dist.get, reverse=True))
```

**Q2**

```python
# Q2
g = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}
order = []
seen = set()

def dfs(u):
    seen.add(u)
    for v in g[u]:
        if v not in seen:
            dfs(v)
    order.append(u)

dfs("a")
print(order, order[::-1])
```

**Q3**

```python
# Q3
from collections import deque

g = {"x": ["y"], "y": ["z"], "z": [], "w": ["y"]}
indeg = {v: 0 for v in g}
for u in g:
    for v in g[u]:
        indeg[v] += 1
ready = deque(sorted(v for v in g if indeg[v] == 0))
out = []
while ready:
    u = ready.popleft()
    out.append(u)
    for v in g[u]:
        indeg[v] -= 1
        if indeg[v] == 0:
            ready.append(v)
print(out, indeg)
```

**Q4**

```python
# Q4
import heapq

g = {"S": {"A": 2, "B": 7}, "A": {"B": 3, "C": 8}, "B": {"C": 1}, "C": {}}
dist = {"S": 0}
heap = [(0, "S")]
while heap:
    d, u = heapq.heappop(heap)
    if d > dist[u]:
        continue
    for v, w in g[u].items():
        if d + w < dist.get(v, 99):
            dist[v] = d + w
            heapq.heappush(heap, (d + w, v))
print(dist)
```

**Q5 — explain in words:** BFS finds a shortest path in an unweighted graph but DFS does not. Explain why, using the order in which each one visits vertices.

**Q6 — explain in words:** In a directed graph `A → B`, `A → C`, `B → D`, `C → D` the vertex `D` is reached twice. Why is this not a cycle, and what extra information does a cycle detector need compared with a simple "visited" set?

**Q7 — explain in words:** Why can Dijkstra's algorithm give wrong answers when an edge has a negative weight, even though it is correct for non-negative weights?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{1: 0, 2: 1, 3: 1, 4: 2, 5: 3}
[5, 4, 2, 3, 1]
```

BFS from 1: vertices 2 and 3 are at distance 1, vertex 4 (reached first through 2) at distance 2, and vertex 5 at distance 3. Sorting by distance descending gives `[5, 4, 2, 3, 1]` (2 before 3 because the sort is stable and 2 was inserted first).

**Q2**

```text
['d', 'b', 'c', 'a'] ['a', 'c', 'b', 'd']
```

DFS from `a` finishes `d` first, then `b`, then `c` (its only neighbour `d` is already done), then `a`: post-order `['d', 'b', 'c', 'a']`. Reversing that gives a valid topological order `['a', 'c', 'b', 'd']`: `a` first, `d` last, with `b` and `c` in between.

**Q3**

```text
['w', 'x', 'y', 'z'] {'x': 0, 'y': 0, 'z': 0, 'w': 0}
```

`x` and `w` start with in-degree 0 (sorted: `w`, `x`). Removing `w` leaves `y` with in-degree 1 (still waiting for `x`); removing `x` frees `y`, and then `z`. Order `['w', 'x', 'y', 'z']`; all in-degrees reach 0.

**Q4**

```text
{'S': 0, 'A': 2, 'B': 5, 'C': 6}
```

From `S`: `A` at 2, `B` at 7 initially. Going `S → A → B` costs 2 + 3 = 5, better than 7, then `C` at 5 + 1 = 6 (cheaper than 2 + 8 = 10). Final distances: `S` 0, `A` 2, `B` 5, `C` 6.

**Q5**

BFS uses a queue, so it processes all vertices at distance 1 before any at distance 2, and so on. The first time it discovers a vertex is therefore via a path with the minimum number of edges: any shorter path would have discovered it in an earlier ring. DFS uses a stack: it follows one branch as deep as possible, and when it first reaches the target it may have taken a long detour through many vertices before getting there. Nothing in its order ensures the first path found is the shortest, so it only guarantees *a* path.

**Q6**

A cycle needs a path that returns to a vertex that is **still being explored** (an ancestor of where we are now). `D` is reached via `B` and then again via `C`, but by the time `C` looks at it, the exploration of `D` through `B` has already *finished*: `D` is not on the current path, so there is no way to go from `D` back to `C` or `A`. A simple visited set can't tell "currently on my path" from "finished earlier", so it would flag this diamond as a cycle by mistake. A cycle detector needs a third state: unvisited, in progress (on the current recursion path), and done. Only reaching an in-progress vertex signals a cycle. (Kahn's algorithm sidesteps the issue: if not every vertex can be removed with in-degree 0, a cycle remains.)

**Q7**

Dijkstra settles a vertex when it is taken from the heap with the smallest distance and never revisits it, which relies on the assumption that any other route to that vertex must pass through vertices that are at least as far away, and adding more non-negative edges can only increase the cost. With a negative edge this reasoning fails: a route through a currently "farther" vertex could later become cheaper by crossing the negative edge, but Dijkstra already considered the cheaper-looking vertex final. In the lesson example, `A` is settled at 4 before the path `S → B → A` with cost 5 − 3 = 2 is discovered, so the answer for `A` is wrong. Bellman–Ford, which keeps relaxing all edges, handles negative weights.

</details>

**Next: Lesson D19 — Backtracking. Building solutions step by step, undoing choices that fail: subsets, permutations, combinations, N-queens, Sudoku, and the pruning that turns an impossible search into a practical one.**

---

# Lesson D19 — Backtracking

Some problems ask you to **find every arrangement** or **find one arrangement that obeys rules**: all the subsets of a list, every ordering of some tasks, a way to place eight queens so none attack each other, a completed Sudoku. There is no formula. The only way forward is to **try**: build a candidate one decision at a time, and whenever a decision leads to a dead end, **undo it and try the next option**. That strategy is **backtracking**.

> **Analogy: a maze and a ball of chalk.**
> At every junction you choose a corridor and mark it. If it ends in a dead end (or you spot a rule being broken), you walk back to the last junction, rub out your mark, and take a different corridor. You never need a map of the whole maze; you only remember the path you're currently on. When you've tried every corridor from the start junction, you have tried every route.

Backtracking is **depth-first search (Lesson D18) over a tree of choices**. The tree is not given to you as data: your recursive function *creates it as it goes* and **prunes** (cuts off) every branch that cannot possibly succeed.

---

## 1. The three-step template

Every backtracking function has the same shape:

```text
def explore(partial_solution):
    if partial_solution is complete:
        record it (or return it)
        return
    for each choice available now:
        if the choice is allowed:            # <- pruning: skip bad choices early
            make the choice                  # 1. CHOOSE
            explore(partial_solution)        # 2. EXPLORE
            undo the choice                  # 3. UNCHOOSE  (this is the "back" in backtracking)
```

The *unchoose* step is what lets one shared `partial_solution` list be reused for the whole search instead of copying it at every step.

### 1.1 The smallest example: all binary strings of length 3

```python
def binary_strings(n):
    results = []
    current = []

    def explore():
        if len(current) == n:                    # complete
            results.append("".join(current))
            return
        for digit in "01":                       # the choices
            current.append(digit)                # choose
            explore()                            # explore
            current.pop()                        # unchoose

    explore()
    return results


print(binary_strings(3))
print(len(binary_strings(10)))
```

```text
['000', '001', '010', '011', '100', '101', '110', '111']
1024
```

The shape of the work is a **decision tree**: at depth 0 choose the first digit (two branches), at depth 1 the second digit, and so on. Eight leaves for n = 3; 2¹⁰ = 1024 for n = 10.

### Watching it run

Printing an indented trace of choose/unchoose makes the "walk forward, walk back" rhythm visible:

```python
def trace(n):
    current = []

    def explore(depth):
        if len(current) == n:
            print("  " * depth + "complete:", "".join(current))
            return
        for digit in "01":
            current.append(digit)
            print("  " * depth + f"choose {digit}  -> {''.join(current)}")
            explore(depth + 1)
            removed = current.pop()
            print("  " * depth + f"undo   {removed}")

    explore(0)


trace(2)
```

```text
choose 0  -> 0
  choose 0  -> 00
    complete: 00
  undo   0
  choose 1  -> 01
    complete: 01
  undo   1
undo   0
choose 1  -> 1
  choose 0  -> 10
    complete: 10
  undo   0
  choose 1  -> 11
    complete: 11
  undo   1
undo   1
```

Read it top to bottom: the program goes down the left side first (`0`, then `00`), reports it, undoes the last digit, tries `01`, undoes both, and so on. **The output is the order in which DFS walks the tree.**

---

## 2. Subsets (the power set)

*Given a list of distinct numbers, return every subset.* For each element there are two choices: **take it** or **skip it**.

### 2.1 Include / exclude

```python
def subsets(items):
    results = []
    current = []

    def explore(i):
        if i == len(items):
            results.append(current[:])           # copy! `current` keeps changing
            return
        explore(i + 1)                           # skip items[i]
        current.append(items[i])                 # take items[i]
        explore(i + 1)
        current.pop()                            # unchoose

    explore(0)
    return results


print(subsets([1, 2, 3]))
print(len(subsets(list(range(10)))), len(subsets([])))
```

```text
[[], [3], [2], [2, 3], [1], [1, 3], [1, 2], [1, 2, 3]]
1024 1
```

> **Common bug: forgetting to copy.** `results.append(current)` would store the *same list* every time. By the end, `current` is empty again, so every stored "subset" would show as `[]`. Always append `current[:]` (or `list(current)`) when recording.

Let's prove the bug rather than just claim it:

```python
def subsets_buggy(items):
    results, current = [], []

    def explore(i):
        if i == len(items):
            results.append(current)              # BUG: stores a reference, not a copy
            return
        explore(i + 1)
        current.append(items[i])
        explore(i + 1)
        current.pop()

    explore(0)
    return results


print(subsets_buggy([1, 2, 3]))
```

```text
[[], [], [], [], [], [], [], []]
```

### 2.2 The "start index" form (every node is an answer)

A second way to look at subsets: at each step choose *which later element to add next*. Every partial list (not just the full-length ones) is a valid subset, so we record at every node:

```python
def subsets_by_start(items):
    results = []
    current = []

    def explore(start):
        results.append(current[:])                   # every node of the tree is a subset
        for i in range(start, len(items)):
            current.append(items[i])
            explore(i + 1)                           # only look at LATER elements: no reordering
            current.pop()

    explore(0)
    return results


print(subsets_by_start([1, 2, 3]))
```

```text
[[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
```

Passing `i + 1` (not `start`) is what keeps `[1, 2]` and `[2, 1]` from both appearing: we only ever move forward. This "start index" idea is the pattern for every **combination**-type problem.

### 2.3 Subsets of a list with duplicates

With `[1, 2, 2]`, the plain method gives `[1, 2]` twice (taking the first 2 or the second 2). The fix: **sort**, then at any one decision point **skip a value equal to the previous option at that same level**:

```python
def subsets_unique(items):
    items = sorted(items)
    results, current = [], []

    def explore(start):
        results.append(current[:])
        for i in range(start, len(items)):
            if i > start and items[i] == items[i - 1]:
                continue                              # same value already tried at this position
            current.append(items[i])
            explore(i + 1)
            current.pop()

    explore(0)
    return results


print(subsets_unique([1, 2, 2]))
print(len(subsets_unique([1, 2, 2, 2, 3])))
```

```text
[[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]
16
```

The condition is `i > start`, not `i > 0`: the first option at a level is always allowed (a *deeper* level may legitimately take the second 2 after taking the first).

### Take a moment and predict it

How many subsets does `[5, 5, 5]` have when duplicates are skipped like this, and what are they?

```python
def subsets_unique(items):
    items = sorted(items)
    results, current = [], []

    def explore(start):
        results.append(current[:])
        for i in range(start, len(items)):
            if i > start and items[i] == items[i - 1]:
                continue
            current.append(items[i])
            explore(i + 1)
            current.pop()

    explore(0)
    return results


print(subsets_unique([5, 5, 5]))
```

Take a moment and predict it.

```text
[[], [5], [5, 5], [5, 5, 5]]
```

The distinct subsets are those with zero, one, two or three fives: 4 subsets, not 8.

---

## 3. Permutations (all orderings)

*Return every ordering of a list of distinct items.* Now order matters, and at each step we may choose **any item not yet used**:

```python
def permutations(items):
    results = []
    current = []
    used = [False] * len(items)

    def explore():
        if len(current) == len(items):
            results.append(current[:])
            return
        for i in range(len(items)):
            if used[i]:
                continue                          # prune: already in the arrangement
            used[i] = True
            current.append(items[i])              # choose
            explore()                             # explore
            current.pop()                         # unchoose
            used[i] = False

    explore()
    return results


print(permutations([1, 2, 3]))
print([len(permutations(list(range(n)))) for n in range(1, 8)])
```

```text
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
[1, 2, 6, 24, 120, 720, 5040]
```

The counts 1, 2, 6, 24, 120, 720, 5040 are n! (factorial). Factorial growth is brutal: 10 items means 3.6 million orderings, 15 items over a trillion. Permutation search is only feasible for small n **or** when pruning cuts nearly everything.

### 3.1 The swap version (no `used` array)

Fix position 0 by swapping each candidate into it, recurse on the rest, swap back:

```python
def permutations_swap(items):
    items = list(items)
    results = []

    def explore(k):
        if k == len(items):
            results.append(items[:])
            return
        for i in range(k, len(items)):
            items[k], items[i] = items[i], items[k]       # choose items[i] for position k
            explore(k + 1)
            items[k], items[i] = items[i], items[k]       # unchoose

    explore(0)
    return results


print(permutations_swap([1, 2, 3]))
```

```text
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 2, 1], [3, 1, 2]]
```

Same set of answers, different order, one less list of bookkeeping.

### 3.2 Permutations with duplicates

For `[1, 1, 2]` there are only 3 distinct orderings, not 6. Sort, and skip a value if its equal twin (immediately before it) is unused (this forces equal values to be used left-to-right):

```python
def permutations_unique(items):
    items = sorted(items)
    results, current = [], []
    used = [False] * len(items)

    def explore():
        if len(current) == len(items):
            results.append(current[:])
            return
        for i in range(len(items)):
            if used[i]:
                continue
            if i > 0 and items[i] == items[i - 1] and not used[i - 1]:
                continue                               # an identical twin to my left is still free: skip
            used[i] = True
            current.append(items[i])
            explore()
            current.pop()
            used[i] = False

    explore()
    return results


print(permutations_unique([1, 1, 2]))
print(len(permutations_unique([1, 1, 2, 2, 3])))
```

```text
[[1, 1, 2], [1, 2, 1], [2, 1, 1]]
30
```

The count for `[1, 1, 2, 2, 3]` is 5! / (2! · 2!) = 30: the multinomial formula for arrangements with repeated items.

---

## 4. Combinations and pruning

*Choose k items out of 1..n* (order irrelevant, so `[1, 2]` and `[2, 1]` are the same).

```python
def combinations(n, k):
    results, current = [], []

    def explore(start):
        if len(current) == k:
            results.append(current[:])
            return
        for number in range(start, n + 1):
            current.append(number)
            explore(number + 1)
            current.pop()

    explore(1)
    return results


print(combinations(4, 2))
print(len(combinations(10, 3)), len(combinations(20, 10)))
```

```text
[[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]
120 184756
```

### 4.1 Pruning: don't walk branches that cannot finish

Look at choosing 3 numbers out of 1..10. If we have picked one number and try `number = 10` as the second, there is no room left for a third: no completion exists. So the loop can stop early: after choosing `number`, there must still be at least `k - len(current) - 1` numbers above it, which means `number` can be at most `n - (k - len(current)) + 1`. We can **count the nodes visited** to measure what pruning saves:

```python
def combos_count(n, k, prune):
    nodes = 0
    found = 0
    current_len = 0

    def explore(start, size):
        nonlocal nodes, found
        nodes += 1
        if size == k:
            found += 1
            return
        last = n - (k - size) + 1 if prune else n       # latest number that still leaves enough room
        for number in range(start, last + 1):
            explore(number + 1, size + 1)

    explore(1, 0)
    return found, nodes


for prune in (False, True):
    found, nodes = combos_count(20, 10, prune)
    print(f"prune={prune!s:<5}  answers={found}  nodes visited={nodes}")
```

```text
prune=False  answers=184756  nodes visited=616666
prune=True   answers=184756  nodes visited=352716
```

Both find the same answers; the pruned search never enters a branch that is doomed. Pruning does not change the *answer*, only the amount of wasted work.

### 4.2 Combination sum: reuse allowed, target sum

*Given distinct positive numbers, find all combinations that sum to `target`; a number may be used any number of times.*

```python
def combination_sum(candidates, target):
    candidates = sorted(candidates)
    results, current = [], []

    def explore(start, remaining):
        if remaining == 0:
            results.append(current[:])
            return
        for i in range(start, len(candidates)):
            value = candidates[i]
            if value > remaining:
                break                                 # sorted: every later value is also too big
            current.append(value)
            explore(i, remaining - value)             # i, not i + 1: the same number may be reused
            current.pop()

    explore(0, target)
    return results


print(combination_sum([2, 3, 6, 7], 7))
print(combination_sum([2, 3, 5], 8))
print(combination_sum([4, 6], 3))
```

```text
[[2, 2, 3], [7]]
[[2, 2, 2, 2], [2, 3, 3], [3, 5]]
[]
```

Two details. Passing `i` (not `i + 1`) allows reuse. The `break` after sorting is a very effective prune: as soon as one value overshoots, all larger ones do too.

### 4.3 Combination sum II: each number once, duplicates in the input

Combine the two ideas (move forward with `i + 1`; skip equal values at the same level):

```python
def combination_sum_unique(candidates, target):
    candidates = sorted(candidates)
    results, current = [], []

    def explore(start, remaining):
        if remaining == 0:
            results.append(current[:])
            return
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            if candidates[i] > remaining:
                break
            current.append(candidates[i])
            explore(i + 1, remaining - candidates[i])
            current.pop()

    explore(0, target)
    return results


print(combination_sum_unique([10, 1, 2, 7, 6, 1, 5], 8))
```

```text
[[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
```

---

## 5. Building strings and text

### 5.1 Generate balanced parentheses

*List all strings of n pairs of parentheses that are properly balanced.* We could generate every string of 2n characters and filter, but better: only allow moves that can still lead to a balanced result. We may add `(` while we have some left, and `)` only when it closes an open one:

```python
def generate_parentheses(n):
    results, current = [], []

    def explore(opened, closed):
        if len(current) == 2 * n:
            results.append("".join(current))
            return
        if opened < n:                       # can still open
            current.append("(")
            explore(opened + 1, closed)
            current.pop()
        if closed < opened:                  # can close only something that's open
            current.append(")")
            explore(opened, closed + 1)
            current.pop()

    explore(0, 0)
    return results


print(generate_parentheses(3))
print([len(generate_parentheses(n)) for n in range(1, 9)])
```

```text
['((()))', '(()())', '(())()', '()(())', '()()()']
[1, 2, 5, 14, 42, 132, 429, 1430]
```

The counts 1, 2, 5, 14, 42, 132, 429, 1430 are the **Catalan numbers**. Compare the search effort with "generate all 2²ⁿ strings then filter":

```python
from itertools import product


def balanced(s):
    depth = 0
    for ch in s:
        depth += 1 if ch == "(" else -1
        if depth < 0:
            return False
    return depth == 0


def by_filter(n):
    return ["".join(p) for p in product("()", repeat=2 * n) if balanced(p)]


def by_backtracking(n):
    results = []

    def explore(current, opened, closed):
        if len(current) == 2 * n:
            results.append(current)
            return
        if opened < n:
            explore(current + "(", opened + 1, closed)
        if closed < opened:
            explore(current + ")", opened, closed + 1)

    explore("", 0, 0)
    return results


n = 8
assert sorted(by_filter(n)) == sorted(by_backtracking(n))
print(f"n={n}: strings generated by the filter approach: {2 ** (2 * n)}; valid answers: {len(by_backtracking(n))}")
```

```text
n=8: strings generated by the filter approach: 65536; valid answers: 1430
```

65,536 candidates examined versus 1,430 answers built directly. At n = 15 the filter approach would examine over a billion strings.

### 5.2 Phone keypad letter combinations

*Digits 2–9 map to letters (like an old phone). List every string a digit sequence could spell.* One decision per digit:

```python
KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def letter_combinations(digits):
    if not digits:
        return []
    results, current = [], []

    def explore(i):
        if i == len(digits):
            results.append("".join(current))
            return
        for letter in KEYS[digits[i]]:
            current.append(letter)
            explore(i + 1)
            current.pop()

    explore(0)
    return results


print(letter_combinations("23"))
print(len(letter_combinations("7979")), letter_combinations(""))
```

```text
['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']
256 []
```

The number of answers is the product of the choices per level: 4 × 4 × 4 × 4 = 256 for `"7979"`.

### 5.3 Palindrome partitioning

*Cut a string into pieces so that every piece is a palindrome. List all ways.* At each position choose where the next piece ends, but only if that piece is a palindrome (pruning):

```python
def palindrome_partitions(s):
    results, current = [], []

    def is_pal(a, b):                      # s[a:b+1]
        return s[a:b + 1] == s[a:b + 1][::-1]

    def explore(start):
        if start == len(s):
            results.append(current[:])
            return
        for end in range(start, len(s)):
            if is_pal(start, end):         # prune: only palindromic pieces
                current.append(s[start:end + 1])
                explore(end + 1)
                current.pop()

    explore(0)
    return results


print(palindrome_partitions("aab"))
print(palindrome_partitions("aaa"))
```

```text
[['a', 'a', 'b'], ['aa', 'b']]
[['a', 'a', 'a'], ['a', 'aa'], ['aa', 'a'], ['aaa']]
```

---

## 6. The N-Queens puzzle

*Place n queens on an n × n chessboard so that no two attack each other (no two share a row, column or diagonal).*

Since each row must contain exactly one queen, the decision is "which column for this row?". We must remember which columns and which **diagonals** are taken. Two cells are on the same `\` diagonal when `row - col` is equal, and on the same `/` diagonal when `row + col` is equal:

```python
def solve_n_queens(n):
    solutions = []
    cols = set()
    diag1 = set()                  # row - col
    diag2 = set()                  # row + col
    placement = []                 # placement[row] = column

    def explore(row):
        if row == n:
            solutions.append(placement[:])
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue                                   # attacked: prune
            cols.add(col); diag1.add(row - col); diag2.add(row + col)
            placement.append(col)                          # choose
            explore(row + 1)                               # explore
            placement.pop()                                # unchoose
            cols.remove(col); diag1.remove(row - col); diag2.remove(row + col)

    explore(0)
    return solutions


def draw(placement):
    n = len(placement)
    return "\n".join("".join("Q" if c == col else "." for c in range(n)) for col in placement)


print(draw(solve_n_queens(6)[0]))
print()
print([len(solve_n_queens(n)) for n in range(1, 9)])
```

```text
.Q....
...Q..
.....Q
Q.....
..Q...
....Q.

[1, 0, 0, 2, 10, 4, 40, 92]
```

The solution counts for n = 1…8 are 1, 0, 0, 2, 10, 4, 40, 92. Boards of size 2 and 3 have *no* solutions; backtracking answers "none" by exhausting the search.

### 6.1 How much does the pruning save?

A naive search that places one queen per row and only checks at the very end would examine nⁿ boards (for n = 8: 16,777,216). Backtracking that rejects attacked squares immediately visits far fewer partial boards. Let's count the nodes:

```python
def queens_nodes(n):
    cols, d1, d2 = set(), set(), set()
    nodes = 0
    solutions = 0

    def explore(row):
        nonlocal nodes, solutions
        nodes += 1
        if row == n:
            solutions += 1
            return
        for col in range(n):
            if col in cols or (row - col) in d1 or (row + col) in d2:
                continue
            cols.add(col); d1.add(row - col); d2.add(row + col)
            explore(row + 1)
            cols.remove(col); d1.remove(row - col); d2.remove(row + col)

    explore(0)
    return solutions, nodes


print(f"{'n':>3} {'solutions':>10} {'nodes visited':>14} {'n**n boards':>16}")
for n in (4, 6, 8, 10):
    solutions, nodes = queens_nodes(n)
    print(f"{n:>3} {solutions:>10} {nodes:>14} {n ** n:>16}")
```

```text
  n  solutions  nodes visited      n**n boards
  4          2             17              256
  6          4            153            46656
  8         92           2057         16777216
 10        724          35539      10000000000
```

For n = 8 the search visits about 2,000 partial boards instead of 16 million. For n = 10, about 35,000 against ten billion. Constraint checking early, not clever arithmetic, is what makes it feasible.

### Why sets rather than scanning the board?

An obvious version checks each new queen against every earlier queen (O(n) per placement). Using sets of occupied columns and diagonals makes each check O(1). It doesn't change which branches are explored, only how fast each node is processed.

---

## 7. Sudoku

*Fill a 9 × 9 grid so each row, column and 3 × 3 box contains 1–9 exactly once.* The decision: pick an empty cell, try each digit that doesn't conflict, recurse; if no digit fits, return failure so the caller backs up. Here "return True when solved" matters: we want **one** solution and stop immediately.

```python
PUZZLE = [
    "53..7....",
    "6..195...",
    ".98....6.",
    "8...6...3",
    "4..8.3..1",
    "7...2...6",
    ".6....28.",
    "...419..5",
    "....8..79",
]


def solve_sudoku(rows):
    grid = [[0 if ch == "." else int(ch) for ch in row] for row in rows]
    row_used = [set() for _ in range(9)]
    col_used = [set() for _ in range(9)]
    box_used = [set() for _ in range(9)]
    empties = []
    for r in range(9):
        for c in range(9):
            if grid[r][c]:
                v = grid[r][c]
                row_used[r].add(v); col_used[c].add(v); box_used[r // 3 * 3 + c // 3].add(v)
            else:
                empties.append((r, c))
    calls = 0

    def explore(i):
        nonlocal calls
        calls += 1
        if i == len(empties):
            return True                                  # every empty cell filled: solved
        r, c = empties[i]
        b = r // 3 * 3 + c // 3
        for v in range(1, 10):
            if v in row_used[r] or v in col_used[c] or v in box_used[b]:
                continue
            grid[r][c] = v
            row_used[r].add(v); col_used[c].add(v); box_used[b].add(v)
            if explore(i + 1):
                return True                             # keep the solution: do not undo
            grid[r][c] = 0
            row_used[r].remove(v); col_used[c].remove(v); box_used[b].remove(v)
        return False                                     # nothing fits: tell the caller to back up

    solved = explore(0)
    return solved, grid, calls


solved, grid, calls = solve_sudoku(PUZZLE)
print("solved:", solved, "| recursive calls:", calls)
for row in grid:
    print(" ".join(map(str, row)))
```

```text
solved: True | recursive calls: 4209
5 3 4 6 7 8 9 1 2
6 7 2 1 9 5 3 4 8
1 9 8 3 4 2 5 6 7
8 5 9 7 6 1 4 2 3
4 2 6 8 5 3 7 9 1
7 1 3 9 2 4 8 5 6
9 6 1 5 3 7 2 8 4
2 8 7 4 1 9 6 3 5
3 4 5 2 8 6 1 7 9
```

Notice the pattern for "find one solution": the recursive call **returns True/False**, and on True we return immediately *without undoing*, so the answer stays in the grid. For "find all solutions" we would instead record and keep going, as before.

A solver is only trustworthy if its answer is *checked*. Verify independently that the result is a valid Sudoku that respects the original clues:

```python
def is_valid_sudoku_solution(grid, puzzle):
    target = set(range(1, 10))
    rows_ok = all(set(row) == target for row in grid)
    cols_ok = all({grid[r][c] for r in range(9)} == target for c in range(9))
    boxes_ok = all(
        {grid[br * 3 + i][bc * 3 + j] for i in range(3) for j in range(3)} == target
        for br in range(3) for bc in range(3)
    )
    clues_ok = all(
        puzzle[r][c] == "." or int(puzzle[r][c]) == grid[r][c]
        for r in range(9) for c in range(9)
    )
    return rows_ok and cols_ok and boxes_ok and clues_ok


PUZZLE = [
    "53..7....", "6..195...", ".98....6.", "8...6...3", "4..8.3..1",
    "7...2...6", ".6....28.", "...419..5", "....8..79",
]
SOLUTION = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2], [6, 7, 2, 1, 9, 5, 3, 4, 8], [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3], [4, 2, 6, 8, 5, 3, 7, 9, 1], [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4], [2, 8, 7, 4, 1, 9, 6, 3, 5], [3, 4, 5, 2, 8, 6, 1, 7, 9],
]
print(is_valid_sudoku_solution(SOLUTION, PUZZLE))
broken = [row[:] for row in SOLUTION]
broken[0][0], broken[0][1] = broken[0][1], broken[0][0]
print(is_valid_sudoku_solution(broken, PUZZLE))
```

```text
True
False
```

### 7.1 A smarter order: most constrained cell first

The plain solver fills empty cells in reading order. A big speed-up (a heuristic called **MRV**, minimum remaining values) is to always pick the cell with the **fewest legal digits**. A cell with exactly one option is forced; a cell with zero options means dead end immediately. On a harder puzzle the difference is dramatic:

```python
HARD = [
    "..9748...", "7........", ".2.1.9...", "..7...24.", ".64.1.59.",
    ".98...3..", "...8.3.2.", "........6", "...2759..",
]


def solve(rows, smart):
    grid = [[0 if ch == "." else int(ch) for ch in row] for row in rows]
    calls = 0

    def options(r, c):
        used = set(grid[r]) | {grid[i][c] for i in range(9)}
        br, bc = r // 3 * 3, c // 3 * 3
        used |= {grid[br + i][bc + j] for i in range(3) for j in range(3)}
        return [v for v in range(1, 10) if v not in used]

    def explore():
        nonlocal calls
        calls += 1
        best = None
        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0:
                    opts = options(r, c)
                    if best is None or len(opts) < len(best[2]):
                        best = (r, c, opts)
                        if not smart or len(opts) <= 1:
                            break
            if best is not None and (not smart or len(best[2]) <= 1):
                break
        if best is None:
            return True
        r, c, opts = best
        for v in opts:
            grid[r][c] = v
            if explore():
                return True
            grid[r][c] = 0
        return False

    return explore(), calls


for smart in (False, True):
    ok, calls = solve(HARD, smart)
    print(f"smart cell choice = {smart!s:<5}  solved={ok}  recursive calls = {calls}")
```

```text
smart cell choice = False  solved=True  recursive calls = 13529
smart cell choice = True   solved=True  recursive calls = 116
```

Same answer, drastically fewer calls: choosing **which decision to make next** is as important as pruning.

---

## 8. Word search on a grid

*Is a word present in a letter grid, built from adjacent cells (up/down/left/right) with no cell used twice?* This is DFS on a grid (Lesson D18) with one twist: the "visited" mark must be **removed again** when we back out, because a cell may be used on a *different* path later. That "unmark" is the backtracking.

```python
def word_search(board, word):
    rows, cols = len(board), len(board[0])

    def explore(r, c, i):
        if i == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
            return False
        saved = board[r][c]
        board[r][c] = "#"                                   # choose: mark as used on this path
        found = (explore(r + 1, c, i + 1) or explore(r - 1, c, i + 1)
                 or explore(r, c + 1, i + 1) or explore(r, c - 1, i + 1))
        board[r][c] = saved                                 # unchoose: free the cell again
        return found

    return any(explore(r, c, 0) for r in range(rows) for c in range(cols))


board = [list("ABCE"), list("SFCS"), list("ADEE")]
print(word_search(board, "ABCCED"), word_search(board, "SEE"), word_search(board, "ABCB"))
print(board)                                                # fully restored
```

```text
True True False
[['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']]
```

`ABCB` is false because it would need to reuse the `B`. The final print shows the board is unchanged: every mark was undone.

---

## 9. Finding one answer, counting answers, or yielding lazily

The same search can serve three purposes. Choosing the right one avoids storing millions of results you don't need.

```python
def solutions_generator(n):
    """Yield N-Queens solutions one at a time instead of building a list."""
    placement, cols, d1, d2 = [], set(), set(), set()

    def explore(row):
        if row == n:
            yield tuple(placement)
            return
        for col in range(n):
            if col in cols or (row - col) in d1 or (row + col) in d2:
                continue
            cols.add(col); d1.add(row - col); d2.add(row + col); placement.append(col)
            yield from explore(row + 1)
            placement.pop(); cols.remove(col); d1.remove(row - col); d2.remove(row + col)

    yield from explore(0)


gen = solutions_generator(8)
print("first solution :", next(gen))                          # work stops after the first one is found
print("second solution:", next(gen))
print("total          :", 2 + sum(1 for _ in gen))             # keep going: count the rest without storing them
```

```text
first solution : (0, 4, 7, 5, 2, 6, 1, 3)
second solution: (0, 5, 7, 2, 6, 3, 1, 4)
total          : 92
```

| Goal | How to structure it |
|------|--------------------|
| **Find one** solution | The recursion returns `True`/`False`; stop at the first `True` (Sudoku, word search) |
| **Find all** solutions | Record each complete candidate; keep exploring (subsets, N-Queens list) |
| **Count** solutions | Increment a counter instead of storing (saves memory) |
| **Stream** solutions | Make the function a generator (`yield from`) so callers can stop early |

---

## 10. The standard library already has some of this

For plain subsets, permutations and combinations, `itertools` is faster, tested and lazy:

```python
from itertools import combinations, permutations, product, chain

items = [1, 2, 3]
print(list(permutations(items)))
print(list(combinations(items, 2)))
print(list(product("ab", repeat=2)))
print(list(chain.from_iterable(combinations(items, k) for k in range(len(items) + 1))))   # the power set
```

```text
[(1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)]
[(1, 2), (1, 3), (2, 3)]
[('a', 'a'), ('a', 'b'), ('b', 'a'), ('b', 'b')]
[(), (1,), (2,), (3,), (1, 2), (1, 3), (2, 3), (1, 2, 3)]
```

Use `itertools` when the problem is exactly one of those shapes. Write your own backtracking when you need **pruning or constraints** (N-Queens, Sudoku, combination sum), which `itertools` cannot do: it generates everything and you would filter afterwards.

---

## 11. Stress-testing backtracking

For these problems the oracle is `itertools` plus a filter (slow but obviously right). We compare our pruned searches against it on many small random inputs:

```python
import random
from itertools import combinations, permutations


def subsets_unique(items):
    items = sorted(items)
    results, current = [], []

    def explore(start):
        results.append(tuple(current))
        for i in range(start, len(items)):
            if i > start and items[i] == items[i - 1]:
                continue
            current.append(items[i])
            explore(i + 1)
            current.pop()

    explore(0)
    return results


def permutations_unique(items):
    items = sorted(items)
    results, current, used = [], [], [False] * len(items)

    def explore():
        if len(current) == len(items):
            results.append(tuple(current))
            return
        for i in range(len(items)):
            if used[i] or (i > 0 and items[i] == items[i - 1] and not used[i - 1]):
                continue
            used[i] = True
            current.append(items[i])
            explore()
            current.pop()
            used[i] = False

    explore()
    return results


def combination_sum(candidates, target):
    candidates = sorted(candidates)
    results, current = [], []

    def explore(start, remaining):
        if remaining == 0:
            results.append(tuple(current))
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            current.append(candidates[i])
            explore(i, remaining - candidates[i])
            current.pop()

    explore(0, target)
    return results


def brute_subsets(items):
    return {tuple(sorted(c)) for k in range(len(items) + 1) for c in combinations(items, k)}


def brute_combination_sum(candidates, target):
    out = set()
    max_len = target // min(candidates)
    from itertools import combinations_with_replacement
    for k in range(1, max_len + 1):
        for c in combinations_with_replacement(sorted(candidates), k):
            if sum(c) == target:
                out.add(c)
    return out


rng = random.Random(19)
for case in range(600):
    items = [rng.randint(1, 4) for _ in range(rng.randint(0, 6))]
    got = subsets_unique(items)
    assert len(got) == len(set(got)), ("duplicates", items)
    assert set(got) == brute_subsets(items), ("subsets", items)

    got = permutations_unique(items)
    assert len(got) == len(set(got)), ("perm duplicates", items)
    assert set(got) == set(permutations(sorted(items))), ("perms", items)

    candidates = rng.sample(range(1, 8), rng.randint(1, 4))
    target = rng.randint(1, 14)
    got = combination_sum(candidates, target)
    assert len(got) == len(set(got))
    assert set(got) == brute_combination_sum(candidates, target), ("combination sum", candidates, target)
print("600 random cases: subsets, permutations and combination sum agree with itertools brute force")
```

```text
600 random cases: subsets, permutations and combination sum agree with itertools brute force
```

---

## 12. When backtracking is the wrong tool

Backtracking explores a space that is typically **exponential** (2ⁿ, n!, kⁿ). It is the right tool when:
- you need *all* solutions, or
- constraints prune most of the tree, or
- the problem is small enough (n ≤ ~20 for subsets, ≤ ~10 for permutations).

It is **wrong** when many branches reach **the same subproblem**. Example: the number of ways to climb n stairs taking 1 or 2 steps. Backtracking recomputes the same stairs again and again; Lesson D21 (dynamic programming) stores each answer once:

```python
def ways_backtracking(n):
    calls = 0

    def explore(remaining):
        nonlocal calls
        calls += 1
        if remaining == 0:
            return 1
        if remaining < 0:
            return 0
        return explore(remaining - 1) + explore(remaining - 2)

    return explore(n), calls


def ways_dp(n):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


for n in (10, 20, 30):
    ways, calls = ways_backtracking(n)
    assert ways == ways_dp(n)
    print(f"n={n:>2}  ways={ways:>8}  recursive calls={calls:>9}")
print("n=90 with the loop:", ways_dp(90))
```

```text
n=10  ways=      89  recursive calls=      287
n=20  ways=   10946  recursive calls=    35421
n=30  ways= 1346269  recursive calls=  4356617
n=90 with the loop: 4660046610375530309
```

Counting thirty stairs already takes millions of calls; ninety is hopeless by backtracking but instant with a loop. A quick test: **if two different partial solutions lead to an identical remaining problem, you want DP (or memoization), not backtracking.** If instead you must *list* the solutions, you're stuck enumerating them anyway.

---

## 13. Common mistakes and how to avoid them

1. **Forgetting to undo** (the unchoose step): state leaks between branches and answers become wrong. Pair every `append` with a `pop`, every `add` with a `remove`, every mark with an unmark.
2. **Appending the shared list without copying** (Section 2.1).
3. **Wrong start index**: using `start` instead of `i + 1` allows repeats (fine for "reuse allowed", wrong otherwise); using `0` instead of `start` produces reordered duplicates.
4. **Duplicate handling with `i > 0` instead of `i > start`** (or forgetting to sort first).
5. **Pruning too late**: check the rule *before* recursing, not at the leaves.
6. **Pruning wrongly**: a prune must never remove a branch that contains a valid answer. Test by comparing against a brute-force version (Section 11).
7. **Not stopping after the first solution** when you only need one; or stopping and *undoing* the solution on the way out.
8. **Recursion depth**: the depth equals the number of decisions (usually small), but a 100,000-decision problem needs an explicit stack.
9. **Choosing a bad decision order** (Section 7.1): decide the most constrained thing first.
10. **Expecting backtracking to scale**: exponential is exponential. Check the sizes; look for DP or greedy structure when there are repeated subproblems or an exchange argument.

---

## 14. Where this appears in the real world

- **Constraint solving.** Timetables, shift rosters, exam schedules, seating plans and Sudoku-like puzzles are solved by assigning one variable at a time and backing up on conflict (SAT/CSP solvers do this with clever pruning).
- **Configuration and test generation.** Listing all valid combinations of options (plants × storage locations × valuation classes, feature flags, browser/OS matrices) and rejecting invalid combinations early. In SAP terms: generating every master-data combination that passes the validation rules instead of generating all and filtering.
- **Parsing and pattern matching.** Regular-expression engines try alternatives and back up when a match fails (this is also why some patterns can blow up exponentially: "catastrophic backtracking").
- **Games and puzzles.** Chess/Go move search, maze solving, crosswords, word-search solvers.
- **Compilers and package managers.** Dependency solvers pick a version for each package and back up on conflict (the "resolver" in `pip`).
- **Agentic AI.** A planner that tries a tool call, checks whether the result violates a constraint, and **retracts** to try an alternative is doing backtracking; tree-of-thought style reasoning is a search with pruning by a scoring function.
- **Security and testing.** Enumerating password/ID patterns, combinatorial test case generation.

---

## ✅ Takeaways

- **Backtracking** = build a solution one decision at a time with the template **choose → explore → unchoose**; it is **DFS over a tree of choices** that your recursion creates.
- Reuse one shared `current` path and **undo** each change; **copy** it when recording an answer.
- **Subsets / combinations:** move forward with a `start` index (`i + 1`, or `i` if reuse is allowed). **Permutations:** pick any unused item (`used` array or swaps). **Duplicates:** sort, then skip `items[i] == items[i-1]` when `i > start` (or when the twin is unused for permutations).
- **Prune early**: reject a choice the moment it breaks a rule or cannot reach a solution (sorted `break`, attacked squares, remaining-count limits). Pruning changes the work, never the answer; verify with brute force.
- **Find one** answer by returning `True`/`False` and stopping; **find all** by recording; **count** with a counter; **stream** with a generator.
- Choose the **most constrained decision first** (MRV) for big speed-ups.
- Counts grow as **2ⁿ, n!, Catalan, kⁿ**: always estimate the size before you run. If branches repeat subproblems, switch to dynamic programming (Lesson D21).
- `itertools` covers plain permutations/combinations/product; write your own when constraints must prune.

---

## 🎯 Checkpoint D19

**Q1**

```python
# Q1
def f(n):
    out, cur = [], []
    def go(start):
        out.append(tuple(cur))
        for i in range(start, n):
            cur.append(i)
            go(i + 1)
            cur.pop()
    go(0)
    return out

print(f(3))
print(len(f(5)))
```

**Q2**

```python
# Q2
out, cur = [], []

def go(left, right):
    if left == 0 and right == 0:
        out.append("".join(cur))
        return
    if left > 0:
        cur.append("(")
        go(left - 1, right + 1)
        cur.pop()
    if right > 0:
        cur.append(")")
        go(left, right - 1)
        cur.pop()

go(2, 0)
print(out)
```

**Q3**

```python
# Q3
def count(nums, target):
    calls = 0
    found = 0
    def go(i, total):
        nonlocal calls, found
        calls += 1
        if total == target:
            found += 1
            return
        if total > target or i == len(nums):
            return
        go(i + 1, total + nums[i])
        go(i + 1, total)
    go(0, 0)
    return found, calls

print(count([2, 3, 5], 5))
```

**Q4**

```python
# Q4
result = []
cur = []

def go():
    if len(cur) == 2:
        result.append(cur)          # note: no copy
        return
    for x in "ab":
        cur.append(x)
        go()
        cur.pop()

go()
print(result)
```

**Q5 — explain in words:** In the N-Queens solution we add a queen's column and both diagonals to sets before recursing and remove them afterwards. What would go wrong in the search if the removal were forgotten, and why would the symptom be "missing solutions" rather than "wrong solutions"?

**Q6 — explain in words:** Why does the duplicate-skipping test use `i > start` rather than `i > 0`? Give a concrete example with `[1, 2, 2]` showing a subset that `i > 0` would wrongly lose.

**Q7 — explain in words:** The climbing-stairs problem can be solved by backtracking, yet we say it should not be. What property of the problem makes backtracking wasteful, and what is the alternative?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[(), (0,), (0, 1), (0, 1, 2), (0, 2), (1,), (1, 2), (2,)]
32
```

`go(start)` records the current path at every node, then extends it with each later index. For n = 3 this lists all 8 subsets of `{0, 1, 2}` in depth-first order, and the count for n = 5 is 2⁵ = 32.

**Q2**

```text
['(())', '()()']
```

`left` counts the `(` still to place and `right` counts `)` that are currently allowed (opened but not closed). Two pairs give the 2 balanced strings (the Catalan number for n = 2 is 2).

**Q3**

```text
(2, 13)
```

Two subsets of `[2, 3, 5]` sum to 5: `{2, 3}` and `{5}`, so `found` is 2. The search made 13 calls in all, against the 15 nodes (1 + 2 + 4 + 8) of the full include/skip tree: the stop at `total == target` and the `total > target` check trim only a little on so small an input, but the saving grows quickly with larger lists.

**Q4**

```text
[[], [], [], []]
```

Because `result.append(cur)` stores a reference to the one shared list, and `cur` is emptied by the final pops, all four stored entries are the same empty list. The fix is `result.append(cur[:])`, which would give `[['a','a'], ['a','b'], ['b','a'], ['b','b']]`.

**Q5**

If the column/diagonal entries were left in the sets after returning, the search would still *think* those squares were attacked by a queen that has actually been removed. Later branches would therefore wrongly reject perfectly legal squares. The symptom is **missing** solutions (and sometimes none at all) rather than invalid ones because the stale entries only ever *add* restrictions: nothing is ever allowed that should be forbidden, only the other way round. The first branch might still find an answer, but then every branch after it is progressively more blocked.

**Q6**

`i > start` means "this value was already tried as the first pick *at this level*". `i > 0` would skip any element equal to its left neighbour regardless of level. With `[1, 2, 2]`, after choosing the first `2` (index 1) at one level, the next level starts at `start = 2` and wants the second `2` (index 2) to form the subset `[1, 2, 2]`. With `i > 0`, index 2 is skipped because `items[2] == items[1]`, so the subset `[1, 2, 2]` would be wrongly lost. With `i > start` the second `2` is allowed there (since `i == start`) but is still skipped at the level where the first `2` was already used.

**Q7**

Different partial solutions (first step 1 then 1, or first step 2) reach the **same remaining problem** ("n − 2 stairs left"), so a backtracking search solves the same subproblem again and again, and the number of calls grows exponentially (about 1.6ⁿ). Because we only need the *count* (not a list of paths), the answer to each subproblem can be stored and reused: dynamic programming or memoization computes it in linear time, and for stairs just a loop with two variables.

</details>

**Next: Lesson D20 — Greedy algorithms. When making the best-looking choice at each step is provably enough: interval scheduling, coin change (and when greedy fails), Huffman coding, jump game, and how to argue that a greedy strategy is correct.**

---

# Lesson D20 — Greedy Algorithms

Backtracking (Lesson D19) tries *everything* and undoes mistakes. Dynamic programming (next lesson) remembers answers to avoid redoing work. A **greedy algorithm** is far bolder: at every step it takes **the choice that looks best right now**, never reconsiders it, and moves on. It is usually the shortest, fastest code you will write: often a sort and a single loop.

The catch is that "looks best right now" is only *sometimes* the same as "best overall". The skill in this lesson is knowing **when greedy is provably correct**, how to **argue** it, and how to **catch it when it lies**.

> **Analogy: a cashier giving change.**
> To give you ₹93 in change, the cashier grabs the biggest note that still fits (₹50), then the biggest that still fits in the rest (₹20), and so on. Nobody needs to try all combinations: this habit happens to give the fewest notes for the Indian currency system. But with a strange currency (say, coins of 1, 3 and 4) the same habit gives a *worse* answer for 6. Greedy works because of the **structure of the problem**, not because it is a clever trick.

---

## 1. The two properties that make greedy correct

A greedy algorithm gives the optimal answer when the problem has both:

1. **Greedy-choice property**: some optimal solution *begins with* the greedy choice. (Taking the locally best option never rules out an overall best answer.)
2. **Optimal substructure**: after making that choice, what remains is a smaller problem of the same kind, and its optimal solution combined with the choice is optimal for the whole.

You rarely prove these formally on the job. Practical workflow:

1. Think of a natural greedy rule (usually: *sort by something, then sweep*).
2. Try to **break it** with small examples (see Section 2).
3. **Stress-test** it against a brute-force version on thousands of random inputs (the habit from every lesson in this phase).
4. If you want certainty, give an **exchange argument** (Section 9).

---

## 2. A first look: coin change, and where greedy fails

*Pay an amount using the fewest coins.* The greedy rule: repeatedly take the largest coin that still fits.

```python
def greedy_coins(coins, amount):
    count = 0
    for coin in sorted(coins, reverse=True):
        count += amount // coin
        amount %= coin
    return count if amount == 0 else None


rupees = [1, 2, 5, 10, 20, 50, 100, 200, 500]
print(greedy_coins(rupees, 93))          # 50 + 20 + 20 + 2 + 1
print(greedy_coins(rupees, 1999))
print(greedy_coins([1, 3, 4], 6))        # greedy takes 4 + 1 + 1 = 3 coins ...
```

```text
5
11
3
```

For `[1, 3, 4]` and amount 6 the greedy answer is 3 coins, but `3 + 3` uses only **2**. To *know* whether greedy is right for a coin system we need an oracle. The dependable one is a small dynamic program (a preview of Lesson D21): the best count for amount `a` is `1 + min(best[a - coin])` over coins:

```python
def greedy_coins(coins, amount):
    count = 0
    for coin in sorted(coins, reverse=True):
        count += amount // coin
        amount %= coin
    return count if amount == 0 else None


def best_coins(coins, amount):
    INF = float("inf")
    best = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and best[a - coin] + 1 < best[a]:
                best[a] = best[a - coin] + 1
    return best[amount] if best[amount] != INF else None


def first_failure(coins, limit):
    for amount in range(1, limit + 1):
        if greedy_coins(coins, amount) != best_coins(coins, amount):
            return amount, greedy_coins(coins, amount), best_coins(coins, amount)
    return None


systems = {
    "Indian rupees": [1, 2, 5, 10, 20, 50, 100, 200, 500],
    "US coins": [1, 5, 10, 25],
    "1, 3, 4": [1, 3, 4],
    "1, 5, 10, 12, 25": [1, 5, 10, 12, 25],
}
for name, coins in systems.items():
    result = first_failure(coins, 500)
    print(f"{name:<18} first amount where greedy loses: {result}")
```

```text
Indian rupees      first amount where greedy loses: None
US coins           first amount where greedy loses: None
1, 3, 4            first amount where greedy loses: (6, 3, 2)
1, 5, 10, 12, 25   first amount where greedy loses: (15, 4, 2)
```

The output reads `(amount, greedy coins, optimal coins)`. Real-world currencies are designed so that greedy works; made-up ones often are not. The lesson: **a greedy rule is a hypothesis; test it.**

---

## 3. Interval scheduling: choosing the right sort key

*Given requests with a start and an end time, accept as many non-overlapping requests as possible.* (Two requests may touch: one ending at 5 and one starting at 5 are fine.)

Several greedy rules sound sensible. Only one is correct:

| Rule | Idea | Correct? |
|------|------|---------|
| Earliest **start** first | Get going soon | no |
| **Shortest** first | Short ones leave room | no |
| Fewest **conflicts** first | Least disruptive | no |
| Earliest **finish** first | Free the resource as soon as possible | **yes** |

```python
from itertools import combinations


def schedule(intervals, key):
    chosen, free_at = [], float("-inf")
    for start, end in sorted(intervals, key=key):
        if start >= free_at:
            chosen.append((start, end))
            free_at = end
    return chosen


def conflicts_key_factory(intervals):
    def count(iv):
        return sum(1 for other in intervals if other != iv and other[0] < iv[1] and iv[0] < other[1])
    return count


def brute_best(intervals):
    best = 0
    for k in range(len(intervals) + 1):
        for subset in combinations(sorted(intervals), k):
            if all(subset[i][1] <= subset[i + 1][0] for i in range(len(subset) - 1)):
                best = max(best, k)
    return best


cases = {
    "earliest start loses": [(0, 10), (1, 2), (3, 4), (5, 6)],
    "shortest loses": [(0, 5), (4, 6), (5, 10)],
    "fewest conflicts loses": [(0, 3), (2, 5), (4, 7), (6, 9), (8, 11), (10, 13), (1, 4), (1, 4), (1, 4), (12, 15), (12, 15), (12, 15)],
}
for name, ivs in cases.items():
    by_conflicts = conflicts_key_factory(ivs)
    results = {
        "earliest start": len(schedule(ivs, key=lambda iv: iv[0])),
        "shortest": len(schedule(ivs, key=lambda iv: iv[1] - iv[0])),
        "fewest conflicts": len(schedule(ivs, key=by_conflicts)),
        "earliest finish": len(schedule(ivs, key=lambda iv: iv[1])),
    }
    print(f"{name:<24} {results}  optimal={brute_best(ivs)}")
```

```text
earliest start loses     {'earliest start': 1, 'shortest': 3, 'fewest conflicts': 3, 'earliest finish': 3}  optimal=3
shortest loses           {'earliest start': 2, 'shortest': 1, 'fewest conflicts': 2, 'earliest finish': 2}  optimal=2
fewest conflicts loses   {'earliest start': 4, 'shortest': 4, 'fewest conflicts': 1, 'earliest finish': 4}  optimal=4
```

Earliest finish is optimal on all three, while each of the other rules loses on at least one input. (The third case is built to trap the "fewest conflicts" rule; you can see which rules lose in the output.)

### Why earliest finish works (the intuition)

The request that finishes first leaves the **most room** for everything after it. Any other first choice finishes later (or at the same time), so it can only leave less room. Swapping it for the earliest-finishing request never hurts. This is an *exchange argument*, made precise in Section 9.

---

## 4. More interval problems built on the same idea

### 4.1 Merge overlapping intervals

*Combine all overlapping intervals.* Sort by start; extend the last merged interval when the next one overlaps, otherwise start a new one:

```python
def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:                  # overlaps (or touches) the previous
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


print(merge_intervals([(1, 3), (2, 6), (8, 10), (15, 18)]))
print(merge_intervals([(1, 4), (4, 5)]))                     # touching intervals merge
print(merge_intervals([(1, 10), (2, 3), (4, 5)]))            # one swallows the others
print(merge_intervals([]))
```

```text
[[1, 6], [8, 10], [15, 18]]
[[1, 5]]
[[1, 10]]
[]
```

### 4.2 Minimum removals so the rest don't overlap

The earliest-finish schedule keeps the maximum, so the answer is `n - kept`:

```python
def min_removals(intervals):
    kept, free_at = 0, float("-inf")
    for start, end in sorted(intervals, key=lambda iv: iv[1]):
        if start >= free_at:
            kept += 1
            free_at = end
    return len(intervals) - kept


print(min_removals([(1, 2), (2, 3), (3, 4), (1, 3)]))      # remove (1, 3)
print(min_removals([(1, 2), (1, 2), (1, 2)]))
print(min_removals([(1, 2), (2, 3)]))
```

```text
1
2
0
```

### 4.3 Fewest arrows to burst all balloons

Balloons are horizontal ranges `[start, end]`; an arrow at x bursts every balloon whose range contains x (the ends count). Sort by end and shoot at each end that is not yet covered:

```python
def min_arrows(balloons):
    arrows, arrow_at = 0, float("-inf")
    for start, end in sorted(balloons, key=lambda b: b[1]):
        if start > arrow_at:               # not hit by the last arrow
            arrows += 1
            arrow_at = end                 # shoot as far right as this balloon allows
    return arrows


print(min_arrows([(10, 16), (2, 8), (1, 6), (7, 12)]))
print(min_arrows([(1, 2), (3, 4), (5, 6), (7, 8)]))
print(min_arrows([(1, 2), (2, 3), (3, 4), (4, 5)]))
```

```text
2
4
2
```

### 4.4 Minimum meeting rooms

*How many rooms are needed so that no two overlapping meetings share one?* (Lesson D16 solved this with a heap.) The greedy sweep needs only two sorted lists: every start that comes before the earliest remaining end needs a new room:

```python
def min_rooms(meetings):
    starts = sorted(s for s, _ in meetings)
    ends = sorted(e for _, e in meetings)
    rooms = 0
    j = 0
    for s in starts:
        if s < ends[j]:
            rooms += 1                    # a meeting begins before any earlier one has ended
        else:
            j += 1                        # reuse the room of the earliest-ending meeting
    return rooms


print(min_rooms([(0, 30), (5, 10), (15, 20)]))
print(min_rooms([(7, 10), (2, 4)]))
print(min_rooms([(1, 5), (5, 9), (9, 13)]))
print(min_rooms([(1, 4), (2, 5), (3, 6), (4, 7)]))
```

```text
2
1
1
3
```

---

## 5. Knapsack: fractional versus 0/1 (greedy works for one, not the other)

You have a bag of capacity 50 kg and three items (value, weight): `(60, 10)`, `(100, 20)`, `(120, 30)`.

- **Fractional knapsack** (you may take part of an item, like grain or liquid): greedy by **value per kg** is optimal.
- **0/1 knapsack** (take an item whole or not at all): the same greedy rule can fail.

```python
from fractions import Fraction
from itertools import combinations


def fractional_knapsack(items, capacity):
    total = Fraction(0)
    for value, weight in sorted(items, key=lambda it: Fraction(it[0], it[1]), reverse=True):
        take = min(weight, capacity)
        total += Fraction(value) * take / weight
        capacity -= take
        if capacity == 0:
            break
    return total


def greedy_01(items, capacity):
    total = 0
    for value, weight in sorted(items, key=lambda it: it[0] / it[1], reverse=True):
        if weight <= capacity:
            total += value
            capacity -= weight
    return total


def best_01(items, capacity):
    best = 0
    for k in range(len(items) + 1):
        for subset in combinations(items, k):
            if sum(w for _, w in subset) <= capacity:
                best = max(best, sum(v for v, _ in subset))
    return best


items = [(60, 10), (100, 20), (120, 30)]
print("fractional greedy :", float(fractional_knapsack(items, 50)))
print("0/1 greedy        :", greedy_01(items, 50))
print("0/1 optimal       :", best_01(items, 50))
```

```text
fractional greedy : 240.0
0/1 greedy        : 160
0/1 optimal       : 220
```

Greedy by ratio takes items 1 and 2 (value 160, 30 kg used) and then cannot fit the 30 kg item, though the pair `(100, 20) + (120, 30)` gives 220. When items are **indivisible**, leftover capacity can't be filled with a fraction, and the greedy choice (best ratio first) is no longer safe. 0/1 knapsack needs dynamic programming (Lesson D21).

> **A pattern to remember:** if you may *split* the choice (fractions), greedy tends to work. If choices are *all-or-nothing* with interacting sizes, expect trouble.

---

## 6. Reaching and covering

### 6.1 Jump game: can you reach the end?

`nums[i]` is the farthest you can jump from position `i`. Track the **farthest position reachable so far**; if you are ever standing beyond it, you're stuck:

```python
def can_jump(nums):
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:
            return False                   # position i is unreachable
        farthest = max(farthest, i + jump)
    return True


print(can_jump([2, 3, 1, 1, 4]), can_jump([3, 2, 1, 0, 4]), can_jump([0]), can_jump([0, 1]))
```

```text
True False True False
```

### 6.2 Jump game II: the fewest jumps

Think of BFS levels (Lesson D18) without building a graph: each jump reaches a window of positions; the next jump's window is bounded by the farthest point seen in the current window.

```python
def min_jumps(nums):
    jumps = 0
    window_end = 0            # the farthest we can be after `jumps` jumps
    farthest = 0              # the farthest we could reach with one more jump
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == window_end:   # we've used up this window: take a jump
            jumps += 1
            window_end = farthest
    return jumps


print(min_jumps([2, 3, 1, 1, 4]), min_jumps([2, 3, 0, 1, 4]), min_jumps([1]), min_jumps([1, 1, 1, 1]))
```

```text
2 2 0 3
```

For `[2, 3, 1, 1, 4]`: from index 0 reach up to 2; the best of indices 1–2 is index 1 with reach 4 ≥ end, so two jumps.

### 6.3 Gas station: where can the circular trip start?

`gas[i]` is the fuel available at station `i`, `cost[i]` the fuel to drive to the next. Find a starting station that completes the circuit, or −1. Two greedy facts: if total gas < total cost, it's impossible; otherwise, whenever the tank goes negative, **no station between the start and here can be the start**, so restart from the next station:

```python
def can_complete_circuit(gas, cost):
    if sum(gas) < sum(cost):
        return -1
    tank = start = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1                  # none of the stations so far can start the journey
            tank = 0
    return start


print(can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]))
print(can_complete_circuit([2, 3, 4], [3, 4, 3]))
print(can_complete_circuit([5], [4]))
```

```text
3
-1
0
```

---

## 7. Greedy with sorting: a collection of classics

Most greedy solutions are "sort, then sweep". Each of these has a short justification you can state aloud.

### 7.1 Assign cookies

Each child has a greed factor; each cookie a size; a child is content if cookie ≥ greed. Give the **smallest cookie that satisfies** each child, smallest greed first (never waste a big cookie on a small appetite):

```python
def content_children(greed, cookies):
    greed, cookies = sorted(greed), sorted(cookies)
    child = 0
    for cookie in cookies:
        if child < len(greed) and cookie >= greed[child]:
            child += 1
    return child


print(content_children([1, 2, 3], [1, 1]), content_children([1, 2], [1, 2, 3]), content_children([5], []))
```

```text
1 2 0
```

### 7.2 Boats to save people

Each boat carries at most two people with a total weight limit. Pair the **heaviest** with the **lightest** if they fit; otherwise the heaviest goes alone:

```python
def boats_needed(weights, limit):
    weights.sort()
    light, heavy, boats = 0, len(weights) - 1, 0
    while light <= heavy:
        if weights[light] + weights[heavy] <= limit:
            light += 1                       # the lightest fits with the heaviest
        heavy -= 1                           # the heaviest always leaves
        boats += 1
    return boats


print(boats_needed([3, 2, 2, 1], 3), boats_needed([3, 5, 3, 4], 5), boats_needed([], 10))
```

```text
3 4 0
```

(Two-pointer technique from Lesson D5, applied to a sorted list.)

### 7.3 Candy: satisfy neighbours in two passes

Children in a line have ratings; each gets ≥ 1 candy; a child with a higher rating than a neighbour must get more than that neighbour. Do a left-to-right pass and a right-to-left pass, then take the maximum for each child:

```python
def candies(ratings):
    n = len(ratings)
    give = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            give[i] = give[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            give[i] = max(give[i], give[i + 1] + 1)
    return sum(give), give


print(candies([1, 0, 2]))
print(candies([1, 2, 2]))
print(candies([1, 3, 4, 5, 2]))
```

```text
(5, [2, 1, 2])
(4, [1, 2, 1])
(11, [1, 2, 3, 4, 1])
```

### 7.4 Partition labels

Cut a string into as many parts as possible so that each letter appears in at most one part. Remember each letter's last position, and close a part when the sweep reaches the farthest last-position seen:

```python
def partition_labels(s):
    last = {ch: i for i, ch in enumerate(s)}
    sizes, start, end = [], 0, 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            sizes.append(end - start + 1)
            start = i + 1
    return sizes


print(partition_labels("ababcbacadefegdehijhklij"))
print(partition_labels("eccbbbbdec"))
```

```text
[9, 7, 8]
[10]
```

### 7.5 Remove k digits to make the smallest number

Scan left to right with a stack (Lesson D8): while the new digit is *smaller* than the stack's top, popping the top makes the number smaller, so pop (up to k times):

```python
def remove_k_digits(num, k):
    stack = []
    for digit in num:
        while k and stack and stack[-1] > digit:
            stack.pop()
            k -= 1
        stack.append(digit)
    if k:
        stack = stack[:-k]                     # still need to remove: drop from the (largest) end
    return "".join(stack).lstrip("0") or "0"


print(remove_k_digits("1432219", 3), remove_k_digits("10200", 1), remove_k_digits("10", 2), remove_k_digits("112", 1))
```

```text
1219 200 0 11
```

### 7.6 Largest number from a list

Which order of `[3, 30, 34, 5, 9]` gives the biggest concatenation? Compare two numbers `a`, `b` by whether `a+b` or `b+a` is bigger (as strings). The sort order is the greedy:

```python
from functools import cmp_to_key


def largest_number(nums):
    words = [str(n) for n in nums]
    words.sort(key=cmp_to_key(lambda a, b: -1 if a + b > b + a else (1 if a + b < b + a else 0)))
    result = "".join(words)
    return "0" if result[0] == "0" else result


print(largest_number([3, 30, 34, 5, 9]))
print(largest_number([10, 2]))
print(largest_number([0, 0]))
```

```text
9534330
210
0
```

Sorting the plain strings in descending order would give `9, 5, 34, 30, 3` and the number `9534303`, which is smaller than `9534330`. The pairwise comparison (`"330"` beats `"303"`, so `3` goes before `30`) is the heart of the solution.

### 7.7 Best time to buy and sell stock (many transactions allowed)

Capture every rise: sum the positive day-to-day differences.

```python
def max_profit(prices):
    return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))


print(max_profit([7, 1, 5, 3, 6, 4]), max_profit([1, 2, 3, 4, 5]), max_profit([7, 6, 4, 3, 1]))
```

```text
7 4 0
```

---

## 8. Scheduling with deadlines

### 8.1 Minimise the maximum lateness

Each job has a duration and a deadline; run them one after another. The *lateness* of a job is how much later than its deadline it finishes (0 if on time). To minimise the **worst** lateness, run jobs in order of **earliest deadline first** (EDF):

```python
from itertools import permutations


def max_lateness(order):
    time, worst = 0, 0
    for duration, deadline in order:
        time += duration
        worst = max(worst, time - deadline)
    return worst


jobs = [(3, 6), (2, 8), (1, 9), (4, 9), (3, 14), (2, 15)]
edf = sorted(jobs, key=lambda job: job[1])
print("EDF order       :", edf)
print("EDF max lateness:", max_lateness(edf))
print("worst possible  :", max(max_lateness(p) for p in permutations(jobs)))
print("best by brute   :", min(max_lateness(p) for p in permutations(jobs)))
```

```text
EDF order       : [(3, 6), (2, 8), (1, 9), (4, 9), (3, 14), (2, 15)]
EDF max lateness: 1
worst possible  : 9
best by brute   : 1
```

### 8.2 Job sequencing: maximise profit with deadlines

Each job takes one time slot and pays a profit if finished by its deadline (slots are 1, 2, 3 …). Process jobs by **highest profit first**, putting each into the **latest free slot** at or before its deadline:

```python
def job_sequencing(jobs):
    # jobs: (name, deadline, profit)
    max_deadline = max(deadline for _, deadline, _ in jobs)
    slots = [None] * (max_deadline + 1)               # slots[1..max_deadline]
    total = 0
    for name, deadline, profit in sorted(jobs, key=lambda j: j[2], reverse=True):
        for slot in range(min(deadline, max_deadline), 0, -1):
            if slots[slot] is None:
                slots[slot] = name
                total += profit
                break
    return total, slots[1:]


jobs = [("a", 2, 100), ("b", 1, 19), ("c", 2, 27), ("d", 1, 25), ("e", 3, 15)]
print(job_sequencing(jobs))
```

```text
(142, ['c', 'a', 'e'])
```

Jobs `a` and `c` take slots 2 and 1 (profit 127), and `e` takes slot 3; `d` and `b` find their slots (1) taken.

---

## 9. Huffman coding: greedy compression

Fixed-length codes spend the same number of bits on every symbol. **Huffman coding** gives frequent symbols short codes and rare ones long codes, such that no code is the start of another (a **prefix-free** code, so decoding is unambiguous). Greedy rule: repeatedly **merge the two least frequent** items into one; the merges form a tree whose paths are the codes. We need a min-heap (Lesson D16):

```python
import heapq
from collections import Counter


def huffman_codes(text):
    frequency = Counter(text)
    if len(frequency) == 1:                               # one distinct symbol: give it a 1-bit code
        return {next(iter(frequency)): "0"}
    heap = [(count, i, symbol) for i, (symbol, count) in enumerate(sorted(frequency.items()))]
    heapq.heapify(heap)
    tie = len(heap)
    while len(heap) > 1:
        c1, _, left = heapq.heappop(heap)                 # the two rarest
        c2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (c1 + c2, tie, (left, right)))
        tie += 1
    codes = {}

    def walk(node, prefix):
        if isinstance(node, str):
            codes[node] = prefix
        else:
            walk(node[0], prefix + "0")
            walk(node[1], prefix + "1")

    walk(heap[0][2], "")
    return codes


def encode(text, codes):
    return "".join(codes[ch] for ch in text)


def decode(bits, codes):
    reverse = {code: symbol for symbol, code in codes.items()}
    out, current = [], ""
    for bit in bits:
        current += bit
        if current in reverse:
            out.append(reverse[current])
            current = ""
    return "".join(out)


text = "abracadabra"
codes = huffman_codes(text)
for symbol, code in sorted(codes.items(), key=lambda kv: (len(kv[1]), kv[0])):
    print(f"{symbol!r}: {code}")
bits = encode(text, codes)
print("encoded:", bits)
print("bits used:", len(bits), "| fixed 3-bit codes would use:", 3 * len(text))
print("decoded correctly:", decode(bits, codes) == text)
```

```text
'a': 0
'b': 110
'c': 100
'd': 101
'r': 111
encoded: 01101110100010101101110
bits used: 23 | fixed 3-bit codes would use: 33
decoded correctly: True
```

A `heapq` entry such as `(count, i, symbol)` includes a unique counter `i` so that two entries with the same count never get compared by the symbol/tuple in the third position (the tie-break trick from Lesson D16).

Checks we can make: no code is a prefix of another; the total size is at least the information-theoretic minimum (the **entropy**) and within one bit per symbol of it:

```python
import heapq
import math
import random
from collections import Counter


def huffman_codes(text):
    frequency = Counter(text)
    if len(frequency) == 1:
        return {next(iter(frequency)): "0"}
    heap = [(count, i, symbol) for i, (symbol, count) in enumerate(sorted(frequency.items()))]
    heapq.heapify(heap)
    tie = len(heap)
    while len(heap) > 1:
        c1, _, left = heapq.heappop(heap)
        c2, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (c1 + c2, tie, (left, right)))
        tie += 1
    codes = {}

    def walk(node, prefix):
        if isinstance(node, str):
            codes[node] = prefix
        else:
            walk(node[0], prefix + "0")
            walk(node[1], prefix + "1")

    walk(heap[0][2], "")
    return codes


rng = random.Random(20)
for case in range(300):
    alphabet = "abcdefgh"[: rng.randint(2, 8)]
    weights = [rng.randint(1, 20) for _ in alphabet]
    text = "".join(rng.choices(alphabet, weights, k=rng.randint(20, 200)))
    codes = huffman_codes(text)
    values = list(codes.values())
    assert not any(a != b and b.startswith(a) for a in values for b in values), "not prefix-free"
    frequency = Counter(text)
    n = len(text)
    total_bits = sum(len(codes[ch]) * c for ch, c in frequency.items())
    entropy_bits = -sum(c * math.log2(c / n) for c in frequency.values())
    assert entropy_bits - 1e-9 <= total_bits <= entropy_bits + n, (total_bits, entropy_bits, n)
print("300 random texts: codes are prefix-free and within one bit per symbol of the entropy limit")

sample = "the quick brown fox jumps over the lazy dog " * 20
codes = huffman_codes(sample)
size = sum(len(codes[ch]) for ch in sample)
print(f"{len(sample)} characters: 8-bit = {len(sample) * 8} bits, Huffman = {size} bits ({size / (len(sample) * 8):.0%})")
```

```text
300 random texts: codes are prefix-free and within one bit per symbol of the entropy limit
880 characters: 8-bit = 7040 bits, Huffman = 3880 bits (55%)
```

Huffman coding is one ingredient of ZIP, gzip and PNG compression.

---

## 10. How to argue that a greedy rule is correct

### 10.1 The exchange argument

Take any optimal solution **O** that differs from the greedy solution **G**. Show you can *swap* one piece of O for the corresponding piece of G without making O worse. Repeat until O becomes G. So G is at least as good as an optimal solution.

For interval scheduling: let `g` be the request that finishes first, and let `o` be the first request in some optimal schedule O. Since `g` finishes no later than `o`, replacing `o` with `g` still doesn't overlap with the second request of O. The new schedule has the same size, so it's also optimal and starts with `g`. Therefore **some optimal solution starts with the greedy choice**, and the same logic applies to what is left.

We can *test* that claim by machine: for random inputs, list **every** optimal schedule and confirm that swapping its first request for the greedy first pick keeps it valid and optimal:

```python
import random
from itertools import combinations


def valid(schedule):
    ordered = sorted(schedule, key=lambda iv: iv[1])
    return all(ordered[i][1] <= ordered[i + 1][0] for i in range(len(ordered) - 1))


def all_optimal_schedules(intervals):
    best_size, best = 0, []
    for k in range(len(intervals) + 1):
        for subset in combinations(intervals, k):
            if valid(subset):
                if k > best_size:
                    best_size, best = k, [subset]
                elif k == best_size:
                    best.append(subset)
    return best_size, best


rng = random.Random(7)
checked = 0
for case in range(300):
    n = rng.randint(1, 7)
    intervals = []
    for _ in range(n):
        start = rng.randint(0, 10)
        intervals.append((start, start + rng.randint(1, 5)))
    intervals = list(dict.fromkeys(intervals))
    greedy_first = min(intervals, key=lambda iv: iv[1])
    size, optimal = all_optimal_schedules(intervals)
    for schedule in optimal:
        first = min(schedule, key=lambda iv: iv[1])
        swapped = [greedy_first] + [iv for iv in schedule if iv != first]
        assert valid(swapped) and len(swapped) == size, (intervals, schedule)
        checked += 1
print(f"exchange step held for all {checked} optimal schedules over 300 random inputs")
```

```text
exchange step held for all 680 optimal schedules over 300 random inputs
```

### 10.2 "Greedy stays ahead"

Another style: show that after each step, the greedy solution is **at least as good as any other** partial solution (for example, "after k jumps the greedy has reached at least as far as any other strategy"). By induction it stays ahead to the end. The jump-game algorithm in Section 6 is exactly this argument.

### 10.3 When it can't be proved: look for a counterexample

If you cannot find the exchange, try to *construct* a counterexample: very small inputs, ties, an extreme item that fools the rule. The coin system `[1, 3, 4]` and the 0/1 knapsack were found this way. Then switch to dynamic programming (Lesson D21).

---

## 11. Stress-testing greedy algorithms

The brute-force oracles: all subsets for scheduling, all orders for lateness, a dynamic program for jumps, and counting covered unit cells for merged intervals.

```python
import random
from itertools import combinations, permutations


def max_non_overlapping(intervals):
    chosen, free_at = 0, float("-inf")
    for start, end in sorted(intervals, key=lambda iv: iv[1]):
        if start >= free_at:
            chosen += 1
            free_at = end
    return chosen


def brute_non_overlapping(intervals):
    best = 0
    for k in range(len(intervals) + 1):
        for subset in combinations(intervals, k):
            ordered = sorted(subset)
            if all(ordered[i][1] <= ordered[i + 1][0] for i in range(len(ordered) - 1)):
                best = max(best, k)
    return best


def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def brute_merge(intervals):
    covered = sorted({x for s, e in intervals for x in range(s, e)})
    runs = []
    for x in covered:
        if runs and runs[-1][1] == x:
            runs[-1][1] = x + 1
        else:
            runs.append([x, x + 1])
    return runs


def can_jump(nums):
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + jump)
    return True


def min_jumps(nums):
    jumps = window_end = farthest = 0
    for i in range(len(nums) - 1):
        farthest = max(farthest, i + nums[i])
        if i == window_end:
            jumps += 1
            window_end = farthest
    return jumps


def dp_jumps(nums):
    INF = float("inf")
    best = [INF] * len(nums)
    best[0] = 0
    for i in range(len(nums)):
        for step in range(1, nums[i] + 1):
            if i + step < len(nums):
                best[i + step] = min(best[i + step], best[i] + 1)
    return best[-1]


def max_lateness(order):
    time = worst = 0
    for duration, deadline in order:
        time += duration
        worst = max(worst, time - deadline)
    return worst


rng = random.Random(2020)
for case in range(500):
    n = rng.randint(0, 8)
    intervals = []
    for _ in range(n):
        s = rng.randint(0, 12)
        intervals.append((s, s + rng.randint(1, 5)))
    assert max_non_overlapping(intervals) == brute_non_overlapping(intervals), intervals
    assert merge_intervals(intervals) == brute_merge(intervals), intervals

    nums = [rng.randint(0, 4) for _ in range(rng.randint(1, 9))]
    reachable = dp_jumps(nums) != float("inf")
    assert can_jump(nums) == reachable, nums
    if reachable:
        assert min_jumps(nums) == dp_jumps(nums), nums

    jobs = [(rng.randint(1, 5), rng.randint(1, 20)) for _ in range(rng.randint(1, 6))]
    edf = sorted(jobs, key=lambda j: j[1])
    assert max_lateness(edf) == min(max_lateness(p) for p in permutations(jobs)), jobs
print("500 random cases: scheduling, merging, jump game, jumps and lateness agree with brute force")
```

```text
500 random cases: scheduling, merging, jump game, jumps and lateness agree with brute force
```

---

## 12. Greedy, backtracking and DP: how to choose

| Question | Strategy |
|----------|----------|
| Must I list **all** solutions? | backtracking |
| Is there a **local rule that is provably safe** (a sort key, a priority)? | greedy |
| Do different choices lead to the **same sub-problem** (overlapping subproblems) and the best answer is needed? | dynamic programming |
| Choices can be undone cheaply and constraints prune the tree? | backtracking |

A reliable workflow when you meet a new optimisation problem:

1. Write an obviously-correct (even exponential) **brute force**.
2. Guess a greedy rule and **race it against the brute force** on random small inputs.
3. If it survives, you likely have a greedy solution (add the exchange argument if the stakes are high).
4. If it fails, look at the *smallest failing input*: it usually shows what state the greedy rule forgot, which tells you what a DP must remember.

---

## 13. Common mistakes and how to avoid them

1. **Assuming greedy works** because the rule sounds natural (coin change with arbitrary coins, 0/1 knapsack, "shortest first" scheduling). Always test.
2. **Sorting by the wrong key**: for intervals, sort by *end* to maximise count, by *start* to merge.
3. **Open versus closed intervals**: decide whether touching intervals conflict (`>=` versus `>`) and be consistent.
4. **Ties and equal keys**: make sure ties cannot break the argument (use a secondary key when needed).
5. **Not handling the empty input** or a single element.
6. **Floating-point ratios** (value per weight) can give wrong ties; use `Fraction` or cross-multiplication when exactness matters.
7. **Mutating the caller's list** by sorting in place: sort a copy unless the caller expects it.
8. **Mixing up "maximum number of items" with "maximum total value"**: they need different greedy rules (earliest finish versus highest profit with deadlines).
9. **Greedy on graphs with negative weights** (Dijkstra is greedy and needs non-negative weights, Lesson D18).
10. **Believing a passing set of hand examples is a proof.** Random testing against brute force is cheap: use it.

---

## 14. Where this appears in the real world

- **Operating systems and schedulers.** Earliest-deadline-first and shortest-job-first style policies; interval scheduling for bookings, meeting rooms and machine allocation (the "double-booking" check in any calendar system is a sort and a sweep).
- **Compression and encoding.** Huffman coding inside ZIP, gzip, PNG and JPEG; prefix codes in network protocols.
- **Networks.** Kruskal's and Prim's minimum spanning trees (Lesson D17) and Dijkstra's shortest paths (Lesson D18) are greedy; so is routing with a "best next hop" rule.
- **Finance and supply chain.** Cash-note/coin dispensing in an ATM (for canonical currency systems), fractional resource allocation (a budget split across divisible resources), loading trucks by value density when loads are divisible.
- **SAP and business operations.** Picking and wave planning by earliest due date; batch-job scheduling with deadlines; dunning and payment runs that clear the oldest invoices first; ATP checks that allocate stock to earliest requirement first.
- **Agentic AI.** A planner that always runs the cheapest or highest-value tool call first, or greedy decoding in language models (always pick the most likely next token: fast, locally best, and sometimes not globally best, which is why beam search exists).
- **Text and data tools.** Line wrapping that fills each line as much as possible, tokenisers that take the longest matching vocabulary entry, packing items into fixed-size containers.

---

## ✅ Takeaways

- A **greedy algorithm** makes the best-looking choice at each step and never revisits it; it is correct only when the problem has the **greedy-choice property** and **optimal substructure**.
- Most greedy solutions are **sort, then sweep** (often with a heap or a two-pointer pass), giving O(n log n) or better.
- **Interval scheduling**: sort by **end time** to maximise how many fit; by **start** to merge; the sweep with two sorted lists counts rooms.
- **Fractional knapsack** (splittable) is greedy by ratio; **0/1 knapsack** and **arbitrary-coin change** are not greedy problems and need DP.
- **Reach/cover** problems (jump game, gas station) keep a running "farthest reachable" or "tank" value and let it decide when to commit.
- **Huffman coding** merges the two rarest symbols repeatedly using a min-heap, giving an optimal prefix-free code.
- **Prove** with an *exchange argument* or *greedy stays ahead*; **test** by racing the greedy against a brute-force oracle on thousands of random small inputs; hunt for the **smallest counterexample** when it fails.
- If different choices lead to the same subproblem and a local rule won't do, move on to dynamic programming.

---

## 🎯 Checkpoint D20

**Q1**

```python
# Q1
def greedy(coins, amount):
    count = 0
    for c in sorted(coins, reverse=True):
        count += amount // c
        amount %= c
    return count

print(greedy([1, 5, 10], 28), greedy([1, 3, 4], 6), greedy([1, 10, 25], 30))
```

**Q2**

```python
# Q2
jobs = [(1, 3), (2, 5), (3, 4), (5, 9)]     # (start, end)
chosen, free = [], 0
for s, e in sorted(jobs, key=lambda j: j[1]):
    if s >= free:
        chosen.append((s, e))
        free = e
print(chosen)
```

**Q3**

```python
# Q3
def can_jump(nums):
    far = 0
    for i, j in enumerate(nums):
        if i > far:
            return False
        far = max(far, i + j)
    return True

print(can_jump([1, 1, 0, 1]), can_jump([2, 0, 0, 1]), can_jump([4, 0, 0, 0, 0]))
```

**Q4**

```python
# Q4
def merge(iv):
    out = []
    for s, e in sorted(iv):
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out

print(merge([(5, 8), (1, 3), (2, 4), (8, 9), (12, 13)]))
```

**Q5 — explain in words:** For the coin system `[1, 3, 4]` and the amount 6, show the greedy answer and the optimal answer, and explain which of the two greedy properties is missing.

**Q6 — explain in words:** Why does "pick the interval that finishes earliest" beat "pick the shortest interval"? Describe a small input where the shortest-first rule loses.

**Q7 — explain in words:** The fractional knapsack has a greedy solution but the 0/1 knapsack does not. What is it about being allowed to take a fraction that makes the greedy rule safe?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
6 3 6
```

For `[1, 5, 10]` and 28: 10 + 10 + 5 + 1 + 1 + 1 = 6 coins. For `[1, 3, 4]` and 6: 4 + 1 + 1 = 3 coins (the optimum is 2). For `[1, 10, 25]` and 30: greedy takes 25 + five 1s = 6 coins, but 10 + 10 + 10 = 3 coins is better, so greedy is wrong for that system too.

**Q2**

```text
[(1, 3), (3, 4), (5, 9)]
```

Sorted by end time: `(1, 3)`, `(3, 4)`, `(2, 5)`, `(5, 9)`. Take `(1, 3)`; `(3, 4)` starts at 3 ≥ 3 so take it; `(2, 5)` starts at 2 < 4 so skip; `(5, 9)` starts at 5 ≥ 4 so take it. Three non-overlapping jobs.

**Q3**

```text
False False True
```

`[1, 1, 0, 1]`: index 0 reaches 1, index 1 reaches 2, index 2 adds nothing, so the farthest reach stays at 2 and index 3 is out of range: `False`. `[2, 0, 0, 1]`: index 0 reaches 2 and indices 1 and 2 add nothing, so index 3 is out of range: `False`. `[4, 0, 0, 0, 0]`: the first jump already reaches the end: `True`.

**Q4**

```text
[[1, 4], [5, 9], [12, 13]]
```

Sorted: `(1, 3), (2, 4), (5, 8), (8, 9), (12, 13)`. `(1, 3)` and `(2, 4)` overlap into `[1, 4]`; `(5, 8)` and `(8, 9)` touch at 8, so they merge into `[5, 9]`; `(12, 13)` stands alone.

**Q5**

Greedy takes the biggest coin first: 4, leaving 2, then 1 + 1, for **3 coins**. The optimal answer is 3 + 3 = **2 coins**. The **greedy-choice property** is missing: no optimal solution for 6 begins with the coin 4, so taking the locally biggest coin rules out the best answer. (Optimal substructure still holds, which is why the DP over amounts works.)

**Q6**

The request that finishes earliest frees the resource soonest, leaving the most room for everything else; a short request may sit in the middle of the timeline and block two others. Example: `(0, 5)`, `(4, 6)`, `(5, 10)`. The shortest is `(4, 6)` (length 2), which overlaps both others, so the shortest-first rule schedules only 1 request. Earliest-finish takes `(0, 5)` and then `(5, 10)`, which is 2 requests, the optimum.

**Q7**

With fractions, the best ratio item can always be taken until the knapsack is full or the item is gone, and any leftover room is filled with the next best ratio. Capacity is never wasted, so taking the highest value per kilogram first is provably optimal (swapping any weight of a lower-ratio item for the same weight of a higher-ratio item can only raise the value). With whole items, a high-ratio item might leave an awkward gap that no remaining item can fill, so a lower-ratio combination can fill the bag better. The leftover space is the interaction that greedy can't see.

</details>

**Next: Lesson D21 — Dynamic programming. Remembering the answers to overlapping subproblems: memoization and tabulation, climbing stairs, house robber, coin change, knapsack, longest common subsequence, edit distance, longest increasing subsequence, grid paths, and a method for recognising and designing a DP.**

---

# Lesson D21 — Dynamic Programming

Dynamic programming (DP) has a fearsome reputation, and it deserves a gentler introduction. Here is the whole idea in one sentence: **if a recursive solution keeps solving the same small problems over and over, solve each one once, write the answer down, and look it up next time.**

Lesson D19 ended with the stairs problem: plain recursion made millions of calls to compute a number a ten-line loop gets instantly. DP is the cure. It is the most important tool for *optimisation* and *counting* problems where greedy (Lesson D20) fails and backtracking (Lesson D19) is too slow.

> **Analogy: a notebook beside your exam paper.**
> You're asked to add a long column of numbers that contains the same sub-sums many times. A careless student recomputes every sub-sum from scratch each time it appears. A sensible student writes each sub-sum in a notebook the first time and glances at the notebook afterwards. The arithmetic is identical; the second student just never repeats work. DP is the notebook.

---

## 1. The problem DP solves: repeated subproblems

Fibonacci is the classic. Each number is the sum of the two before it, and the naive recursion recalculates the same values again and again. Let's measure the waste instead of arguing about it:

```python
def fib_naive(n, counter):
    counter[0] += 1
    if n < 2:
        return n
    return fib_naive(n - 1, counter) + fib_naive(n - 2, counter)


for n in (10, 20, 25, 30):
    counter = [0]
    value = fib_naive(n, counter)
    print(f"fib({n:>2}) = {value:>7}   calls = {counter[0]:>8}")
```

```text
fib(10) =      55   calls =      177
fib(20) =    6765   calls =    21891
fib(25) =   75025   calls =   242785
fib(30) =  832040   calls =  2692537
```

The number of calls grows by about 1.6× for each +1 in n: exponential. Yet there are only n + 1 *different* questions (`fib(0)` … `fib(n)`). The call tree for `fib(5)` shows the repetition:

```text
                    fib(5)
                  /        \
             fib(4)          fib(3)           <- fib(3) is solved twice
            /     \          /    \
        fib(3)   fib(2)   fib(2)  fib(1)      <- fib(2) is solved three times
        /   \     /  \     /  \
    fib(2) fib(1) ...
```

Two properties together make a problem a DP candidate:

1. **Overlapping subproblems**: the recursion asks the same question many times.
2. **Optimal substructure**: the answer to a big question can be built from the answers to smaller ones.

---

## 2. Two ways to write it: memoization and tabulation

### 2.1 Top-down: memoization

Keep the recursion exactly as it is, but **store each result in a dictionary** the first time it's computed and return the stored value afterwards:

```python
def fib_memo(n, memo=None, counter=None):
    if memo is None:
        memo = {}
    counter[0] += 1
    if n < 2:
        return n
    if n in memo:
        return memo[n]                                # already solved: look it up
    memo[n] = fib_memo(n - 1, memo, counter) + fib_memo(n - 2, memo, counter)
    return memo[n]


for n in (10, 20, 30, 90):
    counter = [0]
    value = fib_memo(n, counter=counter)
    print(f"fib({n:>2}) = {value:>20}   calls = {counter[0]:>4}")
```

```text
fib(10) =                   55   calls =   19
fib(20) =                 6765   calls =   39
fib(30) =               832040   calls =   59
fib(90) =  2880067194370816120   calls =  179
```

Calls grow like 2n − 1 instead of 1.6ⁿ: `fib(90)` takes 179 calls where the naive version would need on the order of 10¹⁹.

Python can do the bookkeeping for you with a decorator (Lesson D11):

```python
from functools import cache


@cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(90), fib(200))
print(fib.cache_info())
```

```text
2880067194370816120 280571172992510140037611932413038677189525
CacheInfo(hits=199, misses=201, maxsize=None, currsize=201)
```

`cache_info()` shows how many questions were *hits* (answered from the notebook) and *misses* (actually computed).

### 2.2 Bottom-up: tabulation

Instead of starting from the big question and recursing down, start from the smallest questions and **fill a table upwards** until you reach the answer. No recursion, no recursion limit:

```python
def fib_table(n):
    if n < 2:
        return n
    table = [0] * (n + 1)
    table[1] = 1
    for i in range(2, n + 1):
        table[i] = table[i - 1] + table[i - 2]       # each cell uses cells already filled
    return table[n]


print(fib_table(10), fib_table(90))
```

```text
55 2880067194370816120
```

### 2.3 Space optimisation

`table[i]` only needs the previous **two** cells. Keep just those:

```python
def fib_two_vars(n):
    previous, current = 0, 1
    for _ in range(n):
        previous, current = current, previous + current
    return previous


print(fib_two_vars(10), fib_two_vars(90), fib_two_vars(1000) % 10**9)
```

```text
55 2880067194370816120 849228875
```

Time O(n), memory O(1). This "keep only the last few rows" move recurs throughout the lesson.

### 2.4 Which to use?

| | Top-down (memoization) | Bottom-up (tabulation) |
|---|---|---|
| Code | the recursion you already wrote plus a cache | loops over a table |
| Computes | only the subproblems actually needed | all subproblems in the table |
| Recursion limit | can be hit for deep chains (n ≈ 1000+) | none |
| Speed | function-call overhead | usually faster |
| Space optimisation | harder | easy (keep last rows) |

A very good habit: **write the recursion first** (it's easiest to get right), add `@cache`, test it, and convert to a table only if you need speed or hit the depth limit.

---

## 3. The five-step method

Every DP problem yields to the same questions. Memorise this list:

1. **State**: what small set of numbers uniquely describes a subproblem? (`i` = "using the first i items"; `(i, j)` = "the first i characters of A and the first j of B"; `(i, remaining)`.)
2. **Meaning**: say in a sentence what `dp[state]` stores. ("`dp[i]` is the fewest coins to make amount `i`.")
3. **Recurrence**: how does `dp[state]` depend on smaller states? (The core idea; usually "try each last choice".)
4. **Base cases**: the smallest states whose answers you know directly.
5. **Order and answer**: in what order to compute (smaller first), and which cell holds the final answer?

We'll apply this to each problem below.

---

## 4. One-dimensional DP

### 4.1 Climbing stairs (counting)

*How many ways to climb n stairs taking 1 or 2 steps at a time?*

1. State: `i` stairs remaining. 2. `ways[i]` = number of ways to climb exactly `i` stairs. 3. The last step was 1 or 2: `ways[i] = ways[i-1] + ways[i-2]`. 4. `ways[0] = 1` (do nothing), `ways[1] = 1`. 5. Answer `ways[n]`.

```python
def climb(n, steps=(1, 2)):
    ways = [0] * (n + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        ways[i] = sum(ways[i - s] for s in steps if i - s >= 0)
    return ways[n]


print([climb(n) for n in range(1, 11)])
print(climb(10, steps=(1, 2, 3)), climb(50), climb(90))
```

```text
[1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
274 20365011074 4660046610375530309
```

The "taking 1, 2 or 3 steps" variant needed only a different `steps` tuple; the method did the rest.

### 4.2 House robber (optimisation on a line)

*Houses in a row hold money; robbing two adjacent houses sets off an alarm. What is the most you can take?*

State: first `i` houses. `best[i]` = the most from houses `0..i-1`. For house `i-1`: skip it (`best[i-1]`) or rob it (`best[i-2] + money[i-1]`). Take the maximum.

```python
def rob(money):
    take_prev2, take_prev1 = 0, 0                    # best[i-2], best[i-1]
    for amount in money:
        take_prev2, take_prev1 = take_prev1, max(take_prev1, take_prev2 + amount)
    return take_prev1


print(rob([2, 7, 9, 3, 1]), rob([1, 2, 3, 1]), rob([5]), rob([]))
```

```text
12 4 5 0
```

For `[2, 7, 9, 3, 1]` the best is `2 + 9 + 1 = 12`.

**Circular street (first and last are neighbours):** you can't rob both ends, so solve twice (without the first, without the last) and take the larger:

```python
def rob_line(money):
    a = b = 0
    for amount in money:
        a, b = b, max(b, a + amount)
    return b


def rob_circle(money):
    if len(money) == 1:
        return money[0]
    return max(rob_line(money[1:]), rob_line(money[:-1]))


print(rob_circle([2, 3, 2]), rob_circle([1, 2, 3, 1]), rob_circle([9]))
```

```text
3 4 9
```

### 4.3 Recovering the choices, not just the value

The table gives the best *value*; to learn *which houses*, walk back through the table. This "reconstruction" works the same way in every DP:

```python
def rob_with_houses(money):
    n = len(money)
    best = [0] * (n + 1)
    for i in range(1, n + 1):
        take = (best[i - 2] if i >= 2 else 0) + money[i - 1]
        best[i] = max(best[i - 1], take)
    chosen, i = [], n
    while i > 0:
        take = (best[i - 2] if i >= 2 else 0) + money[i - 1]
        if take >= best[i - 1] and take == best[i]:
            chosen.append(i - 1)                      # house i-1 was robbed
            i -= 2
        else:
            i -= 1
    return best[n], sorted(chosen)


money = [2, 7, 9, 3, 1]
total, houses = rob_with_houses(money)
print(total, houses, [money[h] for h in houses])
```

```text
12 [0, 2, 4] [2, 9, 1]
```

### 4.4 Maximum subarray (Kadane's algorithm)

*Find the contiguous slice with the largest sum.* State: the best sum of a slice that **ends at** position `i`. Either extend the previous slice or start fresh at `i`:

```python
def max_subarray(nums):
    best_ending_here = best = nums[0]
    for x in nums[1:]:
        best_ending_here = max(x, best_ending_here + x)      # extend, or start over
        best = max(best, best_ending_here)
    return best


print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
print(max_subarray([5, 4, -1, 7, 8]), max_subarray([-3, -1, -2]), max_subarray([7]))
```

```text
6
23 -1 7
```

Compare with the sliding window of Lesson D6, which broke on negative numbers: this DP handles them in one pass.

### Take a moment and predict it

For `ways = climb(n, steps=(1, 3, 4))`, what are the values for n = 0 … 6? (Use `ways[i] = ways[i-1] + ways[i-3] + ways[i-4]`, skipping negative indices.)

```python
def climb(n, steps):
    ways = [0] * (n + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        ways[i] = sum(ways[i - s] for s in steps if i - s >= 0)
    return ways


print(climb(6, (1, 3, 4)))
```

Take a moment and predict it.

```text
[1, 1, 1, 2, 4, 6, 9]
```

`ways[1] = 1` (only 1), `ways[2] = 1` (1+1), `ways[3] = ways[2] + ways[0] = 2`, `ways[4] = ways[3] + ways[1] + ways[0] = 4`, and so on.

---

## 5. Coin change, done properly

*Fewest coins to make an amount, with any denominations.* Greedy (Lesson D20) fails for coins like `[1, 3, 4]`; DP never does.

State: amount `a`. `dp[a]` = fewest coins that make exactly `a`. Recurrence: try each coin as the **last** coin: `dp[a] = 1 + min(dp[a - coin])`. Base: `dp[0] = 0`. Unreachable amounts stay at infinity.

```python
def coin_change(coins, amount):
    INF = float("inf")
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and dp[a - coin] + 1 < dp[a]:
                dp[a] = dp[a - coin] + 1
    return dp[amount] if dp[amount] != INF else -1


print(coin_change([1, 2, 5], 11))
print(coin_change([1, 3, 4], 6))                      # greedy said 3
print(coin_change([2], 3))                             # impossible
print(coin_change([1, 5, 10, 12, 25], 15))
print(coin_change([1, 2, 5], 0))
```

```text
3
2
-1
2
0
```

**Recovering the actual coins:** store, for each amount, which coin was last used:

```python
def coin_change_coins(coins, amount):
    INF = float("inf")
    dp = [0] + [INF] * amount
    last = [None] * (amount + 1)
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and dp[a - coin] + 1 < dp[a]:
                dp[a] = dp[a - coin] + 1
                last[a] = coin
    if dp[amount] == INF:
        return None
    used = []
    while amount > 0:
        used.append(last[amount])
        amount -= last[amount]
    return sorted(used, reverse=True)


print(coin_change_coins([1, 3, 4], 6), coin_change_coins([1, 2, 5], 11), coin_change_coins([5], 3))
```

```text
[3, 3] [5, 5, 1] None
```

### 5.1 Counting ways: why the loop order matters

*How many different combinations of coins make the amount?* (`2 + 3` and `3 + 2` count as the same combination.) Now `dp[a]` counts ways. The trick: put the **coins in the outer loop**, so each combination is built in a fixed coin order and never counted twice.

```python
def count_combinations(coins, amount):
    ways = [1] + [0] * amount
    for coin in coins:                               # outer: coins
        for a in range(coin, amount + 1):
            ways[a] += ways[a - coin]
    return ways[amount]


def count_sequences(coins, amount):
    ways = [1] + [0] * amount
    for a in range(1, amount + 1):                   # outer: amounts  => order matters
        for coin in coins:
            if coin <= a:
                ways[a] += ways[a - coin]
    return ways[amount]


print("combinations of [1, 2, 5] for 5:", count_combinations([1, 2, 5], 5))
print("ordered sequences of [1, 2, 5] for 5:", count_sequences([1, 2, 5], 5))
print(count_combinations([2], 3), count_combinations([10], 10), count_combinations([1, 2, 5], 0))
```

```text
combinations of [1, 2, 5] for 5: 4
ordered sequences of [1, 2, 5] for 5: 9
0 1 1
```

For amount 5 with `[1, 2, 5]`: the combinations are `5`, `2+2+1`, `2+1+1+1`, `1+1+1+1+1` (4), but as ordered sequences there are 9 (for example `2+2+1`, `2+1+2` and `1+2+2` are distinct). **Swapping the loops changes which problem you solve.**

---

## 6. Knapsack

### 6.1 0/1 knapsack: each item once

You have the items `(value, weight)` and a bag capacity. Lesson D20 showed greedy fails here. DP:

State: `(i, w)`: considering the first `i` items with capacity `w`. `dp[i][w]` = best value. For item `i`: skip it (`dp[i-1][w]`) or take it if it fits (`dp[i-1][w - weight] + value`).

```python
def knapsack_2d(items, capacity):
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        value, weight = items[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]                                   # skip
            if weight <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - weight] + value)   # take
    return dp[n][capacity], dp


items = [(60, 10), (100, 20), (120, 30)]
best, table = knapsack_2d(items, 50)
print(best)
for row in table:
    print(row[::10])                                   # a peek: capacities 0, 10, 20, ...
```

```text
220
[0, 0, 0, 0, 0, 0]
[0, 60, 60, 60, 60, 60]
[0, 60, 100, 160, 160, 160]
[0, 60, 100, 160, 180, 220]
```

Each row adds one more item; the answer is in the bottom-right cell: 220, which greedy missed (it found 160).

**Space-optimised to one row:** row `i` only needs row `i − 1`, so reuse a single array. Iterate the capacity **downwards** so an item isn't used twice (the cell `w - weight` must still hold the *previous* row's value):

```python
def knapsack_1d(items, capacity):
    dp = [0] * (capacity + 1)
    for value, weight in items:
        for w in range(capacity, weight - 1, -1):               # downwards: each item at most once
            dp[w] = max(dp[w], dp[w - weight] + value)
    return dp[capacity]


def knapsack_unbounded_wrong(items, capacity):
    dp = [0] * (capacity + 1)
    for value, weight in items:
        for w in range(weight, capacity + 1):                   # upwards: an item can be reused!
            dp[w] = max(dp[w], dp[w - weight] + value)
    return dp[capacity]


items = [(60, 10), (100, 20), (120, 30)]
print("0/1 (downwards):", knapsack_1d(items, 50))
print("upwards (items reusable):", knapsack_unbounded_wrong(items, 50))
```

```text
0/1 (downwards): 220
upwards (items reusable): 300
```

Direction is the whole difference between "each item once" (downwards) and "unlimited copies" (upwards: the unbounded knapsack, which with five copies of `(60, 10)` reaches 300).

### 6.2 Which items were chosen?

Walk backwards through the 2D table: if `dp[i][w] != dp[i-1][w]` item `i` was taken:

```python
def knapsack_items(items, capacity):
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        value, weight = items[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if weight <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - weight] + value)
    chosen, w = [], capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(i - 1)
            w -= items[i - 1][1]
    return dp[n][capacity], sorted(chosen)


print(knapsack_items([(60, 10), (100, 20), (120, 30)], 50))
print(knapsack_items([(1, 1), (4, 3), (5, 4), (7, 5)], 7))
```

```text
(220, [1, 2])
(9, [1, 2])
```

### 6.3 Subset sum and equal partition

*Can some subset of the numbers sum to a target?* It is a knapsack where `dp[s]` is simply true/false. *Can a list be split into two groups with equal sums?* is subset sum with target = total / 2:

```python
def subset_sum(nums, target):
    reachable = [True] + [False] * target
    for x in nums:
        for s in range(target, x - 1, -1):
            if reachable[s - x]:
                reachable[s] = True
    return reachable[target]


def can_partition(nums):
    total = sum(nums)
    return total % 2 == 0 and subset_sum(nums, total // 2)


print(subset_sum([3, 34, 4, 12, 5, 2], 9), subset_sum([3, 34, 4, 12, 5, 2], 30))
print(can_partition([1, 5, 11, 5]), can_partition([1, 2, 3, 5]), can_partition([]))
```

```text
True False
True False True
```

Python has a delightful shortcut: use one big integer as a **bitset**. Bit `s` is 1 when sum `s` is reachable; adding a number `x` is a left-shift:

```python
def can_partition_bits(nums):
    total = sum(nums)
    if total % 2:
        return False
    bits = 1                                       # only sum 0 reachable
    for x in nums:
        bits |= bits << x                          # reachable sums, plus those shifted by x
    return bool(bits >> (total // 2) & 1)


print(can_partition_bits([1, 5, 11, 5]), can_partition_bits([1, 2, 3, 5]))
print(can_partition_bits(list(range(1, 201))))     # 200 numbers, huge totals, instant
```

```text
True False
True
```

---

## 7. Two-dimensional DP on grids

### 7.1 Unique paths

*A robot moves only right or down on an m × n grid. How many paths from the top-left to the bottom-right?* The cell can be entered from above or from the left: `paths[r][c] = paths[r-1][c] + paths[r][c-1]`.

```python
def unique_paths(rows, cols):
    paths = [[1] * cols for _ in range(rows)]            # first row and column: only one way
    for r in range(1, rows):
        for c in range(1, cols):
            paths[r][c] = paths[r - 1][c] + paths[r][c - 1]
    return paths[-1][-1]


print(unique_paths(3, 7), unique_paths(3, 3), unique_paths(1, 5))
```

```text
28 6 1
```

With obstacles, an obstacle cell simply has zero paths:

```python
def unique_paths_obstacles(grid):
    rows, cols = len(grid), len(grid[0])
    paths = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                paths[r][c] = 0                          # blocked
            elif r == 0 and c == 0:
                paths[r][c] = 1
            else:
                from_above = paths[r - 1][c] if r else 0
                from_left = paths[r][c - 1] if c else 0
                paths[r][c] = from_above + from_left
    return paths[-1][-1]


grid = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
print(unique_paths_obstacles(grid), unique_paths_obstacles([[0, 1], [0, 0]]), unique_paths_obstacles([[1]]))
```

```text
2 1 0
```

### 7.2 Minimum path sum

*Each cell has a cost; find the cheapest right/down route.* `cost[r][c] = grid[r][c] + min(cost above, cost left)`:

```python
def min_path_sum(grid):
    rows, cols = len(grid), len(grid[0])
    cost = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            if r == 0 and c == 0:
                cost[r][c] = grid[0][0]
            elif r == 0:
                cost[r][c] = cost[r][c - 1] + grid[r][c]
            elif c == 0:
                cost[r][c] = cost[r - 1][c] + grid[r][c]
            else:
                cost[r][c] = grid[r][c] + min(cost[r - 1][c], cost[r][c - 1])
    return cost[-1][-1]


print(min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]))
print(min_path_sum([[1, 2, 3], [4, 5, 6]]))
```

```text
7
12
```

### 7.3 Triangle: minimum path from top to bottom

Each step moves to one of the two cells just below. Work **from the bottom row up**, so each cell becomes "my value + the better of my two children":

```python
def minimum_total(triangle):
    row = triangle[-1][:]
    for r in range(len(triangle) - 2, -1, -1):
        row = [triangle[r][i] + min(row[i], row[i + 1]) for i in range(len(triangle[r]))]
    return row[0]


print(minimum_total([[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]))
print(minimum_total([[-10]]))
```

```text
11
-10
```

---

## 8. Strings: the great DP family

Two strings give a two-dimensional state `(i, j)`: "the first `i` characters of A against the first `j` characters of B".

### 8.1 Longest common subsequence (LCS)

A **subsequence** keeps order but may skip characters (`ACE` is a subsequence of `ABCDE`). *What is the longest subsequence two strings share?*

Recurrence for `lcs[i][j]`: if `A[i-1] == B[j-1]`, extend the diagonal: `1 + lcs[i-1][j-1]`. Otherwise take the better of dropping a character from either string: `max(lcs[i-1][j], lcs[i][j-1])`.

```python
def lcs_table(a, b):
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])
    return table


a, b = "ABCBDAB", "BDCABA"
table = lcs_table(a, b)
print("      " + "  ".join(" " + ch for ch in b))
for i, row in enumerate(table):
    label = " " if i == 0 else a[i - 1]
    print(label, " ", "  ".join(f"{v:>2}" for v in row))
print("LCS length:", table[-1][-1])
```

```text
       B   D   C   A   B   A
     0   0   0   0   0   0   0
A    0   0   0   0   1   1   1
B    0   1   1   1   1   2   2
C    0   1   1   2   2   2   2
B    0   1   1   2   2   3   3
D    0   1   2   2   2   3   3
A    0   1   2   2   3   3   4
B    0   1   2   2   3   4   4
LCS length: 4
```

Read the table: every cell is the answer to a smaller question, and the bottom-right cell is the answer to the whole problem. Now **reconstruct the string itself** by walking back from the corner:

```python
def lcs_string(a, b):
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            table[i][j] = (table[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1]
                           else max(table[i - 1][j], table[i][j - 1]))
    i, j, out = len(a), len(b), []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1])                           # part of the answer
            i -= 1
            j -= 1
        elif table[i - 1][j] >= table[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(out))


print(lcs_string("ABCBDAB", "BDCABA"))
print(lcs_string("AGGTAB", "GXTXAYB"), repr(lcs_string("abc", "xyz")))
```

```text
BCBA
GTAB ''
```

### 8.2 Edit distance (Levenshtein)

*The fewest single-character edits (insert, delete, replace) turning one word into another.* It powers spell-checkers and fuzzy matching. State `(i, j)`: edit the first `i` characters of A into the first `j` of B.

- If the characters match: free, `dist[i-1][j-1]`.
- Otherwise 1 + the cheapest of: replace (`dist[i-1][j-1]`), delete from A (`dist[i-1][j]`), insert into A (`dist[i][j-1]`).
- Base cases: turning a prefix into an empty string needs `i` deletions; empty into a prefix needs `j` insertions.

```python
def edit_distance(a, b):
    dist = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        dist[i][0] = i                                        # delete everything
    for j in range(len(b) + 1):
        dist[0][j] = j                                        # insert everything
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dist[i][j] = dist[i - 1][j - 1]
            else:
                dist[i][j] = 1 + min(dist[i - 1][j - 1], dist[i - 1][j], dist[i][j - 1])
    return dist[-1][-1]


for x, y in (("kitten", "sitting"), ("intention", "execution"), ("", "abc"), ("same", "same"), ("flaw", "lawn")):
    print(f"{x!r:>12} -> {y!r:<12} {edit_distance(x, y)}")
```

```text
    'kitten' -> 'sitting'    3
 'intention' -> 'execution'  5
          '' -> 'abc'        3
      'same' -> 'same'       0
      'flaw' -> 'lawn'       2
```

A spell-checker is this plus a dictionary:

```python
def edit_distance(a, b):
    prev = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        cur = [i] + [0] * len(b)
        for j in range(1, len(b) + 1):
            cur[j] = prev[j - 1] if a[i - 1] == b[j - 1] else 1 + min(prev[j - 1], prev[j], cur[j - 1])
        prev = cur
    return prev[-1]


dictionary = ["receive", "believe", "achieve", "relieve", "recipe", "deceive", "perceive", "reserve"]


def suggest(word, how_many=3):
    ranked = sorted(dictionary, key=lambda w: (edit_distance(word, w), w))
    return [(w, edit_distance(word, w)) for w in ranked[:how_many]]


print(suggest("recieve"))
print(suggest("beleive"))
print(suggest("acheive"))
```

```text
[('relieve', 1), ('believe', 2), ('receive', 2)]
[('believe', 2), ('deceive', 2), ('receive', 2)]
[('achieve', 2), ('deceive', 3), ('receive', 3)]
```

Notice the first line of the first suggestion: `relieve` beats `receive` for "recieve" because swapping the two letters `ie` counts as **two** edits in plain Levenshtein distance, while changing `c` to `l` is only one. Real spell-checkers use the Damerau variant (which counts a swap of neighbours as one edit) and rank by word frequency as well. The DP is the engine; the dictionary and the scoring rules are the product.

This version keeps only two rows (`prev` and `cur`), so memory falls from O(len(a)·len(b)) to O(len(b)): the rolling-array optimisation again.

### 8.3 Longest increasing subsequence (LIS)

*The longest subsequence in which the values strictly increase.* State: `dp[i]` = length of the longest increasing subsequence **ending at** index `i`. It extends any earlier smaller element:

```python
def lis_quadratic(nums):
    if not nums:
        return 0
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


print(lis_quadratic([10, 9, 2, 5, 3, 7, 101, 18]), lis_quadratic([0, 1, 0, 3, 2, 3]), lis_quadratic([7, 7, 7]), lis_quadratic([]))
```

```text
4 4 1 0
```

That is O(n²). A neat trick brings it to **O(n log n)** using binary search (Lesson D12): keep `tails[k]` = the smallest possible last value of an increasing subsequence of length `k + 1`. For each number, find where it belongs in `tails` with `bisect_left`:

```python
from bisect import bisect_left


def lis_fast(nums):
    tails = []
    for x in nums:
        k = bisect_left(tails, x)           # first tail >= x
        if k == len(tails):
            tails.append(x)                 # x extends the longest subsequence so far
        else:
            tails[k] = x                    # x is a smaller ending for length k+1
    return len(tails)


print(lis_fast([10, 9, 2, 5, 3, 7, 101, 18]), lis_fast([0, 1, 0, 3, 2, 3]), lis_fast([7, 7, 7]), lis_fast([]))
```

```text
4 4 1 0
```

(`tails` is **not** itself a subsequence of the input: it is a bookkeeping array whose *length* is the answer.)

### 8.4 Word break

*Can a string be split into dictionary words?* `ok[i]` = "the first `i` characters can be split". It is true if some earlier cut `j` has `ok[j]` and `s[j:i]` is a word:

```python
def word_break(s, words):
    word_set = set(words)
    ok = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        for j in range(i):
            if ok[j] and s[j:i] in word_set:
                ok[i] = True
                break
    return ok[len(s)]


print(word_break("leetcode", ["leet", "code"]))
print(word_break("applepenapple", ["apple", "pen"]))
print(word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]))
print(word_break("", ["a"]))
```

```text
True
True
False
True
```

### 8.5 Decode ways

*A message of digits maps 1→A … 26→Z. In how many ways can it be decoded?* `ways[i]` counts decodings of the first `i` digits: add `ways[i-1]` if the last digit is 1–9, and `ways[i-2]` if the last two digits form 10–26:

```python
def num_decodings(s):
    n = len(s)
    ways = [0] * (n + 1)
    ways[0] = 1
    for i in range(1, n + 1):
        if s[i - 1] != "0":
            ways[i] += ways[i - 1]
        if i >= 2 and 10 <= int(s[i - 2:i]) <= 26:
            ways[i] += ways[i - 2]
    return ways[n]


print(num_decodings("12"), num_decodings("226"), num_decodings("06"), num_decodings("10"), num_decodings("2101"))
```

```text
2 3 0 1 1
```

---

## 9. Top-down for awkward shapes

Some problems have states that are awkward to put in a table. There, `@cache` on a recursive function is simplest. *In how many ways can you reach a target by adding 3, 5 or 8 at a time (order matters)? We also read the cache's miss count to see how many different states were actually computed:*

```python
from functools import cache


def count_paths_to_target(target):
    """Number of ways to reach `target` by adding 3, 5 or 8 each time (order matters)."""

    @cache
    def ways(remaining):
        if remaining == 0:
            return 1
        if remaining < 0:
            return 0
        return ways(remaining - 3) + ways(remaining - 5) + ways(remaining - 8)

    result = ways(target)
    return result, ways.cache_info().misses


print(count_paths_to_target(10))
print(count_paths_to_target(100))
print(count_paths_to_target(1000)[1], "distinct subproblems computed for n=1000")
```

```text
(1, 13)
(1298412897, 104)
1004 distinct subproblems computed for n=1000
```

The cache holds one entry per distinct argument that the recursion ever asked about: the values reachable from the target by subtracting 3, 5 and 8, plus a few negative arguments that return 0 straight away. Here that is close to the whole range 0…target (so a table would have done about the same work), but with large steps such as 100 and 150 a top-down version would touch only a tiny fraction of the values. Also remember that top-down recursion is limited by the call depth (Lesson D11): here it goes about 334 levels deep for a target of 1000, and a target of 10,000 would exceed Python's default limit of about 1000.

---

## 10. Recognising a DP problem

Ask these questions about a new problem:

1. Does it ask for a **count**, a **maximum/minimum**, or a **yes/no feasibility** over many possible arrangements?
2. Can you write a **brute-force recursion** whose branches repeat the same arguments?
3. Is there a small **state** (a few integers) that fully describes "what's left to decide"?
4. Do you have **greedy-failure evidence** (a small counterexample)?

If yes, DP applies. A catalogue of common state shapes:

| State | Meaning | Examples |
|-------|---------|----------|
| `dp[i]` | best for the first `i` items | stairs, house robber, word break, decode ways |
| `dp[i]` (ends at `i`) | best **ending exactly at** `i` | max subarray, LIS |
| `dp[amount]` | best for a target value | coin change, subset sum |
| `dp[i][w]` | first `i` items with budget `w` | 0/1 knapsack |
| `dp[i][j]` over two sequences | prefixes of A and B | LCS, edit distance |
| `dp[r][c]` | cell in a grid | unique paths, min path sum |
| `dp[l][r]` | interval of one sequence | palindromes, matrix chain, burst balloons |
| `dp[mask]` | subset of a small set | travelling salesman (n ≤ ~20) |

---

## 11. Stress-testing: every DP against brute force

For each DP we write a brute-force version that is obviously correct (and exponential) and compare them on many small random inputs:

```python
import random
from itertools import combinations
from bisect import bisect_left


# ---- DP versions ----
def climb(n):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b if n >= 1 else 1


def rob(money):
    a = b = 0
    for x in money:
        a, b = b, max(b, a + x)
    return b


def coin_change(coins, amount):
    INF = float("inf")
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount]


def count_combinations(coins, amount):
    ways = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]


def knapsack(items, cap):
    dp = [0] * (cap + 1)
    for v, w in items:
        for x in range(cap, w - 1, -1):
            dp[x] = max(dp[x], dp[x - w] + v)
    return dp[cap]


def lis(nums):
    tails = []
    for x in nums:
        k = bisect_left(tails, x)
        if k == len(tails):
            tails.append(x)
        else:
            tails[k] = x
    return len(tails)


def lcs(a, b):
    t = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            t[i][j] = t[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1] else max(t[i - 1][j], t[i][j - 1])
    return t[-1][-1]


def edit_distance(a, b):
    prev = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        cur = [i] + [0] * len(b)
        for j in range(1, len(b) + 1):
            cur[j] = prev[j - 1] if a[i - 1] == b[j - 1] else 1 + min(prev[j - 1], prev[j], cur[j - 1])
        prev = cur
    return prev[-1]


def max_subarray(nums):
    best_here = best = nums[0]
    for x in nums[1:]:
        best_here = max(x, best_here + x)
        best = max(best, best_here)
    return best


# ---- brute force versions (obviously right, exponential) ----
def brute_climb(n):
    return 1 if n == 0 else (0 if n < 0 else brute_climb(n - 1) + brute_climb(n - 2))


def brute_rob(money):
    best = 0
    for mask in range(1 << len(money)):
        picked = [i for i in range(len(money)) if mask >> i & 1]
        if all(b - a > 1 for a, b in zip(picked, picked[1:])):
            best = max(best, sum(money[i] for i in picked))
    return best


def brute_coin_change(coins, amount):
    best = float("inf")

    def go(remaining, used):
        nonlocal best
        if remaining == 0:
            best = min(best, used)
            return
        for c in coins:
            if c <= remaining and used + 1 < best:
                go(remaining - c, used + 1)

    go(amount, 0)
    return best


def brute_combinations(coins, amount):
    def go(i, remaining):
        if remaining == 0:
            return 1
        if i == len(coins) or remaining < 0:
            return 0
        return go(i, remaining - coins[i]) + go(i + 1, remaining)

    return go(0, amount)


def brute_knapsack(items, cap):
    best = 0
    for k in range(len(items) + 1):
        for s in combinations(items, k):
            if sum(w for _, w in s) <= cap:
                best = max(best, sum(v for v, _ in s))
    return best


def brute_lis(nums):
    best = 0
    for mask in range(1 << len(nums)):
        seq = [nums[i] for i in range(len(nums)) if mask >> i & 1]
        if all(x < y for x, y in zip(seq, seq[1:])):
            best = max(best, len(seq))
    return best


def is_subsequence(s, t):
    it = iter(t)
    return all(ch in it for ch in s)


def brute_lcs(a, b):
    best = 0
    for mask in range(1 << len(a)):
        s = "".join(a[i] for i in range(len(a)) if mask >> i & 1)
        if is_subsequence(s, b):
            best = max(best, len(s))
    return best


def brute_edit(a, b):
    if not a:
        return len(b)
    if not b:
        return len(a)
    if a[-1] == b[-1]:
        return brute_edit(a[:-1], b[:-1])
    return 1 + min(brute_edit(a[:-1], b), brute_edit(a, b[:-1]), brute_edit(a[:-1], b[:-1]))


def brute_max_subarray(nums):
    return max(sum(nums[i:j]) for i in range(len(nums)) for j in range(i + 1, len(nums) + 1))


rng = random.Random(21)
for case in range(400):
    n = rng.randint(0, 12)
    assert climb(n) == brute_climb(n), n

    money = [rng.randint(0, 9) for _ in range(rng.randint(0, 9))]
    assert rob(money) == brute_rob(money), money

    coins = rng.sample(range(1, 9), rng.randint(1, 3))
    amount = rng.randint(0, 20)
    assert coin_change(coins, amount) == brute_coin_change(coins, amount), (coins, amount)
    assert count_combinations(coins, amount) == brute_combinations(coins, amount), (coins, amount)

    items = [(rng.randint(1, 9), rng.randint(1, 6)) for _ in range(rng.randint(0, 7))]
    cap = rng.randint(0, 15)
    assert knapsack(items, cap) == brute_knapsack(items, cap), (items, cap)

    nums = [rng.randint(0, 6) for _ in range(rng.randint(0, 9))]
    assert lis(nums) == brute_lis(nums), nums

    a = "".join(rng.choices("abc", k=rng.randint(0, 7)))
    b = "".join(rng.choices("abc", k=rng.randint(0, 7)))
    assert lcs(a, b) == brute_lcs(a, b), (a, b)
    assert edit_distance(a, b) == brute_edit(a, b), (a, b)

    signed = [rng.randint(-6, 6) for _ in range(rng.randint(1, 9))]
    assert max_subarray(signed) == brute_max_subarray(signed), signed
print("400 random cases: eight DP solutions all agree with exhaustive brute force")
```

```text
400 random cases: eight DP solutions all agree with exhaustive brute force
```

---

## 12. DP versus the rest: choosing

| Tool | Best when | Cost profile |
|------|-----------|--------------|
| **Greedy** | a provable local rule exists (sort + sweep) | O(n log n) |
| **Backtracking** | you need *all* solutions, or the search is tiny / heavily pruned | exponential |
| **DP** | many paths reach the *same* sub-state; need best/count/feasible | (number of states) × (work per state) |
| **BFS/Dijkstra** | the state space is a graph, with unit/weighted steps | O((V+E) log V) |

DP's running time is simply **(number of distinct states) × (cost to compute one state)**:

| Problem | States | Work per state | Total |
|---------|--------|----------------|-------|
| Stairs / robber | n | O(1) | O(n) |
| Coin change | amount | #coins | O(amount · coins) |
| 0/1 knapsack | n · W | O(1) | O(n · W) |
| LCS / edit distance | n · m | O(1) | O(n · m) |
| LIS (basic) | n | O(n) | O(n²) |

Note that `O(n · W)` for knapsack is *pseudo-polynomial*: it depends on the **numeric value** of the capacity, not just the count of items, so a capacity of a billion makes the table impossibly large. That is why knapsack is still considered a hard problem even though the DP is simple.

---

## 13. Common mistakes and how to avoid them

1. **A state that doesn't capture everything the future needs**: the DP is then wrong. If the next decision depends on something not in the state (like "was the previous house robbed?"), add it to the state.
2. **Wrong base cases**: `dp[0]` is rarely "0 ways"; for counting, "do nothing" is one way (`ways[0] = 1`).
3. **Loop-order bugs**: coin *combinations* (coins outside) versus *sequences* (amounts outside); 0/1 knapsack (capacity downwards) versus unbounded (upwards).
4. **Off-by-one in table sizes** (`n + 1`) and in string indexing (`a[i - 1]` for the first `i` characters).
5. **Mutable default arguments or shared rows**: `[[0] * m] * n` makes every row the same list! Use `[[0] * m for _ in range(n)]`.
6. **Forgetting `INF` for unreachable states** and then taking `min` of something meaningless.
7. **Memoizing a function with unhashable arguments** (lists): pass tuples or indices instead.
8. **Recursion depth** in top-down with large n: raise the limit carefully, or convert to bottom-up.
9. **Using DP when greedy suffices**, or the reverse; test both against brute force.
10. **Not recovering the solution**: remember you can keep a `parent`/`choice` table (as with `last[a]` for coins) or walk the table backwards.

---

## 14. Where this appears in the real world

- **Diff and version control.** `diff` and Git's change summaries compute the longest common subsequence of two files' lines; "edit distance" drives fuzzy search, spell-checking and autocorrect, DNA and protein alignment.
- **Finance and planning.** Optimal budget allocation (knapsack), loan or investment schedules, cutting stock and packing, choosing which invoices to pay early to capture the most cash discount under a limited cash balance (an SAP payment-run optimisation is a knapsack).
- **Speech, language and AI.** The Viterbi algorithm (decoding speech or tagging text) and beam-search style planning are DP over sequences; sequence alignment of agent traces; computing the most probable chain of actions.
- **Operations.** Shortest paths with stops or budgets, scheduling with limited resources, text justification (the least ugly line breaks), minimum-cost routing.
- **Games and puzzles.** Counting the number of ways or best score from a position, from Nim-like games to coin games.
- **Compilers and parsing.** CYK and Earley parsers fill DP tables to parse a sentence under a grammar.
- **Caching and memoization in everyday code.** Any time you wrap an expensive pure function in `@cache` (parsing, price lookups with the same arguments, recursive config resolution), you are doing top-down DP.

---

## ✅ Takeaways

- **DP** = recursion + remembering. Use it when the same subproblems recur (**overlapping subproblems**) and the answer is built from smaller answers (**optimal substructure**).
- Two styles: **memoization** (top-down: `@cache` on the recursion; computes only what's needed) and **tabulation** (bottom-up: fill a table from small to large; no recursion limit; easy to shrink the memory).
- The method: **state → meaning → recurrence → base cases → order and answer.** Say in one sentence what each table cell means.
- Common shapes: 1-D (`stairs`, `robber`, `Kadane`, `LIS`), amount (`coin change`, `subset sum`), item × budget (`knapsack`), two strings (`LCS`, `edit distance`), grids (`paths`, `min path sum`).
- **Loop order encodes the problem**: combinations vs sequences, 0/1 vs unbounded knapsack.
- To get the *solution* and not just its value, store the choice (or walk the table backwards).
- **Rolling arrays** cut memory (keep only the last row or two).
- Running time = **number of states × work per state**; knapsack's O(n·W) is pseudo-polynomial.
- Always **verify against a brute-force version** on small random inputs.

---

## 🎯 Checkpoint D21

**Q1**

```python
# Q1
def f(n):
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        dp[i] = dp[i - 1] + (dp[i - 2] if i >= 2 else 0)
    return dp

print(f(6))
```

**Q2**

```python
# Q2
def coin(coins, amount):
    INF = 99
    dp = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp

print(coin([2, 3], 7))
```

**Q3**

```python
# Q3
def lcs(a, b):
    t = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            t[i][j] = t[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1] else max(t[i - 1][j], t[i][j - 1])
    return t

for row in lcs("abc", "ac"):
    print(row)
```

**Q4**

```python
# Q4
def knap(items, cap, downwards):
    dp = [0] * (cap + 1)
    for v, w in items:
        order = range(cap, w - 1, -1) if downwards else range(w, cap + 1)
        for x in order:
            dp[x] = max(dp[x], dp[x - w] + v)
    return dp[cap]

items = [(5, 2)]
print(knap(items, 6, True), knap(items, 6, False))
```

**Q5 — explain in words:** In the coin-change *counting* problem, why does putting the coins in the **outer** loop count combinations (`2+3` equals `3+2`), but putting the amounts in the outer loop count ordered sequences?

**Q6 — explain in words:** Why must the 1-D 0/1 knapsack loop over the capacity **downwards**? What exact bug appears if you loop upwards?

**Q7 — explain in words:** Fibonacci with plain recursion takes exponential time, while the memoized version takes linear time. Explain precisely what repeated work memoization removes, and why the number of distinct subproblems (not the number of recursive calls) controls the running time.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[1, 1, 2, 3, 5, 8, 13]
```

`dp[i] = dp[i-1] + dp[i-2]` with `dp[0] = 1` and `dp[1] = 1` gives 1, 1, 2, 3, 5, 8, 13: the Fibonacci numbers shifted by one.

**Q2**

```text
[0, 99, 1, 1, 2, 2, 2, 3]
```

With coins 2 and 3, the amount 1 is unreachable (99, our "infinity"), 2 and 3 need one coin, 4 needs two (2+2), 5 two (2+3), 6 two (3+3), and 7 needs three (2+2+3).

**Q3**

```text
[0, 0, 0]
[0, 1, 1]
[0, 1, 1]
[0, 1, 2]
```

Row 0 is the empty prefix of `abc` and column 0 the empty prefix of `ac`. A diagonal match at `a`/`a` gives 1, then `c`/`c` extends it to 2, so the bottom-right cell is 2: the LCS is `ac`.

**Q4**

```text
5 15
```

Downwards (0/1): the single item of value 5 and weight 2 is used at most once, so the best is 5. Upwards: the item is reused as often as it fits, so capacity 6 holds three copies and the answer is 15.

**Q5**

With coins in the outer loop, the algorithm adds coin 1 to the table fully, then coin 2, then coin 5. A way to make an amount is therefore built as "some 1s, then some 2s, then some 5s": every combination can be formed in exactly one order, so `2 + 3` is counted once. With amounts in the outer loop, `ways[a]` sums over every coin that could be the **last** one added, so `2 + 3` (last coin 3) and `3 + 2` (last coin 2) are both counted, as different sequences. Same recurrence, but the loop nesting decides whether the order of the coins is part of the identity of a solution.

**Q6**

The one-row table is reused across items: the cell `dp[w - weight]` must still hold the value from the **previous** item (the row `i - 1`) when we compute `dp[w]` for item `i`. Looping downwards updates the larger capacities first, so the smaller cells that they read have not yet been changed by this item. Looping upwards updates the smaller cells first, so when we later read `dp[w - weight]` it already includes the current item; the item can then be added again, and again: this is the **unbounded** knapsack. The bug is that a one-time item is silently used several times, and the answer is too large.

**Q7**

The naive recursion computes `fib(k)` once for every path in the call tree that reaches it: `fib(3)` is recomputed inside `fib(5)` twice, inside `fib(6)` three times, and so on, so the same question is answered an exponential number of times (the total calls follow the Fibonacci numbers themselves, about 1.6ⁿ). Memoization stores the answer to each question the first time, so each of the n + 1 distinct questions `fib(0)…fib(n)` is **computed once** (and later asks are an O(1) dictionary lookup). The running time of a DP is therefore (number of distinct states) × (work per state), here about n × O(1), no matter how many times the recursion would otherwise have asked the same question.

</details>

**Next: Lesson D22 — Advanced problem-solving patterns. Putting it all together: how to recognise which technique a new problem needs, a step-by-step method for interviews and real projects, plus bit manipulation, tries, segment-tree style range queries, intervals and 'simulate then optimise'.**

---

# Lesson D22 — Advanced Problem-Solving Patterns

You now own a complete toolbox: arrays, hash tables, two pointers, sliding windows, prefix sums, stacks, queues, linked lists, recursion, binary search, sorting, trees, heaps, graphs, backtracking, greedy and dynamic programming. The final skill is the one that makes the tools useful: **looking at a brand-new problem and knowing which one to reach for**, and filling the remaining gaps with a few extra tricks that appear everywhere (bit manipulation, tries, range-query trees, randomised methods).

This lesson has three parts:

1. **A method** for attacking any problem, and a **pattern chooser** that maps clues in the problem to techniques.
2. **Five more tools**: bit manipulation, tries, Fenwick and segment trees, "array as its own hash table", and randomised tricks.
3. **A full worked problem**, solved the way you should solve problems on the job: brute force first, then improve, then stress test.

> **Analogy: a mechanic's diagnosis.**
> A good mechanic doesn't start swapping parts. They listen to the symptoms, narrow the possibilities, run a quick test, and only then pick the tool. The symptoms of a coding problem are things like *"sorted input"*, *"contiguous range"*, *"shortest"*, *"all combinations"*, *"n ≤ 20"*. Learn to hear them.

---

## 1. A method that works on any problem

### The seven steps

1. **Restate the problem** in your own words. What are the inputs, what exactly is the output, what are the limits (size, value ranges)?
2. **Work two or three small examples by hand**, including an *edge case* (empty, one element, all equal, negatives).
3. **Write the obvious brute force**, even if it is exponential. It gives you a correct reference and often reveals the structure.
4. **Find the bottleneck**: what is the repeated or wasted work? (Re-scanning? Re-computing? Re-sorting? Re-checking the same pair?)
5. **Match a pattern** (Section 2) that removes the bottleneck.
6. **Implement** the improved version, keeping it simple.
7. **Test it against the brute force** on thousands of random small inputs (the habit you have practised since Lesson D1), then reason about complexity.

If you are stuck at step 4 or 5, try the standard **unsticking questions**:

- Can I **sort** the input, and does that make the answer easier to see?
- Can I put things in a **hash table** so each lookup is O(1)?
- Is there a **smaller version** of the same problem inside this one (recursion, DP)?
- Can I **track one more number** as I sweep (a running sum, a minimum so far, a count)?
- Would a **different representation** (graph, tree, bitmask, prefix array) make it simple?
- What if I solve it **backwards**, or from both ends?

### 1.1 Let the constraints speak

The size of the input tells you which complexity is acceptable. A computer does roughly 10⁷–10⁸ simple Python operations per second, so this rule of thumb tells you what to aim for:

```python
import math

print(f"{'n':>12} {'n log n':>14} {'n^2':>16} {'n^3':>20} {'2^n':>10}")
for n in (10, 20, 100, 1_000, 100_000, 10_000_000):
    n_log_n = n * math.log2(n)
    two_to_n = f"{2 ** n:.1e}" if n <= 60 else "astronomical"
    print(f"{n:>12,} {n_log_n:>14,.0f} {n ** 2:>16,} {n ** 3:>20,} {two_to_n:>10}")
```

```text
           n        n log n              n^2                  n^3        2^n
          10             33              100                1,000    1.0e+03
          20             86              400                8,000    1.0e+06
         100            664           10,000            1,000,000 astronomical
       1,000          9,966        1,000,000        1,000,000,000 astronomical
     100,000      1,660,964   10,000,000,000 1,000,000,000,000,000 astronomical
  10,000,000    232,534,967 100,000,000,000,000 1,000,000,000,000,000,000,000 astronomical
```

| Input size n | What is feasible in Python | Typical techniques |
|--------------|----------------------------|--------------------|
| ≤ 10 | n!, 10! = 3.6 million | permutations, brute force |
| ≤ 20 | 2ⁿ, about a million | backtracking, bitmask subsets |
| ≤ 40 | 2ⁿᐟ² on each half | **meet in the middle** (Section 8) |
| ≤ 500 | n³ | triple loops, small DP on three indices |
| ≤ 5,000 | n² | double loops, 2-D DP |
| ≤ 100,000 | n log n | sorting, heaps, binary search, sweeps |
| ≤ 10,000,000 | n | single pass, hashing, two pointers |
| ≥ 10⁹ | log n or O(1) | binary search on the answer, maths formulas |

If the limits say n = 100,000 and your idea is O(n²), that's 10¹⁰ operations: look for a better idea **before** writing code.

---

## 2. The pattern chooser

Read the problem for these **clues**; each points to a tool you already know.

| Clue in the problem | Likely tool | Lesson |
|---------------------|-------------|--------|
| "Find a pair / complement / have we seen this?" | hash table or set | D4 |
| Sorted array, pair or triple with a target | two pointers (opposite ends) | D5 |
| "Longest / shortest **contiguous** subarray or substring" with a condition | sliding window (needs non-negative numbers) | D6 |
| "Sum of a range", many queries | prefix sums (+ hash map for "subarray sum = k") | D7 |
| Matching brackets, "next greater element", undo | stack / monotonic stack | D8 |
| Process in arrival order, shortest path in unweighted graph, level order | queue / BFS | D9, D18 |
| Cycle, middle, "n-th from the end" in a list | fast and slow pointers | D10 |
| Self-similar structure, tree, nested data | recursion | D11, D14 |
| Sorted data, or "smallest value such that a condition holds" | binary search (on the answer) | D12 |
| "Top k", running median, merge k sorted, repeatedly take the smallest/largest | heap | D16 |
| Dependencies, networks, grids, relationships | graph: BFS, DFS, topological sort, union-find | D17, D18 |
| Shortest path with weights | Dijkstra (non-negative), Bellman–Ford (negative) | D18 |
| "List **all** combinations / arrangements", constraints, n small | backtracking | D19 |
| "Maximum number of …", intervals, a provable local rule | greedy (sort + sweep) | D20 |
| "Count the ways", "minimum cost", greedy fails, repeated sub-states | dynamic programming | D21 |
| Powers of two, flags, "appears once", sets of ≤ 20 items | bit manipulation | this lesson |
| Many strings sharing prefixes, autocomplete | trie | this lesson |
| Updates **and** range-sum / range-min queries | Fenwick / segment tree | this lesson |
| Values are exactly the range 1…n | array as its own hash table | this lesson |

Two quick sanity checks keep you from over-engineering:

- **Many problems fit more than one pattern**; choose the simplest that meets the limits.
- **Combine patterns**: Dijkstra = graph + heap; LIS in O(n log n) = DP + binary search; word ladder = implicit graph + BFS + hash buckets.

---

## 3. Bit manipulation

Integers are stored as bits; Python lets you work with them directly. Bit tricks give compact, very fast solutions for flags, sets of small items, and "find the odd one out" puzzles.

### 3.1 The operators

```python
a, b = 0b1100, 0b1010                                    # 12 and 10
print(f"a        = {a:04b} ({a})")
print(f"b        = {b:04b} ({b})")
print(f"a & b    = {a & b:04b}   AND: 1 only where both are 1")
print(f"a | b    = {a | b:04b}   OR : 1 where either is 1")
print(f"a ^ b    = {a ^ b:04b}   XOR: 1 where they differ")
print(f"a << 1   = {a << 1:05b}  shift left = multiply by 2")
print(f"a >> 2   = {a >> 2:04b}   shift right = integer-divide by 4")
print("~a       =", ~a, "  (always -a - 1 in Python)")
print("~a & 15  =", ~a & 15, " (mask to 4 bits to see the 'flipped' value)")
```

```text
a        = 1100 (12)
b        = 1010 (10)
a & b    = 1000   AND: 1 only where both are 1
a | b    = 1110   OR : 1 where either is 1
a ^ b    = 0110   XOR: 1 where they differ
a << 1   = 11000  shift left = multiply by 2
a >> 2   = 0011   shift right = integer-divide by 4
~a       = -13   (always -a - 1 in Python)
~a & 15  = 3  (mask to 4 bits to see the 'flipped' value)
```

Python integers have **unlimited length**, so `~12` is `-13` (an infinite string of leading ones). To see a fixed-width view, mask with `& 0xFF` (8 bits), `& 0xFFFFFFFF` (32 bits), and so on.

### 3.2 Work on one bit

```python
def get_bit(n, i):
    return (n >> i) & 1


def set_bit(n, i):
    return n | (1 << i)


def clear_bit(n, i):
    return n & ~(1 << i)


def toggle_bit(n, i):
    return n ^ (1 << i)


n = 0b10110
print(f"{n:05b}")
print(f"{set_bit(n, 0):05b}  set bit 0")
print(f"{clear_bit(n, 2):05b}  clear bit 2")
print(f"{toggle_bit(n, 4):05b}  toggle bit 4")
print([get_bit(n, i) for i in range(5)], " bits 0..4 read from the right")
```

```text
10110
10111  set bit 0
10010  clear bit 2
00110  toggle bit 4
[0, 1, 1, 0, 1]  bits 0..4 read from the right
```

### 3.3 Three small identities worth memorising

```python
for n in (0, 1, 6, 8, 12, 40, 63, 64):
    clear_lowest = n & (n - 1)                       # removes the lowest 1-bit
    isolate_lowest = n & -n                          # keeps only the lowest 1-bit
    is_pow2 = n > 0 and n & (n - 1) == 0
    print(f"n={n:>3} {n:>8b}  n&(n-1)={clear_lowest:>3}  n&-n={isolate_lowest:>3}  power of two: {is_pow2}")
```

```text
n=  0        0  n&(n-1)=  0  n&-n=  0  power of two: False
n=  1        1  n&(n-1)=  0  n&-n=  1  power of two: True
n=  6      110  n&(n-1)=  4  n&-n=  2  power of two: False
n=  8     1000  n&(n-1)=  0  n&-n=  8  power of two: True
n= 12     1100  n&(n-1)=  8  n&-n=  4  power of two: False
n= 40   101000  n&(n-1)= 32  n&-n=  8  power of two: False
n= 63   111111  n&(n-1)= 62  n&-n=  1  power of two: False
n= 64  1000000  n&(n-1)=  0  n&-n= 64  power of two: True
```

- `n & (n - 1)` **removes the lowest set bit**. If the result is 0, there was exactly one bit set: `n` is a power of two.
- `n & -n` **isolates the lowest set bit**.

Counting the 1-bits (the *popcount*) with the first identity takes one step per set bit (Kernighan's method):

```python
def popcount_kernighan(n):
    count = 0
    while n:
        n &= n - 1                  # drop one set bit each time
        count += 1
    return count


for n in (0, 1, 7, 255, 1023, 2**40 + 5):
    assert popcount_kernighan(n) == bin(n).count("1") == n.bit_count()
    print(f"{n:>15}  bits set = {popcount_kernighan(n)}")
```

```text
              0  bits set = 0
              1  bits set = 1
              7  bits set = 3
            255  bits set = 8
           1023  bits set = 10
  1099511627781  bits set = 3
```

(`int.bit_count()` is built in from Python 3.10; `bin(n).count("1")` works on every version.)

### 3.4 XOR: the "cancel out" operator

`x ^ x == 0` and `x ^ 0 == x`, and XOR is commutative. So XOR-ing a list in which every number appears twice **except one** leaves exactly that one, in O(n) time and O(1) memory:

```python
from functools import reduce
from operator import xor


def single_number(nums):
    return reduce(xor, nums, 0)


def missing_number(nums):
    # nums holds 0..n with exactly one value missing
    n = len(nums)
    return reduce(xor, nums, 0) ^ reduce(xor, range(n + 1), 0)


print(single_number([4, 1, 2, 1, 2]), single_number([7]))
print(missing_number([3, 0, 1]), missing_number([0]), missing_number([1, 2, 3, 0, 5]))
```

```text
4 7
2 1 4
```

**Harder variant: two numbers appear once, the rest twice.** XOR-ing everything gives `x ^ y` (the two singles). Any set bit of `x ^ y` is a bit where `x` and `y` differ; split all numbers by that bit, and XOR each group separately:

```python
from functools import reduce
from operator import xor


def two_singles(nums):
    both = reduce(xor, nums, 0)                    # x ^ y
    separator = both & -both                       # lowest bit where x and y differ
    first = second = 0
    for n in nums:
        if n & separator:
            first ^= n
        else:
            second ^= n
    return sorted((first, second))


print(two_singles([1, 2, 1, 3, 2, 5]), two_singles([0, 9]))
```

```text
[3, 5] [0, 9]
```

### 3.5 A bitmask as a tiny set

For a universe of up to ~20-60 items, one integer can hold a whole set: bit `i` set means "item `i` is in". Set operations become single operations:

```python
def to_mask(items, universe):
    mask = 0
    for item in items:
        mask |= 1 << universe.index(item)
    return mask


def from_mask(mask, universe):
    return [universe[i] for i in range(len(universe)) if mask >> i & 1]


skills = ["python", "sql", "sap", "abap", "docker", "llm"]
alice = to_mask(["python", "sql", "llm"], skills)
bob = to_mask(["sql", "abap", "llm", "docker"], skills)
print("both    :", from_mask(alice & bob, skills))
print("either  :", from_mask(alice | bob, skills))
print("only me :", from_mask(alice & ~bob, skills))
print("differ  :", from_mask(alice ^ bob, skills))
print("alice has sql?", bool(alice >> skills.index("sql") & 1), "| number of shared skills:", (alice & bob).bit_count())
```

```text
both    : ['sql', 'llm']
either  : ['python', 'sql', 'abap', 'docker', 'llm']
only me : ['python']
differ  : ['python', 'abap', 'docker']
alice has sql? True | number of shared skills: 2
```

The same idea stores **permissions as flags**: `READ = 1`, `WRITE = 2`, `EXECUTE = 4`, combined with `|` and tested with `&`. (The standard library offers `enum.Flag` for this.)

And a bitmask gives the neatest way to enumerate **all subsets** of a small list: every integer from 0 to 2ⁿ − 1 is a subset:

```python
def all_subsets(items):
    n = len(items)
    return [[items[i] for i in range(n) if mask >> i & 1] for mask in range(1 << n)]


print(all_subsets(["a", "b", "c"]))
print(len(all_subsets(list(range(12)))))
```

```text
[[], ['a'], ['b'], ['a', 'b'], ['c'], ['a', 'c'], ['b', 'c'], ['a', 'b', 'c']]
4096
```

### 3.6 Counting bits for every number up to n

A tiny DP: the bits of `i` are the bits of `i // 2` plus its last bit.

```python
def count_bits_up_to(n):
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + (i & 1)
    return bits


print(count_bits_up_to(10))
assert count_bits_up_to(1000) == [bin(i).count("1") for i in range(1001)]
```

```text
[0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2]
```

---

## 4. Tries (prefix trees)

A **trie** stores a set of strings in a tree where each edge is one character; all words sharing a prefix share the start of their path. Looking up a word, or asking "does any word start with this?", costs **O(length of the word)**, regardless of how many words are stored. That makes it ideal for autocomplete, spell-checkers and prefix filters.

```text
Words: car, card, care, cat, dog

         (root)
         /    \
        c      d
        |      |
        a      o
       /|\     |
      r t      g*
     /|\  *
    * d* e*       (* = a word ends here)
```

```python
class TrieNode:
    __slots__ = ("children", "is_end", "passing")

    def __init__(self):
        self.children = {}
        self.is_end = False
        self.passing = 0                      # how many stored words pass through this node


class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.size = 0

    def insert(self, word):
        if self.search(word):
            return False                      # already stored
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
            node.passing += 1
        node.is_end = True
        self.size += 1
        return True

    def _walk(self, text):
        node = self.root
        for ch in text:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None

    def count_prefix(self, prefix):
        node = self._walk(prefix)
        return 0 if node is None else (node.passing if prefix else self.size)

    def autocomplete(self, prefix, limit=5):
        node = self._walk(prefix)
        if node is None:
            return []
        found = []

        def collect(current, path):
            if len(found) >= limit:
                return
            if current.is_end:
                found.append(prefix + "".join(path))
            for ch in sorted(current.children):
                path.append(ch)
                collect(current.children[ch], path)
                path.pop()

        collect(node, [])
        return found


trie = Trie()
for word in ["car", "card", "care", "cat", "dog", "do", "cart", "carbon"]:
    trie.insert(word)

print(trie.search("car"), trie.search("ca"), trie.starts_with("ca"), trie.starts_with("cb"))
print(trie.count_prefix("car"), trie.count_prefix("do"), trie.count_prefix("x"), trie.count_prefix(""))
print(trie.autocomplete("car"))
print(trie.autocomplete("car", limit=2))
print(trie.autocomplete("z"), trie.insert("car"), trie.size)
```

```text
True False True False
5 2 0 8
['car', 'carbon', 'card', 'care', 'cart']
['car', 'carbon']
[] False 8
```

Compare with simply scanning a list: finding the words with a given prefix costs O(total characters of all words) per query. We can count how many character comparisons each approach performs:

```python
import random
import string


def scan_cost(words, prefix):
    comparisons = 0
    matches = []
    for w in words:
        for a, b in zip(w, prefix):
            comparisons += 1
            if a != b:
                break
        else:
            if len(w) >= len(prefix):
                matches.append(w)
    return comparisons, len(matches)


def trie_cost(root, prefix):
    node, steps = root, 0
    for ch in prefix:
        steps += 1
        node = node.get(ch)
        if node is None:
            return steps, 0
    return steps, "reached"


rng = random.Random(22)
words = ["".join(rng.choices(string.ascii_lowercase, k=rng.randint(4, 10))) for _ in range(20000)]
root = {}
for w in words:
    node = root
    for ch in w:
        node = node.setdefault(ch, {})

for prefix in ("qu", "abc", "zzzz"):
    scan_steps, scan_matches = scan_cost(words, prefix)
    trie_steps, _ = trie_cost(root, prefix)
    print(f"prefix {prefix!r:<7} list scan: {scan_steps:>7} character comparisons ({scan_matches} matches)   trie: {trie_steps} steps")
```

```text
prefix 'qu'    list scan:   20794 character comparisons (24 matches)   trie: 2 steps
prefix 'abc'   list scan:   20835 character comparisons (0 matches)   trie: 3 steps
prefix 'zzzz'  list scan:   20764 character comparisons (0 matches)   trie: 4 steps
```

The list scan examines every one of the 20,000 words for every query; the trie follows at most `len(prefix)` links.

---

## 5. Range queries with updates: Fenwick tree and segment tree

Prefix sums (Lesson D7) answer "sum of a range" in O(1), but if a value **changes**, the whole prefix array must be rebuilt: O(n). When you need both **updates and range queries** many times, use a structure that does each in O(log n).

| Structure | Update | Range query | Code size | Good for |
|-----------|--------|-------------|-----------|----------|
| Plain array | O(1) | O(n) | tiny | few queries |
| Prefix array | O(n) | O(1) | tiny | no updates |
| **Fenwick tree (BIT)** | O(log n) | O(log n) | ~15 lines | sums (and anything invertible) |
| **Segment tree** | O(log n) | O(log n) | ~30 lines | sum, min, max, gcd, any associative combine |

### 5.1 Fenwick tree (binary indexed tree)

Each cell `tree[i]` stores the sum of a block of elements whose length is the lowest set bit of `i` (the `i & -i` trick from Section 3). Moving `i += i & -i` walks up through the blocks that contain a position; `i -= i & -i` walks down through the blocks that make up a prefix.

```python
class Fenwick:
    def __init__(self, values):
        self.n = len(values)
        self.tree = [0] * (self.n + 1)
        for i, v in enumerate(values, start=1):          # O(n) build
            self.tree[i] += v
            j = i + (i & -i)
            if j <= self.n:
                self.tree[j] += self.tree[i]

    def add(self, index, delta):                         # values[index] += delta
        i = index + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def prefix(self, count):                             # sum of the first `count` values
        total, i = 0, count
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total

    def range_sum(self, left, right):                    # sum of values[left:right]
        return self.prefix(right) - self.prefix(left)


data = [5, 3, 7, 9, 6, 4, 1, 2]
fen = Fenwick(data)
print(fen.prefix(4), fen.range_sum(2, 6))
fen.add(3, 10)                                           # 9 becomes 19
print(fen.prefix(4), fen.range_sum(2, 6))
print(fen.tree)
```

```text
24 26
34 36
[0, 5, 8, 7, 34, 6, 10, 1, 47]
```

`range_sum(2, 6)` is `7 + 9 + 6 + 4 = 26`; after adding 10 at index 3 it is 36.

### 5.2 Segment tree (any associative operation)

A segment tree keeps the answer for each block of a binary hierarchy: leaves are single items; each parent combines its two children. This compact **iterative** version stores the tree in an array of size 2n:

```python
class SegmentTree:
    def __init__(self, values, combine, identity):
        self.n = len(values)
        self.combine = combine
        self.identity = identity
        self.tree = [identity] * self.n + list(values)
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = combine(self.tree[2 * i], self.tree[2 * i + 1])

    def update(self, index, value):                       # values[index] = value
        i = index + self.n
        self.tree[i] = value
        while i > 1:
            i //= 2
            self.tree[i] = self.combine(self.tree[2 * i], self.tree[2 * i + 1])

    def query(self, left, right):                         # combine of values[left:right]
        lo, hi = left + self.n, right + self.n
        result_left = result_right = self.identity
        while lo < hi:
            if lo & 1:
                result_left = self.combine(result_left, self.tree[lo])
                lo += 1
            if hi & 1:
                hi -= 1
                result_right = self.combine(self.tree[hi], result_right)
            lo //= 2
            hi //= 2
        return self.combine(result_left, result_right)


data = [5, 3, 7, 9, 6, 4, 1, 2]
sums = SegmentTree(data, lambda a, b: a + b, 0)
mins = SegmentTree(data, min, float("inf"))
maxs = SegmentTree(data, max, float("-inf"))
print("sum[2:6] =", sums.query(2, 6), "| min[2:6] =", mins.query(2, 6), "| max[2:6] =", maxs.query(2, 6))
sums.update(3, 100)
mins.update(4, 0)
print("after updates: sum[2:6] =", sums.query(2, 6), "| min[2:6] =", mins.query(2, 6))
print("whole array:", sums.query(0, 8), mins.query(0, 8), maxs.query(0, 8))
```

```text
sum[2:6] = 26 | min[2:6] = 4 | max[2:6] = 9
after updates: sum[2:6] = 117 | min[2:6] = 0
whole array: 128 0 9
```

(The three trees here are separate structures over the same starting data, which is why the update to `sums` at index 3 does not change what `mins` and `maxs` report: `sum[2:6]` becomes 7 + 100 + 6 + 4 = 117, while `min[2:6]` becomes 0 only because we updated the `mins` tree at index 4.)

Change the `combine` function and the same code gives range-minimum, range-maximum, range-gcd or range-product queries. The `identity` is the "do nothing" value for that operation (0 for sum, +∞ for min).

### 5.3 Stress test and speed

```python
import random


class Fenwick:
    def __init__(self, values):
        self.n = len(values)
        self.tree = [0] * (self.n + 1)
        for i, v in enumerate(values, start=1):
            self.tree[i] += v
            j = i + (i & -i)
            if j <= self.n:
                self.tree[j] += self.tree[i]

    def add(self, index, delta):
        i = index + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i

    def prefix(self, count):
        total, i = 0, count
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total


class SegmentTree:
    def __init__(self, values, combine, identity):
        self.n = len(values)
        self.combine, self.identity = combine, identity
        self.tree = [identity] * self.n + list(values)
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = combine(self.tree[2 * i], self.tree[2 * i + 1])

    def update(self, index, value):
        i = index + self.n
        self.tree[i] = value
        while i > 1:
            i //= 2
            self.tree[i] = self.combine(self.tree[2 * i], self.tree[2 * i + 1])

    def query(self, left, right):
        lo, hi = left + self.n, right + self.n
        rl = rr = self.identity
        while lo < hi:
            if lo & 1:
                rl = self.combine(rl, self.tree[lo])
                lo += 1
            if hi & 1:
                hi -= 1
                rr = self.combine(self.tree[hi], rr)
            lo //= 2
            hi //= 2
        return self.combine(rl, rr)


rng = random.Random(5)
checks = 0
for case in range(300):
    n = rng.randint(1, 40)
    data = [rng.randint(-50, 50) for _ in range(n)]
    fen = Fenwick(data)
    seg_sum = SegmentTree(data, lambda a, b: a + b, 0)
    seg_min = SegmentTree(data, min, float("inf"))
    for _ in range(60):
        if rng.random() < 0.4:
            i, v = rng.randrange(n), rng.randint(-50, 50)
            fen.add(i, v - data[i])
            seg_sum.update(i, v)
            seg_min.update(i, v)
            data[i] = v
        else:
            left = rng.randint(0, n - 1)
            right = rng.randint(left + 1, n)
            assert fen.prefix(right) - fen.prefix(left) == sum(data[left:right])
            assert seg_sum.query(left, right) == sum(data[left:right])
            assert seg_min.query(left, right) == min(data[left:right])
            checks += 1
print(f"300 random arrays with interleaved updates: {checks} range queries matched the naive answers")

# how much work: naive range sum vs Fenwick, counting loop steps for a 100,000-element array
n = 100_000
fen_steps = 0
i = n
while i > 0:
    fen_steps += 1
    i -= i & -i
print(f"prefix sum over {n:,} elements: naive = {n:,} additions; Fenwick = {fen_steps} steps (worst case about {n.bit_length()})")
```

```text
300 random arrays with interleaved updates: 10802 range queries matched the naive answers
prefix sum over 100,000 elements: naive = 100,000 additions; Fenwick = 6 steps (worst case about 17)
```

---

## 6. The array as its own hash table

When the values are guaranteed to lie in `1…n` for an array of length `n`, **the value itself is a valid index**. You can use the array's own cells as marks, solving "which numbers are duplicated or missing" in O(n) time and O(1) extra space, with no set.

### 6.1 Find all duplicates (mark by negating)

Each value `v` points at index `v − 1`. The first time we see `v`, negate the number stored there; if it is *already* negative, `v` has been seen before:

```python
def find_duplicates(nums):
    nums = nums[:]                                  # don't destroy the caller's list
    duplicates = []
    for x in nums:
        index = abs(x) - 1
        if nums[index] < 0:
            duplicates.append(abs(x))               # already marked: seen before
        else:
            nums[index] = -nums[index]              # mark "v has been seen"
    return duplicates


print(find_duplicates([4, 3, 2, 7, 8, 2, 3, 1]))
print(find_duplicates([1, 1, 2]), find_duplicates([1]))
```

```text
[2, 3]
[1] []
```

### 6.2 First missing positive (cyclic placement)

*Given any unsorted integers, find the smallest positive integer that is absent.* The answer is at most `n + 1`, so only values `1…n` matter. Put each value `v` into slot `v − 1` by swapping; the first slot that doesn't hold its own number reveals the answer:

```python
def first_missing_positive(nums):
    nums = nums[:]
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            j = nums[i] - 1                          # where this value belongs
            nums[i], nums[j] = nums[j], nums[i]      # (write it with a named index: see the warning below)
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    return n + 1


print(first_missing_positive([3, 4, -1, 1]), first_missing_positive([1, 2, 0]), first_missing_positive([7, 8, 9]), first_missing_positive([]))
```

```text
2 3 1 1
```

> **Warning.** Writing the swap as `nums[i], nums[nums[i] - 1] = nums[nums[i] - 1], nums[i]` looks equivalent but is a famous trap: the left-hand targets are assigned **left to right**, so after `nums[i]` is overwritten the index expression `nums[i] - 1` is evaluated with the *new* value and the wrong cell is changed. Computing the index into a variable first (`j`) avoids it.

---

## 7. Randomised and "clever pass" tricks

### 7.1 Majority element (Boyer–Moore voting)

*Find the value that appears more than n/2 times, in one pass and O(1) memory.* Keep a candidate and a counter: matching values increment, others decrement; at zero, pick a new candidate. Pairs of different values cancel, and the majority element survives:

```python
def majority_element(nums):
    candidate, count = None, 0
    for x in nums:
        if count == 0:
            candidate = x
        count += 1 if x == candidate else -1
    return candidate


print(majority_element([2, 2, 1, 1, 1, 2, 2]), majority_element([3, 3, 4]), majority_element([7]))
```

```text
2 3 7
```

(It trusts that a majority exists. If it might not, make a second pass to count the candidate.)

### 7.2 Reservoir sampling: a fair random pick from a stream

*Pick one item uniformly at random from a stream whose length you don't know in advance, keeping only one item in memory.* The i-th item replaces the current choice with probability 1/i. Let's check that every item is equally likely by running it many times:

```python
import random
from collections import Counter


def reservoir_pick(stream, rng):
    chosen = None
    for i, item in enumerate(stream, start=1):
        if rng.randrange(i) == 0:             # with probability 1/i, take the new item
            chosen = item
    return chosen


rng = random.Random(2024)
trials = 20_000
counts = Counter(reservoir_pick(range(10), rng) for _ in range(trials))
expected = trials / 10
print("every item picked about", int(expected), "times:", all(0.9 * expected <= counts[i] <= 1.1 * expected for i in range(10)))
```

```text
every item picked about 2000 times: True
```

Why it's fair: item `k` is chosen at step `k` with probability 1/k, then survives each later step `j` with probability `(j - 1) / j`. Multiplying: `(1/k) · (k/(k+1)) · ((k+1)/(k+2)) ··· ((n-1)/n) = 1/n` for every `k`. (The same idea underlies sampling log lines or events for monitoring when you can't store the whole stream.)

### 7.3 Shuffle correctly

The Fisher–Yates shuffle swaps each position with a random position at or after it. It produces every permutation with equal probability. A "swap with any random index" shuffle looks similar but is **biased**. We can see the bias by counting how often each of the 6 permutations of 3 items comes out:

```python
import random
from collections import Counter


def fisher_yates(items, rng):
    items = items[:]
    for i in range(len(items) - 1):
        j = rng.randrange(i, len(items))              # only from position i onwards
        items[i], items[j] = items[j], items[i]
    return tuple(items)


def naive_shuffle(items, rng):
    items = items[:]
    for i in range(len(items)):
        j = rng.randrange(len(items))                 # from the WHOLE array: biased
        items[i], items[j] = items[j], items[i]
    return tuple(items)


rng = random.Random(1)
trials = 60_000
for name, shuffle in (("Fisher-Yates", fisher_yates), ("naive", naive_shuffle)):
    counts = Counter(shuffle([1, 2, 3], rng) for _ in range(trials))
    spread = max(counts.values()) / min(counts.values())
    print(f"{name:<13} permutations seen: {len(counts)}   most/least common ratio: {spread:.2f}")
```

```text
Fisher-Yates  permutations seen: 6   most/least common ratio: 1.03
naive         permutations seen: 6   most/least common ratio: 1.26
```

For a fair shuffle the ratio hovers near 1.0 (only random noise); the naive shuffle's six permutations cannot be equally likely because it has 3³ = 27 equally likely swap sequences and 27 isn't divisible by 6. Python's `random.shuffle` is Fisher–Yates.

### 7.4 O(1) insert, delete and random pick

*Design a set with `insert`, `remove` and `get_random` all in O(1).* A dict maps value → index in a list. To remove, **swap the item with the last element** and pop (no shifting):

```python
import random


class RandomizedSet:
    def __init__(self, rng=None):
        self.items = []
        self.index = {}
        self.rng = rng or random.Random()

    def insert(self, value):
        if value in self.index:
            return False
        self.index[value] = len(self.items)
        self.items.append(value)
        return True

    def remove(self, value):
        if value not in self.index:
            return False
        i = self.index.pop(value)
        last = self.items.pop()
        if last != value:                       # move the last item into the hole
            self.items[i] = last
            self.index[last] = i
        return True

    def get_random(self):
        return self.rng.choice(self.items)


rs = RandomizedSet(random.Random(8))
print([rs.insert(x) for x in (1, 2, 3, 2)], [rs.remove(x) for x in (2, 9, 1)], rs.items, rs.index)
print(rs.get_random() in {3}, len(rs.items))

rng = random.Random(77)
mirror = set()
fast = RandomizedSet(rng)
for _ in range(5000):
    x = rng.randint(0, 30)
    if rng.random() < 0.5:
        assert fast.insert(x) == (x not in mirror)
        mirror.add(x)
    else:
        assert fast.remove(x) == (x in mirror)
        mirror.discard(x)
    assert set(fast.items) == mirror and all(fast.items[fast.index[v]] == v for v in mirror)
print("5000 random operations: matches a plain set, and the index map stays consistent")
```

```text
[True, True, True, False] [True, False, True] [3] {3: 0}
True 1
5000 random operations: matches a plain set, and the index map stays consistent
```

### 7.5 Time-based key–value store (binary search in a data structure)

*Store `(key, value, timestamp)` and answer "what was the value of key at time t?" (the latest value at or before t).* Timestamps arrive in increasing order, so each key's history is a sorted list: use `bisect` (Lesson D12):

```python
from bisect import bisect_right
from collections import defaultdict


class TimeMap:
    def __init__(self):
        self.times = defaultdict(list)
        self.values = defaultdict(list)

    def set(self, key, value, timestamp):
        self.times[key].append(timestamp)
        self.values[key].append(value)

    def get(self, key, timestamp):
        i = bisect_right(self.times[key], timestamp)       # first index with time > timestamp
        return self.values[key][i - 1] if i else ""


config = TimeMap()
config.set("tax_rate", "18%", 10)
config.set("tax_rate", "12%", 20)
config.set("region", "IN", 5)
print(config.get("tax_rate", 5) == "", config.get("tax_rate", 10), config.get("tax_rate", 15), config.get("tax_rate", 99))
print(config.get("region", 5), config.get("missing", 5) == "")
```

```text
True 18% 18% 12%
IN True
```

An audit log, a configuration history, or "what was the exchange rate on this posting date?" are all this pattern.

---

## 8. Meet in the middle

Subset-sum style questions with n around 30–40 are too big for 2ⁿ (a billion-plus subsets) but too small to need anything clever with the values. The trick: split the list in **two halves**, enumerate the 2ⁿᐟ² subset sums of each half, and match them with a hash table. That is about 2·2ⁿᐟ² work instead of 2ⁿ.

*Count the subsets whose sum equals the target:*

```python
from collections import Counter
from itertools import combinations


def half_sums(half):
    sums = [0]
    for x in half:
        sums += [s + x for s in sums]                  # each element doubles the list: include / exclude
    return sums


def count_subsets_mitm(nums, target):
    mid = len(nums) // 2
    left = half_sums(nums[:mid])
    right = Counter(half_sums(nums[mid:]))
    return sum(right[target - s] for s in left)


def count_subsets_brute(nums, target):
    return sum(1 for k in range(len(nums) + 1) for c in combinations(nums, k) if sum(c) == target)


nums = [3, 34, 4, 12, 5, 2, 7, 8, 1, 9, 6, 10]
print(count_subsets_mitm(nums, 20), count_subsets_brute(nums, 20))

# 36 numbers: brute force would need 2**36 = 68.7 billion subsets; meet in the middle needs two lists of 2**18
big = list(range(1, 37))
print(count_subsets_mitm(big, 200), "subsets of 1..36 sum to 200;", 2 ** 36, "subsets in total; work done ~", 2 * 2 ** 18)
```

```text
37 37
49432163 subsets of 1..36 sum to 200; 68719476736 subsets in total; work done ~ 524288
```

---

## 9. Simulate first, then find the pattern: the Josephus problem

*n people stand in a circle. Starting from person 1, count k and remove that person; continue counting from the next person. Who survives?* The simulation is easy and certainly right (use it as an oracle); studying its output leads to a formula that skips the simulation entirely.

```python
from collections import deque


def josephus_simulate(n, k):
    people = deque(range(1, n + 1))
    while len(people) > 1:
        people.rotate(-(k - 1))             # skip k - 1 people (move them to the back)
        people.popleft()                    # remove the k-th
    return people[0]


def josephus_formula(n, k):
    survivor = 0                            # with 1 person, the survivor is position 0
    for size in range(2, n + 1):
        survivor = (survivor + k) % size    # re-number after the first removal
    return survivor + 1


print(josephus_simulate(41, 3), josephus_formula(41, 3))
print([josephus_formula(n, 2) for n in range(1, 17)])

for n in range(1, 80):
    for k in range(1, 12):
        assert josephus_simulate(n, k) == josephus_formula(n, k), (n, k)
print("simulation and formula agree for 79 x 11 combinations")
```

```text
31 31
[1, 1, 3, 1, 3, 5, 7, 1, 3, 5, 7, 9, 11, 13, 15, 1]
simulation and formula agree for 79 x 11 combinations
```

For k = 2 the survivor sequence `1, 1, 3, 1, 3, 5, 7, 1, 3, 5, 7, 9, 11, 13, 15, 1` has a pattern: it resets to 1 at each power of two and then climbs by 2. That is `2 * (n - 2^m) + 1`, where `2^m` is the largest power of two ≤ n. The method "**brute-force, print a table, spot the pattern, prove or test the formula**" solves many puzzle-style problems.

---

## 10. Matrix patterns

Grids and matrices appear often. Two index manipulations are worth knowing:

```python
def rotate_clockwise(matrix):
    n = len(matrix)
    for i in range(n):                                 # transpose in place
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:                                 # then reverse each row
        row.reverse()
    return matrix


def spiral_order(matrix):
    result = []
    top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1
    while top <= bottom and left <= right:
        result += matrix[top][left:right + 1]                              # across the top
        result += [matrix[r][right] for r in range(top + 1, bottom + 1)]   # down the right side
        if top < bottom:
            result += matrix[bottom][left:right][::-1]                     # back along the bottom
        if left < right:
            result += [matrix[r][left] for r in range(bottom - 1, top, -1)]   # up the left side
        top, bottom, left, right = top + 1, bottom - 1, left + 1, right - 1
    return result


grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(spiral_order(grid))
print(rotate_clockwise([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(spiral_order([[1, 2, 3, 4], [5, 6, 7, 8]]), spiral_order([[1], [2], [3]]))
```

```text
[1, 2, 3, 6, 9, 8, 7, 4, 5]
[[7, 4, 1], [8, 5, 2], [9, 6, 3]]
[1, 2, 3, 4, 8, 7, 6, 5] [1, 2, 3]
```

Rotating clockwise is "transpose, then reverse each row"; rotating anticlockwise is "reverse each row, then transpose" (or transpose then reverse the order of the rows). Remembering the *composition* beats memorising index formulas.

---

## 11. A full worked problem: cheapest flights within K stops

Time to use the seven-step method end to end on a problem we haven't seen.

**Problem.** There are `n` cities and a list of one-way flights `[from, to, price]`. Find the cheapest price from `src` to `dst` using **at most `k` stops** (intermediate cities), or −1 if impossible.

### Step 1–2: restate and try examples

```text
n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
src = 0, dst = 3
  k = 1 stop : 0 -> 1 -> 3        cost 700     (0 -> 1 -> 2 -> 3 is cheaper, 400, but has 2 stops)
  k = 2 stops: 0 -> 1 -> 2 -> 3   cost 400
  k = 0 stops: no direct flight   -> -1
```

Note the trap: the cheapest path overall is not allowed when `k` is small. So plain Dijkstra on price is **not** enough; the number of stops is part of the state.

### Step 3: brute force (try every route)

```python
def cheapest_brute(n, flights, src, dst, k):
    outgoing = {i: [] for i in range(n)}
    for u, v, price in flights:
        outgoing[u].append((v, price))
    best = float("inf")

    def explore(city, stops_used, cost):
        nonlocal best
        if city == dst:
            best = min(best, cost)
            return
        if stops_used > k:
            return                                  # too many stops
        for nxt, price in outgoing[city]:
            explore(nxt, stops_used + 1, cost + price)

    explore(src, 0, 0)
    return -1 if best == float("inf") else best


flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
print(cheapest_brute(4, flights, 0, 3, 1), cheapest_brute(4, flights, 0, 3, 2), cheapest_brute(4, flights, 0, 3, 0))
```

```text
700 400 -1
```

This explores every path of up to `k + 1` flights: about (flights per city)ᵏ paths: exponential in `k`.

### Step 4–5: find the bottleneck and match a pattern

The bottleneck: many different routes arrive at the same city with the same number of flights used, and the search keeps extending each of them. Only the **cheapest** way to reach a city in `j` flights matters: that's overlapping subproblems with the state `(city, flights used)`, i.e. dynamic programming; and since each round extends paths by one edge it is the **Bellman–Ford** idea limited to `k + 1` rounds.

### Step 6: implement

```python
def cheapest_dp(n, flights, src, dst, k):
    INF = float("inf")
    cost = [INF] * n
    cost[src] = 0
    for _ in range(k + 1):                         # allow one more flight each round
        previous = cost[:]                         # IMPORTANT: relax using last round's values only
        for u, v, price in flights:
            if previous[u] + price < cost[v]:
                cost[v] = previous[u] + price
    return -1 if cost[dst] == INF else cost[dst]


flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
print(cheapest_dp(4, flights, 0, 3, 1), cheapest_dp(4, flights, 0, 3, 2), cheapest_dp(4, flights, 0, 3, 0))
print(cheapest_dp(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1), cheapest_dp(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0))
```

```text
700 400 -1
200 500
```

The line `previous = cost[:]` is the crucial detail. Without it, a cost improved earlier in the *same* round could be extended again in that same round, quietly allowing more flights than permitted. We can show this bug by deleting the line:

```python
def cheapest_buggy(n, flights, src, dst, k):
    INF = float("inf")
    cost = [INF] * n
    cost[src] = 0
    for _ in range(k + 1):
        for u, v, price in flights:                # BUG: uses values already updated in this round
            if cost[u] + price < cost[v]:
                cost[v] = cost[u] + price
    return -1 if cost[dst] == INF else cost[dst]


flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]]
print("k=1 correct answer is 700; buggy version says", cheapest_buggy(4, flights, 0, 3, 1))
```

```text
k=1 correct answer is 700; buggy version says 400
```

### Step 7: stress test against the brute force

```python
import random


def cheapest_brute(n, flights, src, dst, k):
    outgoing = {i: [] for i in range(n)}
    for u, v, price in flights:
        outgoing[u].append((v, price))
    best = float("inf")

    def explore(city, stops_used, cost):
        nonlocal best
        if city == dst:
            best = min(best, cost)
            return
        if stops_used > k:
            return
        for nxt, price in outgoing[city]:
            explore(nxt, stops_used + 1, cost + price)

    explore(src, 0, 0)
    return -1 if best == float("inf") else best


def cheapest_dp(n, flights, src, dst, k):
    INF = float("inf")
    cost = [INF] * n
    cost[src] = 0
    for _ in range(k + 1):
        previous = cost[:]
        for u, v, price in flights:
            if previous[u] + price < cost[v]:
                cost[v] = previous[u] + price
    return -1 if cost[dst] == INF else cost[dst]


rng = random.Random(11)
for case in range(1500):
    n = rng.randint(2, 6)
    flights = [[u, v, rng.randint(1, 20)] for u in range(n) for v in range(n) if u != v and rng.random() < 0.4]
    src, dst = rng.sample(range(n), 2)
    k = rng.randint(0, 4)
    assert cheapest_brute(n, flights, src, dst, k) == cheapest_dp(n, flights, src, dst, k), (n, flights, src, dst, k)
print("1500 random flight networks: the O(k * flights) DP matches exhaustive route search")
```

```text
1500 random flight networks: the O(k * flights) DP matches exhaustive route search
```

**Complexity:** the DP is O(k · F) time (F = number of flights) and O(n) memory, compared with an exponential brute force. The same problem could also be solved by a Dijkstra variant whose state is `(city, stops)`, which is the same graph idea with a heap. Having the brute force in hand is what let us trust whichever optimisation we chose.

---

## 12. A checklist for real projects

When the problem is not a puzzle but part of a system (a slow report, a matching job, a recommendation service), the same discipline applies with a few extras:

1. **Measure first.** Profile before optimising; the bottleneck is often not where you think (Phase 4 covers `cProfile` and `timeit`).
2. **Know the sizes.** An O(n²) step on 200 rows is fine; on 2 million it is an outage.
3. **Choose the data structure before the algorithm.** A `set` or `dict` often removes a whole loop; a `deque` removes an O(n) pop; a heap removes a sort.
4. **Keep the simple version** as a test oracle, and test the fast version against it on random inputs (as in every lesson here).
5. **Watch memory as well as time**: a table of 10⁸ cells will not fit; consider rolling arrays, generators, streaming.
6. **Prefer the standard library** (`bisect`, `heapq`, `collections`, `itertools`, `functools.cache`, `graphlib`) to hand-written code unless you need something it doesn't offer.
7. **Write down the complexity** in a docstring or comment when it matters, so the next reader knows the limits.
8. **Stop when it is fast enough.** A clear O(n log n) solution that meets the target beats a clever O(n) one nobody can maintain.

---

## 13. Common mistakes and how to avoid them

1. **Coding before understanding**: spend the first minutes on examples and edge cases.
2. **Skipping the brute force**, then having no way to know whether the clever version is right.
3. **Choosing a pattern by habit** instead of by the constraints and clues.
4. **Forgetting edge cases**: empty input, one element, duplicates, negatives, huge values.
5. **Off-by-one errors** in ranges (`[left, right)` versus `[left, right]`); choose a convention and keep it.
6. **Mutating the input** when the caller does not expect it; copy first.
7. **Premature optimisation** of code that is not the bottleneck.
8. **Ignoring the cost of "innocent" operations** (`in` on a list, `list.pop(0)`, slicing in a loop, string `+=` in a loop).
9. **Trusting a handful of examples** as proof; random testing finds the bug on case 800.
10. **Over-engineering**: reaching for a segment tree where a prefix array or a sort would do.

---

## 14. Where this appears in the real world

- **Search and autocomplete.** Tries or their compressed cousins power prefix search, IP routing tables, and spell suggestions in editors and in SAP search helps.
- **Databases.** B-trees and indexes (Lesson D15 ideas), bitmap indexes (Section 3), range counts and running totals (Fenwick / segment trees), and the planner's choice between scanning and index lookup are exactly the trade-offs of this phase.
- **Analytics and dashboards.** Rolling windows, top-k, quantiles, and range sums over data that keeps changing are Fenwick/segment-tree territory.
- **Systems and security.** Permission flags, feature flags and compact set encodings use bitmasks; hash-based and randomised sampling keep monitoring cheap.
- **Streaming and big data.** Reservoir sampling, one-pass majority/heavy-hitter detection, and "meet in the middle" splitting are staples when data is too large to hold or enumerate.
- **Agentic AI.** Retrieval stages use tries and hash/priority structures for fast candidate lookup; planners use graph search with pruning; evaluation harnesses use random-testing oracles exactly as in Section 11; a tool-routing layer that asks "which tools could handle this prefix or pattern?" is a trie lookup.

---

## ✅ Takeaways

- Solve problems with a **method**: restate → examples (including edge cases) → **brute force** → bottleneck → **pattern** → implement → **stress test** against the brute force.
- **Constraints choose the complexity**: n ≤ 20 allows 2ⁿ, ≤ 5,000 allows n², ≤ 100,000 needs n log n, and larger needs about O(n) or better.
- Learn the **clue → tool** table (Section 2); most problems combine two or three tools.
- **Bit tricks**: `n & (n-1)` clears the lowest set bit, `n & -n` isolates it, XOR cancels pairs, a mask can be a small set, `1 << n` counts subsets.
- A **trie** answers prefix questions in O(length), independent of how many words are stored.
- **Fenwick / segment trees** give O(log n) updates and range queries; use prefix sums if nothing changes.
- When values are `1…n`, the **array can be its own hash table** (negation marks or cyclic swaps).
- **Randomised tricks**: Boyer–Moore majority vote, reservoir sampling, Fisher–Yates; swap-with-last for O(1) random deletion.
- **Meet in the middle** turns 2ⁿ into about 2ⁿᐟ² for n ≈ 30–40; **simulate-then-find-the-pattern** turns puzzles into formulas.
- A trustworthy fast solution is one that has **survived thousands of random comparisons with a slow, obviously correct one**.

---

## 🎯 Checkpoint D22

**Q1**

```python
# Q1
n = 0b101100
print(n & (n - 1), n & -n, bin(n).count("1"))
print(7 ^ 7, 5 ^ 0, 6 ^ 3)
```

**Q2**

```python
# Q2
from functools import reduce
from operator import xor

print(reduce(xor, [9, 4, 9, 7, 4]))
print(reduce(xor, range(1, 6)) ^ reduce(xor, [1, 2, 4, 5]))
```

**Q3**

```python
# Q3
class Fen:
    def __init__(self, n):
        self.t = [0] * (n + 1)
        self.n = n
    def add(self, i, d):
        i += 1
        while i <= self.n:
            self.t[i] += d
            i += i & -i
    def prefix(self, c):
        s = 0
        while c > 0:
            s += self.t[c]
            c -= c & -c
        return s

f = Fen(6)
for i, v in enumerate([1, 2, 3, 4, 5, 6]):
    f.add(i, v)
print(f.prefix(3), f.prefix(6), f.prefix(6) - f.prefix(2))
```

**Q4**

```python
# Q4
def first_missing(nums):
    nums = nums[:]
    n = len(nums)
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            j = nums[i] - 1
            nums[i], nums[j] = nums[j], nums[i]
    return next((i + 1 for i in range(n) if nums[i] != i + 1), n + 1), nums

print(first_missing([3, 1, 5, 2]))
```

**Q5 — explain in words:** A problem says "n = 200,000; find the number of subarrays whose sum equals k; values may be negative". Walk through the seven-step method: what is the brute force, why is the sliding window from Lesson D6 *not* usable, and which tool fixes it?

**Q6 — explain in words:** Why does the one-pass reservoir sampling method give every item the same probability 1/n, even though the earlier items are replaced with decreasing probability? Show the product.

**Q7 — explain in words:** In the "cheapest flights within K stops" DP, why is the copy `previous = cost[:]` necessary at the start of each round, and what does it correspond to in terms of the number of flights used?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
40 4 3
0 5 5
```

`0b101100` is 44. `n & (n - 1)` removes the lowest set bit (the 4), leaving 40. `n & -n` isolates that lowest bit: 4. There are three 1-bits. In the second line, a number XOR itself is 0, XOR 0 is unchanged, and `6 ^ 3` is `110 ^ 011 = 101 = 5`.

**Q2**

```text
7
3
```

In `[9, 4, 9, 7, 4]` the pairs 9, 9 and 4, 4 cancel, leaving 7. In the second line, XOR-ing 1…5 and then XOR-ing the list `[1, 2, 4, 5]` cancels everything except the missing number 3.

**Q3**

```text
6 21 18
```

`prefix(3)` is 1 + 2 + 3 = 6; `prefix(6)` is the total 21; `prefix(6) - prefix(2)` is 3 + 4 + 5 + 6 = 18.

**Q4**

```text
(4, [1, 2, 3, 5])
```

The values 1, 2, 3 land in slots 0, 1, 2; the value 5 is bigger than n = 4 so it stays out of the way, and the value 4 is absent, so slot 3 holds the wrong number (the 5) and the answer is 4. The second element of the result shows the rearranged list.

**Q5**

Step 1–2: input up to 200,000 numbers, count the subarrays whose sum is exactly `k`; examples with negatives and zeros such as `[1, -1, 1, -1]`. Step 3: the brute force tries every `(left, right)` pair and sums the slice, O(n³), or O(n²) with a running sum. With n = 200,000, n² is 4 × 10¹⁰, far too slow. The sliding window of Lesson D6 depends on the sum moving in **one direction** as the window grows or shrinks, which only holds when all values are non-negative; with negative values, extending the window can lower the sum, so there is no rule for when to shrink. The fix is **prefix sums plus a hash map** (Lesson D7): a subarray `(i, j]` sums to `k` exactly when `prefix[j] - prefix[i] = k`, so for each `j` count how many earlier prefixes equal `prefix[j] - k`, storing counts in a dictionary (with `seen[0] = 1` for the empty prefix). That is O(n) time and O(n) memory, and step 7 is to test it against the O(n²) brute force on random small arrays.

**Q6**

Item `k` is chosen at step `k` with probability `1/k`. It then has to **survive** every later step: at step `j` the new item replaces the current choice with probability `1/j`, so the current choice survives with probability `(j - 1)/j`. The probability that item `k` is the final answer is `(1/k) · (k/(k+1)) · ((k+1)/(k+2)) ··· ((n-1)/n)`. Everything telescopes: each numerator cancels the next denominator, leaving `1/n`. Early items are replaced with decreasing probability, but they also had a head start, and exactly balance out. The first item starts as the choice with probability 1, then survives with `1/2 · 2/3 · ... · (n-1)/n = 1/n`.

**Q7**

Each round of the loop represents "allow one more flight". If you update `cost` in place while scanning the flights, a cost that was just improved in this round can immediately be used to improve a neighbour in the **same** round, so one round can chain several flights together and you end up using more than `k + 1` flights in total, which breaks the stop limit and can return a cheaper price than is allowed (the buggy demo returns 400 instead of 700 for `k = 1`). Copying `previous = cost[:]` and relaxing from `previous` means that after round `r`, `cost[v]` is the cheapest price using **at most `r` flights**, exactly the layered "state = (city, flights used)" structure of the DP.

</details>

**Next: the Phase 7 capstone. A Problem-Solving Gym that races brute-force against optimised solutions and a pattern-identification drill, and a Dependency Analyzer project that uses graphs, BFS/DFS and topological sorting on an ABAP-includes-like structure.**

---

# 🏁 Phase 7 Capstone — The Problem-Solving Gym and the Dependency Analyzer

Twenty-two lessons give you the tools. This capstone makes them *yours*, in two parts:

- **Part A: The Problem-Solving Gym.** A small testing harness that races any "clever" solution against a slow-but-obviously-correct one and shows you the smallest input where they disagree; a drill in recognising which pattern a problem needs; and **eight challenges** with full, stress-tested solutions.
- **Part B: The Dependency Analyzer.** A real, small tool, built with graphs, BFS/DFS, topological sort, cycle detection and a heap, that reads ABAP-like source files and answers the questions every large code base eventually raises: *In what order do things build? What breaks if I change this? Is anything caught in a loop? What is dead?* It comes with 26 automated tests.

---

# Part A — The Problem-Solving Gym

## A.1 The race harness

The single most useful habit of this phase is **racing your fast solution against a slow, obviously correct one on thousands of random inputs**. Here it is as a reusable function. When the two disagree, it reports the *smallest* input that exposes the difference, which is almost always enough to see the bug.

```python
import copy
import random


def race(name, fast, brute, make_input, trials=500, seed=0):
    """Run fast() and brute() on random inputs; report the smallest input where they disagree."""
    rng = random.Random(seed)
    failures = []
    for _ in range(trials):
        args = make_input(rng)
        expected = brute(*copy.deepcopy(args))       # deepcopy: a solution may modify its input
        actual = fast(*copy.deepcopy(args))
        if expected != actual:
            failures.append((args, expected, actual))
    if not failures:
        print(f"PASS  {name}: {trials} random inputs agree")
        return True
    args, expected, actual = min(failures, key=lambda failure: len(repr(failure[0])))
    print(f"FAIL  {name}: {len(failures)} of {trials} inputs disagree")
    print(f"      smallest: {args}  expected {expected}, got {actual}")
    return False


# ---- four candidate solutions, two of them wrong ----

def pair_exists_fast(nums, target):                  # two pointers on a SORTED list (Lesson D5)
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return True
        if total < target:
            left += 1
        else:
            right -= 1
    return False


def pair_exists_brute(nums, target):
    return any(nums[i] + nums[j] == target for i in range(len(nums)) for j in range(i + 1, len(nums)))


def greedy_coins(coins, amount):                     # greedy (Lesson D20): sounds right, isn't always
    count = 0
    for coin in sorted(coins, reverse=True):
        count += amount // coin
        amount %= coin
    return count


def dp_coins(coins, amount):                         # dynamic programming (Lesson D21)
    best = [0] + [10 ** 9] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                best[a] = min(best[a], best[a - coin] + 1)
    return best[amount]


def shortest_window_fast(nums, target):              # sliding window (Lesson D6)
    best, total, left = 0, 0, 0
    for right, x in enumerate(nums):
        total += x
        while total >= target and left <= right:
            length = right - left + 1
            best = length if best == 0 else min(best, length)
            total -= nums[left]
            left += 1
    return best


def shortest_window_brute(nums, target):
    best = 0
    for i in range(len(nums)):
        for j in range(i, len(nums)):
            if sum(nums[i:j + 1]) >= target and (best == 0 or j - i + 1 < best):
                best = j - i + 1
    return best


race("pair sum (two pointers)", pair_exists_fast, pair_exists_brute,
     lambda rng: (sorted(rng.randint(-9, 9) for _ in range(rng.randint(0, 8))), rng.randint(-12, 12)))

race("coin change (greedy)", greedy_coins, dp_coins,
     lambda rng: (rng.sample(range(1, 13), rng.randint(2, 4)) + [1], rng.randint(1, 30)))

race("shortest window, non-negative numbers", shortest_window_fast, shortest_window_brute,
     lambda rng: ([rng.randint(0, 6) for _ in range(rng.randint(0, 8))], rng.randint(1, 12)))

race("shortest window, with negatives", shortest_window_fast, shortest_window_brute,
     lambda rng: ([rng.randint(-5, 6) for _ in range(rng.randint(0, 8))], rng.randint(1, 12)))
```

```text
PASS  pair sum (two pointers): 500 random inputs agree
FAIL  coin change (greedy): 63 of 500 inputs disagree
      smallest: ([8, 6, 1], 28)  expected 4, got 7
PASS  shortest window, non-negative numbers: 500 random inputs agree
FAIL  shortest window, with negatives: 49 of 500 inputs disagree
      smallest: ([-3, 2], 2)  expected 1, got 0
```

Read the failures like a detective:

- **Greedy coin change** was beaten by the coins `[8, 6, 1]` and the amount 28. Greedy takes three 8s and four 1s (7 coins); the best is `8 + 8 + 6 + 6` (4 coins). The harness found it because it keeps the *smallest* failing input out of 63 failures.
- **The sliding window** passed with non-negative numbers and failed with negatives: for `[-3, 2]` and target 2, the correct answer is the single value `2` (length 1), but the window had already swallowed the `-3`, so its running total never reached 2 (Lesson D6: windows need non-negative numbers).

Both counterexamples are tiny, which is typical: **bugs in algorithms usually show up on very small inputs**, so a random tester that generates *small* inputs finds them fast.

One more classic, an off-by-one in a binary search (Lesson D12), is just as easy to catch. Here the "predicate" is simply `x >= cut`, so the whole input is printable:

```python
import copy
import random


def race(name, fast, brute, make_input, trials=500, seed=0):
    rng = random.Random(seed)
    failures = []
    for _ in range(trials):
        args = make_input(rng)
        expected = brute(*copy.deepcopy(args))
        actual = fast(*copy.deepcopy(args))
        if expected != actual:
            failures.append((args, expected, actual))
    if not failures:
        print(f"PASS  {name}: {trials} random inputs agree")
        return True
    args, expected, actual = min(failures, key=lambda failure: len(repr(failure[0])))
    print(f"FAIL  {name}: {len(failures)} of {trials} inputs disagree")
    print(f"      smallest: {args}  expected {expected}, got {actual}")
    return False


def first_at_least_buggy(cut, hi):          # smallest x in 0..hi with x >= cut; the loop stops one step early
    lo = 0
    while lo < hi - 1:
        mid = (lo + hi) // 2
        if mid >= cut:
            hi = mid
        else:
            lo = mid
    return hi


def first_at_least_fixed(cut, hi):
    lo = 0
    while lo < hi:
        mid = (lo + hi) // 2
        if mid >= cut:
            hi = mid                         # mid might be the answer: keep it
        else:
            lo = mid + 1                     # mid is too small: discard it
    return lo


def first_at_least_brute(cut, hi):
    return next(x for x in range(0, hi + 1) if x >= cut)


make = lambda rng: (rng.randint(0, 20), 20)
race("binary search (stops early)", first_at_least_buggy, first_at_least_brute, make)
race("binary search (lo = mid + 1)", first_at_least_fixed, first_at_least_brute, make)
```

```text
FAIL  binary search (stops early): 21 of 500 inputs disagree
      smallest: (0, 20)  expected 0, got 1
PASS  binary search (lo = mid + 1): 500 random inputs agree
```

The fixed version uses the invariant of Lesson D12: the answer always lies in `[lo, hi]`; `hi = mid` keeps a possible answer and `lo = mid + 1` discards a definite non-answer.

---

## A.2 Pattern drill

For each statement, decide **which technique** it needs before you open the answers. Aim for the *clue words*, not for code. (Lesson numbers are given in the answers.)

1. Given a **sorted** list of prices, find two that add up to a budget.
2. Find the longest stretch of days in which **at most two kinds** of item were sold.
3. Count the contiguous slices of a list that sum to `k`; the numbers may be **negative**.
4. Check that a chunk of HTML has every tag **properly closed in the right order**.
5. Find the **fewest moves** for a knight to reach a square on a chessboard.
6. Decide the **order to release** SAP transports so that each goes after those it depends on.
7. Find the **cheapest route** across a road network where each road has a toll.
8. List **every way** to split a 10-digit string into valid parts.
9. Schedule the **maximum number** of non-overlapping meetings in one room.
10. Count the **number of ways** to pay exactly ₹500 using the available notes and coins.
11. Report the **median** of a stream of numbers after every new number.
12. Find the **smallest ship capacity** that delivers all parcels within D days.
13. Find the single **duplicate** in an array of `n + 1` numbers from `1..n` using **no extra memory**.
14. Return all stored words that start with what the user has typed so far.

<details>
<summary><b>Show the pattern for each</b></summary>

1. **Two pointers** from both ends (Lesson D5), or a hash set (Lesson D4) if unsorted.
2. **Sliding window** with a count of the kinds inside (Lesson D6): variable window.
3. **Prefix sums + hash map** (Lesson D7); a sliding window fails because of negatives.
4. **Stack** (Lesson D8).
5. **BFS** on the board's implicit graph (Lesson D18): unweighted shortest path.
6. **Topological sort** (Lesson D18); a cycle means the dependencies are impossible.
7. **Dijkstra** with a heap (Lessons D16 and D18): weighted shortest path, non-negative tolls.
8. **Backtracking** (Lesson D19): list all solutions, prune invalid parts early.
9. **Greedy**: sort by end time (Lesson D20).
10. **Dynamic programming**, coin combinations with coins in the outer loop (Lesson D21).
11. **Two heaps** (Lesson D16): a max-heap for the lower half and a min-heap for the upper half.
12. **Binary search on the answer** (Lesson D12): feasibility is monotonic in the capacity.
13. **Array as its own hash table / fast-slow pointers** (Lessons D10 and D22): treat the values as "next" pointers and find the cycle's entrance.
14. **Trie** (Lesson D22).

If you hesitated on any item, reread the lesson named next to it; those are your revision list.

</details>

---

## A.3 The challenges

Each challenge has a statement, hints you can open one at a time, and a full solution that includes the **stress test against a brute force**. Try it yourself first. Star ratings: ⭐ warm-up · ⭐⭐ solid · ⭐⭐⭐ hard.

### Challenge 1 ⭐ — the longest mountain

A **mountain** in a list is a stretch of at least 3 values that strictly rises to a single peak and then strictly falls. Return the length of the longest mountain (0 if there is none). `[2, 1, 4, 7, 3, 2, 5]` has the mountain `1, 4, 7, 3, 2` (length 5).

<details>
<summary><b>Hint</b></summary>

Look for peaks (a value bigger than both neighbours); from each peak, walk left while the values keep falling away and right while they keep falling. Afterwards jump past the mountain so each element is visited only a few times: O(n).

</details>

<details>
<summary><b>Show solution</b></summary>

```python
import random


def longest_mountain(a):
    n, best, i = len(a), 0, 1
    while i < n - 1:
        if a[i - 1] < a[i] > a[i + 1]:                       # a peak
            left = i - 1
            while left > 0 and a[left - 1] < a[left]:
                left -= 1
            right = i + 1
            while right < n - 1 and a[right] > a[right + 1]:
                right += 1
            best = max(best, right - left + 1)
            i = right                                         # nothing inside this mountain can start another
        else:
            i += 1
    return best


def brute(a):
    best = 0
    for i in range(len(a)):
        for j in range(i + 2, len(a)):
            window = a[i:j + 1]
            peak = window.index(max(window))
            if 0 < peak < len(window) - 1 \
                    and all(window[k] < window[k + 1] for k in range(peak)) \
                    and all(window[k] > window[k + 1] for k in range(peak, len(window) - 1)):
                best = max(best, len(window))
    return best


print(longest_mountain([2, 1, 4, 7, 3, 2, 5]), longest_mountain([2, 2, 2]), longest_mountain([1, 2, 3]), longest_mountain([]))
rng = random.Random(1)
for _ in range(2000):
    a = [rng.randint(0, 5) for _ in range(rng.randint(0, 12))]
    assert longest_mountain(a) == brute(a), a
print("2000 random lists agree with the brute force")
```

```text
5 0 0 0
2000 random lists agree with the brute force
```

</details>

### Challenge 2 ⭐⭐ — trapping rain water

A row of bars has the heights given. After rain, how many units of water are trapped between the bars? For `[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]` the answer is 6.

<details>
<summary><b>Hint 1</b></summary>

Water above bar `i` is `min(tallest bar to its left, tallest bar to its right) - height[i]`. Computing both maxima for every bar is O(n²); prefix-maximum arrays make it O(n).

</details>

<details>
<summary><b>Hint 2</b></summary>

Do you really need both maxima? Two pointers from the ends: whichever side currently has the **lower** wall is the one whose water level is already decided by its own running maximum.

</details>

<details>
<summary><b>Show solution</b></summary>

```python
import random


def trap(heights):
    left, right = 0, len(heights) - 1
    left_max = right_max = water = 0
    while left < right:
        if heights[left] < heights[right]:                   # the left wall is lower: it decides the level
            left_max = max(left_max, heights[left])
            water += left_max - heights[left]
            left += 1
        else:
            right_max = max(right_max, heights[right])
            water += right_max - heights[right]
            right -= 1
    return water


def brute(heights):
    return sum(min(max(heights[:i + 1]), max(heights[i:])) - h for i, h in enumerate(heights))


print(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), trap([4, 2, 0, 3, 2, 5]), trap([1, 2, 3]), trap([]))
rng = random.Random(2)
for _ in range(2000):
    h = [rng.randint(0, 6) for _ in range(rng.randint(0, 12))]
    assert trap(h) == brute(h), h
print("2000 random skylines agree with the brute force")
```

```text
6 9 0 0
2000 random skylines agree with the brute force
```

</details>

### Challenge 3 ⭐⭐ — parentheses with wildcards

A string contains `(`, `)` and `*`. Each `*` may be treated as `(`, `)` or an empty string. Is there any way to make the string balanced?

<details>
<summary><b>Hint</b></summary>

Trying every assignment of the stars is 3ᵏ. Instead track the **range** of possible numbers of open parentheses after each character: `lo` (fewest) and `hi` (most). A `*` widens the range both ways. If `hi` ever goes negative, no assignment works; keep `lo` from dropping below zero.

</details>

<details>
<summary><b>Show solution</b></summary>

```python
import random
from itertools import product


def check_valid_string(s):
    lo = hi = 0                                  # fewest / most open parentheses we could be holding
    for ch in s:
        if ch == "(":
            lo, hi = lo + 1, hi + 1
        elif ch == ")":
            lo, hi = lo - 1, hi - 1
        else:                                    # '*' is '(' or ')' or nothing
            lo, hi = lo - 1, hi + 1
        if hi < 0:
            return False                         # too many ')' even using every star as '('
        lo = max(lo, 0)                          # we never owe a negative number of closers
    return lo == 0


def brute(s):
    stars = [i for i, ch in enumerate(s) if ch == "*"]
    for choice in product(("(", ")", ""), repeat=len(stars)):
        chars = list(s)
        for index, replacement in zip(stars, choice):
            chars[index] = replacement
        depth = 0
        for ch in chars:
            depth += 1 if ch == "(" else (-1 if ch == ")" else 0)
            if depth < 0:
                break
        else:
            if depth == 0:
                return True
    return False


print(check_valid_string("(*)"), check_valid_string("(*))"), check_valid_string("((*"), check_valid_string(")*("), check_valid_string(""))
rng = random.Random(3)
for _ in range(3000):
    s = "".join(rng.choice("()*") for _ in range(rng.randint(0, 9)))
    assert check_valid_string(s) == brute(s), s
print("3000 random strings agree with the brute force")
```

```text
True True False False True
3000 random strings agree with the brute force
```

</details>

### Challenge 4 ⭐⭐ — rotting oranges

A grid holds `0` (empty), `1` (fresh orange) and `2` (rotten orange). Every minute, each fresh orange next to (up, down, left, right) a rotten one becomes rotten. How many minutes until no fresh orange is left? Return −1 if some can never rot.

<details>
<summary><b>Hint</b></summary>

All rotten oranges spread at the same time: this is a **multi-source BFS** (Lesson D18). Put every rotten orange in the queue first, then process the queue one level (= one minute) at a time.

</details>

<details>
<summary><b>Show solution</b></summary>

```python
import copy
import random
from collections import deque


def oranges_rotting(grid):
    grid = copy.deepcopy(grid)
    rows, cols = len(grid), len(grid[0])
    queue, fresh = deque(), 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while queue and fresh:
        for _ in range(len(queue)):                          # exactly one minute = one BFS level
            r, c = queue.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))
        minutes += 1
    return minutes if fresh == 0 else -1


def brute(grid):
    grid = copy.deepcopy(grid)
    rows, cols = len(grid), len(grid[0])
    minutes = 0
    while True:
        changed = [(r, c) for r in range(rows) for c in range(cols)
                   if grid[r][c] == 1 and any(
                       0 <= r + dr < rows and 0 <= c + dc < cols and grid[r + dr][c + dc] == 2
                       for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
        if not changed:
            break
        for r, c in changed:
            grid[r][c] = 2
        minutes += 1
    return -1 if any(1 in row for row in grid) else minutes


print(oranges_rotting([[2, 1, 1], [1, 1, 0], [0, 1, 1]]), oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]), oranges_rotting([[0]]))
rng = random.Random(4)
for _ in range(2000):
    rows, cols = rng.randint(1, 5), rng.randint(1, 5)
    grid = [[rng.choice([0, 1, 1, 2]) for _ in range(cols)] for _ in range(rows)]
    assert oranges_rotting(grid) == brute(grid), grid
print("2000 random grids agree with the minute-by-minute simulation")
```

```text
4 -1 0
2000 random grids agree with the minute-by-minute simulation
```

</details>

### Challenge 5 ⭐⭐ — the k-th smallest in a sorted matrix

An n × n matrix has every row and every column sorted ascending. Find the k-th smallest value overall (counting duplicates), **without** sorting all n² values.

<details>
<summary><b>Hint 1</b></summary>

A heap that always holds the smallest not-yet-taken value of each row (Lesson D16, "merge k sorted lists"). Pop k − 1 times.

</details>

<details>
<summary><b>Hint 2</b></summary>

Or binary-search the **value** (Lesson D12): for a guess `x`, count how many entries are ≤ `x` with one `bisect_right` per row. The answer is the smallest `x` whose count is at least `k`.

</details>

<details>
<summary><b>Show solution (both methods)</b></summary>

```python
import heapq
import random
from bisect import bisect_right


def kth_smallest_heap(matrix, k):
    n = len(matrix)
    heap = [(matrix[r][0], r, 0) for r in range(min(n, k))]    # first value of each useful row
    heapq.heapify(heap)
    for _ in range(k - 1):
        value, r, c = heapq.heappop(heap)
        if c + 1 < n:
            heapq.heappush(heap, (matrix[r][c + 1], r, c + 1))
    return heap[0][0]


def kth_smallest_bisect(matrix, k):
    lo, hi = matrix[0][0], matrix[-1][-1]
    while lo < hi:
        mid = (lo + hi) // 2
        count = sum(bisect_right(row, mid) for row in matrix)     # how many values are <= mid
        if count >= k:
            hi = mid
        else:
            lo = mid + 1
    return lo


def make_matrix(rng, n):
    m = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            above = m[r - 1][c] if r else 0
            left = m[r][c - 1] if c else 0
            m[r][c] = max(above, left) + rng.randint(0, 3)        # never smaller than the neighbours above / left
    return m


m = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
print(kth_smallest_heap(m, 8), kth_smallest_bisect(m, 8), kth_smallest_heap([[-5]], 1))
rng = random.Random(5)
for _ in range(1500):
    n = rng.randint(1, 6)
    matrix = make_matrix(rng, n)
    k = rng.randint(1, n * n)
    expected = sorted(v for row in matrix for v in row)[k - 1]
    assert kth_smallest_heap(matrix, k) == expected, (matrix, k)
    assert kth_smallest_bisect(matrix, k) == expected, (matrix, k)
print("1500 random matrices: both methods agree with 'flatten and sort'")
```

```text
13 13 -5
1500 random matrices: both methods agree with 'flatten and sort'
```

The heap costs O(k log n); the value search costs O(n log n · log(max − min)). Both beat sorting n² values when n is large.

</details>

### Challenge 6 ⭐⭐⭐ — the alien dictionary

An alien language uses the usual letters but in an **unknown alphabetical order**. You are given a list of words that are sorted according to that order. Return a string giving a valid ordering of the letters, or `""` if the list is contradictory. For `["wrt", "wrf", "er", "ett", "rftt"]` one valid order is `"wertf"`.

<details>
<summary><b>Hint</b></summary>

Compare each pair of **adjacent** words: the first position where they differ gives one fact "`x` comes before `y`". Those facts are the edges of a graph; any valid alphabet is a topological order (Lesson D18). Watch for the invalid case where a longer word comes before its own prefix (`"abc"` before `"ab"`), and for a cycle.

</details>

<details>
<summary><b>Show solution</b></summary>

```python
import random
from collections import deque
from itertools import permutations


def alien_order(words):
    letters = sorted(set("".join(words)))
    after = {c: set() for c in letters}
    in_degree = {c: 0 for c in letters}
    for a, b in zip(words, words[1:]):
        for x, y in zip(a, b):
            if x != y:
                if y not in after[x]:
                    after[x].add(y)
                    in_degree[y] += 1
                break
        else:
            if len(a) > len(b):
                return ""                                    # "abc" cannot come before "ab"
    ready = deque(c for c in letters if in_degree[c] == 0)
    order = []
    while ready:
        c = ready.popleft()
        order.append(c)
        for d in sorted(after[c]):
            in_degree[d] -= 1
            if in_degree[d] == 0:
                ready.append(d)
    return "".join(order) if len(order) == len(letters) else ""   # leftovers mean a cycle


def sorted_under(words, alphabet):
    position = {c: i for i, c in enumerate(alphabet)}
    keys = [[position[c] for c in w] for w in words]
    return all(keys[i] <= keys[i + 1] for i in range(len(keys) - 1))


def some_order_exists(words):
    letters = sorted(set("".join(words)))
    return any(sorted_under(words, perm) for perm in permutations(letters))


print(alien_order(["wrt", "wrf", "er", "ett", "rftt"]), repr(alien_order(["z", "x", "z"])), repr(alien_order(["abc", "ab"])), alien_order(["z", "z"]))
rng = random.Random(6)
valid = invalid = 0
for _ in range(1500):
    alphabet = rng.sample("abcde", rng.randint(1, 5))
    words = ["".join(rng.choices(alphabet, k=rng.randint(1, 3))) for _ in range(rng.randint(1, 6))]
    if rng.random() < 0.6:
        position = {c: i for i, c in enumerate(alphabet)}
        words.sort(key=lambda w: [position[c] for c in w])   # sorted under a hidden alphabet: always solvable
    result = alien_order(words)
    if some_order_exists(words):
        assert result != "" and sorted_under(words, result), (words, result)
        valid += 1
    else:
        assert result == "", (words, result)
        invalid += 1
print(f"1500 random word lists: {valid} solvable, {invalid} contradictory; every answer verified against all permutations")
```

```text
wertf '' '' z
1500 random word lists: 1175 solvable, 325 contradictory; every answer verified against all permutations
```

</details>

### Challenge 7 ⭐⭐⭐ — weighted job scheduling

Each job has a start, an end and a profit. You can run jobs one after another (a job may start exactly when the previous one ends) but never at the same time. Maximise the total profit. (Unlike Lesson D20's plain interval scheduling, a long, valuable job can beat several short ones, so greedy by end time fails.)

<details>
<summary><b>Hint</b></summary>

Sort the jobs by end time. `best[i]` = the best profit using only the first `i` jobs. For job `i` you either skip it (`best[i-1]`) or take it and add the best profit achievable with jobs that finish by its start: find that count with binary search (Lesson D12).

</details>

<details>
<summary><b>Show solution</b></summary>

```python
import random
from bisect import bisect_right
from itertools import combinations


def max_profit(jobs):
    jobs = sorted(jobs, key=lambda job: job[1])              # by end time
    ends = [job[1] for job in jobs]
    best = [0] * (len(jobs) + 1)                             # best[i]: using only the first i jobs
    for i, (start, end, profit) in enumerate(jobs, start=1):
        k = bisect_right(ends, start, 0, i - 1)              # how many earlier jobs end by `start`
        best[i] = max(best[i - 1], best[k] + profit)
    return best[-1]


def brute(jobs):
    best = 0
    for size in range(len(jobs) + 1):
        for chosen in combinations(jobs, size):
            ordered = sorted(chosen, key=lambda job: job[1])
            if all(ordered[i][1] <= ordered[i + 1][0] for i in range(len(ordered) - 1)):
                best = max(best, sum(job[2] for job in chosen))
    return best


jobs = [(1, 3, 50), (3, 5, 20), (6, 19, 100), (2, 100, 200)]
print(max_profit(jobs), max_profit([(1, 2, 5), (2, 3, 6)]), max_profit([]))
rng = random.Random(7)
for _ in range(1500):
    jobs = []
    for _ in range(rng.randint(0, 8)):
        start = rng.randint(0, 12)
        jobs.append((start, start + rng.randint(1, 6), rng.randint(1, 20)))
    assert max_profit(jobs) == brute(jobs), jobs
print("1500 random job lists agree with trying every subset")
```

```text
200 11 0
1500 random job lists agree with trying every subset
```

</details>

### Challenge 8 ⭐⭐⭐ — split into k equal-sum groups

Can a list of positive integers be divided into `k` groups, all with the **same sum**? (Every number goes in exactly one group.)

<details>
<summary><b>Hint 1</b></summary>

The total must divide evenly by `k`; each group's sum must be `total / k` and no number may exceed it.

</details>

<details>
<summary><b>Hint 2</b></summary>

Backtracking (Lesson D19): place numbers one at a time into one of `k` buckets without exceeding the target. Two prunings make it fast: place the **largest numbers first**, and never try two buckets that currently hold the same sum (they're interchangeable).

</details>

<details>
<summary><b>Show solution</b></summary>

```python
import random


def can_partition_k(nums, k):
    total = sum(nums)
    if total % k:
        return False
    target = total // k
    nums = sorted(nums, reverse=True)                        # big numbers first: dead ends appear early
    if nums and nums[0] > target:
        return False
    buckets = [0] * k

    def place(i):
        if i == len(nums):
            return True                                      # every number placed; all buckets must equal target
        tried = set()
        for b in range(k):
            if buckets[b] + nums[i] <= target and buckets[b] not in tried:
                tried.add(buckets[b])                        # identical buckets are interchangeable: try one
                buckets[b] += nums[i]
                if place(i + 1):
                    return True
                buckets[b] -= nums[i]
        return False

    return place(0)


def brute(nums, k):                                          # bitmask DP: dp[mask] = fill of the current bucket
    total = sum(nums)
    if total % k:
        return False
    target = total // k
    n = len(nums)
    dp = [-1] * (1 << n)
    dp[0] = 0
    for mask in range(1 << n):
        if dp[mask] < 0:
            continue
        for i in range(n):
            if not mask >> i & 1 and dp[mask] + nums[i] <= target:
                dp[mask | 1 << i] = (dp[mask] + nums[i]) % target
    return dp[-1] == 0


print(can_partition_k([4, 3, 2, 3, 5, 2, 1], 4), can_partition_k([1, 2, 3, 4], 3), can_partition_k([2, 2, 2, 2, 3, 4, 5], 4))
rng = random.Random(8)
yes = no = 0
for _ in range(1500):
    k = rng.randint(1, 4)
    if rng.random() < 0.5:                                   # build a guaranteed "yes" case, then shuffle
        target = rng.randint(2, 8)
        nums = []
        for _ in range(k):
            left = target
            while left:
                part = rng.randint(1, left)
                nums.append(part)
                left -= part
        rng.shuffle(nums)
        if len(nums) > 12:
            continue                                         # keep the brute force small
    else:
        nums = [rng.randint(1, 6) for _ in range(rng.randint(1, 9))]
    result = can_partition_k(nums, k)
    assert result == brute(nums, k), (nums, k)
    yes, no = yes + result, no + (not result)
print(f"{yes + no} random cases ({yes} yes, {no} no) agree with the bitmask DP")
```

```text
True False False
1487 random cases (1040 yes, 447 no) agree with the bitmask DP
```

Sorting big-first and skipping equal buckets turn a search that could try kⁿ placements into one that finishes instantly on these sizes.

</details>

---

# Part B — The Dependency Analyzer

## B.1 What we are building and why

Every large SAP landscape (and every large code base) has the same recurring questions:

| Question | Algorithm | Lesson |
|----------|-----------|:------:|
| In what order can things be transported or built, dependencies first? | topological sort (Kahn's algorithm, with a heap for a stable alphabetical tie-break) | D18, D16 |
| Which things can be built **in parallel**? | Kahn's algorithm, level by level | D18 |
| What is affected if I change object X? | BFS on the **reversed** graph, level by level | D18, D17 |
| What does X need, directly and indirectly? | DFS (transitive closure) | D18 |
| How does A end up depending on B? | BFS shortest chain with parent pointers | D18 |
| Is anything caught in a loop (includes that include each other)? | strongly connected components (Kosaraju: two DFS passes plus a transposed graph) | D17, D18 |
| What is the longest chain of dependencies? | dynamic programming over a topological order | D21 |
| Which objects would hurt the most if they broke? | impact size, ranked | D16 |
| What do we use that we do not own (standard tables, BAPIs)? | set difference | D4 |

The input is **ABAP-like source text**: `INCLUDE` statements, `CALL FUNCTION '…'` and `SELECT … FROM table` / `JOIN table`. Comments (`*` at the start of a line, and everything after `"`) are ignored. This is a deliberately small slice of real ABAP; the structure (parse → graph → questions → report) is the same for a full tool.

The design keeps the **parser** (text in, references out), the **graph** (all the algorithms) and the **report** (formatting) separate, so each can be tested alone.

```text
depan/
├── depan/
│   ├── __init__.py     public names
│   ├── parser.py       source text -> [(kind, NAME), ...]
│   ├── graph.py        DependencyGraph: every algorithm lives here
│   ├── report.py       graph -> readable text
│   ├── samples.py      a small made-up code base (+ writes it to disk)
│   └── __main__.py     command line:  python -m depan FOLDER [--focus NAME]
├── tests/
│   ├── __init__.py
│   └── test_depan.py   26 tests, including randomised comparisons with brute force
└── demo.py             a guided tour
```

Only the standard library is used: no installation needed.

## B.2 The package and the parser

Create the folders `depan\depan` and `depan\tests`. The package's `__init__.py` just exposes the public names; `tests\__init__.py` is an **empty file** (it makes `tests` a package so `python -m unittest` can find it).

```python
# file: depan/__init__.py
"""depan: a small dependency analyser for ABAP-like source code."""
from .graph import CycleError, DependencyGraph
from .parser import kind_of, references

__all__ = ["CycleError", "DependencyGraph", "kind_of", "references"]
```


Four regular expressions (Phase 4, Lesson 83), each capturing the object name. Comments are removed first so a commented-out `INCLUDE` doesn't count. The function returns each reference once, in the order it first appears.

```python
# file: depan/parser.py
"""Find the objects that an ABAP-like source file refers to."""
import re

# A line starting with * is a comment; so is everything after a double quote.
_COMMENT = re.compile(r'^\*[^\n]*|"[^\n]*', re.M)
_INCLUDE = re.compile(r"^\s*INCLUDE\s+(\w+)\s*\.", re.I | re.M)
_CALL = re.compile(r"\bCALL\s+FUNCTION\s+'(\w+)'", re.I)
_FROM = re.compile(r"\bSELECT\b[^.]*?\bFROM\s+(\w+)", re.I | re.S)
_JOIN = re.compile(r"\bJOIN\s+(\w+)", re.I)
_REPORT = re.compile(r"^\s*(?:REPORT|PROGRAM)\b", re.I | re.M)
_FUNCTION = re.compile(r"^\s*FUNCTION\s+\w+\s*\.", re.I | re.M)

_PATTERNS = (
    ("INCLUDE", _INCLUDE),
    ("FUNCTION", _CALL),
    ("TABLE", _FROM),
    ("TABLE", _JOIN),
)


def strip_comments(text):
    return _COMMENT.sub("", text)


def kind_of(text):
    """What kind of object does this source define?"""
    clean = strip_comments(text)
    if _REPORT.search(clean):
        return "REPORT"
    if _FUNCTION.search(clean):
        return "FUNCTION"
    return "INCLUDE"


def references(text):
    """Return [(kind, NAME), ...]: every object the source uses, once each, in the order first used."""
    clean = strip_comments(text)
    hits = []
    for kind, pattern in _PATTERNS:
        for match in pattern.finditer(clean):
            hits.append((match.start(1), kind, match.group(1).upper()))
    hits.sort()
    seen, result = set(), []
    for _, kind, name in hits:
        if (kind, name) not in seen:
            seen.add((kind, name))
            result.append((kind, name))
    return result
```

## B.3 The graph

The graph stores **both directions**: `uses[A]` (what A needs) and `used_by[A]` (who needs A). Keeping the reversed graph costs a little memory and makes "what breaks if I change A?" as cheap as "what does A need?". Everything interesting lives in this one class:

- `dependencies` / `impact`: iterative DFS over `uses` or `used_by`.
- `impact_levels`: BFS on `used_by`, one list per distance.
- `chain`: BFS with parent pointers for the shortest explanation of "why does A depend on B".
- `cycles`: Kosaraju's algorithm. A first DFS records the order in which nodes *finish*; a second search on the reversed graph, starting from the node that finished last, collects each strongly connected group. A group with more than one member, or a node that depends on itself, is a cycle.
- `build_order`: Kahn's algorithm with a **heap** for the ready set, so ties break alphabetically and the output is the same every run. Raises `CycleError` (carrying the cycles) if some objects never become ready.
- `layers`: the same idea one level at a time (what can be built in parallel).
- `longest_chain`: dynamic programming in build order: `height[node] = 1 + max(height of its dependencies)`.

```python
# file: depan/graph.py
"""The dependency graph and everything we can ask of it."""
import heapq
from collections import deque

from .parser import kind_of, references


class CycleError(Exception):
    """Raised when something needs an order but the objects depend on each other in a loop."""

    def __init__(self, cycles):
        self.cycles = cycles
        text = "; ".join(" -> ".join(group + [group[0]]) for group in cycles)
        super().__init__("dependency cycle: " + text)


class DependencyGraph:
    """A directed graph: an edge A -> B means "A depends on B" (A includes or calls B)."""

    def __init__(self):
        self.uses = {}        # name -> set of names it depends on
        self.used_by = {}     # name -> set of names that depend on it (the reversed graph)
        self.kind = {}        # name -> REPORT / INCLUDE / FUNCTION / TABLE
        self.defined = set()  # names for which we have source code (the rest are external)

    # ---------------------------------------------------------------- building
    def add_node(self, name, kind=None):
        name = name.upper()
        self.uses.setdefault(name, set())
        self.used_by.setdefault(name, set())
        if kind and (name not in self.kind or name in self.defined):
            self.kind[name] = kind
        return name

    def add_dependency(self, user, used):
        user, used = self.add_node(user), self.add_node(used)
        self.uses[user].add(used)
        self.used_by[used].add(user)

    @classmethod
    def from_sources(cls, sources):
        """sources: {object name: source text}."""
        graph = cls()
        for name, text in sources.items():
            name = graph.add_node(name)
            graph.defined.add(name)
            graph.kind[name] = kind_of(text)
        for name, text in sources.items():
            for kind, target in references(text):
                graph.add_node(target, kind)
                graph.add_dependency(name, target)
        return graph

    @property
    def nodes(self):
        return sorted(self.uses)

    def edge_count(self):
        return sum(len(targets) for targets in self.uses.values())

    # ---------------------------------------------------------------- reachability
    def dependencies(self, name):
        """Everything `name` needs, directly or indirectly (depth-first search)."""
        return self._reach(name.upper(), self.uses)

    def impact(self, name):
        """Everything that would be affected if `name` changed: its direct and indirect users."""
        return self._reach(name.upper(), self.used_by)

    @staticmethod
    def _reach(start, edges):
        seen, stack = set(), [start]
        while stack:
            node = stack.pop()
            for nxt in edges[node]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        return sorted(seen)

    def impact_levels(self, name):
        """Breadth-first search on the reversed graph: [[direct users], [users of those], ...]."""
        start = name.upper()
        seen = {start}
        level, levels = [start], []
        while True:
            nxt = sorted({u for node in level for u in self.used_by[node] if u not in seen})
            if not nxt:
                return levels
            seen.update(nxt)
            levels.append(nxt)
            level = nxt

    def chain(self, source, target):
        """A shortest chain of dependencies from `source` down to `target`, or None."""
        source, target = source.upper(), target.upper()
        parent = {source: None}
        queue = deque([source])
        while queue:
            node = queue.popleft()
            if node == target:
                path = []
                while node is not None:
                    path.append(node)
                    node = parent[node]
                return path[::-1]
            for nxt in sorted(self.uses[node]):
                if nxt not in parent:
                    parent[nxt] = node
                    queue.append(nxt)
        return None

    # ---------------------------------------------------------------- cycles
    def cycles(self):
        """Groups of objects that depend on each other in a loop (Kosaraju's algorithm).

        Pass 1: depth-first search on the graph, recording the order in which nodes *finish*.
        Pass 2: search the reversed graph, starting from the node that finished last. Each search
        tree is one strongly connected group.
        """
        seen, finish_order = set(), []
        for start in self.nodes:
            if start in seen:
                continue
            seen.add(start)
            stack = [(start, iter(sorted(self.uses[start])))]
            while stack:
                node, children = stack[-1]
                for child in children:
                    if child not in seen:
                        seen.add(child)
                        stack.append((child, iter(sorted(self.uses[child]))))
                        break
                else:
                    finish_order.append(node)
                    stack.pop()
        assigned, groups = set(), []
        for start in reversed(finish_order):
            if start in assigned:
                continue
            assigned.add(start)
            group, stack = [], [start]
            while stack:
                node = stack.pop()
                group.append(node)
                for user in self.used_by[node]:
                    if user not in assigned:
                        assigned.add(user)
                        stack.append(user)
            if len(group) > 1 or start in self.uses[start]:
                groups.append(sorted(group))
        return sorted(groups)

    # ---------------------------------------------------------------- ordering
    def build_order(self):
        """Dependencies first (topological order, ties broken alphabetically). Raises CycleError."""
        waiting = {n: len(self.uses[n]) for n in self.uses}
        ready = [n for n, count in waiting.items() if count == 0]
        heapq.heapify(ready)
        order = []
        while ready:
            node = heapq.heappop(ready)
            order.append(node)
            for user in self.used_by[node]:
                waiting[user] -= 1
                if waiting[user] == 0:
                    heapq.heappush(ready, user)
        if len(order) != len(self.uses):
            raise CycleError(self.cycles())
        return order

    def layers(self):
        """Groups that can be built in parallel: layer 0 needs nothing, layer 1 needs only layer 0, ..."""
        waiting = {n: len(self.uses[n]) for n in self.uses}
        layer = sorted(n for n, count in waiting.items() if count == 0)
        result, done = [], 0
        while layer:
            result.append(layer)
            done += len(layer)
            nxt = []
            for node in layer:
                for user in self.used_by[node]:
                    waiting[user] -= 1
                    if waiting[user] == 0:
                        nxt.append(user)
            layer = sorted(nxt)
        if done != len(self.uses):
            raise CycleError(self.cycles())
        return result

    def longest_chain(self):
        """The longest chain of dependencies (a dynamic programme over the build order)."""
        height, best_child = {}, {}
        for node in self.build_order():                      # dependencies are processed first
            children = sorted(self.uses[node], key=lambda c: (-height[c], c))
            best_child[node] = children[0] if children else None
            height[node] = 1 + (height[children[0]] if children else 0)
        if not height:
            return []
        node = min(height, key=lambda n: (-height[n], n))
        chain = []
        while node is not None:
            chain.append(node)
            node = best_child[node]
        return chain

    # ---------------------------------------------------------------- questions for a report
    def roots(self):
        """Defined objects nothing else uses: entry points, or dead code worth a second look."""
        return sorted(n for n in self.defined if not self.used_by[n])

    def external(self):
        """Objects that are used but for which we have no source (standard SAP objects, other systems)."""
        return sorted(set(self.uses) - self.defined)

    def most_impactful(self, count=3):
        """The objects whose change would affect the most other objects."""
        sizes = [(n, len(self.impact(n))) for n in self.uses]
        sizes.sort(key=lambda item: (-item[1], item[0]))         # biggest impact first, then by name
        return sizes[:count]
```

## B.4 The report, samples and command line

```python
# file: depan/report.py
"""Turn a graph into a readable report."""
from .graph import CycleError, DependencyGraph


def build_report(graph, focus=None):
    lines = []
    out = lines.append
    kinds = {}
    for name in graph.nodes:
        kinds[graph.kind.get(name, "?")] = kinds.get(graph.kind.get(name, "?"), 0) + 1
    summary = ", ".join(f"{count} {kind.lower()}" for kind, count in sorted(kinds.items()))
    out(f"Objects: {len(graph.nodes)} ({summary}); dependencies: {graph.edge_count()}")

    cycles = graph.cycles()
    if cycles:
        out("")
        out("CYCLES (these cannot be ordered until the loop is broken):")
        for group in cycles:
            out("  " + " -> ".join(group + [group[0]]))
    else:
        out("")
        out("Build order (dependencies first):")
        for number, layer in enumerate(graph.layers(), start=1):
            out(f"  step {number}: {', '.join(layer)}")
        chain = graph.longest_chain()
        out(f"Longest dependency chain ({len(chain)} objects): {' -> '.join(chain)}")

    out("")
    out("Entry points / unused (nothing depends on them): " + (", ".join(graph.roots()) or "none"))
    out("External (no source here): " + (", ".join(graph.external()) or "none"))
    out("Most impactful objects (a change here affects the most others):")
    for name, size in graph.most_impactful(3):
        out(f"  {name:<22} affects {size}")

    if focus:
        focus = focus.upper()
        out("")
        out(f"Impact of changing {focus}:")
        levels = graph.impact_levels(focus)
        if not levels:
            out("  nothing depends on it")
        for distance, names in enumerate(levels, start=1):
            label = "direct" if distance == 1 else f"{distance} steps"
            out(f"  {label:<9} {', '.join(names)}")
    return "\n".join(lines)


def analyse(sources, focus=None):
    return build_report(DependencyGraph.from_sources(sources), focus)


__all__ = ["CycleError", "analyse", "build_report"]
```

The sample code base is small enough to read in a minute and includes the interesting cases: a standard SAP table (`MARA`) and a BAPI that have no source here, a function module used from several places, a shared include (`ZTYPES`) that sits at the bottom of many chains, and an old report nobody uses.

```python
# file: depan/samples.py
"""A small, made-up ABAP-like code base used by the demo and the tests."""

SOURCES = {
    "ZSALES_REPORT": """
REPORT zsales_report.
* Sales overview report
INCLUDE zsales_top.
INCLUDE zsales_sel.
START-OF-SELECTION.
  SELECT * FROM zorders INTO TABLE lt_orders.
  CALL FUNCTION 'Z_PRICE_CALC'.
""",
    "ZSALES_TOP": """
* global data of the sales report
INCLUDE ztypes.
DATA gv_total TYPE p.
""",
    "ZSALES_SEL": """
* selection screen
INCLUDE ztypes.
SELECT-OPTIONS s_date FOR sy-datum.
""",
    "ZSTOCK_REPORT": """
REPORT zstock_report.
INCLUDE zstock_top.
SELECT matnr FROM mara INTO TABLE lt_mat.
CALL FUNCTION 'BAPI_MATERIAL_GET_DETAIL'.
CALL FUNCTION 'Z_ROUND'.
""",
    "ZSTOCK_TOP": """
INCLUDE ztypes.
""",
    "Z_PRICE_CALC": """
FUNCTION z_price_calc.
  INCLUDE zpricing_core.
  SELECT * FROM konv INTO TABLE lt_cond.   " pricing conditions
  CALL FUNCTION 'Z_ROUND'.
ENDFUNCTION.
""",
    "ZPRICING_CORE": """
INCLUDE ztypes.
CALL FUNCTION 'Z_ROUND'.
""",
    "Z_ROUND": """
FUNCTION z_round.
  rounded = round( value ).
ENDFUNCTION.
""",
    "ZTYPES": """
TYPES: ty_amount TYPE p LENGTH 8 DECIMALS 2.
""",
    "ZOLD_REPORT": """
REPORT zold_report.
INCLUDE zold_util.
""",
    "ZOLD_UTIL": """
* nobody includes the old report any more
""",
}


def write_to(folder):
    """Write the sample code base as one .abap file per object."""
    from pathlib import Path

    target = Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    for name, text in SOURCES.items():
        (target / f"{name.lower()}.abap").write_text(text.lstrip("\n"), encoding="utf-8")
    return sorted(p.name for p in target.iterdir())


if __name__ == "__main__":
    import sys

    folder = sys.argv[1] if len(sys.argv) > 1 else "sample_src"
    files = write_to(folder)
    print(f"wrote {len(files)} files to {folder}")
```

```python
# file: depan/__main__.py
"""Command line:  python -m depan FOLDER [--focus NAME]"""
import argparse
import sys
from pathlib import Path

from .report import analyse


def load_sources(folder):
    """Read every .abap / .txt file under `folder`; the file name (without extension) is the object name."""
    sources = {}
    for path in sorted(Path(folder).rglob("*")):
        if path.is_file() and path.suffix.lower() in {".abap", ".txt"}:
            sources[path.stem.upper()] = path.read_text(encoding="utf-8", errors="replace")
    return sources


def main(argv=None):
    parser = argparse.ArgumentParser(prog="depan", description="Analyse dependencies in ABAP-like source files.")
    parser.add_argument("folder", help="folder containing the source files")
    parser.add_argument("--focus", help="also list everything affected by a change to this object")
    args = parser.parse_args(argv)
    sources = load_sources(args.folder)
    if not sources:
        print(f"No .abap or .txt files found under {args.folder!r}", file=sys.stderr)
        return 1
    print(analyse(sources, args.focus))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## B.5 A guided tour

```python
# file: demo.py
"""Run the analyser on the sample code base."""
from depan import CycleError, DependencyGraph
from depan.report import analyse
from depan.samples import SOURCES

print(analyse(SOURCES, focus="ZTYPES"))

print()
graph = DependencyGraph.from_sources(SOURCES)
print("Does ZSALES_REPORT depend on ZTYPES?   ", graph.chain("ZSALES_REPORT", "ZTYPES"))
print("All dependencies of Z_PRICE_CALC:       ", graph.dependencies("Z_PRICE_CALC"))
print("Who is affected if Z_ROUND changes?     ", graph.impact("Z_ROUND"))

print()
broken = dict(SOURCES)
broken["ZTYPES"] += "\nINCLUDE zsales_top.\n"        # ZTYPES now includes ZSALES_TOP, which includes ZTYPES
broken_graph = DependencyGraph.from_sources(broken)
print("cycles found:", broken_graph.cycles())
try:
    broken_graph.build_order()
except CycleError as error:
    print("CycleError:", error)
```

Run it from CMD inside the project folder:

```bat
python demo.py
```

and you get:

```text
Objects: 15 (3 function, 6 include, 3 report, 3 table); dependencies: 17

Build order (dependencies first):
  step 1: BAPI_MATERIAL_GET_DETAIL, KONV, MARA, ZOLD_UTIL, ZORDERS, ZTYPES, Z_ROUND
  step 2: ZOLD_REPORT, ZPRICING_CORE, ZSALES_SEL, ZSALES_TOP, ZSTOCK_TOP
  step 3: ZSTOCK_REPORT, Z_PRICE_CALC
  step 4: ZSALES_REPORT
Longest dependency chain (4 objects): ZSALES_REPORT -> Z_PRICE_CALC -> ZPRICING_CORE -> ZTYPES

Entry points / unused (nothing depends on them): ZOLD_REPORT, ZSALES_REPORT, ZSTOCK_REPORT
External (no source here): BAPI_MATERIAL_GET_DETAIL, KONV, MARA, ZORDERS
Most impactful objects (a change here affects the most others):
  ZTYPES                 affects 7
  Z_ROUND                affects 4
  KONV                   affects 2

Impact of changing ZTYPES:
  direct    ZPRICING_CORE, ZSALES_SEL, ZSALES_TOP, ZSTOCK_TOP
  2 steps   ZSALES_REPORT, ZSTOCK_REPORT, Z_PRICE_CALC

Does ZSALES_REPORT depend on ZTYPES?    ['ZSALES_REPORT', 'ZSALES_SEL', 'ZTYPES']
All dependencies of Z_PRICE_CALC:        ['KONV', 'ZPRICING_CORE', 'ZTYPES', 'Z_ROUND']
Who is affected if Z_ROUND changes?      ['ZPRICING_CORE', 'ZSALES_REPORT', 'ZSTOCK_REPORT', 'Z_PRICE_CALC']

cycles found: [['ZSALES_TOP', 'ZTYPES']]
CycleError: dependency cycle: ZSALES_TOP -> ZTYPES -> ZSALES_TOP
```

Read the output the way a consultant would:

- **Build order.** Step 1 holds everything with no dependencies (including the external `MARA` and `KONV`); `ZSALES_REPORT` can only be built in step 4. Four steps for 15 objects is the parallelism available.
- **Longest chain.** `ZSALES_REPORT -> Z_PRICE_CALC -> ZPRICING_CORE -> ZTYPES`: four objects deep. Chain length is a rough measure of how far a change at the bottom can travel.
- **Entry points / unused.** `ZSALES_REPORT` and `ZSTOCK_REPORT` are real entry points; `ZOLD_REPORT` is the candidate for deletion (its only include `ZOLD_UTIL` is also dead).
- **Most impactful.** Changing `ZTYPES` touches 7 other objects, almost half of the code base. That is exactly the object to protect with tests and change control.
- **Impact of `ZTYPES`.** Four direct users, then three more one level further out.
- **The cycle.** When `ZTYPES` is made to include `ZSALES_TOP` (which includes `ZTYPES`), the analyser names the loop and refuses to produce an order.

## B.6 The command line

`samples.py` can write the sample code base to disk as one file per object, and `python -m depan` analyses any folder of `.abap` or `.txt` files (the file name is the object name):

```bat
python -m depan.samples sample_src
python -m depan sample_src --focus ZTYPES
```

```text
wrote 11 files to sample_src
```

Point it at a folder of your own exported sources the same way. A missing or empty folder prints a message and exits with status 1.

## B.7 The tests

The 26 tests are in four groups:

| Group | What it proves |
|-------|----------------|
| `ParserTests` | includes, calls, selects and joins are found; comments are ignored; case and duplicates are normalised; the empty source works |
| `SampleGraphTests` | exact counts, external objects and roots, build-order validity *by definition* (every dependency comes earlier), layers, impact, chain, longest chain, ranking |
| `CycleTests` | a 2-cycle, a self-dependency, a diamond (not a cycle), two separate cycles, the empty graph |
| `RandomisedTests` | on hundreds of random graphs, `dependencies`, `impact`, `cycles`, build order and `layers` are compared with a slow transitive-closure oracle; `longest_chain` is compared with plain recursion |

The complete test file (read the `RandomisedTests` class last; it is the interesting one):

```python
# file: tests/test_depan.py
import contextlib
import io
import random
import tempfile
import unittest
from itertools import product

from depan import CycleError, DependencyGraph, kind_of, references
from depan.__main__ import load_sources, main
from depan.report import analyse
from depan.samples import SOURCES, write_to


class ParserTests(unittest.TestCase):
    def test_include_function_and_table_are_found_in_order(self):
        text = "INCLUDE zone.\nSELECT * FROM ztab INTO TABLE t.\nCALL FUNCTION 'Z_F'.\n"
        self.assertEqual(references(text), [("INCLUDE", "ZONE"), ("TABLE", "ZTAB"), ("FUNCTION", "Z_F")])

    def test_comments_are_ignored(self):
        text = "* INCLUDE zhidden.\nINCLUDE zreal.   \" INCLUDE zalso_hidden.\n"
        self.assertEqual(references(text), [("INCLUDE", "ZREAL")])

    def test_names_are_upper_cased_and_deduplicated(self):
        text = "include zabc.\nINCLUDE ZABC.\nCALL FUNCTION 'z_x'.\nCALL FUNCTION 'Z_X'.\n"
        self.assertEqual(references(text), [("INCLUDE", "ZABC"), ("FUNCTION", "Z_X")])

    def test_select_spanning_lines_and_joins(self):
        text = "SELECT a b\n  FROM zorders AS o\n  INNER JOIN zitems AS i ON o~id = i~id\n  INTO TABLE t.\n"
        self.assertEqual(references(text), [("TABLE", "ZORDERS"), ("TABLE", "ZITEMS")])

    def test_kinds(self):
        self.assertEqual(kind_of("REPORT zr.\n"), "REPORT")
        self.assertEqual(kind_of("FUNCTION z_f.\nENDFUNCTION.\n"), "FUNCTION")
        self.assertEqual(kind_of("DATA x TYPE i.\n"), "INCLUDE")
        self.assertEqual(kind_of("* REPORT in a comment\nDATA x TYPE i.\n"), "INCLUDE")

    def test_empty_source(self):
        self.assertEqual(references(""), [])


class SampleGraphTests(unittest.TestCase):
    def setUp(self):
        self.graph = DependencyGraph.from_sources(SOURCES)

    def test_counts(self):
        self.assertEqual(len(self.graph.nodes), 15)
        self.assertEqual(self.graph.edge_count(), 17)

    def test_external_and_roots(self):
        self.assertEqual(self.graph.external(), ["BAPI_MATERIAL_GET_DETAIL", "KONV", "MARA", "ZORDERS"])
        self.assertEqual(self.graph.roots(), ["ZOLD_REPORT", "ZSALES_REPORT", "ZSTOCK_REPORT"])

    def test_build_order_puts_dependencies_first(self):
        position = {name: i for i, name in enumerate(self.graph.build_order())}
        for user, used_set in self.graph.uses.items():
            for used in used_set:
                self.assertLess(position[used], position[user])

    def test_layers_cover_everything_once(self):
        layers = self.graph.layers()
        flat = [name for layer in layers for name in layer]
        self.assertEqual(sorted(flat), self.graph.nodes)
        self.assertEqual(len(layers), 4)

    def test_impact_and_dependencies(self):
        self.assertEqual(self.graph.impact("ztypes"), ["ZPRICING_CORE", "ZSALES_REPORT", "ZSALES_SEL", "ZSALES_TOP",
                                                       "ZSTOCK_REPORT", "ZSTOCK_TOP", "Z_PRICE_CALC"])
        self.assertEqual(self.graph.dependencies("Z_PRICE_CALC"), ["KONV", "ZPRICING_CORE", "ZTYPES", "Z_ROUND"])
        self.assertEqual(self.graph.impact("ZSALES_REPORT"), [])

    def test_impact_levels(self):
        self.assertEqual(self.graph.impact_levels("ZTYPES"),
                         [["ZPRICING_CORE", "ZSALES_SEL", "ZSALES_TOP", "ZSTOCK_TOP"],
                          ["ZSALES_REPORT", "ZSTOCK_REPORT", "Z_PRICE_CALC"]])

    def test_chain(self):
        self.assertEqual(self.graph.chain("ZSALES_REPORT", "ZTYPES"), ["ZSALES_REPORT", "ZSALES_SEL", "ZTYPES"])
        self.assertIsNone(self.graph.chain("ZTYPES", "ZSALES_REPORT"))
        self.assertEqual(self.graph.chain("MARA", "MARA"), ["MARA"])

    def test_longest_chain(self):
        self.assertEqual(self.graph.longest_chain(),
                         ["ZSALES_REPORT", "Z_PRICE_CALC", "ZPRICING_CORE", "ZTYPES"])

    def test_most_impactful(self):
        self.assertEqual(self.graph.most_impactful(2), [("ZTYPES", 7), ("Z_ROUND", 4)])

    def test_no_cycles_in_the_sample(self):
        self.assertEqual(self.graph.cycles(), [])

    def test_report_mentions_the_essentials(self):
        text = analyse(SOURCES, focus="Z_ROUND")
        self.assertIn("Build order", text)
        self.assertIn("Longest dependency chain (4 objects)", text)
        self.assertIn("Impact of changing Z_ROUND", text)


class CycleTests(unittest.TestCase):
    def make(self, edges):
        graph = DependencyGraph()
        for user, used in edges:
            graph.add_dependency(user, used)
        return graph

    def test_two_node_cycle(self):
        graph = self.make([("A", "B"), ("B", "A"), ("C", "A")])
        self.assertEqual(graph.cycles(), [["A", "B"]])
        with self.assertRaises(CycleError) as caught:
            graph.build_order()
        self.assertEqual(caught.exception.cycles, [["A", "B"]])
        self.assertIn("A -> B -> A", str(caught.exception))

    def test_self_dependency_is_a_cycle(self):
        graph = self.make([("A", "A")])
        self.assertEqual(graph.cycles(), [["A"]])
        with self.assertRaises(CycleError):
            graph.layers()

    def test_diamond_is_not_a_cycle(self):
        graph = self.make([("A", "B"), ("A", "C"), ("B", "D"), ("C", "D")])
        self.assertEqual(graph.cycles(), [])
        self.assertEqual(graph.build_order(), ["D", "B", "C", "A"])

    def test_two_separate_cycles(self):
        graph = self.make([("A", "B"), ("B", "A"), ("X", "Y"), ("Y", "Z"), ("Z", "X"), ("A", "X")])
        self.assertEqual(graph.cycles(), [["A", "B"], ["X", "Y", "Z"]])

    def test_empty_graph(self):
        graph = DependencyGraph()
        self.assertEqual(graph.build_order(), [])
        self.assertEqual(graph.layers(), [])
        self.assertEqual(graph.longest_chain(), [])
        self.assertEqual(graph.cycles(), [])


class CommandLineTests(unittest.TestCase):
    def test_files_on_disk_give_the_same_graph(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(len(write_to(folder)), len(SOURCES))
            loaded = load_sources(folder)
        self.assertEqual(sorted(loaded), sorted(SOURCES))
        self.assertEqual(analyse(loaded), analyse(SOURCES))

    def test_main_prints_a_report_and_reports_empty_folders(self):
        with tempfile.TemporaryDirectory() as folder:
            with contextlib.redirect_stderr(io.StringIO()):   # the error message is expected; keep the test output clean
                self.assertEqual(main([folder]), 1)           # nothing there yet
            write_to(folder)
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                self.assertEqual(main([folder, "--focus", "z_round"]), 0)
        self.assertIn("Impact of changing Z_ROUND", buffer.getvalue())


class RandomisedTests(unittest.TestCase):
    """Compare the fast algorithms with slow but obviously correct ones on random graphs."""

    @staticmethod
    def random_graph(rng, size, density, acyclic):
        graph = DependencyGraph()
        names = [f"N{i}" for i in range(size)]
        for name in names:
            graph.add_node(name)
        for a, b in product(range(size), repeat=2):
            if rng.random() < density and (a < b if acyclic else a != b or rng.random() < 0.1):
                graph.add_dependency(names[a], names[b])
        return graph

    @staticmethod
    def reachability(graph):
        """Warshall's transitive closure: reach[a][b] is True if a depends (indirectly) on b."""
        names = graph.nodes
        reach = {a: {b: b in graph.uses[a] for b in names} for a in names}
        for k in names:
            for i in names:
                if reach[i][k]:
                    for j in names:
                        if reach[k][j]:
                            reach[i][j] = True
        return reach

    def test_reachability_cycles_and_order(self):
        rng = random.Random(7)
        for case in range(300):
            graph = self.random_graph(rng, rng.randint(1, 9), rng.choice([0.1, 0.25, 0.5]), acyclic=rng.random() < 0.5)
            reach = self.reachability(graph)
            for name in graph.nodes:
                self.assertEqual(graph.dependencies(name), sorted(b for b in graph.nodes if reach[name][b]))
                self.assertEqual(graph.impact(name), sorted(a for a in graph.nodes if reach[a][name]))
            expected = sorted(
                sorted(b for b in graph.nodes if b == a or (reach[a][b] and reach[b][a]))
                for a in graph.nodes if reach[a][a]
            )
            expected = sorted({tuple(group) for group in expected})
            self.assertEqual([tuple(g) for g in graph.cycles()], expected)
            if expected:
                with self.assertRaises(CycleError):
                    graph.build_order()
            else:
                order = graph.build_order()
                position = {n: i for i, n in enumerate(order)}
                self.assertEqual(sorted(order), graph.nodes)
                for user in graph.nodes:
                    for used in graph.uses[user]:
                        self.assertLess(position[used], position[user])
                layer_of = {n: i for i, layer in enumerate(graph.layers()) for n in layer}
                for user in graph.nodes:
                    for used in graph.uses[user]:
                        self.assertLess(layer_of[used], layer_of[user])

    def test_longest_chain_against_brute_force(self):
        rng = random.Random(8)
        for case in range(300):
            graph = self.random_graph(rng, rng.randint(1, 8), rng.choice([0.15, 0.3, 0.5]), acyclic=True)

            def longest_from(node):
                return 1 + max((longest_from(n) for n in graph.uses[node]), default=0)

            best = max(longest_from(n) for n in graph.nodes)
            chain = graph.longest_chain()
            self.assertEqual(len(chain), best)
            for a, b in zip(chain, chain[1:]):
                self.assertIn(b, graph.uses[a])


if __name__ == "__main__":
    unittest.main()
```

Run them:

```bat
python -m unittest
```

```text
..........................
----------------------------------------------------------------------
Ran 26 tests in 0.04s

OK
```

Add `-v` to see each test by name. The last group is the one that gives real confidence: it is the same *race against a brute force* you practised in the Gym, applied to a real tool. (As a check on the checkers, we deliberately broke the code twice, changing the cycle threshold and following the wrong edge direction, and the tests failed both times.)

## B.8 Extending it

Pick two; each uses ideas from the phase.

1. **More statements.** Parse `PERFORM … IN PROGRAM`, `SUBMIT`, `CALL METHOD`, `CALL TRANSACTION`. Add a `kind` to each edge and let `--only INCLUDE` filter the report.
2. **Graphviz export.** Write `to_dot(graph)` that returns a `digraph` in DOT text, colouring cycles red and external objects grey; render it with Graphviz or paste it into an online viewer.
3. **Incremental analysis.** When one file changes, re-parse just that file and update `uses` / `used_by` instead of rebuilding the graph. What invariant must `add_dependency` and a new `remove_dependency` keep?
4. **Dead-code closure.** An object is dead if nothing *reachable from a real entry point* uses it. Given a list of entry points, compute the dead set with one BFS. Compare it with `roots()`.
5. **Parallel build planner.** Given `w` workers and a duration per object, simulate the build with a heap of finish times and report the total time. How does it compare with the number of layers?
6. **Cycle report with a suggested fix.** For each cycle, list the edges inside it and suggest the edge whose removal breaks the most cycles (a greedy heuristic: why is "minimum feedback edge set" hard in general?).
7. **Scale test.** Generate a random DAG with 100,000 objects and 500,000 edges, time every operation, and find which one is the first to be slow. Is it what the complexity table predicts?
8. **A design question.** The graph lives in memory. How would you answer "what does X depend on?" for a code base too large to load, with a database? Which of the lessons' ideas (index, BFS in SQL with a recursive query, caching) would you use?

---

# ✅ Phase 7 Exit Checklist

Tick an item only if you could do it **without looking**, on a blank file. The ones you can't are your revision list.

**Foundations (D1 – D4)**
- [ ] Explain Big-O as "how the cost grows with the input", name O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ), O(n!) with an example of each, and say why constants and lower-order terms are dropped.
- [ ] Distinguish best, worst, average and **amortised** cost, and explain why `list.append` is amortised O(1) while `list.insert(0, x)` and `list.pop(0)` are O(n).
- [ ] State the cost of the common list, string, dict, set and deque operations from memory, and spot the hidden O(n) (`x in list`, `s += t` in a loop, slicing in a loop).
- [ ] Explain how a hash table finds a key in about one step, what a collision is, why keys must be hashable and immutable, and when a `Counter`, `defaultdict` or `set` replaces a loop.
- [ ] Solve "have I seen this?", "count the occurrences", "group by", "two-sum" and "first non-repeating" with a hash table instead of a nested loop.

**Techniques on sequences (D5 – D7)**
- [ ] Write opposite-end two pointers (pair sum, palindrome, container with most water), read/write pointers (dedupe in place, move zeroes, partition), and merge-style pointers.
- [ ] Write a fixed window and a variable window (longest substring without repeats, minimum window substring); say why windows need non-negative numbers and what to use otherwise.
- [ ] Build a prefix-sum array, answer a range sum in O(1), count subarrays with sum `k` using a prefix sum plus a hash map (`seen[0] = 1`), and explain a difference array.

**Linear structures (D8 – D10)**
- [ ] Use a stack for bracket matching, undo, postfix evaluation and a monotonic stack ("next greater element"); use a deque for a queue and explain why `list.pop(0)` is the wrong tool.
- [ ] Implement a queue with two stacks and a ring buffer, and say which one gives amortised O(1).
- [ ] Reverse a linked list, find the middle and detect a cycle with fast and slow pointers, use a dummy head, and build an LRU cache from a dictionary and a doubly linked list.

**Recursion, search and sorting (D11 – D13)**
- [ ] Write a recursive function by naming the base case, the smaller problem and how the results combine; read a recursion's call tree and say why naive Fibonacci is exponential.
- [ ] Explain Python's recursion limit and the absence of tail-call optimisation, and convert a recursion into a loop with an explicit stack.
- [ ] Write binary search with a stated invariant (no off-by-one), lower/upper bound with `bisect`, search in a rotated array, and **binary search on the answer** with a monotonic feasibility test.
- [ ] Describe bubble, selection and insertion sort (O(n²)), merge sort and heap sort (O(n log n) always), quicksort (O(n log n) average, O(n²) worst, and what makes the worst case), counting sort (O(n + k)); explain why comparison sorting cannot beat n log n; explain stability and Python's Timsort and `key=`.

**Trees, heaps and graphs (D14 – D18)**
- [ ] Define root, leaf, height, depth, subtree; write pre-, in-, post- and level-order traversals recursively and iteratively; compute height, diameter, lowest common ancestor.
- [ ] Explain the BST invariant, write search, insert and delete (all three cases), and say why sorted insertion gives a chain and how self-balancing (AVL) fixes it.
- [ ] Explain a binary heap's array layout (children at `2i + 1`, `2i + 2`), sift-up and sift-down, why heapify is O(n), and use `heapq` for top-k, k-way merge, a running median and scheduling.
- [ ] Choose between an edge list, an adjacency matrix and an adjacency list, and say what each costs; build a graph class; explain degree, path, cycle, connected component, DAG.
- [ ] Write BFS (shortest path in an unweighted graph, levels, multi-source), iterative and recursive DFS, directed cycle detection with three colours, topological sort two ways, and Dijkstra with `heapq`; say why Dijkstra needs non-negative weights.
- [ ] Write union-find with path compression and union by size, and explain what Kruskal's algorithm uses it for.

**Strategies (D19 – D22)**
- [ ] Write the choose–explore–unchoose template for subsets, permutations, combinations, N-Queens and Sudoku, skip duplicates correctly, and prune early.
- [ ] Say when a greedy rule is correct (greedy-choice property, optimal substructure), give an exchange argument for interval scheduling, and produce a counterexample for coin change with `[1, 3, 4]` and for 0/1 knapsack.
- [ ] Solve a new problem with dynamic programming using the five steps (state, meaning, recurrence, base cases, order); write memoised and tabulated versions; recover the actual solution; write LCS, edit distance, knapsack (explain the loop direction) and coin change (explain the loop order).
- [ ] Use the bit identities `n & (n - 1)` and `n & -n`, XOR-cancelling, and a bitmask as a small set; sketch a trie; explain what a Fenwick or segment tree adds over prefix sums.
- [ ] Apply the seven-step method to an unfamiliar problem and use the **constraints table** to decide what complexity to aim for.

**The capstone**
- [ ] The Gym's `race()` harness runs on your machine and you can explain every failure it reports.
- [ ] Challenges 1 – 5 done without opening the solution; at least two of 6 – 8 attempted.
- [ ] The Dependency Analyzer runs, all 26 tests pass, and you can explain which lesson each method comes from.

**Explain-it-aloud questions** (two minutes each, to a rubber duck or a colleague)

1. A report that took 2 seconds on 1,000 rows takes 3 minutes on 20,000. What growth rate is that, and which two data-structure changes would you try first?
2. You have a sorted list of a million IDs and need to know whether 10,000 other IDs are in it. Compare three approaches and their costs.
3. A service must always process the most urgent job next, with jobs arriving all the time. Which structure, and what does each operation cost?
4. How do you decide between greedy, backtracking and dynamic programming for a new optimisation problem? What test do you run before trusting a greedy rule?
5. A build system must run thousands of tasks with dependencies, as many in parallel as possible, and must refuse impossible plans. Name the algorithms and what they cost.

---

# 📌 Phase 7 Quick Reference

### Growth rates at a glance

| Notation | Name | Doubling n does… | Typical example |
|----------|------|------------------|-----------------|
| O(1) | constant | nothing | dict lookup, `list.append` (amortised), array index |
| O(log n) | logarithmic | adds one step | binary search, heap push/pop, balanced BST |
| O(n) | linear | doubles the work | one pass, `x in list`, building a dict |
| O(n log n) | linearithmic | slightly more than doubles | good sorting, heap-based top-k |
| O(n²) | quadratic | quadruples | nested loops, bubble/insertion sort |
| O(2ⁿ) | exponential | squares the work | all subsets, naive Fibonacci |
| O(n!) | factorial | explodes | all permutations |

**What fits in about a second of Python:** n ≈ 10 for n!; ≈ 20 for 2ⁿ; ≈ 500 for n³; ≈ 5,000 for n²; ≈ 10⁵ for n log n; ≈ 10⁷ for n.

### What the built-ins cost

| Structure | Operation | Cost |
|-----------|-----------|------|
| `list` | `lst[i]`, `lst[i] = x`, `len`, `lst.append(x)`, `lst.pop()` | O(1) (append amortised) |
| `list` | `lst.insert(i, x)`, `lst.pop(i)`, `lst.pop(0)`, `del lst[i]`, `x in lst`, `lst.index(x)`, `lst.remove(x)` | O(n) |
| `list` | `lst[a:b]` (a copy), `lst + other`, `lst.copy()` | O(k) for k items |
| `list` | `lst.sort()`, `sorted(...)` | O(n log n), stable (Timsort); O(n) if already sorted |
| `dict` / `set` | get, set, delete, `in` | O(1) average, O(n) worst case |
| `dict` / `set` | iteration, `len` | O(n) / O(1) |
| `set` | `a & b` / `a \| b` / `a - b` | O(min(len(a), len(b))) / O(len(a) + len(b)) / O(len(a)) |
| `collections.deque` | `append`, `appendleft`, `pop`, `popleft` | O(1) |
| `collections.deque` | `d[i]` in the middle, `x in d` | O(n) |
| `heapq` | `heappush`, `heappop` | O(log n) |
| `heapq` | `heapify` | O(n) |
| `heapq` | `nsmallest(k, ...)`, `nlargest(k, ...)` | O(n log k) |
| `bisect` | `bisect_left`, `bisect_right` | O(log n) (on a sorted list) |
| `bisect` | `insort` | O(n) (the search is cheap, the shift is not) |
| `str` | `s[i]`, `len(s)`, `s.find(t)` | O(1), O(1), O(n·m) worst |
| `str` | `s += t` in a loop | O(n²) in total; build a list and `"".join(...)` instead |
| `functools.cache` | cached call | O(1) after the first |

### Algorithms and structures at a glance

| Task | Tool | Cost |
|------|------|------|
| Find in unsorted data | linear scan, or build a `set` / `dict` first | O(n) / O(1) after O(n) |
| Find in sorted data | binary search (`bisect`) | O(log n) |
| Sort | `sorted` (Timsort) | O(n log n) |
| Sort small integers | counting / radix sort | O(n + k) / O(d · (n + k)) |
| k largest | `heapq.nlargest` or a size-k min-heap | O(n log k) |
| Merge k sorted lists | `heapq.merge` | O(N log k) |
| Pair with a target sum | sorted + two pointers; or a hash set | O(n log n) / O(n) |
| Range sum, no updates | prefix sums | O(1) per query |
| Range sum, with updates | Fenwick / segment tree | O(log n) |
| Shortest path, unweighted | BFS | O(V + E) |
| Shortest path, weights ≥ 0 | Dijkstra with a heap | O((V + E) log V) |
| Shortest path, negative weights | Bellman–Ford | O(V · E) |
| Order with dependencies | topological sort (Kahn / DFS) | O(V + E) |
| Connected components, "same group?" | union-find / BFS | ≈ O(α(n)) per op / O(V + E) |
| Minimum spanning tree | Kruskal (sort + union-find) | O(E log E) |
| All subsets / permutations | backtracking | O(2ⁿ) / O(n!) |
| Count ways, min cost, feasible? | dynamic programming | states × work per state |
| LCS, edit distance | 2-D DP | O(n · m) |
| LIS | DP, or `bisect` on tails | O(n²) / O(n log n) |

### Choosing a data structure

| I need… | Use |
|---------|-----|
| Fast lookup by key, "have I seen it?" | `dict`, `set` |
| Counting | `collections.Counter` |
| Grouping | `collections.defaultdict(list)` |
| First in, first out | `collections.deque` |
| Last in, first out | a `list` (`append` / `pop`) |
| Always the smallest (or largest) next | `heapq` (negate for a max-heap) |
| Keep a list sorted while inserting | `bisect.insort` (small) or a balanced tree / a heap, depending on the access pattern |
| Ordered with fast insert/delete at both ends | `deque` |
| Prefix questions on many strings | trie |
| Least-recently-used eviction | `OrderedDict` or dict + doubly linked list |
| Dependencies between things | a graph (adjacency list) |

### Pattern chooser (the short version)

| Clue | Tool |
|------|------|
| pair / complement / seen before | hash table |
| sorted + pair or triple | two pointers |
| longest/shortest contiguous slice with a condition (non-negative) | sliding window |
| range sums, "subarray sums to k" | prefix sums (+ hash map) |
| matching, nesting, "next greater" | stack |
| level by level, fewest steps | BFS |
| explore everything, cycles, components | DFS |
| dependencies / ordering | topological sort |
| cheapest path | Dijkstra |
| sorted data / smallest value that works | binary search |
| top-k / always-the-extreme | heap |
| all combinations with constraints | backtracking |
| maximum count with a provable local rule | greedy |
| count ways / min cost / repeated sub-states | dynamic programming |
| flags, "appears once", tiny sets | bits |
| prefix lookups over many strings | trie |

### Templates you can type from memory

Each of these was run and checked as part of this file.

```python
import heapq
from bisect import bisect_left
from collections import Counter, defaultdict, deque


def first_true(lo, hi, ok):
    """Smallest x in [lo, hi] with ok(x) True; ok must be False...False True...True. Returns hi + 1 if none."""
    while lo <= hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid - 1
        else:
            lo = mid + 1
    return lo


def pair_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return left, right
        left, right = (left + 1, right) if total < target else (left, right - 1)
    return None


def longest_unique(s):
    last, start, best = {}, 0, 0
    for i, ch in enumerate(s):
        if last.get(ch, -1) >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best


def count_subarrays_sum_k(nums, k):
    seen, running, count = Counter({0: 1}), 0, 0
    for x in nums:
        running += x
        count += seen[running - k]
        seen[running] += 1
    return count


def next_greater(nums):
    answer, stack = [-1] * len(nums), []
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            answer[stack.pop()] = x
        stack.append(i)
    return answer


def bfs_distances(graph, start):
    dist, queue = {start: 0}, deque([start])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def dfs_order(graph, start):
    seen, stack, order = set(), [start], []
    while stack:
        u = stack.pop()
        if u not in seen:
            seen.add(u)
            order.append(u)
            stack.extend(reversed(graph[u]))
    return order


def dijkstra(graph, start):
    dist, heap = {start: 0}, [(0, start)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph[u].items():
            if d + w < dist.get(v, float("inf")):
                dist[v] = d + w
                heapq.heappush(heap, (d + w, v))
    return dist


def topological_order(graph):
    indegree = {u: 0 for u in graph}
    for u in graph:
        for v in graph[u]:
            indegree[v] += 1
    ready, order = deque(u for u in graph if indegree[u] == 0), []
    while ready:
        u = ready.popleft()
        order.append(u)
        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                ready.append(v)
    return order if len(order) == len(graph) else None        # None: there is a cycle


class UnionFind:
    def __init__(self, n):
        self.parent, self.size = list(range(n)), [1] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]       # path halving
            x = self.parent[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        return True


def subsets(items):
    results, current = [], []

    def explore(start):
        results.append(current[:])                             # record a COPY
        for i in range(start, len(items)):
            current.append(items[i])                           # choose
            explore(i + 1)                                     # explore
            current.pop()                                      # unchoose

    explore(0)
    return results


def min_coins(coins, amount):
    best = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                best[a] = min(best[a], best[a - c] + 1)
    return best[amount] if best[amount] != float("inf") else -1


def lcs_length(a, b):
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            table[i][j] = (table[i - 1][j - 1] + 1 if a[i - 1] == b[j - 1]
                           else max(table[i - 1][j], table[i][j - 1]))
    return table[-1][-1]


def top_k(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)                                # drop the smallest: keep the k largest
    return sorted(heap, reverse=True)


# ---- quick checks that every template does what it says ----
assert first_true(0, 100, lambda x: x * x >= 50) == 8 and first_true(0, 10, lambda x: False) == 11
assert pair_sum_sorted([1, 3, 4, 6, 9], 10) == (0, 4) and pair_sum_sorted([1, 2], 9) is None
assert longest_unique("abcabcbb") == 3 and longest_unique("") == 0
assert count_subarrays_sum_k([1, 1, 1], 2) == 2 and count_subarrays_sum_k([1, -1, 0], 0) == 3
assert next_greater([2, 1, 5, 3, 4]) == [5, 5, -1, 4, -1]
g = {1: [2, 3], 2: [4], 3: [4], 4: []}
assert bfs_distances(g, 1) == {1: 0, 2: 1, 3: 1, 4: 2} and dfs_order(g, 1) == [1, 2, 4, 3]
assert dijkstra({"a": {"b": 1, "c": 5}, "b": {"c": 1}, "c": {}}, "a") == {"a": 0, "b": 1, "c": 2}
assert topological_order(g) == [1, 2, 3, 4] and topological_order({1: [2], 2: [1]}) is None
uf = UnionFind(5)
assert uf.union(0, 1) and uf.union(1, 2) and not uf.union(0, 2) and uf.find(2) == uf.find(0) != uf.find(4)
assert len(subsets([1, 2, 3])) == 8 and subsets([1, 2]) == [[], [1], [1, 2], [2]]
assert min_coins([1, 3, 4], 6) == 2 and min_coins([2], 3) == -1
assert lcs_length("ABCBDAB", "BDCABA") == 4
assert top_k([5, 1, 9, 3, 7, 8], 3) == [9, 8, 7]
print("all templates passed their checks")
```

```text
all templates passed their checks
```

### Commands (cmd)

```text
python file.py                                          run a script
python -m unittest                                      run the tests in the current project
python -m unittest -v                                   ... with one line per test
python -m timeit -s "data = list(range(10000))" "9999 in data"      time one statement (many repetitions)
python -m cProfile -s cumtime file.py                   where does the time go?
```

---

# 🌱 Where This Leaves You

You started this curriculum with variables and loops. Seven phases later you can write Python in its idiomatic style, structure and test programs, work with files and data, run work concurrently, build and secure a web API, and now **reason about what your code costs and choose the right structure and algorithm for the job**.

That last skill is the one that does not go out of date. Frameworks change every few years; the ideas in this phase are decades old and will still be the ones that matter when you open the next tool. A few ways to keep using them, tuned to the work you do in SAP and agentic AI:

| Idea from this phase | Where it turns up in your work |
|----------------------|--------------------------------|
| Hash tables, `Counter`, grouping (D4) | De-duplicating and reconciling large master-data extracts without nested loops |
| Sliding window, rate limiting (D6, D9) | Throttling API and LLM calls; rolling metrics over events |
| LRU cache, memoisation (D10, D21) | Caching expensive RFC/OData calls and repeated model prompts |
| Heaps, priority queues (D16) | Job schedulers, "most urgent ticket first", top-k retrieval results |
| Graphs, topological sort, cycle detection (D17, D18) | Transport and dependency analysis, multi-step agent workflows that must be ordered and loop-free, tool-planner DAGs that run independent steps in parallel |
| Tries and prefix search (D22) | Autocomplete in search helps and command routers |
| Dynamic programming, edit distance (D21) | Fuzzy matching of vendor and customer names, sequence alignment of agent traces |
| Stress testing against a brute force (every lesson) | Verifying any optimised rewrite of a slow report before it goes live |

Three habits to carry forward, in order of importance:

1. **Write the simple version first and keep it** as the test oracle for the fast one.
2. **Measure, then optimise**: count the operations or profile, and attack the biggest cost.
3. **Build things.** The Dependency Analyzer is a starting point: feed it real exported sources, add the statements your landscape uses, and put a graph view in front of it. A tool that answers a question your team genuinely asks is worth more than any number of exercises, and it is exactly the kind of solution that stands out.

*End of Phase 7 — and of the Python curriculum.*
