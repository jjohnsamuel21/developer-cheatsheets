# 🐍 Python Learning Plan — Master Index & Phase 1 Notes

> **Part 1:** the full 7-phase curriculum index with a progress tracker.
> **Part 2:** structured study notes for the lessons completed so far (Phase 1).
> Each lesson follows the same layout: **Concept → Mental model → Examples → Edge cases → Takeaways → Checkpoint**.

---

# 🗺️ Master Curriculum Index & Progress

**Legend:** ✅ Covered in the notes · 🟡 Partially covered / introduced · ⬜ Not started

> **How to update:** after finishing a topic, change its status emoji in the tables below, add the lesson reference in the *Notes* column, and update the counts in the summary table.

## Overall Summary

| Phase | Focus                          | Topics | ✅ | 🟡 | ⬜ |
|-------|--------------------------------|:------:|:--:|:--:|:---:|
| 1     | Python Fundamentals            | 22     | 22 | 0  | 0   |
| 2     | Python's Object Model          | 20     | 0  | 3  | 17  |
| 3     | Advanced Python                | 22     | 0  | 1  | 21  |
| 4     | Modern Python                  | 19     | 0  | 0  | 19  |
| 5     | Concurrency & Performance      | 16     | 0  | 0  | 16  |
| 6     | Production Python              | 17     | 0  | 0  | 17  |
| 7     | DSA *(after Python is solid)*  | 22     | 0  | 0  | 22  |
|       | **Total**                      | **138**| **22** | **4** | **112** |

---

## Phase 1 — Python Fundamentals

| #  | Topic                                              | Status | Notes |
|----|----------------------------------------------------|:------:|-------|
| 1  | Python execution model and syntax                  | ✅ | Lesson 22, Part A |
| 2  | Variables, objects, references, and identity       | ✅ | Lesson 1 |
| 3  | Numbers, strings, booleans, `None`                 | ✅ | Lesson 22, Part B |
| 4  | Operators and comparisons                          | ✅ | Lesson 1 (`==` vs `is`) and Lesson 22, Part C |
| 5  | `if / elif / else`                                 | ✅ | Lesson 22, Part D |
| 6  | `for`, `while`, `break`, `continue`, `else`        | ✅ | Lesson 7 (`for` and iterators) and Lesson 22, Part E |
| 7  | Lists, tuples, sets, dictionaries                  | ✅ | Lesson 22, Part F |
| 8  | Indexing, slicing, unpacking                       | ✅ | Lesson 3 (call-site unpacking) and Lesson 22, Part G |
| 9  | Mutable vs immutable                               | ✅ | Lesson 1 |
| 10 | Functions                                          | ✅ | Lessons 2, 3, 5 |
| 11 | Positional vs keyword arguments                    | ✅ | Lesson 3 |
| 12 | Default arguments and their edge cases             | ✅ | Lessons 2, 3 (mutable default trap), 5 (late-binding fix) |
| 13 | `*args` and `**kwargs`                             | ✅ | Lesson 3 |
| 14 | Scope and LEGB                                     | ✅ | Lesson 4 |
| 15 | `global` / `nonlocal`                              | ✅ | Lessons 4, 5 |
| 16 | Closures                                           | ✅ | Lesson 5 |
| 17 | List/set/dict comprehensions                       | ✅ | Lesson 6 |
| 18 | `map`, `filter`, `reduce`                          | ✅ | Lesson 6 |
| 19 | `lambda`                                           | ✅ | Lesson 6 |
| 20 | Sorting — `key`, `lambda`, `sorted()` vs `.sort()` | ✅ | Lesson 6 |
| 21 | `any`, `all`, `zip`, `enumerate`                   | ✅ | Lesson 21 |
| 22 | Iterables, iterators, iterator protocol            | ✅ | Lesson 7 |

---

## Phase 2 — Python's Object Model

| #  | Topic                                           | Status | Notes |
|----|-------------------------------------------------|:------:|-------|
| 23 | Objects and references                          | 🟡 | Introduced in Lesson 1; deeper dive planned here |
| 24 | `is` vs `==`                                    | 🟡 | Introduced in Lesson 1 |
| 25 | `id()`                                          | 🟡 | Introduced in Lesson 1 |
| 26 | Shallow copy vs deep copy                       | ⬜ | |
| 27 | Nested mutable structures                       | ⬜ | |
| 28 | Garbage collection and reference counting       | ⬜ | |
| 29 | `__str__`, `__repr__`                           | ⬜ | |
| 30 | Dunder methods                                  | ⬜ | |
| 31 | Classes and objects                             | ⬜ | |
| 32 | Instance/class/static methods                   | ⬜ | |
| 33 | Class attributes vs instance attributes         | ⬜ | |
| 34 | `classmethod` vs `staticmethod` vs instance method | ⬜ | |
| 35 | Constructors and `__new__`                      | ⬜ | |
| 36 | Inheritance                                     | ⬜ | |
| 37 | Method overriding                               | ⬜ | |
| 38 | Polymorphism                                    | ⬜ | |
| 39 | Duck typing                                     | ⬜ | |
| 40 | Abstract base classes                           | ⬜ | |
| 41 | Composition vs inheritance                      | ⬜ | |
| 42 | Properties and descriptors                      | ⬜ | |

---

## Phase 3 — Advanced Python

| #  | Topic                                  | Status | Notes |
|----|----------------------------------------|:------:|-------|
| 43 | Decorators                             | ⬜ | Closure groundwork done in Lesson 5 |
| 44 | Decorators with arguments              | ⬜ | |
| 45 | `functools.wraps`                      | ⬜ | |
| 46 | Generators                             | ⬜ | Preview in Lesson 7 |
| 47 | `yield`                                | ⬜ | |
| 48 | `yield from`                           | ⬜ | |
| 49 | Generator expressions                  | 🟡 | Introduced in Lessons 6 and 7 |
| 50 | Context managers                       | ⬜ | |
| 51 | `with`                                 | ⬜ | |
| 52 | `__enter__` / `__exit__`               | ⬜ | |
| 53 | Exception hierarchy                    | ⬜ | |
| 54 | `try / except / else / finally`        | ⬜ | |
| 55 | Custom exceptions                      | ⬜ | |
| 56 | Exception chaining                     | ⬜ | |
| 57 | `raise`                                | ⬜ | |
| 58 | Assertions                             | ⬜ | |
| 59 | Modules and packages                   | ⬜ | |
| 60 | Imports and import mechanics           | ⬜ | |
| 61 | `__name__ == "__main__"`               | ⬜ | |
| 62 | Virtual environments                   | ⬜ | |
| 63 | Dependency management                  | ⬜ | |
| 64 | Logging                                | ⬜ | |

---

## Phase 4 — Modern Python

| #  | Topic                                   | Status | Notes |
|----|-----------------------------------------|:------:|-------|
| 65 | Type hints                              | ⬜ | |
| 66 | `Optional`, `Union`, `Literal`          | ⬜ | |
| 67 | `list[str]` vs `List[str]`              | ⬜ | |
| 68 | `TypeAlias`                             | ⬜ | |
| 69 | `TypedDict`                             | ⬜ | |
| 70 | `Protocol`                              | ⬜ | |
| 71 | Generics                                | ⬜ | |
| 72 | `dataclass`                             | ⬜ | |
| 73 | `Enum`                                  | ⬜ | |
| 74 | Structural pattern matching             | ⬜ | |
| 75 | Modern Python syntax/features           | ⬜ | |
| 76 | `f` strings and advanced formatting     | ⬜ | |
| 77 | `functools`                             | ⬜ | `reduce` seen in Lesson 6 |
| 78 | `itertools`                             | ⬜ | |
| 79 | `collections`                           | ⬜ | |
| 80 | `datetime`                              | ⬜ | |
| 81 | `pathlib`                               | ⬜ | |
| 82 | `json`                                  | ⬜ | |
| 83 | `re`                                    | ⬜ | |

---

## Phase 5 — Concurrency & Performance

| #  | Topic                                   | Status | Notes |
|----|-----------------------------------------|:------:|-------|
| 84 | Processes vs threads                    | ⬜ | |
| 85 | GIL                                     | ⬜ | |
| 86 | CPU-bound vs I/O-bound                  | ⬜ | |
| 87 | `threading`                             | ⬜ | |
| 88 | `multiprocessing`                       | ⬜ | |
| 89 | `concurrent.futures`                    | ⬜ | |
| 90 | `asyncio`                               | ⬜ | |
| 91 | `async` / `await`                       | ⬜ | |
| 92 | Coroutines                              | ⬜ | |
| 93 | Tasks                                   | ⬜ | |
| 94 | Event loop                              | ⬜ | |
| 95 | Async generators                        | ⬜ | |
| 96 | Async context managers                  | ⬜ | |
| 97 | Common async mistakes                   | ⬜ | |
| 98 | When async actually helps               | ⬜ | |
| 99 | Python performance fundamentals         | ⬜ | |

---

## Phase 6 — Production Python

| #   | Topic                                  | Status | Notes |
|-----|----------------------------------------|:------:|-------|
| 100 | Pydantic                               | ⬜ | |
| 101 | Models and validation                  | ⬜ | |
| 102 | Pydantic v2 concepts                   | ⬜ | |
| 103 | Serialization/deserialization          | ⬜ | |
| 104 | Settings/configuration                 | ⬜ | |
| 105 | FastAPI                                | ⬜ | |
| 106 | Routing                                | ⬜ | |
| 107 | Request/response models                | ⬜ | |
| 108 | Dependency injection                   | ⬜ | |
| 109 | Middleware                             | ⬜ | |
| 110 | Exception handlers                     | ⬜ | |
| 111 | Async endpoints                        | ⬜ | |
| 112 | Background tasks                       | ⬜ | |
| 113 | Authentication concepts                | ⬜ | |
| 114 | API design                             | ⬜ | |
| 115 | Testing Python/FastAPI                 | ⬜ | |
| 116 | Production project structure           | ⬜ | |

---

## Phase 7 — DSA

> Only after the Python foundation is solid. Numbered **D1–D22** to avoid clashing with the Python topic numbers.

| #   | Topic                           | Status | Notes |
|-----|---------------------------------|:------:|-------|
| D1  | Big-O                           | ⬜ | |
| D2  | Arrays                          | ⬜ | |
| D3  | Strings                         | ⬜ | |
| D4  | Hash tables                     | ⬜ | |
| D5  | Two pointers                    | ⬜ | |
| D6  | Sliding window                  | ⬜ | |
| D7  | Prefix sums                     | ⬜ | |
| D8  | Stack                           | ⬜ | |
| D9  | Queue                           | ⬜ | |
| D10 | Linked list                     | ⬜ | |
| D11 | Recursion                       | ⬜ | |
| D12 | Binary search                   | ⬜ | |
| D13 | Sorting algorithms              | ⬜ | |
| D14 | Trees                           | ⬜ | |
| D15 | BST                             | ⬜ | |
| D16 | Heap / priority queue           | ⬜ | |
| D17 | Graphs                          | ⬜ | |
| D18 | BFS / DFS                       | ⬜ | |
| D19 | Backtracking                    | ⬜ | |
| D20 | Greedy                          | ⬜ | |
| D21 | Dynamic programming             | ⬜ | |
| D22 | Advanced problem-solving patterns | ⬜ | |

---

## ✅ Phase 1 Gaps — Closed in Lesson 22

- [x] **#1** Python execution model and syntax → Part A
- [x] **#3** Numbers, strings, booleans, `None` → Part B
- [x] **#4** Operators and comparisons → Part C
- [x] **#5** `if / elif / else` → Part D
- [x] **#6** Loops (`while`, `break`, `continue`, loop `else`) → Part E
- [x] **#7** Lists, tuples, sets, dictionaries → Part F
- [x] **#8** Indexing, slicing, unpacking → Part G

> Phase 1 is now fully covered. Lesson 22 ends with a capstone and an exit checklist to close it off.

---

# 📖 Phase 1 Study Notes

> Lessons below were written in the order they were taught in chat. Lesson numbers in the headings are the original chat lesson numbers, so they don't always match the index topic numbers above (for example, Lesson 7 is index topic #22).

---

## 📌 Lesson Map

| Lesson | Title                                                  | Index topics covered |
|:------:|--------------------------------------------------------|----------------------|
| 1      | Python's Object & Reference Model                      | #2, #9 (also introduces #23–#25) |
| 2      | Function Arguments: References, Mutation & Rebinding   | #10, #12 |
| 3      | Python Function Arguments (full signature model)       | #10, #11, #12, #13 |
| 4      | Scope and LEGB                                         | #14, #15 |
| 5      | Closures (late binding, `nonlocal`, decorators)        | #15, #16 |
| 6      | Comprehensions, `lambda`, `map`, `filter`, `reduce`    | #17, #18, #19, #20 |
| 7      | Iterables, Iterators & the Iterator Protocol           | #22 (partly #6) |
| 21     | `any()`, `all()`, `zip()`, `enumerate()`               | #21 |
| 22     | Phase 1 Closer: execution model, core types, operators, control flow, collections, slicing & unpacking | #1, #3, #4, #5, #6, #7, #8 |

> **Note on numbering:** Lesson 21 keeps the label from the source notes, although it logically follows Lesson 7. Lesson 4 appeared twice in the source and has been merged into one.

### How the concepts connect

```text
Object & Reference Model (1)
        ↓
Function Arguments (2, 3)
        ↓
Scope & LEGB (4)
        ↓
Closures (5)  ──► Decorators ──► FastAPI dependency injection
        ↓
Comprehensions / lambda / map / filter / reduce (6)
        ↓
Iterables & Iterators (7)  ──► Generators (Advanced Python)
        ↓
any / all / zip / enumerate (21)
        ↓
Phase 1 Closer (22): execution model, types, operators,
control flow, collections, slicing & unpacking
        ↓
Phase 2 → Python's Object Model
```

### Table of Contents

1. [Lesson 1 — Object & Reference Model](#lesson-1--objects--reference-model)
2. [Lesson 2 — Function Arguments: References, Mutation & Rebinding](#lesson-2--function-arguments-references-mutation--rebinding)
3. [Lesson 3 — Python Function Arguments](#lesson-3--python-function-arguments)
4. [Lesson 4 — Scope and LEGB](#lesson-4--scope-and-legb)
5. [Lesson 5 — Closures](#lesson-5--closures)
6. [Lesson 6 — Comprehensions, lambda, map, filter, reduce](#lesson-6--comprehensions-lambda-map-filter-reduce)
7. [Lesson 7 — Iterables, Iterators & the Iterator Protocol](#lesson-7--iterables-iterators--the-iterator-protocol)
8. [Lesson 21 — any, all, zip, enumerate](#lesson-21--any-all-zip-enumerate)
9. [Lesson 22 — Phase 1 Closer](#lesson-22--phase-1-closer)
10. [Quick Reference Cheat Sheet](#-quick-reference-cheat-sheet)

---

# Lesson 1 — Objects & Reference Model

> The foundation for mutability, function arguments, shallow copies, closures and classes.

## 1.1 Variables don't "contain" values

Technically, `x = 10` does **not** mean "x contains 10".

```text
x ───────► 10
           ↑
        object
```

- `x` is a **name**.
- `10` is an **object**.
- The name is **bound** to the object.

```python
x = 10
print(type(x))   # what kind of object
print(id(x))     # identity during the object's lifetime
```

## 1.2 Assignment doesn't necessarily copy

```python
x = 10
y = x
```

```text
        ┌─────────────┐
x ─────►│             │
        │ int object  │
y ─────►│     10      │
        └─────────────┘
```

```python
print(id(x), id(y))
print(x is y)        # True — same object
```

## 1.3 `==` vs `is`

| Operator | Checks                  | Use for              |
|----------|-------------------------|----------------------|
| `==`     | Value equality          | Comparing contents   |
| `is`     | Object identity         | `None` checks        |

```python
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)   # True  — equal contents
print(a is b)   # False — two different list objects
```

```text
a ─────► [1, 2, 3]
b ─────► [1, 2, 3]      (two objects, same contents)
```

**Practical rule:**

```python
if value is None:      # ✅ preferred
    ...

if value == None:      # ❌ avoid
    ...
```

## 1.4 Mutation through a shared reference

```python
a = [1, 2, 3]
b = a
b.append(4)

print(a)   # [1, 2, 3, 4]
print(b)   # [1, 2, 3, 4]
```

```text
             ┌─────────────────┐
a ──────────►│                 │
             │ [1, 2, 3, 4]    │
b ──────────►│                 │
             └─────────────────┘
```

`b = a` created **no new list**. `append` mutated the shared object, so `a` sees the change.

## 1.5 Mutable vs immutable

| Category      | Types                                               | Behaviour                         |
|---------------|-----------------------------------------------------|-----------------------------------|
| **Mutable**   | `list`, `dict`, `set`, `bytearray`                  | Contents can change in place      |
| **Immutable** | `int`, `float`, `bool`, `str`, `tuple`, `frozenset`, `bytes` | Value cannot change after creation |

```python
items = [1, 2, 3]
items.append(4)      # same list object modified
```

For immutables, "changing" means **rebinding**:

```python
x = 10
x = 20
```

```text
Before:  x ───► 10
After:   x ───► 20      (name rebound; 10 untouched)
```

## 1.6 Key edge case — immutable shared value

```python
x = 10
y = x
x = 20

print(x)   # 20
print(y)   # 10
```

```text
Initially:        x ───┐
                       ├──► 10
                  y ───┘

After x = 20:     y ────► 10
                  x ────► 20
```

## 1.7 Mutation vs rebinding (the core distinction)

**Case A — mutation**

```python
a = [1, 2]
b = a
a.append(3)
# a == [1, 2, 3], b == [1, 2, 3]
```

**Case B — rebinding**

```python
a = [1, 2]
b = a
a = [1, 2, 3]
# a == [1, 2, 3], b == [1, 2]
```

## ✅ Takeaways

- Names are bound to objects; assignment copies the **reference**, not the object.
- `==` compares values, `is` compares identity.
- **Mutation** changes the shared object; **rebinding** only moves one name.

## 🎯 Checkpoint 1 — predict the output (don't run)

```python
# Q1
a = [1, 2, 3]
b = a
b.append(4)
print(a)
print(b)
print(a is b)
```

```python
# Q2
a = [1, 2, 3]
b = a
a = [10, 20]
print(a)
print(b)
print(a is b)
```

```python
# Q3
a = 10
b = 10
print(a == b)
print(a is b)
```

```python
# Q4 — edge case
a = [1, 2]
b = a
b = b + [3]
print(a)
print(b)
print(a is b)
```

- [ ] Q1  - [ ] Q2  - [ ] Q3  - [ ] Q4

---

# Lesson 2 — Function Arguments: References, Mutation & Rebinding

> Python is **not** "pass by reference". It uses **call-by-sharing** (pass-by-object-reference): the function receives a new local name referring to the **same object** the caller passed.

## 2.1 Basic example

```python
def greet(name):
    print(name)

user = "John"
greet(user)
```

```text
Before call:      user ─────► "John"
Inside greet():   name ─────► "John"     (new local name, same object)
```

## 2.2 Immutable argument

```python
def change(x):
    x = 20

a = 10
change(a)
print(a)   # 10
```

```text
a ─────► 10
x ─────► 20     (x was rebound; 10 is untouched)
```

## 2.3 Mutable argument

```python
def change(items):
    items.append(4)

numbers = [1, 2, 3]
change(numbers)
print(numbers)   # [1, 2, 3, 4]
```

```text
numbers ───┐
           ├──► [1, 2, 3, 4]
items ─────┘
```

## 2.4 Mutation vs reassignment inside functions

| Example | Code                       | Effect on caller         |
|---------|----------------------------|--------------------------|
| A       | `items.append(4)`          | ✅ Caller sees `[1,2,3,4]` |
| B       | `items = [10, 20]`         | ❌ Caller still `[1,2,3]`  |

```python
def modify(items):        # Example A
    items.append(4)

def modify(items):        # Example B
    items = [10, 20]
```

## 2.5 Modifying an element of a mutable object

```python
def modify(data):
    data[0] = 999

numbers = [1, 2, 3]
modify(numbers)
print(numbers)   # [999, 2, 3]
```

## 2.6 Passing an immutable element

```python
def modify(x):
    x = 999

numbers = [1, 2, 3]
modify(numbers[0])
print(numbers)   # [1, 2, 3]
```

`x` only receives the integer object `1`; rebinding `x` can't affect the list.

## 2.7 Classic interview question

```python
def modify(data):
    data.append(4)
    data = [10, 20]

numbers = [1, 2, 3]
modify(numbers)
print(numbers)   # [1, 2, 3, 4]
```

```text
After data.append(4):   numbers ───┐
                                   ├──► [1, 2, 3, 4]
                        data ──────┘

After data = [10, 20]:  numbers ───► [1, 2, 3, 4]
                        data ──────► [10, 20]      (disappears at return)
```

## 2.8 Why it matters in backend code

Request/response objects, dictionaries, config objects, Pydantic models, DB record lists, caches, class instances, function defaults, FastAPI dependencies.

```python
def add_header(headers):
    headers["X-Service"] = "backend"

headers = {}
add_header(headers)     # caller's dict is modified
```

## 2.9 Preview — the mutable default argument trap

```python
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item(1))   # [1]
print(add_item(2))   # [1, 2]
print(add_item(3))   # [1, 2, 3]
```

The default list is created **once, at function definition time**, not on each call. (Fix covered in Lesson 3.)

## ✅ Takeaways

- Functions receive **new names for the same objects**.
- Mutation inside a function is visible to the caller; rebinding is not.
- Default argument values are evaluated once.

---

# Lesson 3 — Python Function Arguments

> Essential for `*args`, `**kwargs`, decorators, FastAPI and class methods.

## 3.1 Parameter vs argument

```python
def greet(name):     # `name` is the PARAMETER
    print(name)

greet("John")        # "John" is the ARGUMENT
```

- **Parameter** = variable defined by the function.
- **Argument** = actual value supplied at the call.

## 3.2 Positional arguments

```python
def introduce(name, age, city):
    print(name)
    print(age)
    print(city)

introduce("John", 30, "Chennai")
```

Matched by position: 1st arg → 1st param, and so on.

## 3.3 Keyword arguments

```python
introduce(name="John", age=30, city="Chennai")
introduce(city="Chennai", name="John", age=30)    # order doesn't matter
```

## 3.4 Mixing positional and keyword

```python
introduce("John", age=30, city="Chennai")        # ✅ valid
introduce(name="John", 30, "Chennai")            # ❌ SyntaxError
```

> **Rule:** positional arguments must come **before** keyword arguments.

## 3.5 Default arguments

```python
def greet(name, country="India"):
    print(name, country)

greet("John")           # John India
greet("John", "USA")    # John USA
```

## 3.6 Default parameter ordering

```python
def greet(name="John", age):    # ❌ SyntaxError: non-default argument follows default argument
    ...

def greet(name, age=30):        # ✅
    ...
```

> **Rule:** required parameters → default parameters.

## 3.7 Keyword-only parameters (`*`)

```python
def create_user(name, age, *, city, country="India"):
    ...

create_user("John", 30, city="Chennai")      # ✅
create_user("John", 30, "Chennai")           # ❌
```

Everything **after** `*` must be passed by keyword. Great for explicit API design.

## 3.8 Positional-only parameters (`/`)

```python
def calculate(x, y, /, operation="add"):
    ...

calculate(10, 20)         # ✅
calculate(x=10, y=20)     # ❌ x and y are positional-only
```

```text
def f(x, y, /, z, *, a, b):
      └──┬──┘  └┬┘  └──┬──┘
   positional   normal  keyword-only
      only
```

## 3.9 `*args` — collect extra positional arguments

```python
def add(*args):
    print(args)

add(10, 20, 30, 40)    # (10, 20, 30, 40)  ← a tuple
```

`args` is only a convention; the `*` is what matters:

```python
def add(*numbers):
    print(numbers)
```

## 3.10 `**kwargs` — collect extra keyword arguments

```python
def display(**kwargs):
    print(kwargs)

display(name="John", age=30, city="Chennai")
# {'name': 'John', 'age': 30, 'city': 'Chennai'}   ← a dict
```

## 3.11 Using both

```python
def test(*args, **kwargs):
    print(args)
    print(kwargs)

test(10, 20, 30, name="John", age=30)
# (10, 20, 30)
# {'name': 'John', 'age': 30}
```

## 3.12 Packing vs unpacking

| Where               | Syntax    | Meaning          |
|---------------------|-----------|------------------|
| Function definition | `*args`   | **Pack** into tuple |
| Function definition | `**kwargs`| **Pack** into dict  |
| Function call       | `*list`   | **Unpack** iterable |
| Function call       | `**dict`  | **Unpack** mapping  |

```python
def add(a, b, c):
    return a + b + c

numbers = [10, 20, 30]
add(*numbers)            # add(10, 20, 30)

data = {"a": 10, "b": 20, "c": 30}
add(**data)              # add(a=10, b=20, c=30)
```

## 3.13 Common backend pattern

```python
def create_user(name, age, city):
    print(name, age, city)

user = {"name": "John", "age": 30, "city": "Chennai"}
create_user(**user)
```

Seen in config dicts, API params, object construction, Pydantic, FastAPI, decorators.

## 3.14 Subtle `*args` edge case

```python
def test(*args):
    print(args)

numbers = [1, 2, 3]

test(numbers)     # ([1, 2, 3],)  ← ONE argument: the list
test(*numbers)    # (1, 2, 3)     ← list unpacked
```

## 3.15 The mutable default argument trap (fix)

```python
# ❌ Bug: default list shared across calls
def add_item(item, items=[]):
    items.append(item)
    return items

# ✅ Correct pattern
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item(1))   # [1]
print(add_item(2))   # [2]
print(add_item(3))   # [3]
```

## 3.16 The full signature

```python
def example(
    a,
    b=10,
    /,
    c=20,
    *args,
    d,
    e=50,
    **kwargs
):
    print(a, b, c, args, d, e, kwargs)


example(10, 20, 30, 40, 50, 5000, d=50, e=60, name="john")
```

| Part       | Meaning                                  |
|------------|------------------------------------------|
| `a`        | Positional-only, required                |
| `b=10`     | Positional-only, with default           |
| `/`        | End of positional-only section           |
| `c=20`     | Normal (positional or keyword)           |
| `*args`    | Extra positional arguments               |
| `d`        | Keyword-only, required                   |
| `e=50`     | Keyword-only, with default               |
| `**kwargs` | Extra keyword arguments                  |

## ✅ Takeaways

- Positional before keyword; required before defaults.
- `*` makes everything after it keyword-only; `/` makes everything before it positional-only.
- `*` / `**` **pack** in definitions and **unpack** in calls.
- Never use a mutable object as a default value — use `None`.

## 🎯 Checkpoint 3 — predict the output

```python
# A
def test(*args):
    print(args)

test([1, 2, 3])
```

```python
# B
def test(*args):
    print(args)

numbers = [1, 2, 3]
test(*numbers)
```

```python
# C — challenging (four outputs)
def test(a, b=10, *args, **kwargs):
    print(a)
    print(b)
    print(args)
    print(kwargs)

test(1, 2, 3, 4, x=100, y=200)
```

- [ ] A  - [ ] B  - [ ] C

---

# Lesson 4 — Scope and LEGB

> The bridge to closures, decorators, classes and real applications.

## 4.1 What is scope?

Scope determines **where a name can be accessed**.

```python
def greet():
    name = "John"
    print(name)     # ✅ works

greet()
```

```python
def greet():
    name = "John"

print(name)         # ❌ NameError — `name` is local to greet()
```

## 4.2 The LEGB rule

Python looks up names in this order:

```text
L → Local          (inside the current function)
E → Enclosing      (outer function(s))
G → Global         (module level)
B → Built-in       (print, len, sum, ...)
```

## 4.3 Each level

### L — Local

```python
def test():
    x = 10
    print(x)
```

Another function can't see `x`:

```python
def test():
    x = 10

def another():
    print(x)     # doesn't know about x
```

### G — Global

```python
x = 100

def test():
    print(x)     # Local ✗ → Enclosing n/a → Global ✓ → 100

test()
```

### B — Built-in

```python
numbers = [1, 2, 3]
print(len(numbers))
# Local ✗ → Enclosing ✗ → Global ✗ → Built-in ✓
```

### E — Enclosing

```python
def outer():
    x = 10

    def inner():
        print(x)     # not local, not global → found in outer()

    inner()

outer()
```

```text
Global
│
└── outer()
     ├── x = 10
     └── inner()
          └── print(x)    →  inner? no.  outer? yes.
```

## 4.4 Dangerous built-in shadowing

```python
len = 100
numbers = [1, 2, 3]
print(len(numbers))    # ❌ TypeError — global `len` found before built-in
```

Avoid naming variables: `list`, `str`, `dict`, `set`, `id`, `input`, `sum`, `max`, `min`, `len`.

## 4.5 Shadowing

```python
x = 100

def outer():
    x = 200

    def inner():
        x = 300
        print(x)     # 300 — local wins

    inner()

outer()
```

Remove the local `x` in `inner()` → output becomes `200`.

## 4.6 Modifying globals — `global`

```python
x = 10

def change():
    x = 20       # creates a NEW local x

change()
print(x)         # 10
```

```python
x = 10

def change():
    global x     # "assignments to x refer to the global x"
    x = 20

change()
print(x)         # 20
```

## 4.7 Modifying enclosing variables — `nonlocal`

```python
def outer():
    x = 10

    def inner():
        nonlocal x
        x = 20

    inner()
    print(x)     # 20

outer()
```

Without `nonlocal`, `x = 20` creates a new local inside `inner()` and `outer()` prints `10`.

## 4.8 `global` vs `nonlocal`

| Keyword    | Targets                        |
|------------|--------------------------------|
| `global`   | Module/global scope            |
| `nonlocal` | Nearest **enclosing function** scope |

```python
x = 100

def outer():
    x = 200

    def inner():
        nonlocal x
        x = 300

    inner()
    print(x)     # 300

outer()
print(x)         # 100  (global untouched)
```

## 4.9 ⚠️ Subtle edge case — `UnboundLocalError`

```python
x = 10

def test():
    print(x)     # ❌ UnboundLocalError
    x = 20

test()
```

Because `x = 20` appears **anywhere** in the function, Python treats `x` as **local for the entire function**. `print(x)` therefore reads a local that hasn't been assigned yet.

## 4.10 LEGB in one example

```python
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)       # "local"

    inner()

outer()
```

| Remove…                         | Result        |
|---------------------------------|---------------|
| nothing                         | `"local"`     |
| the local `x`                   | `"enclosing"` |
| local + enclosing `x`           | `"global"`    |
| local + enclosing + global `x`  | Built-in or `NameError` |

## 4.11 Why this matters for closures

```python
def outer():
    x = 10

    def inner():
        return x

    return inner

func = outer()
print(func())     # 10 — even though outer() has finished
```

`inner` **captures** the enclosing variable — that's a **closure** (Lesson 5).

> **Scope ≠ lifetime.** A name may be inaccessible by normal lookup while the object it referred to lives on because something else still references it.

## ✅ Takeaways

- Lookup order: **L → E → G → B**; first match wins.
- Assignment inside a function makes the name local unless declared `global` / `nonlocal`.
- Never shadow built-ins.

---

# Lesson 5 — Closures

> Closures feel strange at first, but they follow logically from **LEGB + function objects + references**. They are also the foundation for **decorators**.

## 5.1 Start with a nested function

```python
def outer():
    x = 10

    def inner():
        print(x)

    inner()

outer()
```

`inner()` can access `x` even though `x` isn't local to it — that's the **E (Enclosing)** in LEGB.

```text
outer()
│
├── x = 10
│
└── inner()
     └── accesses x
```

## 5.2 Now return the inner function

```python
def outer():
    x = 10

    def inner():
        print(x)

    return inner

func = outer()    # func IS the inner function
func()            # 10
```

The interesting part: `outer()` has **already finished executing**, yet `func()` can still access `x`.

## 5.3 What happened to `x`?

Normally you'd expect:

```text
outer() starts → x = 10 → inner created → outer returns → locals disappear
```

But `inner` still needs `x`, so Python retains the necessary enclosing state.

```text
func
 │
 └──► inner function
        │
        └──► x = 10
```

> **Closure** = a function **+** references to variables from its enclosing scope.

## 5.4 Practical example — functions with state

```python
def counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


counter1 = counter()

print(counter1())   # 1
print(counter1())   # 2
print(counter1())   # 3
```

Where does `count` live? Not global, not local to `increment()` — it belongs to the **enclosing scope created when `counter()` ran**.

## 5.5 Each closure gets independent state

```python
counter1 = counter()
counter2 = counter()

print(counter1())   # 1
print(counter1())   # 2

print(counter2())   # 1
print(counter2())   # 2
```

```text
counter1 ──► count = 2
counter2 ──► count = 2      (separate environments, nothing shared)
```

## 5.6 Why `nonlocal` is required

```python
def counter():
    count = 0

    def increment():
        count += 1          # ❌ UnboundLocalError
        return count

    return increment
```

`count += 1` is effectively `count = count + 1`. The assignment makes Python treat `count` as **local** to `increment()`, then it tries to evaluate `count + 1` before the local `count` has a value.

`nonlocal count` fixes this: *"use the `count` belonging to the enclosing function."*

## 5.7 Inspecting closure variables

```python
def outer():
    x = 10

    def inner():
        return x

    return inner

func = outer()

print(func.__closure__)                       # tuple of cell objects
print(func.__closure__[0].cell_contents)      # 10
```

You rarely need this in real code, but it shows what's happening under the hood.

## 5.8 Capturing multiple variables

```python
def create_calculator(x, y):
    def calculate():
        return x + y

    return calculate

calc = create_calculator(10, 20)
print(calc())      # 30
```

The closure has captured `x → 10` and `y → 20`.

## 5.9 Closures aren't necessarily about mutation

You don't need `nonlocal` just to create a closure — only when you **rebind** the captured variable.

```python
def multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply

double = multiplier(2)
triple = multiplier(3)

print(double(10))   # 20
print(triple(10))   # 30
```

`double` remembers `factor = 2`; `triple` remembers `factor = 3`.

## 5.10 Closure vs global variable

```python
# Global — shared by everything
factor = 2

def multiply(number):
    return number * factor
```

```python
# Closure — state encapsulated in the returned function
def multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply
```

Closures keep state **private to the returned function** instead of globally shared.

## 5.11 ⚠️ The famous late-binding problem

```python
functions = []

for i in range(3):
    def func():
        return i

    functions.append(func)

print(functions[0]())   # 2
print(functions[1]())   # 2
print(functions[2]())   # 2
```

You might expect `0, 1, 2`. The functions don't capture the **value** of `i` at each iteration — they capture the **variable** from the enclosing scope. By the time they run, `i = 2`.

```text
func[0] ─┐
func[1] ─┼──► i ──► 2
func[2] ─┘
```

This is called **late binding**.

## 5.12 Fix 1 — default argument

```python
functions = []

for i in range(3):
    def func(i=i):        # captured at function-creation time
        return i

    functions.append(func)

print(functions[0]())   # 0
print(functions[1]())   # 1
print(functions[2]())   # 2
```

The default `i=i` is evaluated **once, when `func` is defined**, freezing the current value (ties back to default-argument evaluation in Lesson 3).

## 5.13 Fix 2 — factory function

```python
def create_function(i):
    def func():
        return i

    return func

functions = []

for i in range(3):
    functions.append(create_function(i))

print(functions[0]())   # 0
print(functions[1]())   # 1
print(functions[2]())   # 2
```

Each call to `create_function` creates a **separate enclosing scope**:

```text
function[0] → i = 0
function[1] → i = 1
function[2] → i = 2
```

| Fix              | Idea                                          |
|------------------|-----------------------------------------------|
| Default argument | Snapshot the value when the function is defined |
| Factory function | Give each function its own enclosing scope    |

## 5.14 Why closures matter for decorators

```python
def my_decorator(func):

    def wrapper(*args, **kwargs):
        print("Before")
        result = func(*args, **kwargs)
        print("After")
        return result

    return wrapper
```

`wrapper()` needs `func`, which belongs to the enclosing `my_decorator()` scope — that's a closure.

```text
LEGB → Enclosing scope → Closures → Decorators
```

## 5.15 ⚠️ Closures capture variables, not snapshots

```python
def outer():
    x = 10

    def inner():
        return x

    x = 20

    return inner

func = outer()
print(func())      # 20, not 10
```

```text
outer scope:   x ─────► 20
                         ↑
                      closure
```

The closure holds a reference to the **variable** `x`, whose final value was `20`.

## 5.16 Closure mental model

```python
def outer():
    state = ...

    def inner():
        use(state)

    return inner
```

```text
returned function
       │
       ├── function code
       │
       └── captured enclosing state      ← together, a closure
```

## ✅ Takeaways

- A closure = function + captured variables from its enclosing scope.
- State survives after the outer function returns because the inner function still references it.
- Each call to the outer function creates an **independent** environment.
- `nonlocal` is only needed when you **rebind** a captured variable.
- Closures capture **variables**, not snapshots → late-binding bug in loops; fix with a default argument or a factory function.
- Closures are the mechanism behind **decorators**.

## 🎯 Checkpoint 5

```python
def make_counter(start):
    count = start

    def increment(step=1):
        nonlocal count
        count += step
        return count

    return increment


counter = make_counter(10)

print(counter())
print(counter(5))
print(counter(10))
```

```python
counter_a = make_counter(100)
counter_b = make_counter(100)

print(counter_a())
print(counter_a())
print(counter_b())
```

Key questions:

1. What does `nonlocal` modify?
2. Why does the state survive after `make_counter()` returns?
3. Why don't `counter_a` and `counter_b` share `count`?

- [ ] Part 1  - [ ] Part 2  - [ ] Q1  - [ ] Q2  - [ ] Q3

---

# Lesson 6 — Comprehensions, lambda, map, filter, reduce

> Appear constantly in backend code and interviews.

## 6.1 List comprehension

```python
# Loop
squares = []
for n in numbers:
    squares.append(n * n)

# Comprehension
squares = [n * n for n in numbers]
```

```text
[expression  for item in iterable]
```

## 6.2 Filtering with `if`

```python
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = [n for n in numbers if n % 2 == 0]   # [2, 4, 6]
```

```text
[expression  for item in iterable  if condition]
```

## 6.3 Condition inside the expression (transformation)

```python
numbers = [1, 2, 3, 4, 5]
result = ["even" if n % 2 == 0 else "odd" for n in numbers]
# ['odd', 'even', 'odd', 'even', 'odd']
```

| Pattern                             | Purpose               | Result for `[1..5]` |
|-------------------------------------|-----------------------|---------------------|
| `[n for n in nums if n % 2 == 0]`   | **Filter**            | `[2, 4]`            |
| `["even" if ... else "odd" for ...]`| **Transform**         | `['odd','even',...]`|

## 6.4 Nested loops

```python
result = [
    (x, y)
    for x in [1, 2, 3]
    for y in [10, 20]
]
# [(1,10), (1,20), (2,10), (2,20), (3,10), (3,20)]
```

Loop order in the comprehension matches the order of nested `for` statements.

## 6.5 Flattening a nested list

```python
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [x for row in matrix for x in row]
# [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

## 6.6 Dictionary & set comprehensions

```python
numbers = [1, 2, 3, 4]

squares = {n: n * n for n in numbers}                    # {1: 1, 2: 4, 3: 9, 4: 16}
even_sq = {n: n * n for n in numbers if n % 2 == 0}      # {2: 4, 4: 16}

unique_squares = {n * n for n in [1, 2, 2, 3, 3, 4]}     # {1, 4, 9, 16}
```

## 6.7 Generator expression

```python
squares = (n * n for n in numbers)     # lazy — note the ( )
print(squares)                          # <generator object ...>
```

| Brackets | Result                                |
|----------|---------------------------------------|
| `[ ]`    | List built **immediately**            |
| `( )`    | Generator producing values **lazily** |

## 6.8 Comprehension scope

```python
x = 100
result = [x for x in range(5)]
print(x)      # 100 — loop variable doesn't leak in Python 3
```

## 6.9 Don't abuse comprehensions

```python
# ❌ Side effects in a comprehension
[print(x) for x in range(5)]

# ✅ Use a loop
for x in range(5):
    print(x)
```

> Good Python isn't necessarily the shortest Python.

## 6.10 `lambda`

```python
def square(x):
    return x * x

square = lambda x: x * x
print(square(5))     # 25
```

```text
lambda parameters: expression
```

A lambda holds **one expression only**. For multiple statements use `def`.

## 6.11 Where lambda shines — sorting

```python
users = [
    {"name": "John",  "age": 30},
    {"name": "Alice", "age": 25},
    {"name": "Bob",   "age": 35},
]

users.sort(key=lambda user: user["age"])
# Alice (25), John (30), Bob (35)
```

## 6.12 `.sort()` vs `sorted()`

| Feature          | `list.sort()`          | `sorted(iterable)`        |
|------------------|------------------------|---------------------------|
| Modifies original| ✅ Yes (in place)       | ❌ No                      |
| Returns          | `None`                 | New sorted list           |

```python
numbers = [3, 1, 2]
result = numbers.sort()
print(result)           # None   ← classic trap

numbers = [3, 1, 2]
result = sorted(numbers)
print(numbers)          # [3, 1, 2]
print(result)           # [1, 2, 3]
```

## 6.13 Sorting with `key`

```python
numbers = [5, -10, 3, -2]
numbers.sort(key=abs)
print(numbers)          # [-2, 3, 5, -10]
```

Keys computed: `5→5, -10→10, 3→3, -2→2`. The original values are kept.

## 6.14 `key` is **not** a comparator

`key=lambda user: user["age"]` doesn't ask "should A come before B?". It asks **"what value should represent this item for sorting?"**

```text
John → 30    Alice → 25    Bob → 35    →  sort by those keys
```

## 6.15 Multiple sorting criteria

```python
users = [("John", 30), ("Alice", 25), ("Bob", 30), ("David", 25)]

result = sorted(users, key=lambda user: (user[1], user[0]))
# [('Alice', 25), ('David', 25), ('Bob', 30), ('John', 30)]
```

The key is a **tuple**; tuples compare lexicographically.

## 6.16 `reverse=True`

```python
numbers.sort(reverse=True)
users.sort(key=lambda user: user["age"], reverse=True)
```

## 6.17 Stable sorting

Python's sort is **stable**: equal keys preserve their original relative order.

```python
users = [("John", 30), ("Alice", 25), ("Bob", 30), ("David", 25)]
sorted(users, key=lambda user: user[1])
# [('Alice', 25), ('David', 25), ('John', 30), ('Bob', 30)]
```

## 6.18 `map()` — transform each item

```python
numbers = [1, 2, 3, 4]
result = list(map(lambda x: x * 2, numbers))     # [2, 4, 6, 8]
```

- Returns an **iterator**, not a list.
- Equivalent: `[x * 2 for x in numbers]` (often more readable).

## 6.19 `filter()` — keep matching items

```python
result = list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5, 6]))   # [2, 4, 6]
```

Equivalent: `[x for x in numbers if x % 2 == 0]`.

## 6.20 `reduce()` — combine into one value

```python
from functools import reduce

reduce(lambda a, b: a + b, [1, 2, 3, 4])      # 10
```

```text
1 + 2 = 3
3 + 3 = 6
6 + 4 = 10
```

```python
reduce(lambda a, b: a * b, [1, 2, 3, 4, 5])   # 120
```

### With an initializer

```python
reduce(lambda a, b: a + b, [1, 2, 3], 10)     # 16
# 10+1=11 → 11+2=13 → 13+3=16
```

### Empty iterable edge case

```python
reduce(lambda a, b: a + b, [])         # ❌ TypeError
reduce(lambda a, b: a + b, [], 0)      # ✅ 0
```

## 6.21 Which tool to use

| Tool            | Purpose                           |
|-----------------|-----------------------------------|
| comprehension   | **Create** a collection           |
| `map()`         | **Transform** each item           |
| `filter()`      | **Keep/remove** items             |
| `reduce()`      | **Combine** items into one result |
| `sorted()` / `.sort()` | **Order** items            |

```text
Create a collection?      → comprehension
Transform each item?      → map
Select some items?        → filter
Combine into one value?   → reduce
Order items?              → sorted / sort
```

## 6.22 Interview combo

```python
employees = [
    {"name": "John",  "salary": 70000},
    {"name": "Alice", "salary": 90000},
    {"name": "Bob",   "salary": 50000},
    {"name": "David", "salary": 80000},
]
```

*Names of employees earning more than 70,000, sorted by salary descending:*

```python
result = [
    employee["name"]
    for employee in sorted(
        employees,
        key=lambda employee: employee["salary"],
        reverse=True,
    )
    if employee["salary"] > 70000
]
# ['Alice', 'David']
```

Filter-first variant (often easier to maintain):

```python
filtered = [e for e in employees if e["salary"] > 70000]

result = [
    e["name"]
    for e in sorted(filtered, key=lambda e: e["salary"], reverse=True)
]
```

## 6.23 Execution order of a comprehension

```python
[expression
 for x in iterable1
 for y in iterable2
 if condition]
```

is conceptually:

```python
for x in iterable1:
    for y in iterable2:
        if condition:
            expression
```

## 6.24 ⚠️ Interview traps

| Trap | Code                                              | Result                          |
|------|---------------------------------------------------|---------------------------------|
| 1    | `result = [1,2,3].sort()` → `print(result)`       | `None`                          |
| 2    | `sorted(x)` → `print(x)`                          | Original unchanged              |
| 3    | `[x for x in range(5) if x]`                      | `[1, 2, 3, 4]` (0 is falsy)     |
| 4    | `[x if x % 2 == 0 else -x for x in range(5)]`     | `[0, -1, 2, -3, 4]` (transform) |
| 5    | `print(map(lambda x: x*2, [1,2,3]))`              | A `map` object, not a list      |

## ✅ Takeaways

- Prefer comprehensions for readability; use `map`/`filter` when you already have a named function.
- `sort()` returns `None`; `sorted()` returns a new list.
- `key` maps each item to a sort value; use tuples for multi-level sorting.
- `reduce` needs an initializer for possibly-empty input.

## 🎯 Checkpoint 6

```python
# A
numbers = [1, 2, 3, 4, 5, 6]
result = [x * x for x in numbers if x % 2 == 0]
```

```python
# B
words = ["python", "api", "backend", "db"]
result = sorted(words, key=lambda x: len(x))
```

```python
# C
numbers = [1, 2, 3, 4]
result = list(map(lambda x: x + 10, numbers))
```

```python
# D — tricky: reduce is sequential, subtraction isn't associative
from functools import reduce
numbers = [1, 2, 3, 4]
result = reduce(lambda a, b: a - b, numbers)
```

- [ ] A  - [ ] B  - [ ] C  - [ ] D

---

# Lesson 7 — Iterables, Iterators & the Iterator Protocol

> Connects lists, `for` loops, `map`, `filter`, `zip`, file handling and generators.

```text
list → for loop → iterable → iterator → __iter__() → __next__() → StopIteration → generators
```

## 7.1 What does `for` actually do?

```python
numbers = [10, 20, 30]
for number in numbers:
    print(number)
```

Conceptually:

```python
iterator = iter(numbers)

while True:
    try:
        number = next(iterator)
        print(number)
    except StopIteration:
        break
```

## 7.2 Iterable vs iterator

| Concept      | Definition                                              | How you use it   |
|--------------|---------------------------------------------------------|------------------|
| **Iterable** | Object you can call `iter(obj)` on to get an iterator   | `iter(obj)`      |
| **Iterator** | Object that produces the next value and keeps state     | `next(obj)`      |

```text
Iterable ──iter()──► Iterator ──next()──► Value
```

Examples of iterables: `list`, `tuple`, `str`, `set`, `dict`, `range`, file.

## 7.3 Seeing it in action

```python
numbers = [10, 20, 30]
iterator = iter(numbers)

print(next(iterator))   # 10
print(next(iterator))   # 20
print(next(iterator))   # 30
print(next(iterator))   # StopIteration
```

`StopIteration` isn't a "bug" error — it's Python's signal that **no more values remain**. `for` loops handle it silently.

## 7.4 The iterator protocol

An iterator implements:

```python
__iter__()     # returns itself
__next__()     # returns next value or raises StopIteration
```

Use `iter()` / `next()` in real code rather than calling dunders directly.

## 7.5 An iterator is itself iterable

```python
numbers = [1, 2, 3]
iterator = iter(numbers)
print(iter(iterator) is iterator)    # True
```

```text
iterable ──iter()──► iterator
                       ├── __iter__() → itself
                       └── __next__() → next value
```

## 7.6 Each `iter()` call creates an independent iterator

```python
numbers = [1, 2, 3]
it1 = iter(numbers)
it2 = iter(numbers)

print(next(it1))   # 1
print(next(it1))   # 2
print(next(it2))   # 1
```

```text
numbers
   ├── it1 → position 2
   └── it2 → position 1
```

## 7.7 Same iterator, two names → shared position

```python
iterator = iter([1, 2, 3])
a = iterator
b = iterator

print(next(a))   # 1
print(next(b))   # 2
print(next(a))   # 3
```

(Direct link back to Lesson 1: names pointing to the same object.)

## 7.8 Data vs traversal state

```text
LIST      → the data: 1, 2, 3
ITERATOR  → source: list + current position
```

## 7.9 Why lists can be looped repeatedly

```python
for x in numbers: print(x)    # new iterator
for x in numbers: print(x)    # another new iterator
```

## 7.10 Generators are different (preview)

```python
def numbers():
    yield 1
    yield 2
    yield 3

gen = numbers()

for x in gen:
    print(x)       # 1 2 3

for x in gen:
    print(x)       # prints nothing — already exhausted
```

## 7.11 Other iterables

**Strings**

```python
for char in "John":
    print(char)         # J o h n
```

**Dictionaries — iterate over keys by default**

```python
data = {"name": "John", "age": 30}

for x in data:                    # keys
    print(x)

for value in data.values():       # values
    print(value)

for key, value in data.items():   # both
    print(key, value)
```

**`range`** — doesn't store its numbers:

```python
range(1_000_000_000)    # no billion-element list is created
```

## 7.12 Materialization vs lazy iteration

```python
numbers = [x * 2 for x in range(1_000_000)]     # builds everything now
numbers = (x * 2 for x in range(1_000_000))     # produces values on demand
```

```text
List comprehension:   calculate everything → store everything → list
Generator:            calculate one → yield one → calculate next → yield next
```

## 7.13 Why this matters in backend work

Processing millions of records without holding them all in memory:

```python
for record in records:
    process(record)

def process_records(records):
    for record in records:
        yield process(record)
```

Applies to: large files, DB cursors, streaming responses, ETL pipelines, log processing, large API responses.

## 7.14 Build your own iterator

```python
class Counter:
    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration

        value = self.current
        self.current += 1
        return value


counter = Counter(5)
print(next(counter))    # 1
print(next(counter))    # 2

for number in counter:  # continues from current state: 3, 4, 5
    print(number)
```

`__iter__` returns `self` because `Counter` **is** the iterator.

## 7.15 Iterable that is *not* its own iterator

If `__iter__()` returns a separate iterator object, the container is iterable but not the iterator — this is how `list` works:

```text
list ──iter()──► list_iterator ──► __next__()
```

> **Definition (interview-ready):** An *iterable* is an object from which an iterator can be obtained. An *iterator* produces values one at a time and maintains traversal state; it implements `__iter__()` (returning itself) and `__next__()`.

## 7.16 ⚠️ Edge cases

**Manually consuming then looping**

```python
numbers = [10, 20, 30]
iterator = iter(numbers)

print(next(iterator))        # 10
for number in iterator:
    print(number)            # 20, 30
```

**Exhausted iterator**

```python
iterator = iter([10, 20])
next(iterator)
next(iterator)
next(iterator)               # StopIteration

for x in iterator:           # nothing happens
    print(x)
```

## 7.17 `map()` and `filter()` are lazy iterators

```python
result = map(lambda x: x * 2, [1, 2, 3])
print(result)            # <map object ...>, NOT [2, 4, 6]
print(list(result))      # [2, 4, 6]
```

```text
map iterator
  next() → 2
  next() → 4
  next() → 6
  next() → StopIteration
```

`filter` works the same way: it finds the next matching value on demand.

## 7.18 Lazy ≠ faster

Lazy evaluation changes **when** work happens and typically lowers **peak memory**; it doesn't automatically make code faster.

```python
numbers = range(10_000_000)
result = map(lambda x: x * 2, numbers)     # no 10M-element list created
```

## 7.19 Iterable vs iterator vs generator

| Term         | Meaning                                       | Examples                                |
|--------------|-----------------------------------------------|-----------------------------------------|
| **Iterable** | Can give you an iterator                      | `list`, `tuple`, `str`, `dict`, `set`, `range` |
| **Iterator** | Produces values one at a time, keeps state    | `iter(list)`, `map(...)`, `filter(...)` |
| **Generator**| A special iterator, usually created with `yield` | `numbers()` above                    |

Three diagnostic questions:

1. Can I call `iter(obj)`? → iterable
2. Can I call `next(obj)`? → iterator
3. Does it maintain traversal state? → iterator-like

## ✅ Takeaways

- `for` = `iter()` + repeated `next()` until `StopIteration`.
- Iterators are **single-use** and **stateful**; iterables can usually be re-iterated.
- `map`, `filter`, `zip`, `enumerate` and generators are lazy.

## 🎯 Checkpoint 7

```python
# A
numbers = [10, 20, 30]
it = iter(numbers)
print(next(it))
print(next(it))
```

```python
# B
numbers = [10, 20, 30]
it = iter(numbers)
print(next(it))
for x in it:
    print(x)
```

```python
# C
numbers = [10, 20, 30]
it1 = iter(numbers)
it2 = iter(numbers)
print(next(it1))
print(next(it1))
print(next(it2))
```

```python
# D — important
numbers = [10, 20, 30]
it = iter(numbers)
print(iter(it) is it)
```

```python
# E — interview trap
numbers = [1, 2, 3]
result = map(lambda x: x * 2, numbers)
print(list(result))
print(list(result))      # what happens here?
```

**F — Protocol question:** Why does `for x in [1, 2, 3]` work, when conceptually Python needs `iterator = iter([1, 2, 3])` before it can repeatedly call `next(iterator)`?

- [ ] A  - [ ] B  - [ ] C  - [ ] D  - [ ] E  - [ ] F

---

# Lesson 21 — `any()`, `all()`, `zip()`, `enumerate()`

> Extremely useful for processing collections in real code. (Label kept from the source notes.)

## 21.1 `any()` — is at least ONE item truthy?

```python
print(any([0, 0, 5, 0]))        # True
print(any([False, False, False]))   # False
```

```text
[False, False, True, False] ──► any() ──► True
```

### With conditions

```python
numbers = [1, 3, 5, 8, 9]
any(x % 2 == 0 for x in numbers)     # True (8 is even)
```

### Backend example

```python
users = [
    {"name": "John", "role": "user"},
    {"name": "Sam",  "role": "user"},
    {"name": "Alex", "role": "admin"},
]

has_admin = any(user["role"] == "admin" for user in users)   # True
```

## 21.2 `any()` short-circuits

```python
numbers = [2, 4, 6, 7, 100000000]
any(x % 2 != 0 for x in numbers)
```

```text
2 → False
4 → False
6 → False
7 → True   ← stops here; the rest are never checked
```

## 21.3 `all()` — are ALL items truthy?

```python
all([1, 2, 3, 4])     # True
all([1, 2, 0, 4])     # False
```

```python
all(x % 2 == 0 for x in [2, 4, 6, 8])    # True
all(x % 2 == 0 for x in [2, 4, 6, 7])    # False
```

## 21.4 `all()` short-circuits too

| Function | Stops at the first…  |
|----------|----------------------|
| `any()`  | **truthy** result    |
| `all()`  | **falsy** result     |

```python
all(x % 2 == 0 for x in [2, 4, 7, 8, 10])    # stops at 7
```

## 21.5 ⚠️ Empty-iterable edge case (vacuous truth)

```python
print(any([]))    # False — no item satisfies the condition
print(all([]))    # True  — no item violates the condition
```

## 21.6 `zip()` — combine corresponding elements

```python
names = ["John", "Sam", "Alex"]
ages  = [25, 30, 28]

print(list(zip(names, ages)))
# [('John', 25), ('Sam', 30), ('Alex', 28)]
```

```text
names:  John   Sam   Alex
         ↓      ↓     ↓
ages:    25     30    28
```

`zip()` is **lazy** — it returns a zip object; wrap in `list()` to materialize.

## 21.7 Unequal lengths

```python
names = ["John", "Sam", "Alex"]
ages  = [25, 30]

list(zip(names, ages))     # [('John', 25), ('Sam', 30)]
```

> By default `zip()` stops at the **shortest** iterable and does **not** raise an error. "Alex" is silently dropped.

## 21.8 Three or more iterables

```python
cities = ["Chennai", "Bangalore", "Mumbai"]
list(zip(names, [25, 30, 28], cities))
# [("John", 25, "Chennai"), ("Sam", 30, "Bangalore"), ("Alex", 28, "Mumbai")]
```

## 21.9 Common use — build a dict

```python
keys   = ["name", "age", "city"]
values = ["John", 30, "Chennai"]

dict(zip(keys, values))
# {'name': 'John', 'age': 30, 'city': 'Chennai'}
```

## 21.10 `enumerate()` — index + value

```python
names = ["John", "Sam", "Alex"]

for i, name in enumerate(names):
    print(i, name)
# 0 John
# 1 Sam
# 2 Alex
```

Also lazy:

```python
list(enumerate(names))    # [(0, 'John'), (1, 'Sam'), (2, 'Alex')]
```

### Custom start

```python
for i, name in enumerate(names, start=1):
    print(i, name)
# 1 John
# 2 Sam
# 3 Alex
```

## 21.11 `enumerate()` vs `range(len())`

```python
# ❌ Less Pythonic
for i in range(len(names)):
    print(i, names[i])

# ✅ Expresses intent directly
for i, name in enumerate(names):
    print(i, name)
```

## 21.12 Combining `zip()` and `enumerate()`

```python
names = ["John", "Sam", "Alex"]
ages  = [25, 30, 28]

for index, (name, age) in enumerate(zip(names, ages)):
    print(index, name, age)
# 0 John 25
# 1 Sam 30
# 2 Alex 28
```

Each `zip` item is a tuple `("John", 25)`; `enumerate` wraps it as `(0, ("John", 25))`.

## 21.13 Mental-model table

| Function      | Purpose                         | Behaviour       |
|---------------|---------------------------------|-----------------|
| `any()`       | Is at least one truthy?         | Short-circuits  |
| `all()`       | Are all truthy?                 | Short-circuits  |
| `zip()`       | Combine corresponding elements  | Lazy            |
| `enumerate()` | Get index + value               | Lazy            |

## 21.14 Backend patterns

```python
# Validate required fields
required = ["name", "email", "age"]
payload = {"name": "John", "email": "john@example.com", "age": 30}
valid = all(field in payload for field in required)

# Check whether a permission exists
permissions = ["read", "write", "delete"]
has_delete = any(p == "delete" for p in permissions)

# Pair API fields with values
fields = ["name", "email", "age"]
values = ["John", "john@example.com", 30]
data = dict(zip(fields, values))

# Process records with position
records = ["record_a", "record_b", "record_c"]
for index, record in enumerate(records):
    print(f"Processing record {index}: {record}")
```

## 21.15 ⚠️ Common mistakes

| # | Mistake                                         | Reality                                              |
|---|-------------------------------------------------|------------------------------------------------------|
| 1 | Expecting `any()` to return the matching item   | It returns a **bool** (`True`, not `8`)              |
| 2 | Forgetting `zip()` is lazy                      | Need `list(zip(...))` to see the pairs               |
| 3 | Assuming `zip()` errors on unequal lengths      | It silently truncates to the shortest                |
| 4 | Using `range(len(x))` when you need index+value | Prefer `enumerate(x)`                                |

## ✅ Takeaways

- `any` / `all` return booleans and stop early.
- `any([])` → `False`, `all([])` → `True`.
- `zip` truncates to the shortest; `enumerate` gives clean index+value loops.

## 🎯 Checkpoint 21

```python
# A
values = [0, "", None, False, 10]
print(any(values))
print(all(values))
```

```python
# B
a = [1, 2, 3]
b = ["a", "b"]
print(list(zip(a, b)))     # what happens and why?
```

```python
# C
items = ["a", "b", "c"]
for x in enumerate(items, start=1):
    print(x)               # what does x contain each iteration?
```

**D —** What's the difference between

```python
for i in range(len(items)):
    print(i, items[i])
```

and

```python
for i, item in enumerate(items):
    print(i, item)
```

**E — Interview level:** Why can `any(x > 100 for x in numbers)` be more efficient than `[x for x in numbers if x > 100]` when you only need to know whether at least one value exceeds 100?

- [ ] A  - [ ] B  - [ ] C  - [ ] D  - [ ] E

---

# Lesson 22 — Phase 1 Closer

> Closes Phase 1 by covering the fundamentals that the earlier lessons relied on but never taught directly.
> Covers index topics **#1, #3, #4, #5, #6, #7, #8**.

```text
Part A  → Execution model & syntax                (#1)
Part B  → Numbers, strings, booleans, None        (#3)
Part C  → Operators & comparisons                 (#4)
Part D  → if / elif / else                        (#5)
Part E  → Loops: for, while, break, continue, else (#6)
Part F  → Lists, tuples, sets, dictionaries       (#7)
Part G  → Indexing, slicing, unpacking            (#8)
Capstone → Challenges + Phase 1 exit checklist
```

---

## Part A — Python Execution Model & Syntax

### A1. What actually happens when you run Python

CPython (the standard Python) isn't purely "interpreted" or purely "compiled". It does both:

```text
hello.py  (source code)
     │
     │  compile
     ▼
bytecode  (low-level instructions)
     │
     │  execute
     ▼
Python Virtual Machine (PVM)  ──►  output
```

Two consequences matter in practice:

1. The **whole file is compiled first**, so a `SyntaxError` stops everything before any line runs.
2. Errors like `NameError` or `TypeError` happen at **runtime**, only when that line executes.

```python
print("start")
x = (1 +
```

Result: `SyntaxError`, and `"start"` is **never printed** — the file never began executing.

```python
print("start")
print(undefined_name)
```

Result: `start` **is** printed, then `NameError: name 'undefined_name' is not defined`.

### A2. Running Python from Windows CMD

```bat
python --version
echo print("Hello from CMD")> hello.py
type hello.py
python hello.py
python -c "print(1 + 1)"
python -i hello.py
python -m py_compile hello.py
dir __pycache__
py -3 hello.py
```

| Command                        | What it does                                                    |
|--------------------------------|-----------------------------------------------------------------|
| `python --version`             | Shows the installed Python version                              |
| `python hello.py`              | Runs a script                                                   |
| `python -c "print(1 + 1)"`     | Runs a one-liner (use **double quotes** in CMD)                 |
| `python`                       | Opens the interactive REPL (exit with `exit()` or `Ctrl+Z` then `Enter`) |
| `python -i hello.py`           | Runs the script, then drops into the REPL with its names available |
| `python -m py_compile hello.py`| Compiles to bytecode and writes it under `__pycache__\`         |
| `py -3 hello.py`               | Windows `py` launcher — picks a Python 3 installation           |

> Running `python hello.py` doesn't leave a `.pyc` for `hello.py` itself. **Imported modules** get their bytecode cached in `__pycache__\`.

### A3. Code runs top to bottom — and `def` is a statement

```python
print("1. before def")

def greet():
    print("inside greet")

print("2. after def")
greet()
```

Output:

```text
1. before def
2. after def
inside greet
```

`def` is **executed** when Python reaches it. It creates a function object and binds the name to it (this is Lesson 1's *name → object* model):

```text
greet ───────► <function greet>
```

The body does **not** run at definition time — only when called.

Because `def` is executed in order, this fails:

```python
print(add(2, 3))      # NameError: name 'add' is not defined

def add(a, b):
    return a + b
```

But a function may *refer* to another function defined later, as long as it's defined **before the call happens**:

```python
def a():
    return b()

def b():
    return 1

print(a())    # 1
```

> This is also why default arguments are evaluated **once, at definition time** (Lessons 2 and 3): the `def` line runs once.

### A4. Everything is an object

```python
import math

def f():
    pass

print(type(f))       # <class 'function'>
print(type(print))   # <class 'builtin_function_or_method'>
print(type(int))     # <class 'type'>
print(type(math))    # <class 'module'>
```

Functions, classes and modules are all objects: they can be assigned to names, passed to functions and returned from them. This is what made closures, `lambda` and `key=` work.

### A5. Peeking at bytecode with `dis`

```python
import dis

def add(a, b):
    return a + b

dis.dis(add)
```

You'll see instructions such as `LOAD_FAST` (read a local variable), an add instruction (`BINARY_OP` in recent versions) and `RETURN_VALUE`. The exact names vary by Python version, so treat this as a window into the model rather than something to memorize. `LOAD_FAST` is the "L" in LEGB: locals are resolved quickly.

### A6. Syntax essentials

**Indentation defines blocks**

```python
if True:
    print("inside the block")
print("outside the block")
```

- Use **4 spaces** per level.
- A block starts after a colon `:`.
- Mixing tabs and spaces raises `TabError`; wrong indentation raises `IndentationError`.

**Comments and docstrings**

```python
# This is a comment

def add(a, b):
    """Return the sum of a and b."""
    return a + b

print(add.__doc__)     # Return the sum of a and b.
```

**Line continuation**

```python
total = (1 + 2 +
         3 + 4)          # preferred: brackets continue the line

long_text = "abc" \
            "def"        # backslash works, but brackets are cleaner
```

**Identifiers**

- Letters, digits and `_`; cannot start with a digit.
- **Case-sensitive**: `name` and `Name` are different.
- Cannot be a keyword:

```python
import keyword
print(keyword.kwlist)
```

**Naming conventions (PEP 8)**

| Kind                | Style          | Example           |
|---------------------|----------------|-------------------|
| Variables/functions | `snake_case`   | `user_name`       |
| Classes             | `PascalCase`   | `UserProfile`     |
| Constants           | `UPPER_CASE`   | `MAX_RETRIES`     |
| "Private" by convention | leading `_` | `_internal_cache` |

**Statement vs expression**

| Type          | Produces a value? | Examples                                 |
|---------------|:-----------------:|------------------------------------------|
| **Expression**| ✅                | `2 + 3`, `len(x)`, `x if c else y`       |
| **Statement** | ❌                | `x = 5`, `if ...:`, `for ...:`, `return` |

You can pass an expression to `print()`, but not a statement.

### A7. Dynamically typed, but strongly typed

```python
x = 10
x = "ten"        # fine — names have no fixed type
```

```python
print("5" + 5)   # TypeError: can only concatenate str (not "int") to str
```

- **Dynamic:** the *name* `x` has no type; the *object* it points to does (Lesson 1).
- **Strong:** Python won't silently convert between unrelated types.

### A8. Common error types

| Error              | Typical cause                                    |
|--------------------|--------------------------------------------------|
| `SyntaxError`      | Invalid code structure (found at compile time)   |
| `IndentationError` | Missing or inconsistent indentation              |
| `NameError`        | Using a name that isn't defined                  |
| `TypeError`        | Wrong type for an operation                      |
| `ValueError`       | Right type, invalid value (`int("abc")`)         |
| `IndexError` / `KeyError` | Missing index / key                       |

### ✅ Takeaways (Part A)

- Source → bytecode → PVM. Syntax errors stop everything; runtime errors stop at the failing line.
- `def` and `class` are executed statements; bodies run only when called.
- Functions, classes and modules are objects.
- Indentation is syntax. Names have no type; objects do.

### 🎯 Checkpoint A

```python
# A1
print(add(2, 3))

def add(a, b):
    return a + b
```

```python
# A2
def f():
    print("inside f")

print("start")
```

```python
# A3
x = "5"
y = x + 5
```

```python
# A4 — conceptual
# Why does `python main.py` not create main.cpython-XY.pyc,
# while importing a module does?
```

```python
# A5
print("before")
x = (1 +
```

- [ ] A1  - [ ] A2  - [ ] A3  - [ ] A4  - [ ] A5

---

## Part B — Numbers, Strings, Booleans & `None`

### B1. Numbers

Python has three built-in numeric types:

| Type      | Example        | Notes                                      |
|-----------|----------------|--------------------------------------------|
| `int`     | `42`, `1_000_000` | **Arbitrary precision** — no overflow   |
| `float`   | `3.14`         | 64-bit IEEE 754 floating point             |
| `complex` | `2 + 3j`       | Rarely needed in backend work              |

```python
print(2 ** 100)     # 1267650600228229401496703205376
```

### B2. Division operators

```python
print(7 / 2)        # 3.5     true division — always a float
print(7 // 2)       # 3       floor division
print(7 % 2)        # 1       remainder
print(2 ** 10)      # 1024    power
print(divmod(7, 2)) # (3, 1)  quotient and remainder together
```

**Edge case — negatives:** `//` **floors** (rounds toward negative infinity), it does not truncate.

```python
print(-7 // 2)      # -4
print(-7 % 2)       # 1
```

The invariant is `a == (a // b) * b + a % b`:

```text
-7 == (-4 * 2) + 1
```

### B3. Float precision

```python
print(0.1 + 0.2)           # 0.30000000000000004
print(0.1 + 0.2 == 0.3)    # False
```

Many decimal fractions can't be stored exactly in binary. Never compare floats with `==`:

```python
import math
print(math.isclose(0.1 + 0.2, 0.3))    # True
```

For money, use `Decimal` (built from **strings**):

```python
from decimal import Decimal
print(Decimal("0.1") + Decimal("0.2"))  # 0.3
```

### B4. Rounding

```python
print(round(2.5))        # 2    banker's rounding: ties go to the nearest even number
print(round(3.5))        # 4
print(round(2.675, 2))   # 2.67 (2.675 isn't stored exactly as a float)
```

### B5. Type conversion

```python
print(int(3.9))        # 3     truncates toward zero
print(int(-3.9))       # -3
print(int("42"))       # 42
print(float("3.14"))   # 3.14
print(str(42))         # "42"

int("3.5")             # ValueError: invalid literal for int()
int("abc")             # ValueError
print(int(float("3.5")))   # 3
```

### B6. Small-integer caching (link to Lesson 1)

```python
a = 256
b = 256
print(a is b)    # True in CPython
```

CPython reuses small integer objects, which is why Lesson 1's `a = 10; b = 10; a is b` printed `True`. This is an **implementation detail**. Never use `is` to compare numbers. Use `==`.

### B7. Strings

A string is an **immutable sequence of Unicode characters**.

```python
s = "python"
print(s[0])       # p
print(len(s))     # 6

s[0] = "P"        # TypeError: 'str' object does not support item assignment
s = "P" + s[1:]   # rebinding to a NEW string → "Python"
```

This is Lesson 1 again: immutable objects are never changed; names are rebound.

**Quotes**

```python
a = 'single'
b = "double"
c = """triple quotes
span multiple lines"""
d = "It's fine"          # mix quote types instead of escaping
```

### B8. Escape sequences and raw strings (important on Windows)

```python
print("Line1\nLine2")      # \n = newline
print("Col1\tCol2")        # \t = tab
```

Windows paths contain backslashes, which can be misread as escapes:

```python
path = "C:\new\table"
print(path)
# C:
# ew    able       ← \n and \t were interpreted!
```

Fixes:

```python
path = r"C:\new\table"       # raw string
path = "C:\\new\\table"      # escaped backslashes
```

**Edge case:** a raw string can't end with a single backslash.

```python
r"C:\folder\"       # SyntaxError
r"C:\folder" "\\"   # workaround
```

### B9. String methods (all return NEW strings)

```python
text = "  Hello, World  "

print(text.strip())              # "Hello, World"
print(text.strip().lower())      # "hello, world"
print("a,b,c".split(","))        # ['a', 'b', 'c']
print("-".join(["a", "b", "c"])) # a-b-c
print("hello".replace("l", "L")) # heLLo
print("hello".startswith("he"))  # True
print("hello".endswith("lo"))    # True
print("banana".count("a"))       # 3
print("hello".find("z"))         # -1
"hello".index("z")               # ValueError: substring not found
```

**`find()` returns `-1`; `index()` raises.**

**Methods don't modify the original:**

```python
name = "john"
name.upper()
print(name)          # john

name = name.upper()
print(name)          # JOHN
```

### B10. Building strings

```python
parts = ["a", "b", "c"]

# Slow pattern: many intermediate strings
result = ""
for p in parts:
    result += p

# Preferred
result = "".join(parts)
```

**f-strings** (more in Phase 4, topic #76):

```python
name = "John"
age = 30
print(f"{name} is {age} years old")
print(f"{3.14159:.2f}")     # 3.14
print(f"{1234567:,}")       # 1,234,567
```

### B11. Strings vs bytes

```python
data = "é".encode("utf-8")
print(data)                  # b'\xc3\xa9'
print(len("é"), len(data))   # 1 2
print(data.decode("utf-8"))  # é
```

`str` = text, `bytes` = raw data. You convert between them with `encode` / `decode`. This matters for files, network I/O and APIs.

### B12. Booleans

```python
print(True + True)            # 2
print(isinstance(True, int))  # True
print(type(True) is int)      # False
```

`bool` is a **subclass of `int`**.

**Truthiness** — every object has a boolean value.

| Falsy                                    | Everything else |
|------------------------------------------|-----------------|
| `None`, `False`                          | is truthy       |
| `0`, `0.0`, `0j`                         |                 |
| `""`, `[]`, `()`, `{}`, `set()`, `range(0)` |              |

```python
print(bool("False"))   # True   (non-empty string)
print(bool(" "))       # True
print(bool([0]))       # True   (non-empty list)
print(bool(0.0))       # False
print(bool(None))      # False
```

### B13. `None`

`None` is Python's "no value" object — the only instance of `NoneType`.

```python
def greet(name):
    print("Hello", name)

result = greet("John")
print(result)          # None  (no return statement)
print(type(None))      # <class 'NoneType'>
```

```python
a = None
b = None
print(a is b)          # True — there is only ONE None object
```

That single-object guarantee is why the rule is `is None`, not `== None`.

**Edge case — truthiness vs None:**

```python
count = 0

if count:                 # ❌ treats 0 as "missing"
    ...

if count is not None:     # ✅ checks for absence only
    ...
```

Recall: `list.sort()` returns `None` (Lesson 6) — it mutates in place.

### B14. `type()` vs `isinstance()`

```python
print(type(5) is int)                 # True
print(isinstance(5, int))             # True
print(isinstance(True, int))          # True
print(isinstance(5, (int, float)))    # True   tuple of types
```

Prefer `isinstance()`: it respects inheritance and accepts several types.

### ✅ Takeaways (Part B)

- `int` has no overflow; `float` is inexact — use `math.isclose()` or `Decimal`.
- `/` is float division, `//` floors (careful with negatives).
- Strings are immutable; methods return new strings; build with `join`.
- Use raw strings for Windows paths.
- Falsy: `None`, `False`, zeros, empty containers. Use `is None` to test for absence.

### 🎯 Checkpoint B

```python
# B1
print(-7 // 2)
print(-7 % 2)
```

```python
# B2
print(0.1 + 0.2 == 0.3)
```

```python
# B3
print(round(2.5), round(3.5))
```

```python
# B4
s = "hello"
s.upper()
print(s)
```

```python
# B5
print(bool("False"), bool([0]), bool(0.0), bool(None))
```

```python
# B6
print(True + True + False)
print(type(None))
```

```python
# B7
print("hello".find("z"))
print("hello".index("z"))
```

- [ ] B1  - [ ] B2  - [ ] B3  - [ ] B4  - [ ] B5  - [ ] B6  - [ ] B7

---

## Part C — Operators & Comparisons

### C1. The operator families

| Family       | Operators                                  |
|--------------|--------------------------------------------|
| Arithmetic   | `+  -  *  /  //  %  **`                    |
| Comparison   | `==  !=  <  >  <=  >=`                     |
| Logical      | `and  or  not`                             |
| Identity     | `is  is not`                               |
| Membership   | `in  not in`                               |
| Assignment   | `=  +=  -=  *=  /=  //=  %=  **=  :=`      |
| Bitwise      | `&  \|  ^  ~  <<  >>`                      |

Arithmetic operators also work on other types:

```python
print("ab" * 3)          # ababab
print([0] * 3)           # [0, 0, 0]
print("a" + "b")         # ab
print([1, 2] + [3])      # [1, 2, 3]
print("a" + 1)           # TypeError
```

### C2. Precedence (highest → lowest)

```text
**
+x  -x  ~x           (unary)
*  /  //  %
+  -
<<  >>
&
^
|
==  !=  <  >  <=  >=  is  is not  in  not in
not
and
or
x if c else y
:=
```

When unsure, add parentheses.

**Edge cases**

```python
print(-2 ** 2)        # -4    ** binds tighter than unary minus
print((-2) ** 2)      # 4
print(2 ** 3 ** 2)    # 512   ** is right-associative: 2 ** (3 ** 2)
print(2 + 3 * 4 ** 2) # 50
```

### C3. Comparison operators

```python
print(1 == 1.0)        # True
print(1 == True)       # True    (True is 1)
print("1" == 1)        # False
print("a" < "b")       # True    compared by Unicode code point
print("Z" < "a")       # True    uppercase sorts before lowercase
print("10" < "9")      # True    string comparison, not numeric!
print(1 < "a")         # TypeError
```

**Sequences compare lexicographically:**

```python
print((1, 2) < (1, 3))       # True
print([1, 2, 3] < [1, 2, 4]) # True
print((1, 2) < (1, 2, 0))    # True  — a shorter prefix is smaller
```

This is exactly why tuple keys sort correctly (Lesson 6).

**`NaN` is never equal to itself:**

```python
nan = float("nan")
print(nan == nan)      # False
```

### C4. Chained comparisons

```python
x = 5
print(1 < x < 10)      # True
print(1 < x < 3)       # False
```

`1 < x < 10` means `1 < x and x < 10`, but `x` is evaluated **once**. It reads like math and is idiomatic Python.

```python
print(1 < 2 > 1)       # True   (1 < 2) and (2 > 1)
```

### C5. Logical operators — they return operands

`and` / `or` don't return `True`/`False`; they return **one of their operands**.

| Expression | Returns                                         |
|------------|-------------------------------------------------|
| `a or b`   | `a` if `a` is truthy, otherwise `b`             |
| `a and b`  | `a` if `a` is falsy, otherwise `b`              |
| `not a`    | Always a real `bool`                            |

```python
print("" or "default")      # default
print("hi" or "default")    # hi
print("a" and "b")          # b
print(0 and 5)              # 0
print(not 0)                # True
print(not "x")              # False
```

**Short-circuiting** — the right side isn't evaluated if the left decides the result:

```python
items = []

if items and items[0] > 5:    # safe: items[0] is never evaluated
    ...
```

**Default-value pattern and its trap:**

```python
name = user_input or "Anonymous"      # fine for strings

count = 0
value = count or 10                   # 10 — but 0 was a legitimate value!
```

If `0` or `""` are valid, use an explicit check:

```python
value = count if count is not None else 10
```

(Recall `any()` / `all()` from Lesson 21 — they short-circuit the same way.)

### C6. Identity and membership

```python
print(x is None)             # identity
print(x is not None)

print(3 in [1, 2, 3])        # True
print("ell" in "hello")      # True   substring
print("a" in {"a": 1})       # True   dict checks KEYS
print(3 not in {1, 2})       # True
```

| Container       | `in` cost (average) |
|-----------------|---------------------|
| `list` / `tuple`| O(n)                |
| `set` / `dict`  | O(1)                |
| `str`           | substring search    |

### C7. Augmented assignment and the in-place trap

For immutable types, `x += 1` is just `x = x + 1` — it **rebinds**.

For lists, `+=` **mutates in place**:

```python
a = [1, 2]
b = a
b += [3]
print(a)      # [1, 2, 3]   same object was mutated
```

```python
a = [1, 2]
b = a
b = b + [3]
print(a)      # [1, 2]      b was rebound to a NEW list
```

```python
a = (1, 2)
b = a
b += (3,)
print(a)      # (1, 2)      tuples are immutable → rebinding
```

This is the exact distinction from Lesson 1 (Q4): **mutation vs rebinding**.

### C8. The walrus operator `:=`

Assigns **and** returns a value inside an expression (Python 3.8+):

```python
items = [1, 2, 3, 4]

if (n := len(items)) > 3:
    print(f"{n} items")      # 4 items
```

Use it sparingly, for cases where it avoids computing something twice.

### C9. Bitwise operators (short version)

```python
print(5 & 3)     # 1   AND   (101 & 011)
print(5 | 3)     # 7   OR
print(5 ^ 3)     # 6   XOR
print(~5)        # -6  NOT
print(1 << 3)    # 8   shift left
print(16 >> 2)   # 4   shift right
```

Also used on sets (`|`, `&`, `-`, `^`) and, since Python 3.9, dict merging (`|`).

### ✅ Takeaways (Part C)

- `**` is right-associative and beats unary minus; use parentheses when unsure.
- Chained comparisons (`1 < x < 10`) are idiomatic.
- `and` / `or` return operands and short-circuit.
- `+=` mutates lists in place but rebinds immutables.
- Compare with `==`; use `is` only for `None`.

### 🎯 Checkpoint C

```python
# C1
print(2 + 3 * 4 ** 2)
```

```python
# C2
print(not 1 == 2)
```

```python
# C3
print(0 or [] or "x" or 5)
print(1 and 2 and 0 and 3)
```

```python
# C4
print(1 < 2 < 3 > 5)
```

```python
# C5
a = [1, 2]
b = a
b += [3]
print(a)

a = (1, 2)
b = a
b += (3,)
print(a)
```

```python
# C6
print("10" < "9")
print((1, 2) < (1, 2, 0))
```

```python
# C7
print(-2 ** 2)
print(2 ** 3 ** 2)
```

- [ ] C1  - [ ] C2  - [ ] C3  - [ ] C4  - [ ] C5  - [ ] C6  - [ ] C7

---

## Part D — `if / elif / else`

### D1. Basic structure

```python
age = 20

if age >= 18:
    print("adult")
elif age >= 13:
    print("teen")
else:
    print("child")
```

Python checks top to bottom, runs the **first** branch whose condition is truthy, and **skips the rest**. `elif` and `else` are both optional.

```text
age >= 18 ?  ── yes ──► "adult"  (stop)
    │ no
age >= 13 ?  ── yes ──► "teen"   (stop)
    │ no
else ───────────────► "child"
```

### D2. Conditions use truthiness

Any object can be a condition (see the falsy table in Part B).

```python
items = []

if items:
    print("has items")
else:
    print("empty")          # this runs
```

Prefer:

| Instead of                  | Write            |
|-----------------------------|------------------|
| `if len(items) > 0:`        | `if items:`      |
| `if len(items) == 0:`       | `if not items:`  |
| `if flag == True:`          | `if flag:`       |
| `if value == None:`         | `if value is None:` |

**Edge case:** `if value:` is also false for `0` and `""`. If those are valid values, test with `is None` (Part B, B13).

### D3. Order matters

```python
score = 95

if score >= 60:
    print("pass")
elif score >= 90:
    print("distinction")     # never reached
```

`95 >= 60` is already true, so the second branch is dead code. Check the **most specific** condition first:

```python
if score >= 90:
    print("distinction")
elif score >= 60:
    print("pass")
else:
    print("fail")
```

### D4. Conditional expression (ternary)

```python
status = "adult" if age >= 18 else "minor"
```

```text
value_if_true  if  condition  else  value_if_false
```

This is an **expression** (it produces a value), unlike an `if` statement. You've already seen it inside comprehensions (Lesson 6). Avoid nesting ternaries — a normal `if` is more readable.

### D5. Guard clauses — flatten nested logic

Deeply nested:

```python
def process(user):
    if user is not None:
        if user.get("active"):
            return f"processing {user['name']}"
        else:
            return "inactive"
    else:
        return "no user"
```

Flat, with early returns:

```python
def process(user):
    if user is None:
        return "no user"
    if not user.get("active"):
        return "inactive"
    return f"processing {user['name']}"
```

### D6. Common bugs

**1. Assignment instead of comparison**

```python
if x = 5:        # SyntaxError — use ==
```

**2. The `or 2` trap**

```python
x = 5

if x == 1 or 2:
    print("matched")      # prints!
```

Python reads this as `(x == 1) or 2`. Since `2` is truthy, the condition is **always** true. Correct versions:

```python
if x == 1 or x == 2:
    ...

if x in (1, 2):           # preferred
    ...
```

**3. Comparing with `True` / `None` using `==`** — see D2.

### D7. `pass` as a placeholder

A block can't be empty:

```python
if condition:
    pass        # TODO: implement later
```

### D8. Beyond `if` chains

A dictionary can replace a long `elif` chain when you're mapping a value to an action:

```python
def start():
    print("starting")

def stop():
    print("stopping")

actions = {"start": start, "stop": stop}

command = "start"
handler = actions.get(command)

if handler:
    handler()
```

Python 3.10+ also has structural pattern matching (`match` / `case`) — that's Phase 4, topic #74.

### ✅ Takeaways (Part D)

- First true branch wins; order matters.
- Use truthiness for emptiness, `is None` for absence.
- `x == 1 or 2` is always truthy; use `x in (1, 2)`.
- Guard clauses keep code flat.

### 🎯 Checkpoint D

```python
# D1
x = 0

if x:
    print("A")
elif x is None:
    print("B")
else:
    print("C")
```

```python
# D2
x = 3

if x == 1 or 2:
    print("yes")
else:
    print("no")
```

```python
# D3
score = 70

if score >= 60:
    print("pass")
elif score >= 40:
    print("retry")
else:
    print("fail")
```

```python
# D4 — rewrite using guard clauses
def check(order):
    if order is not None:
        if order["paid"]:
            if order["items"]:
                return "ship"
            else:
                return "empty"
        else:
            return "unpaid"
    else:
        return "missing"
```

- [ ] D1  - [ ] D2  - [ ] D3  - [ ] D4

---

## Part E — Loops: `for`, `while`, `break`, `continue`, `else`

### E1. `for` recap

Lesson 7 showed that `for` calls `iter()` and then `next()` until `StopIteration`.

```python
for ch in "abc":
    print(ch)
```

### E2. `range()`

```python
print(list(range(5)))          # [0, 1, 2, 3, 4]
print(list(range(2, 10, 3)))   # [2, 5, 8]
print(list(range(5, 0, -1)))   # [5, 4, 3, 2, 1]
print(list(range(0)))          # []
```

```text
range(start, stop, step)
  start → inclusive (default 0)
  stop  → EXCLUSIVE
  step  → default 1; may be negative
```

`range` is a lazy sequence — it never builds the full list:

```python
r = range(10)
print(r[3])       # 3
print(7 in r)     # True
print(len(r))     # 10
```

### E3. `while`

Runs as long as the condition is truthy:

```python
count = 0

while count < 3:
    print(count)
    count += 1
```

Output: `0 1 2`.

**When to use which**

| Use `for` when…                          | Use `while` when…                        |
|------------------------------------------|------------------------------------------|
| You iterate over a known collection/range| The number of iterations isn't known     |
| You need each item                       | You're waiting on a condition (retry, polling, reading until empty) |

### E4. `break` and `continue`

```python
for n in range(10):
    if n == 3:
        continue        # skip the rest of THIS iteration
    if n == 6:
        break           # leave the loop completely
    print(n)
# 0 1 2 4 5
```

**Infinite loop with an exit:**

```python
attempts = 0

while True:
    attempts += 1
    if attempts == 3:
        break

print(attempts)    # 3
```

**Edge case — `continue` in a `while` loop:** if the update step comes *after* `continue`, you create an infinite loop.

```python
i = 0
while i < 5:
    if i == 2:
        continue      # ❌ i never changes → infinite loop
    i += 1
```

### E5. Loop `else` — one of Python's lesser-known features

The `else` block runs **only if the loop finished without hitting `break`**.

```python
numbers = [3, 5, 7]
target = 9

for n in numbers:
    if n == target:
        print("found")
        break
else:
    print("not found")       # runs — no break happened
```

A classic use — primality check:

```python
n = 29

for i in range(2, n):
    if n % i == 0:
        print("not prime")
        break
else:
    print("prime")           # prime
```

```text
loop finishes normally  →  else runs
loop exits via break    →  else skipped
```

**Edge cases**

```python
for i in range(0):
    pass
else:
    print("runs")     # runs — an empty loop also "finishes normally"
```

- `continue` does **not** prevent `else` from running.
- `while` loops support `else` as well.
- An exception or `return` inside the loop also skips `else`.

### E6. Nested loops and `break`

`break` only exits the **innermost** loop.

```python
for i in range(3):
    for j in range(3):
        if j == 1:
            break
        print(i, j)
# (0, 0) (1, 0) (2, 0)
```

To exit several levels, wrap the loops in a function and `return`:

```python
def find_pair(matrix, target):
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if value == target:
                return i, j
    return None
```

### E7. ⚠️ Modifying a collection while iterating

```python
numbers = [2, 4, 6, 8]

for n in numbers:
    if n % 2 == 0:
        numbers.remove(n)

print(numbers)     # [4, 8]  — not []
```

Why? The list iterator (Lesson 7) tracks a **position**. After removing `2`, everything shifts left, so the iterator's next position skips `4`.

```text
[2, 4, 6, 8]  pos 0 → 2 removed → [4, 6, 8]
              pos 1 → 6 removed → [4, 8]
              pos 2 → end
```

Fixes:

```python
numbers = [x for x in numbers if x % 2 != 0]     # build a new list

for n in numbers[:]:                              # iterate over a copy
    if n % 2 == 0:
        numbers.remove(n)
```

For dictionaries it's an outright error:

```python
d = {"a": 1, "b": 2}

for key in d:
    del d[key]       # RuntimeError: dictionary changed size during iteration
```

Fix: `for key in list(d): ...`

### E8. Loop variables leak (unlike comprehensions)

```python
for i in range(3):
    pass

print(i)       # 2 — still available
```

Contrast Lesson 6: a comprehension's loop variable does **not** leak.

```python
for i in range(0):
    pass

print(i)       # NameError if i was never defined
```

This leaking behaviour is also what caused the late-binding closure bug in Lesson 5.

### E9. Patterns worth remembering

```python
# Accumulate
total = 0
for n in [1, 2, 3]:
    total += n

# Index + value
for i, item in enumerate(["a", "b"], start=1):
    print(i, item)

# Two sequences together
for name, age in zip(["John", "Sam"], [25, 30]):
    print(name, age)

# Dict items
for key, value in {"x": 1, "y": 2}.items():
    print(key, value)
```

### ✅ Takeaways (Part E)

- `range` stop is exclusive and lazy.
- `break` leaves the innermost loop; `continue` skips to the next iteration.
- Loop `else` means "no `break` happened" — ideal for searches.
- Never mutate a list or dict while iterating over it; iterate over a copy or build a new one.
- Loop variables stay alive after the loop.

### 🎯 Checkpoint E

```python
# E1
for i in range(3):
    print(i)
else:
    print("done")
```

```python
# E2
for i in range(5):
    if i == 2:
        break
    print(i)
else:
    print("done")
```

```python
# E3
numbers = [2, 4, 6, 8]

for n in numbers:
    if n % 2 == 0:
        numbers.remove(n)

print(numbers)
```

```python
# E4
for i in range(3):
    pass

print(i)
```

```python
# E5
i = 0

while i < 5:
    i += 1
    if i % 2 == 0:
        continue
    print(i)
```

```python
# E6
print(list(range(10, 0, -3)))
```

- [ ] E1  - [ ] E2  - [ ] E3  - [ ] E4  - [ ] E5  - [ ] E6

---

## Part F — Lists, Tuples, Sets & Dictionaries

### F1. Comparison at a glance

| Type    | Syntax       | Ordered | Mutable | Duplicates | Lookup by      | Hashable? |
|---------|--------------|:-------:|:-------:|:----------:|----------------|:---------:|
| `list`  | `[1, 2]`     | ✅      | ✅      | ✅         | index          | ❌        |
| `tuple` | `(1, 2)`     | ✅      | ❌      | ✅         | index          | ✅ *(if its items are)* |
| `set`   | `{1, 2}`     | ❌      | ✅      | ❌         | membership     | ❌        |
| `dict`  | `{"a": 1}`   | ✅ (insertion order) | ✅ | keys unique | key        | ❌        |

### F2. Lists

```python
nums = [3, 1, 2]

nums.append(4)         # [3, 1, 2, 4]
nums.extend([5, 6])    # [3, 1, 2, 4, 5, 6]
nums.insert(0, 99)     # [99, 3, 1, 2, 4, 5, 6]
nums.remove(1)         # [99, 3, 2, 4, 5, 6]   removes first match
last = nums.pop()      # 6     → [99, 3, 2, 4, 5]
first = nums.pop(0)    # 99    → [3, 2, 4, 5]
```

| Method             | Purpose                                | Returns       |
|--------------------|----------------------------------------|---------------|
| `append(x)`        | Add one item at the end                | `None`        |
| `extend(iterable)` | Add each item of an iterable           | `None`        |
| `insert(i, x)`     | Insert before index `i`                | `None`        |
| `remove(x)`        | Remove first occurrence (`ValueError` if absent) | `None` |
| `pop([i])`         | Remove and return item (default last)  | the item      |
| `index(x)` / `count(x)` | Position / number of occurrences  | `int`         |
| `sort()` / `reverse()` | In place                           | `None`        |
| `copy()`           | Shallow copy                           | new list      |
| `clear()`          | Empty the list                         | `None`        |

**`append` vs `extend`:**

```python
a = [1, 2]
a.append([3, 4])
print(a)          # [1, 2, [3, 4]]

a = [1, 2]
a.extend([3, 4])
print(a)          # [1, 2, 3, 4]
```

**In-place methods return `None`:**

```python
result = [1, 2].append(3)
print(result)     # None
```

**Performance notes**

- `append` / `pop()` at the end: O(1)
- `insert(0, x)` / `pop(0)`: O(n)
- `x in my_list`: O(n)

### F3. ⚠️ The list-multiplication trap

```python
grid = [[0] * 3] * 3
grid[0][0] = 1
print(grid)      # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
```

`[[0] * 3] * 3` repeats the **same inner list** three times (Lesson 1: shared reference).

```python
print(grid[0] is grid[1])      # True
```

Fix — create separate lists:

```python
grid = [[0] * 3 for _ in range(3)]
grid[0][0] = 1
print(grid)      # [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

### F4. Tuples

```python
point = (3, 4)
x, y = point             # unpacking

single = (5,)            # tuple — the comma makes it one
not_tuple = (5)          # just the int 5
empty = ()
packed = 1, 2, 3         # parentheses are optional

point[0] = 10            # TypeError: 'tuple' object does not support item assignment
```

**When to use a tuple:** fixed-size records, multiple return values, dictionary keys, set elements.

```python
def min_max(values):
    return min(values), max(values)

low, high = min_max([3, 1, 4])
```

**Immutable container, mutable contents:**

```python
t = ([1, 2], 3)

try:
    t[0] += [10]
except TypeError as e:
    print("Error:", e)      # 'tuple' object does not support item assignment

print(t)                    # ([1, 2, 10], 3)
```

The list was mutated in place (`+=`), then Python tried to rebind `t[0]` and failed. (`try / except` is Phase 3; here it only catches the error.)

### F5. Sets

```python
a = {1, 2, 3}
b = {3, 4, 5}

print(a | b)       # {1, 2, 3, 4, 5}   union
print(a & b)       # {3}               intersection
print(a - b)       # {1, 2}            difference
print(a ^ b)       # {1, 2, 4, 5}      symmetric difference
print({1, 2} <= a) # True              subset
print(a.isdisjoint({7, 8}))   # True
```

**Edge cases**

```python
empty = {}           # this is a DICT
empty_set = set()    # this is an empty set
```

```python
s = {1, 2}
s.add(3)
s.remove(99)         # KeyError
s.discard(99)        # no error
```

```python
{[1, 2]}             # TypeError: unhashable type: 'list'
{(1, 2)}             # fine — tuples of hashables are hashable
```

Set ordering is **not guaranteed** — never depend on it.

**Removing duplicates**

```python
items = [3, 1, 3, 2, 1]

list(set(items))                 # unique, but order is arbitrary
list(dict.fromkeys(items))       # [3, 1, 2]  unique, order preserved
```

### F6. Dictionaries

```python
user = {"name": "John", "age": 30}

user["city"] = "Chennai"            # add / update
print(user["name"])                 # John
print(user.get("email"))            # None
print(user.get("email", "n/a"))     # n/a
user["email"]                       # KeyError: 'email'
```

| Operation                | Purpose                                         |
|--------------------------|-------------------------------------------------|
| `d[k]`                   | Get value (`KeyError` if missing)               |
| `d.get(k, default)`      | Get value or default                            |
| `d.setdefault(k, v)`     | Return `d[k]`; insert `v` first if missing      |
| `d.update(other)`        | Merge another mapping in                        |
| `d.pop(k[, default])`    | Remove and return                               |
| `del d[k]`               | Remove (`KeyError` if missing)                  |
| `k in d`                 | Key membership (O(1))                           |
| `d.keys()` / `values()` / `items()` | Live views                           |

**Views are live:**

```python
keys = user.keys()
user["zip"] = "600001"
print(keys)        # dict_keys(['name', 'age', 'city', 'zip'])
```

**Merging (later keys win)**

```python
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}

print({**d1, **d2})    # {'a': 1, 'b': 3, 'c': 4}
print(d1 | d2)         # same result (Python 3.9+)
```

**Counting pattern**

```python
text = "banana"
counts = {}

for ch in text:
    counts[ch] = counts.get(ch, 0) + 1

print(counts)          # {'b': 1, 'a': 3, 'n': 2}
```

**Grouping pattern**

```python
words = ["apple", "avocado", "banana", "blueberry", "cherry"]
groups = {}

for w in words:
    groups.setdefault(w[0], []).append(w)

print(groups)
# {'a': ['apple', 'avocado'], 'b': ['banana', 'blueberry'], 'c': ['cherry']}
```

Dictionaries preserve **insertion order** (guaranteed since Python 3.7).

### F7. Why keys must be hashable

A dict or set finds items by `hash(key)`. For that to work, an object's hash must **never change while it's in the collection** — so mutable containers aren't allowed.

```python
hash("abc")             # fine (value varies between runs)
hash((1, 2))            # fine
hash([1, 2])            # TypeError: unhashable type: 'list'

d = {(1, 2): "ok"}      # tuple key works
d = {[1, 2]: "no"}      # TypeError
hash(([1], 2))          # TypeError — a tuple is hashable only if ALL its items are
```

Rule: **equal objects must have equal hashes**.

### F8. Preview — copies are shallow

```python
a = [[1, 2], [3, 4]]
b = a.copy()          # also: a[:]  or  list(a)

b[0].append(99)
print(a)              # [[1, 2, 99], [3, 4]]
```

The outer list was copied, but both lists share the **same inner lists**. Shallow vs deep copy is covered in Phase 2 (#26).

### F9. Choosing the right structure

| Need                                    | Use      |
|-----------------------------------------|----------|
| Ordered, changeable collection          | `list`   |
| Fixed record / dict key / return values | `tuple`  |
| Uniqueness or fast membership test      | `set`    |
| Lookup by key                           | `dict`   |

### ✅ Takeaways (Part F)

- Lists mutate in place and their methods return `None`.
- `[[0] * n] * m` shares rows — use a comprehension.
- `(5,)` is a tuple; `(5)` is an int; `{}` is a dict.
- Set/dict keys must be hashable; mutable containers aren't.
- Prefer `get`/`setdefault` over manual `KeyError` handling.
- Copies are shallow by default.

### 🎯 Checkpoint F

```python
# F1
a = [1, 2]
a.append([3, 4])
print(len(a))
```

```python
# F2
x = (5)
y = (5,)
print(type(x), type(y))
```

```python
# F3
print(type({}), type(set()))
```

```python
# F4
grid = [[0] * 2] * 2
grid[0][0] = 7
print(grid)
```

```python
# F5
d = {"a": 1}
print(d.get("b"), d.get("b", 0))
print(d["b"])
```

```python
# F6
s = {1, 2, 3}
print(s & {2, 3, 4}, s - {2})
```

```python
# F7
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}
print({**d1, **d2})
```

```python
# F8
print(list(dict.fromkeys([3, 1, 3, 2, 1])))
```

```python
# F9 — explain why this fails
d = {[1, 2]: "value"}
```

- [ ] F1  - [ ] F2  - [ ] F3  - [ ] F4  - [ ] F5  - [ ] F6  - [ ] F7  - [ ] F8  - [ ] F9

---

## Part G — Indexing, Slicing & Unpacking

### G1. Indexing

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[0])      # 10
print(numbers[-1])     # 50    last item
print(numbers[-2])     # 40
numbers[10]            # IndexError: list index out of range
```

`numbers[-1]` is shorthand for `numbers[len(numbers) - 1]`. Indexing works on lists, tuples, strings and `range` (not on sets or dicts).

### G2. Slicing

```text
sequence[start : stop : step]
   start → inclusive (default 0)
   stop  → EXCLUSIVE (default len)
   step  → default 1; negative walks backwards
```

Think of indexes as pointing **between** items:

```text
item:      10   20   30   40   50
         ┌────┬────┬────┬────┬────┐
         │ 10 │ 20 │ 30 │ 40 │ 50 │
         └────┴────┴────┴────┴────┘
position: 0    1    2    3    4    5
neg idx:  -5   -4   -3   -2   -1
```

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])      # [20, 30, 40]
print(numbers[:3])       # [10, 20, 30]
print(numbers[3:])       # [40, 50]
print(numbers[-2:])      # [40, 50]
print(numbers[:-1])      # [10, 20, 30, 40]
print(numbers[1:-1])     # [20, 30, 40]
print(numbers[::2])      # [10, 30, 50]
print(numbers[::-1])     # [50, 40, 30, 20, 10]
print(numbers[4:1:-1])   # [50, 40, 30]
```

**Slices never raise `IndexError`:**

```python
print(numbers[10:20])    # []
print(numbers[2:100])    # [30, 40, 50]
```

**Works on strings and tuples too:**

```python
print("python"[1:4])     # yth
print("python"[::-1])    # nohtyp
print((1, 2, 3)[1:])     # (2, 3)

word = "level"
print(word == word[::-1])    # True — palindrome check
```

### G3. Slices create copies (shallow)

```python
a = [1, 2, 3]
b = a[:]

print(a == b)     # True
print(a is b)     # False — a new list

b.append(4)
print(a)          # [1, 2, 3]
```

Same shallow-copy caveat as F8: nested objects are still shared.

### G4. Slice assignment and deletion (lists only)

```python
nums = [1, 2, 3, 4, 5]

nums[1:3] = [20, 30, 40]
print(nums)       # [1, 20, 30, 40, 4, 5]   length changed

del nums[1:3]
print(nums)       # [1, 40, 4, 5]
```

Extended slices (with a step) require matching lengths:

```python
nums = [1, 2, 3, 4, 5]
nums[::2] = [0, 0]      # ValueError: attempt to assign sequence of size 2 to extended slice of size 3
```

Strings and tuples are immutable, so slice assignment fails.

### G5. `slice` objects

```python
s = slice(1, 4)
print([10, 20, 30, 40, 50][s])    # [20, 30, 40]
```

`seq[1:4]` is shorthand for `seq[slice(1, 4)]`. Dicts and sets don't support slicing.

### G6. Unpacking

```python
a, b = 1, 2

a, b = b, a            # swap — the right side becomes a tuple first
print(a, b)            # 2 1
```

**Fibonacci step:**

```python
a, b = 0, 1
a, b = b, a + b
print(a, b)            # 1 1
```

**Extended unpacking with `*`:**

```python
first, *rest = [1, 2, 3, 4]
print(first, rest)          # 1 [2, 3, 4]

*start, last = [1, 2, 3, 4]
print(start, last)          # [1, 2, 3] 4

first, *middle, last = [1, 2, 3, 4, 5]
print(middle)               # [2, 3, 4]

first, *rest = [1]
print(rest)                 # []   — the starred target is ALWAYS a list
```

**Counts must match (unless you use `*`):**

```python
a, b = [1, 2, 3]      # ValueError: too many values to unpack (expected 2)
a, b, c = [1, 2]      # ValueError: not enough values to unpack (expected 3, got 2)
```

**Works with any iterable:**

```python
a, b, c = "abc"
print(a, b, c)            # a b c

x, y = {"x": 1, "y": 2}
print(x, y)               # x y   — dicts unpack their KEYS
```

**Nested unpacking:**

```python
(a, (b, c)) = (1, (2, 3))
print(a, b, c)            # 1 2 3
```

**In loops and ignoring values:**

```python
for key, value in {"x": 1, "y": 2}.items():
    print(key, value)

name, *_ = ["John", 30, "Chennai"]    # _ = "ignore this"
```

### G7. Unpacking when building collections

```python
a = [1, 2]
b = [3, 4]

print([*a, *b])                # [1, 2, 3, 4]
print((*a, 5))                 # (1, 2, 5)
print([*"abc"])                # ['a', 'b', 'c']

d1 = {"x": 1}
d2 = {"y": 2}
print({**d1, **d2})            # {'x': 1, 'y': 2}
```

And at call sites (Lesson 3):

```python
def add(a, b, c):
    return a + b + c

print(add(*[1, 2, 3]))                  # 6
print(add(**{"a": 1, "b": 2, "c": 3}))  # 6
```

**Packing vs unpacking recap**

| Context             | `*` means          |
|---------------------|--------------------|
| `def f(*args)`      | **pack** extras into a tuple |
| `f(*items)`         | **unpack** an iterable into arguments |
| `a, *rest = items`  | **collect** leftovers into a list |
| `[*a, *b]`          | **spread** into a new collection |

### ✅ Takeaways (Part G)

- Negative indexes count from the end; slice stop is exclusive; out-of-range slices don't raise.
- `[::-1]` reverses; `[:]` makes a shallow copy.
- Unpacking works on any iterable; the starred target is always a list.
- `a, b = b, a` swaps without a temp variable.

### 🎯 Checkpoint G

```python
numbers = [10, 20, 30, 40, 50]
```

```python
# G1
print(numbers[1:4])
print(numbers[-3:])
print(numbers[::-1])
print(numbers[10:])
print(numbers[4:1:-1])
```

```python
# G2
first, *rest = [1]
print(first, rest)
```

```python
# G3
a, b = 1, 2
a, b = b, a + b
print(a, b)
```

```python
# G4
a, *b, c = range(5)
print(a, b, c)
```

```python
# G5
nums = [1, 2, 3, 4, 5]
nums[1:3] = [9]
print(nums)
```

```python
# G6
x, y = 1, 2, 3
```

```python
# G7
s = "python"
print(s[1:4], s[::-1], s[-3:])
```

- [ ] G1  - [ ] G2  - [ ] G3  - [ ] G4  - [ ] G5  - [ ] G6  - [ ] G7

---

## 🏁 Phase 1 Capstone Challenges

These combine ideas from **all** of Phase 1. Attempt them without looking back at the notes, then send me your answers for review.

### Challenge 1 — Word frequency (dicts, loops, sorting, `enumerate`)

```python
sentence = "the quick brown fox jumps over the lazy dog the fox"
```

Count each word, then print the **top 3** as:

```text
1. the (3)
2. fox (2)
3. brown (1)
```

Ties are broken alphabetically. *(Hint: sort with a tuple key — Lesson 6.)*

### Challenge 2 — Flatten and de-duplicate (comprehensions, sets/dicts)

```python
data = [[3, 1, 2], [2, 4], [1, 5]]
```

Produce `[3, 1, 2, 4, 5]` — flattened, duplicates removed, **original order preserved**.

### Challenge 3 — Closure with state (Lesson 5)

Write `make_logger(prefix)` that returns a function. Each call prints `"<prefix> #<n>: <message>"`, where `n` counts that logger's calls.

```python
log = make_logger("API")
log("started")     # API #1: started
log("working")     # API #2: working
```

Two loggers must keep **independent** counts.

### Challenge 4 — Signatures (Lesson 3)

```python
def connect(host, port=8080, /, *, timeout=30, **options):
    print(host, port, timeout, options)
```

Predict the result of each call (valid / error, and output):

```python
connect("db")
connect("db", 5432, timeout=10)
connect("db", port=5432)
connect("db", 5432, 10)
connect("db", retries=3, ssl=True)
```

### Challenge 5 — Custom iterator (Lesson 7)

Write a class `Countdown(n)` that yields `n, n-1, ..., 1` and then stops.

- It must work in a `for` loop and with `list()`.
- Explain why calling `list()` on the **same** object a second time returns `[]`.

### Challenge 6 — Invert and group (dicts)

```python
scores = {"a": 1, "b": 2, "c": 1}
```

Produce `{1: ["a", "c"], 2: ["b"]}` using `setdefault`.

### Challenge 7 — First duplicate (sets, loop `else`)

Return the first repeated element in a list, or print `"no duplicates"` using a loop `else`.

```python
find_duplicate([3, 1, 4, 1, 5])   # 1
find_duplicate([1, 2, 3])         # no duplicates
```

### Challenge 8 — Transpose (`zip`, unpacking)

```python
matrix = [[1, 2, 3], [4, 5, 6]]
```

Produce `[[1, 4], [2, 5], [3, 6]]` using `zip` and `*`.

### Challenge 9 — Find and fix the 4 bugs

```python
# Bug A
def add_item(item, items=[]):
    items.append(item)
    return items

# Bug B
functions = []
for i in range(3):
    functions.append(lambda: i)

# Bug C
numbers = [1, 2, 3, 4, 5, 6]
for n in numbers:
    if n % 2 == 0:
        numbers.remove(n)

# Bug D
grid = [[0] * 3] * 3
grid[1][1] = 5
```

For each: what goes wrong, which lesson explains it, and the fix.

### Challenge 10 — Slicing puzzles

Given `text = "Python Is Fun"`:

1. Reverse the whole string.
2. Reverse each word but keep the word order → `"nohtyP sI nuF"`.
3. Check whether a given word is a palindrome.
4. Return the last 3 characters and every second character.

---

## ✅ Phase 1 Exit Checklist

Tick an item only if you can explain it **out loud** and predict code involving it without running it.

**Objects & references**
- [ ] #2 Names are bound to objects; assignment copies references
- [ ] #9 Mutation vs rebinding; mutable vs immutable types

**Core types & operators**
- [ ] #1 Source → bytecode → PVM; `def` is a runtime statement
- [ ] #3 `/` vs `//`, float precision, string immutability, falsy values, `None`
- [ ] #4 Precedence, chained comparisons, `and`/`or` returning operands, `+=` on lists

**Control flow**
- [ ] #5 `if/elif/else` ordering, truthiness, the `or 2` trap
- [ ] #6 `for`, `while`, `break`, `continue`, loop `else`; never mutate while iterating

**Collections**
- [ ] #7 `list`, `tuple`, `set`, `dict` — differences, hashability, the `[[0]*3]*3` trap
- [ ] #8 Negative indexes, slicing, `[::-1]`, `*` unpacking

**Functions**
- [ ] #10 Functions are objects
- [ ] #11 Positional vs keyword, `*` and `/` markers
- [ ] #12 Default arguments and the mutable-default trap
- [ ] #13 `*args` / `**kwargs` packing and unpacking

**Scope & closures**
- [ ] #14 LEGB and `UnboundLocalError`
- [ ] #15 `global` vs `nonlocal`
- [ ] #16 Closures, independent state, late binding

**Functional tools**
- [ ] #17 List/set/dict comprehensions and execution order
- [ ] #18 `map`, `filter`, `reduce`
- [ ] #19 `lambda`
- [ ] #20 `sorted()` vs `.sort()`, `key=`, stability

**Iteration**
- [ ] #21 `any`, `all`, `zip`, `enumerate`
- [ ] #22 Iterable vs iterator, `StopIteration`, exhausted iterators

> **To close Phase 1:** complete the checkpoints, attempt the capstone challenges, then tick the checklist. Once that's done, change nothing in the Master Index — it already shows Phase 1 as ✅ — and move on to **Phase 2 — Python's Object Model**.

---

# 📚 Quick Reference Cheat Sheet

## Core types, operators & control flow

| Concept               | Remember                                                        |
|-----------------------|-----------------------------------------------------------------|
| `/` vs `//`           | `/` always returns a float; `//` floors (`-7 // 2 == -4`)       |
| Float equality        | Use `math.isclose()` or `Decimal`, never `==`                   |
| Strings               | Immutable; methods return new strings; build with `"".join(...)` |
| Raw strings           | `r"C:\path\new"` for Windows paths and regex                    |
| Falsy values          | `None, False, 0, 0.0, "", [], (), {}, set(), range(0)`          |
| `bool`                | Subclass of `int` (`True + True == 2`)                          |
| `None`                | Singleton; test with `is None`                                  |
| `and` / `or`          | Short-circuit; return an **operand**, not necessarily a bool    |
| Chained comparison    | `1 < x < 10` evaluates `x` once                                 |
| `-2 ** 2`             | `-4` — `**` binds tighter than unary minus                      |
| `+=` on a list        | Mutates **in place**; on `int`/`str`/`tuple` it **rebinds**     |
| `if x == 1 or 2`      | Always truthy — write `x in (1, 2)`                             |
| `range(a, b, step)`   | Stop is exclusive; lazy; supports indexing and `in`             |
| Loop `else`           | Runs only if the loop finished **without** `break`              |
| `break` / `continue`  | Affect the innermost loop only                                  |
| Mutating while iterating | Skips elements (list) / `RuntimeError` (dict) — iterate a copy |

## Collections, slicing & unpacking

| Concept                | Remember                                                       |
|------------------------|----------------------------------------------------------------|
| `list`                 | Ordered, mutable; `in` is O(n)                                 |
| `tuple`                | Ordered, immutable; single element needs a comma: `(5,)`       |
| `set`                  | Unique, unordered, O(1) membership; empty set is `set()`       |
| `dict`                 | Key→value, insertion-ordered; keys must be hashable            |
| `[[0] * 3] * 3`        | Rows are the **same list** — use a comprehension               |
| `d[k]` vs `d.get(k)`   | `KeyError` vs `None` / default                                 |
| `seq[start:stop:step]` | Stop exclusive; out-of-range slices don't raise; `[::-1]` reverses |
| Slicing                | Creates a new (shallow) copy                                   |
| `first, *rest = seq`   | Star target is always a list                                   |
| `a, b = b, a`          | Right side is built as a tuple first, then unpacked            |

## Object model & arguments

| Concept                  | Remember                                                      |
|--------------------------|---------------------------------------------------------------|
| Names vs objects         | Names are bound to objects; assignment copies the reference   |
| `==` vs `is`             | Value vs identity; use `is None`                              |
| Mutation vs rebinding    | `append()` mutates shared object; `x = ...` only moves the name |
| Argument passing         | Call-by-sharing                                               |
| Default arguments        | Evaluated once → use `None` + create inside                   |
| `*` / `**` (definition)  | Pack extra args into tuple / dict                             |
| `*` / `**` (call)        | Unpack iterable / mapping                                     |
| Signature order          | `positional-only, /, normal, *args, keyword-only, **kwargs`   |

## Scope

| Concept                 | Remember                                         |
|-------------------------|--------------------------------------------------|
| LEGB                    | Local → Enclosing → Global → Built-in            |
| `global`                | Rebind module-level names                        |
| `nonlocal`              | Rebind nearest enclosing function's names        |
| `UnboundLocalError`     | Assigning anywhere in a function makes it local  |
| Closure                 | Function + captured enclosing variables; state survives after outer returns |
| Closure state           | Each outer call creates an independent environment |
| Late binding            | Closures capture variables, not values; fix with `i=i` default or a factory function |

## Functional tools & iteration

| Tool            | One-liner                                              |
|-----------------|--------------------------------------------------------|
| comprehension   | `[expr for x in it if cond]`                           |
| `lambda`        | One-expression anonymous function                      |
| `sorted(key=)`  | Sort by derived key; stable; returns new list          |
| `.sort()`       | In place; returns `None`                               |
| `map` / `filter`| Lazy iterators — wrap with `list()`                    |
| `reduce`        | Fold to one value; supply initializer for empty input  |
| `iter()` / `next()` | Get iterator / get next value                      |
| `StopIteration` | "No more values" signal                                |
| `any` / `all`   | Short-circuiting booleans; `any([])=False`, `all([])=True` |
| `zip`           | Pair up elements; stops at shortest                    |
| `enumerate`     | Index + value; `start=` to change base                 |

---

## 🗺️ What's Next

1. **Close out Phase 1:** attempt the Lesson 22 capstone challenges and tick off the exit checklist.
2. **Work through the checkpoints** for Lessons 1, 3, 5, 6, 7, 21 and 22.
3. **Phase 2 — Python's Object Model** (topics #23–#42).
4. **Phase 3 — Advanced Python:** generators in depth, decorators (built on closures), context managers, exceptions.
5. Later phases follow the Master Index; DSA only once the Python foundation is solid.
