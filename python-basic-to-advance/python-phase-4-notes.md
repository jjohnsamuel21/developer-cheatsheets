# 🐍 Python Learning Plan — Phase 4: Modern Python

> Study notes for **Lessons 65 – 83**. Every lesson number matches its topic number in the Master Curriculum Index, so Lesson 65 is index topic #65, Lesson 66 is #66, and so on.
>
> These notes are written to be read slowly. Each lesson builds the idea step by step, shows the code, explains *why* it behaves that way, walks through the edge cases, and ends with a checkpoint so you can test yourself.

---

## 📖 How to Study This File

1. **Read one lesson at a time, in order.** Lessons 65–71 are one long story about type hints. Lessons 72–74 build on that story. Lessons 77–83 are a toolkit and can be read in any order once you reach them, but the order given is the gentlest.
2. **Predict before you read the answer.** Whenever a lesson says *"Take a moment and predict it"*, stop and actually do it. Being wrong and finding out why is where most of the learning happens.
3. **Run the code yourself.** Save a snippet as `test.py` and run it from CMD:

   ```bat
   python test.py
   ```

   For a one-liner, use double quotes on the outside in CMD:

   ```bat
   python -c "print(sum(x for x in range(5)))"
   ```

4. **Install a type checker once** (Lessons 65–71 use it). Do it inside a virtual environment from Phase 3, Lesson 62:

   ```bat
   python -m venv .venv
   .venv\Scripts\activate.bat
   python -m pip install mypy
   python -m mypy test.py
   ```

5. **Use the checkpoints.** Each lesson ends with questions. Try them first, then open the *Show answers* block.
6. **Tick the exit checklist** at the end of the file once you can explain each item out loud.

> **A note on Python versions.** Every output shown in these notes was produced by running the code on **Python 3.13**. A few things (exact wording of error messages, `repr` formats, the newest syntax) differ between versions. Where that matters, the lesson says so. A feature that needs a recent Python is marked, for example *"3.12+"*.

> **A note on the type checker.** The messages labelled *mypy says* were produced by **mypy 2.4** with its default settings. Other checkers (Pyright, Pylance in VS Code, PyCharm) catch the same mistakes but word them differently, and newer mypy versions may tweak the text. Learn the *idea* of each message, not the exact words.

> **A note on commands.** Everything you type in a terminal is given as **Windows CMD**. If a command is only for PowerShell, it is labelled **PowerShell** explicitly.

---

## 🧰 What You Need from Earlier Phases

| Idea | Where | Why Phase 4 needs it |
|------|-------|----------------------|
| Functions, parameters, defaults, `*args` / `**kwargs` | Phase 1, Lessons 2–3 | Every type hint annotates one of these |
| Closures and `lambda` | Phase 1, Lesson 5 | `functools.partial`, key functions, `reduce` |
| `map`, `filter`, `reduce` (first look) | Phase 1, Lesson 6 | `functools.reduce` is revisited in Lesson 77 |
| Iterables, iterators | Phase 1, Lesson 7 | `itertools` is a whole library of iterators |
| Classes, `__init__`, `__repr__`, `__eq__`, `__hash__` | Phase 2, Lessons 29–32 | `dataclass` writes these for you |
| Duck typing, abstract base classes, `typing.Protocol` (teaser) | Phase 2, Lessons 39–40 | Lesson 70 finishes `Protocol` |
| Descriptors, `cached_property` (teaser) | Phase 2, Lesson 42 | Lesson 77 uses `cached_property` |
| Decorators, `functools.wraps` | Phase 3, Lessons 43–45 | `@dataclass`, `@lru_cache`, `@singledispatch` are decorators |
| Generators | Phase 3, Lessons 46–49 | `itertools` returns lazy iterators |
| Exceptions | Phase 3, Lessons 53–58 | `ValueError`, `KeyError`, `JSONDecodeError` appear everywhere |
| Modules, imports, virtual environments | Phase 3, Lessons 59–62 | Installing and importing the type checker |

---

## 🗺️ Phase 4 Roadmap

```text
Phase 3 (decorators, generators, exceptions, modules, venv, logging)
        ↓
PART 1 — Telling Python (and your tools) what types you mean   Lessons 65 – 71
   type hints → Optional / Union / Literal → list[str] vs List[str]
   → TypeAlias → TypedDict → Protocol → Generics
        ↓
PART 2 — Data classes, enums and matching                      Lessons 72 – 74
   dataclass → Enum → structural pattern matching (match / case)
        ↓
PART 3 — Modern syntax and formatting                          Lessons 75 – 76
   walrus, / and *, merge operators, new syntax → f-strings
        ↓
PART 4 — The standard-library toolkit                          Lessons 77 – 83
   functools → itertools → collections → datetime
   → pathlib → json → re
        ↓
Phase 5 → Processes vs threads, the GIL, threading, multiprocessing,
          concurrent.futures, asyncio, performance
```

---

## ✅ Phase 4 Progress Tracker

**Legend:** ✅ Studied · 🟡 In progress · ⬜ Not started

Update the status column as you finish each lesson.

| Lesson | Topic                                        | Status | Builds on                                   |
|:------:|----------------------------------------------|:------:|---------------------------------------------|
| 65     | Type hints                                   | ⬜ | Phase 1 Lessons 2–3                         |
| 66     | `Optional`, `Union`, `Literal`               | ⬜ | 65                                          |
| 67     | `list[str]` vs `List[str]`                   | ⬜ | 65, 66                                      |
| 68     | `TypeAlias`                                  | ⬜ | 65–67                                       |
| 69     | `TypedDict`                                  | ⬜ | 65–68, Phase 1 (dicts)                      |
| 70     | `Protocol`                                   | ⬜ | 65, Phase 2 Lessons 39–40                   |
| 71     | Generics                                     | ⬜ | 65–70                                       |
| 72     | `dataclass`                                  | ⬜ | 65, Phase 2 Lessons 29–32, Phase 3 Lesson 43 |
| 73     | `Enum`                                       | ⬜ | Phase 2 Lessons 31–36                       |
| 74     | Structural pattern matching                  | ⬜ | 72, 73, Phase 1 (`if`/`elif`)               |
| 75     | Modern Python syntax / features              | ⬜ | Phase 1–3                                   |
| 76     | `f` strings and advanced formatting          | 🟡 | Phase 1 (strings)                           |
| 77     | `functools`                                  | 🟡 | Phase 1 Lesson 6, Phase 3 Lessons 43–45     |
| 78     | `itertools`                                  | 🟡 | Phase 3 Lessons 46–49                       |
| 79     | `collections`                                | ⬜ | Phase 1 (list, dict, tuple)                 |
| 80     | `datetime`                                   | ⬜ | Phase 2 (classes, operators)                |
| 81     | `pathlib`                                    | ⬜ | Phase 3 Lessons 50–52 (files, `with`)       |
| 82     | `json`                                       | ⬜ | Phase 1 (dict, list), Phase 3 (exceptions)  |
| 83     | `re`                                         | ⬜ | Phase 1 (strings)                           |

> Topics 76, 77 and 78 are marked 🟡 because earlier phases already showed you a first taste (basic f-strings, `reduce`, `islice` and friends). Phase 4 completes them.

---

# Lesson 65 — Type Hints

Python is a **dynamically typed** language: a variable has no fixed type, and a function accepts anything you hand it.

```python
def add(a, b):
    return a + b

print(add(1, 2))        # 3
print(add("x", "y"))    # xy
```

That freedom is lovely for quick scripts. It is painful in a big codebase, and you know the pain from SAP integrations: *"Is `amount` a number, a string, or a `Decimal`? Can `customer` be `None`?"* You find out when it crashes in production.

**Type hints** let you write the answer down, right in the code:

```python
def add(a: int, b: int) -> int:
    return a + b
```

This lesson is about what type hints **are**, and, just as important, what they are **not**.

---

## 1. The syntax

```python
name: str = "John"          # a variable with a type hint
age: int                    # a hint only; no value yet (more on this below)

def greet(name: str, times: int = 1) -> str:
    return ("Hello " + name + "! ") * times

def log(message: str) -> None:      # returns nothing useful
    print(message)
```

| Piece | Meaning |
|-------|---------|
| `name: str` | "`name` is meant to be a `str`" |
| `times: int = 1` | parameter with a hint **and** a default |
| `-> str` | the function is meant to return a `str` |
| `-> None` | the function returns nothing (`None`) |

The hint is just a colon and a type after the name. Nothing else about the function changes.

---

## 2. The big surprise: Python does NOT enforce them

Take a moment and predict it.

```python
def add(a: int, b: int) -> int:
    return a + b

print(add("x", "y"))
```

Output:

```text
xy
```

No error. Python happily ran it. The hints said `int`, we passed strings, and Python did not care.

```text
   Your code with hints
          │
          ├──────────────► Python interpreter : IGNORES them at runtime
          │                (stores them, never checks them)
          │
          └──────────────► Type checker (mypy, Pyright) : READS them,
                           checks your code WITHOUT running it,
                           and reports mistakes
```

So type hints are **documentation that tools can check**. Think of them as labels on boxes in a warehouse. A label does not stop anyone from putting the wrong thing in the box, but a person (or a tool) who audits the warehouse can spot the mismatch immediately.

> **Why does Python work this way?** Backwards compatibility and flexibility. Python existed for decades before hints did, and checking types at runtime costs speed. The language keeps hints optional and lets separate tools do the checking.

---

## 3. Where do the hints go? They are stored, not used

Python does keep them, in an attribute called `__annotations__`:

```python
def add(a: int, b: int) -> int:
    return a + b

print(add.__annotations__)
```

Output:

```text
{'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}
```

The hints are plain data attached to the function. Libraries can read them and do something useful (Pydantic, FastAPI and `dataclasses` all do). To read them safely, use `typing.get_type_hints`:

```python
import typing
print(typing.get_type_hints(add))
```

`get_type_hints` also resolves hints written as strings (see section 7).

---

## 4. Variable annotations: hint without a value

```python
x: int
print(x)
```

Output:

```text
NameError: name 'x' is not defined
```

⚠️ **`x: int` alone does not create a variable.** It only records the hint. The name does not exist until you assign something.

Annotations on class bodies behave the same way:

```python
class P:
    name: str
    age: int = 0

print(P.__annotations__)    # {'name': <class 'str'>, 'age': <class 'int'>}
print(hasattr(P, "name"))   # False  ← no value was assigned
print(hasattr(P, "age"))    # True
```

You will see this pattern again in Lesson 72, where `@dataclass` reads those class annotations and builds `__init__` from them.

---

## 5. The common types you will use

```python
count: int = 3
price: float = 9.99
ok: bool = True
name: str = "KTern"
raw: bytes = b"abc"
nothing: None = None

items: list[int] = [1, 2, 3]
point: tuple[float, float] = (1.0, 2.5)
scores: dict[str, int] = {"a": 1}
unique: set[str] = {"x", "y"}
```

For functions and "anything that behaves like":

```python
from collections.abc import Callable, Iterable, Sequence, Mapping

def apply(f: Callable[[int], str], x: int) -> str:     # f takes an int, returns a str
    return f(x)

def total(nums: Iterable[int]) -> int:                 # any iterable of ints will do
    return sum(nums)
```

`Callable[[int, str], bool]` reads as: *a function taking an `int` and a `str`, returning a `bool`*.

Two special types worth knowing right now:

| Type | Meaning |
|------|---------|
| `Any` | "anything; stop checking this value" |
| `object` | "any object" — but you can only do what *every* object can do |

```python
from typing import Any

def show(x: Any) -> None:
    print(x.whatever)       # the checker allows this; it may crash at runtime

def show2(x: object) -> None:
    print(x.whatever)       # the checker REJECTS this: object has no "whatever"
```

`Any` switches the checker off for that value. `object` is the safe version. Prefer specific types; use `Any` only as a last resort.

---

## 6. Let a type checker catch the mistake

Save this as `m1.py`:

```python
def add(a: int, b: int) -> int:
    return a + b

add("x", "y")

total: str = add(1, 2)
```

Run it:

```bat
python -m mypy m1.py
```

**mypy says** (shortened):

```text
m1.py:4: error: Argument 1 to "add" has incompatible type "str"; expected "int"  [arg-type]
m1.py:4: error: Argument 2 to "add" has incompatible type "str"; expected "int"  [arg-type]
m1.py:6: error: Incompatible types in assignment (expression has type "int", variable has type "str")  [assignment]
```

The program was never run. mypy read the hints, followed the values through the code, and found three mismatches. That is the whole point of hints: **finding bugs before they run**.

```text
 WITHOUT hints                       WITH hints + checker
 ───────────────                     ─────────────────────
 bug found in production             bug found in your editor / CI
```

### What the checker does and does not do

- It checks **annotated** code. In default mode, functions with **no** annotations at all are skipped, so they can hide bugs. The strict flag (`--strict`) reports missing annotations too.
- It cannot know values that only exist at runtime (data from an API, a file, a database). Hints about that data are promises you make; if the promise is wrong, the checker will not know.
- It understands simple logic, such as `if x is None: ...` (see Lesson 66).

---

## 7. Forward references: hints that mention a class not yet defined

```python
class Node:
    def __init__(self, nxt: Node | None):      # ❌ NameError in older Pythons
        self.nxt = nxt
```

When Python evaluates the signature, the name `Node` does not exist yet (we are still *inside* its definition). The classic fix is to write the hint as a **string**:

```python
class Node:
    def __init__(self, nxt: "Node | None"):
        self.nxt = nxt
```

The string is only a label. A checker understands it; Python does not evaluate it. If you ask Python to resolve it before the class exists, you get an error:

```python
import typing

def f(x: "Later") -> None: ...

typing.get_type_hints(f)
# NameError: name 'Later' is not defined

class Later: ...
print(typing.get_type_hints(f))     # works now: {'x': <class '__main__.Later'>, 'return': <class 'NoneType'>}
```

> **Version note.** Python 3.14 evaluates annotations lazily (PEP 649), which removes most of the need for string hints. On 3.13 and earlier, keep using quotes, or add `from __future__ import annotations` at the top of the file, which turns every annotation into a string automatically.

---

## 8. `self`, `cls` and the return-your-own-type problem

Inside a class you rarely hint `self`. For methods that return the object itself (chaining), use `Self` (3.11+):

```python
from typing import Self

class Builder:
    def __init__(self) -> None:
        self.parts: list[str] = []

    def add(self, part: str) -> Self:      # returns "whatever class I am"
        self.parts.append(part)
        return self

b = Builder().add("a").add("b")
```

`Self` stays correct in subclasses, which `-> "Builder"` would not.

---

## 9. A few more built-in helpers (just meet them)

```python
from typing import ClassVar, Final, cast, TYPE_CHECKING

class Config:
    MAX: Final = 10                    # never reassign this
    registry: ClassVar[dict] = {}      # belongs to the class, not each instance

x = cast(int, "not really an int")     # tells the checker "trust me"
print(x)                               # not really an int   ← cast does NOTHING at runtime

if TYPE_CHECKING:
    print("only the checker sees this")
print(TYPE_CHECKING)                   # False at runtime
```

| Helper | What it does for the checker | What it does at runtime |
|--------|------------------------------|-------------------------|
| `Final` | flags later reassignment (mypy: `Cannot assign to final name "MAX"  [misc]`) | nothing; `Config.MAX = 11` still works |
| `ClassVar` | says "not an instance attribute" | nothing |
| `cast(T, v)` | pretends `v` is a `T` | returns `v` unchanged |
| `TYPE_CHECKING` | is `True` | is `False` |

`if TYPE_CHECKING:` is the classic way to import something *just for hints* without importing it for real, which avoids circular imports (Phase 3, Lesson 60).

---

## 10. Narrowing: the checker follows your `if`s

```python
def length(s: str | None) -> int:
    return len(s)            # ❌ mypy: Argument 1 to "len" has incompatible type "str | None"

def length(s: str | None) -> int:
    if s is None:
        return 0
    return len(s)            # ✅ here the checker knows s is a str
```

After `if s is None: return 0`, the checker **narrows** `s` from `str | None` to `str`. `if s:`, `isinstance(s, str)` and `is None` all narrow. Lesson 66 goes deeper.

---

## 11. A gradual adoption strategy

You do not have to annotate everything on day one. A practical order for a real project:

1. Annotate **function signatures** first (parameters and return types). That gives the best payoff.
2. Annotate public classes and module-level constants.
3. Run the checker in CI so new code stays clean.
4. Turn on stricter flags (`--strict`) gradually, module by module.

Local variables rarely need hints: the checker infers `x = 5` as `int` by itself.

---

## ✅ Takeaways

- Type hints are **labels**: `name: str`, `-> int`. They are stored in `__annotations__`.
- **Python never enforces them at runtime.** `add("x", "y")` runs fine even if the hints say `int`.
- A **type checker** (mypy, Pyright) reads the hints and finds mistakes without running the code.
- `x: int` alone creates no variable; it only records a hint.
- Use a string (or `from __future__ import annotations`) for hints that mention a class not yet defined.
- `Any` turns checking off for a value; `object` is the safe alternative.
- `Final`, `ClassVar`, `cast` and `TYPE_CHECKING` help the checker and do nothing at runtime.
- The checker narrows types after `is None`, `isinstance` and truthiness tests.
- Adopt hints gradually: signatures first.

---

## 🎯 Checkpoint 65

**Q1**

```python
def double(n: int) -> int:
    return n * 2

print(double("ab"))
```

**Q2**

```python
def f(a: int, b: str = "x") -> bool:
    return True

print(f.__annotations__)
```

**Q3**

```python
y: int
print(y)
```

**Q4**

```python
class P:
    name: str
    age: int = 3

print(hasattr(P, "name"), hasattr(P, "age"))
```

**Q5**

```python
from typing import cast
v = cast(int, "hello")
print(v, type(v).__name__)
```

**Q6 — explain in words:** If Python ignores type hints at runtime, why bother writing them?

**Q7 — explain in words:** Why can a function with *no* annotations hide bugs from the type checker?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
abab
```

The hint says `int`, but Python does not check. `"ab" * 2` is valid string repetition. A type checker would complain about the call.

**Q2**

```text
{'a': <class 'int'>, 'b': <class 'str'>, 'return': <class 'bool'>}
```

Defaults are not part of annotations.

**Q3**

```text
NameError: name 'y' is not defined
```

An annotation without a value creates no variable.

**Q4**

```text
False True
```

`name: str` was only annotated, so no class attribute exists. `age` has a value, so it does.

**Q5**

```text
hello str
```

`cast` does nothing at runtime. It only tells the checker to treat the value as `int`.

**Q6**

Hints document intent for humans, power editor autocomplete, and let a checker find whole classes of bugs (wrong argument types, forgetting `None`, wrong return types) **before** the code runs. Libraries like Pydantic, FastAPI and `dataclasses` also read them at runtime.

**Q7**

In default mode mypy treats unannotated functions as "untyped" and does not check their bodies, because it has no promises to compare against. Values flowing through them become effectively `Any`. Strict mode reports the missing annotations so you can close those gaps.

</details>

**Next: Lesson 66 — `Optional`, `Union` and `Literal`. Real values are often "this *or* that"; now we say so.**

---

# Lesson 66 — `Optional`, `Union`, `Literal`

A plain `int` hint says "always an int". Real data is messier:

- a user might *or might not* have a phone number
- an ID could arrive as an `int` or as a `str`
- a file mode must be exactly `"r"` or `"w"`, not any random string

Three tools cover those cases.

---

## 1. `Union` — one of several types

```python
from typing import Union

def parse_id(raw: Union[int, str]) -> int:
    return int(raw)
```

Since Python 3.10 there is a nicer spelling using `|`:

```python
def parse_id(raw: int | str) -> int:
    return int(raw)
```

They mean the same thing. In new code, prefer `int | str`.

```python
from typing import Union

print(Union[int, str] == (int | str))       # True
print(type(int | str))                      # <class 'types.UnionType'>
```

(Exactly how `Union[int, str]` prints varies slightly across Python versions; they compare equal.)

`|` unions even work at runtime in `isinstance`:

```python
print(isinstance(5, int | str))             # True
print(isinstance(None, int | str))          # False
```

---

## 2. `Optional` — "this, or `None`"

```python
from typing import Optional

def find_user(user_id: int) -> Optional[str]:
    users = {1: "John"}
    return users.get(user_id)
```

`Optional[str]` is just shorthand for `str | None`:

```python
from typing import Optional, Union

print(Optional[int] == Union[int, None] == (int | None))     # True
```

> ⚠️ **The name is misleading.** `Optional[int]` does **not** mean "this parameter is optional to pass". It means "the value may be `None`". A parameter becomes optional only when it has a default value.

```python
def f(x: Optional[int]):        # x MUST be passed, but it may be None
    ...

def g(x: int | None = None):    # x may be omitted AND may be None
    ...
```

Modern style: write `int | None` and skip `Optional` entirely. You will still see `Optional` in older code, so you must read it fluently.

---

## 3. The classic bug the checker finds: forgetting `None`

```python
def first_char(s: str | None) -> str:
    return s[0]                         # ❌
```

**mypy says:**

```text
error: Value of type "str | None" is not indexable  [index]
```

Because `s` might be `None`, and `None[0]` crashes. The fix is to **narrow** the value first:

```python
def first_char(s: str | None) -> str:
    if s is None:
        return ""
    return s[0]                         # ✅ checker knows s is str here
```

Another example, arithmetic with a possibly-`None` value:

```python
def total(a: int | None, b: int) -> int:
    return a + b
```

**mypy says:**

```text
error: Unsupported operand types for + ("None" and "int")  [operator]
note: Left operand is of type "int | None"
```

Python would crash only on the day `a` is `None`. The checker tells you now.

### The narrowing tools

```python
def demo(v: int | str | None) -> str:
    if v is None:                 # narrows: v is None here
        return "nothing"
    if isinstance(v, int):        # narrows: v is int here
        return f"int {v + 1}"
    return f"str {v.upper()}"     # only str is left
```

Truthiness also narrows (`if v:`), but be careful: `0` and `""` are falsy, so `if v:` is **not** the same as `if v is not None:`.

```text
v : int | str | None
   │
   ├─ is None? ──yes──► None
   │
   └─ isinstance int? ──yes──► int
                        │
                        └─no──► str
```

---

## 4. The "implicit Optional" trap

Older code often wrote:

```python
def k(x: str = None):       # ❌ says "str" but the default is None
    ...
```

**mypy says:**

```text
error: Incompatible default for parameter "x" (default has type "None", parameter has type "str")
note: PEP 484 prohibits implicit Optional. Accordingly, mypy has changed its default to no_implicit_optional=True
```

Write what you mean:

```python
def k(x: str | None = None):    # ✅
    ...
```

---

## 5. `Literal` — only these exact values

```python
from typing import Literal

def open_file(path: str, mode: Literal["r", "w"]) -> None:
    ...

open_file("a.txt", "r")      # ✅
open_file("a.txt", "x")      # ❌ for the checker
```

**mypy says:**

```text
error: Argument 2 to "open_file" has incompatible type "Literal['x']"; expected "Literal['r', 'w']"  [arg-type]
```

At runtime, `open_file("a.txt", "x")` still runs, because hints are not enforced. If you need runtime protection, check it yourself or use an `Enum` (Lesson 73).

You can read the allowed values:

```python
from typing import Literal, get_args

Mode = Literal["r", "w"]
print(get_args(Mode))        # ('r', 'w')
```

`Literal` accepts ints, strings, bools, `None` and enum members:

```python
Direction = Literal["N", "S", "E", "W"]
Level = Literal[1, 2, 3]
```

### `Literal` vs `Enum` vs plain `str`

| Need | Pick |
|------|------|
| Just a hint for tools, values are simple strings or numbers | `Literal["r", "w"]` |
| Real objects at runtime, validation, iteration, methods | `Enum` (Lesson 73) |
| Any text | `str` |

`Literal` shines in function signatures where the allowed set is small and fixed, like `mode`, `method="GET" | "POST"`, or `how="inner" | "left"`.

---

## 6. `None` in a union at runtime: be careful with `isinstance`

```python
x = None
print(isinstance(x, type(None)))      # True
print(isinstance(x, int | None))      # True  (3.10+)
```

On older Pythons, you wrote `isinstance(x, (int, type(None)))`. Using `X is None` is simplest and clearest.

---

## 7. Putting it together

```python
from typing import Literal

Status = Literal["active", "disabled"]

def describe(user_id: int | str, status: Status, phone: str | None = None) -> str:
    parts = [f"user={user_id}", f"status={status}"]
    if phone is not None:
        parts.append(f"phone={phone}")
    return ", ".join(parts)

print(describe(7, "active"))
print(describe("u-9", "disabled", "555-0100"))
```

Output:

```text
user=7, status=active
user=u-9, status=disabled, phone=555-0100
```

---

## ✅ Takeaways

- `A | B` (or `Union[A, B]`) means "one of these types". Prefer `|` on Python 3.10+.
- `Optional[T]` is exactly `T | None`. It means "may be `None`", **not** "may be omitted".
- A parameter becomes omittable only through a default value.
- The checker forces you to handle `None` before using the value (narrowing with `is None`, `isinstance`, truthiness).
- `def f(x: str = None)` is the old "implicit Optional" mistake; write `str | None = None`.
- `Literal["r", "w"]` limits a value to exact constants; `get_args` reads them.
- None of this is enforced at runtime; `Enum` or manual checks give runtime protection.

---

## 🎯 Checkpoint 66

**Q1**

```python
from typing import Optional, Union
print(Optional[int] == Union[int, None])
print(Optional[int] == (int | None))
```

**Q2**

```python
print(isinstance(5, int | str))
print(isinstance(2.5, int | str))
print(isinstance(None, int | None))
```

**Q3**

```python
def f(x: int | None = None):
    return x

print(f(), f(5))
```

**Q4**

```python
from typing import Literal

def mode(m: Literal["r", "w"]) -> str:
    return m

print(mode("x"))
```

(What does Python print? What would a type checker say?)

**Q5**

```python
from typing import Literal, get_args
Color = Literal["red", "green"]
print(get_args(Color))
```

**Q6 — explain in words:** Does `def f(x: Optional[int])` make `x` optional to pass? Why or why not?

**Q7 — explain in words:** What is wrong with this code, and how would you fix it?

```python
def shout(s: str | None) -> str:
    return s.upper()
```

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
True
True
```

All three spellings describe the same union.

**Q2**

```text
True
False
True
```

**Q3**

```text
None 5
```

**Q4**

Python prints `x`. Hints are not enforced.

A type checker reports: `Argument 1 to "mode" has incompatible type "Literal['x']"; expected "Literal['r', 'w']"`.

**Q5**

```text
('red', 'green')
```

**Q6**

No. `Optional[int]` means the value may be `None`. The parameter still has no default, so callers must pass something (possibly `None`). Optional-to-pass comes only from a default value.

**Q7**

`s` may be `None`, and `None.upper()` raises `AttributeError`. The checker flags it. Fix by narrowing first:

```python
def shout(s: str | None) -> str:
    if s is None:
        return ""
    return s.upper()
```

</details>

**Next: Lesson 67 — `list[str]` vs `List[str]`. Two spellings of the same idea; which one is modern and why both exist.**

---

# Lesson 67 — `list[str]` vs `List[str]`

You will meet both spellings in real code:

```python
from typing import List, Dict

def old_style(names: List[str]) -> Dict[str, int]: ...
def new_style(names: list[str]) -> dict[str, int]: ...
```

They mean the same thing to a type checker. This lesson explains **why two exist**, which to use, and what happens at runtime.

---

## 1. A little history

```text
Python 3.5 – 3.8   Built-in list/dict could NOT be subscripted:  list[int]  ✗
                   So the typing module provided stand-ins:      List[int]  ✓

Python 3.9+        Built-in collections accept subscripts:       list[int]  ✓
                   The typing.List etc. became "deprecated aliases"
```

So `typing.List` existed to work around a limitation that no longer exists.

**Rule of thumb for new code (3.9+):** use the built-in generics: `list[int]`, `dict[str, int]`, `set[str]`, `tuple[int, str]`, `type[Foo]`.

---

## 2. What do they look like at runtime?

```python
from typing import List

print(List[int])          # typing.List[int]
print(list[int])          # list[int]
print(List[int] == list[int])                      # False
```

Output:

```text
typing.List[int]
list[int]
False
```

They are **different objects** (so `==` is False), but both point at the same real class:

```python
from typing import List, get_origin, get_args

print(get_origin(List[int]))      # <class 'list'>
print(get_origin(list[int]))      # <class 'list'>
print(get_args(list[int]))        # (<class 'int'>,)
```

A type checker treats them identically. The difference is only in the runtime wrapper object.

---

## 3. `list[int]` is not a new type

```python
x = list[int]([1, 2])
print(x, type(x))              # [1, 2] <class 'list'>
```

Calling `list[int](...)` just builds an ordinary list. The `[int]` part is label data. Python does not check that the elements are ints.

⚠️ **You cannot use a parameterised generic in `isinstance`:**

```python
isinstance([1], list[int])
```

```text
TypeError: isinstance() argument 2 cannot be a parameterized generic
```

Use the plain class for runtime checks:

```python
isinstance([1], list)      # True
```

The `int` part exists only for tools. At runtime, a `list[int]` and a `list[str]` are the same kind of object.

---

## 4. The common generics, side by side

| Old (`typing`) | New (builtin, 3.9+) | Meaning |
|----------------|---------------------|---------|
| `List[int]` | `list[int]` | list of ints |
| `Dict[str, int]` | `dict[str, int]` | dict from str to int |
| `Set[str]` | `set[str]` | set of strs |
| `FrozenSet[int]` | `frozenset[int]` | frozenset |
| `Tuple[int, str]` | `tuple[int, str]` | fixed-length: an int then a str |
| `Tuple[int, ...]` | `tuple[int, ...]` | any length, all ints |
| `Type[Foo]` | `type[Foo]` | the class `Foo` itself (or a subclass) |
| `Callable[[int], str]` | `collections.abc.Callable[[int], str]` | function |
| `Iterable[int]` | `collections.abc.Iterable[int]` | anything iterable |

⚠️ **Tuples are special.** A tuple hint lists each position:

```python
point: tuple[float, float] = (1.0, 2.5)         # exactly two floats
row: tuple[int, str, bool] = (1, "a", True)     # exactly these three
nums: tuple[int, ...] = (1, 2, 3, 4)            # any number of ints
```

`tuple[int]` means a tuple with exactly **one** int, not "a tuple of ints". Use `tuple[int, ...]` for that.

---

## 5. Which collection type should a function *parameter* use?

This is a design question the checker cares about.

```python
def total(nums: list[int]) -> int:      # too strict
    return sum(nums)
```

This only accepts a real `list`. A tuple, a set or a generator would be rejected, even though `sum` works with all of them. Loosen the parameter to what you actually need:

```python
from collections.abc import Iterable, Sequence, Mapping

def total(nums: Iterable[int]) -> int:   # anything you can loop over once
    return sum(nums)

def middle(items: Sequence[str]) -> str: # needs indexing and len()
    return items[len(items) // 2]

def lookup(table: Mapping[str, int], key: str) -> int:   # read-only dict-like
    return table[key]
```

| Your function does | Parameter type |
|--------------------|----------------|
| only loops once | `Iterable[T]` |
| loops, indexes, uses `len()` | `Sequence[T]` |
| reads a dict-like | `Mapping[K, V]` |
| **modifies** the list/dict in place | `list[T]` / `dict[K, V]` |

The saying: **be liberal in what you accept, specific in what you return.** Parameters use the loosest abstract type that works; return types use the concrete type.

---

## 6. Containers are *invariant*: `list[int]` is not a `list[float]`

Here is a classic trap. Take a moment and predict whether the checker accepts this.

```python
def add_half(xs: list[float]) -> None:
    xs.append(0.5)

nums: list[int] = [1, 2, 3]
add_half(nums)
```

It does **not**. mypy reports an `arg-type` error: `list[int]` is not accepted where `list[float]` is expected.

Why? If it were allowed, `add_half` would put a `float` into what the caller believes is a list of ints, breaking the caller's promise. This property is called **invariance** for mutable containers.

The fix is to accept something read-only:

```python
from collections.abc import Sequence

def sum_half(xs: Sequence[float]) -> float:    # read-only: safe for list[int] too
    return sum(xs) / 2

sum_half([1, 2, 3])        # ✅
```

A read-only `Sequence[float]` accepts a `list[int]` because you cannot put anything wrong into it. (This is why `Sequence`, `Mapping` and `Iterable` are *covariant*.) Do not worry about the vocabulary; remember the practical rule: **use `Sequence` / `Iterable` / `Mapping` for parameters you only read.**

---

## 7. Using built-in generics on Python 3.8 or earlier

If you must support old versions, you can still write `list[int]` if every annotation is a string:

```python
from __future__ import annotations      # makes all annotations lazy strings

def f(xs: list[int]) -> dict[str, int]:     # fine for a checker even on 3.8
    ...
```

But Python 3.8 is long past end of life. In new work, target 3.10+ and write `list[int]`, `int | None`.

---

## 8. Deprecated aliases, still around

`typing.List`, `typing.Dict` and friends are **deprecated aliases** but there are no plans to make them stop working in the near future. Tools like `ruff` have a rule that rewrites them automatically (rule family `UP`). You do not need to rush to change old code, but write new code the new way.

---

## ✅ Takeaways

- `List[int]` (from `typing`) and `list[int]` (built-in, 3.9+) mean the same to a checker.
- Prefer `list[int]`, `dict[str, int]`, `set[str]`, `tuple[...]`, `type[...]` in new code.
- At runtime they are different wrapper objects (`List[int] != list[int]`) but share the origin `list`, and neither validates elements.
- You cannot `isinstance(x, list[int])`; use `isinstance(x, list)`.
- `tuple[int, str]` is positional; `tuple[int, ...]` is "any number of ints".
- For parameters you only read, prefer `Iterable`, `Sequence` or `Mapping` over `list` / `dict`.
- Mutable containers are invariant: `list[int]` is not accepted as `list[float]`.

---

## 🎯 Checkpoint 67

**Q1**

```python
from typing import List
print(List[int])
print(list[int])
print(List[int] == list[int])
```

**Q2**

```python
print(isinstance([1, 2], list))
print(isinstance([1, 2], list[int]))
```

**Q3**

```python
x = list[str]([1, 2, 3])
print(x)
```

**Q4**

```python
a: tuple[int, str] = (1, "x")
b: tuple[int, ...] = (1, 2, 3, 4)
print(len(a), len(b))
```

What is the difference between the two hints?

**Q5 — explain in words:** Why should `def total(nums: list[int])` often be `def total(nums: Iterable[int])`?

**Q6 — explain in words:** Why does the checker refuse to pass a `list[int]` to a parameter declared `list[float]`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
typing.List[int]
list[int]
False
```

**Q2**

```text
True
```

then `TypeError: isinstance() argument 2 cannot be a parameterized generic` on the second line.

**Q3**

```text
[1, 2, 3]
```

The `[str]` is only a label. Python does not check it, and does not convert the elements.

**Q4**

```text
2 4
```

`tuple[int, str]` is exactly two items in that order; `tuple[int, ...]` is any number of ints.

**Q5**

`sum` works with tuples, sets and generators, but `list[int]` rejects them. `Iterable[int]` states the real requirement, so callers can pass anything iterable.

**Q6**

The function could append a float to the list, which would break the caller's `list[int]`. Mutable containers are invariant. Accept a read-only `Sequence[float]` when you only read.

</details>

**Next: Lesson 68 — `TypeAlias`. Give long, repeated hints a short readable name.**

---

# Lesson 68 — `TypeAlias`

Type hints can get long and ugly:

```python
def process(
    rows: list[dict[str, int | float | str | None]],
) -> dict[str, list[tuple[int, float]]]:
    ...
```

Reading that signature is work. A **type alias** gives a complicated type a short, meaningful name, exactly like a variable for a repeated value.

---

## 1. The idea

```python
Row = dict[str, int | float | str | None]
Table = list[Row]

def process(rows: Table) -> dict[str, list[tuple[int, float]]]:
    ...
```

`Row` and `Table` are just names for those types. To a checker, `Table` and `list[dict[str, int | float | str | None]]` are the **same** type, interchangeable everywhere.

---

## 2. Three ways to write an alias

### Style A — a plain assignment (old, works everywhere)

```python
Point = tuple[float, float]
```

Fine, but it looks like an ordinary variable. Can a reader tell `Point` is a type and not a value? Not at a glance.

### Style B — explicit `TypeAlias` (3.10+)

```python
from typing import TypeAlias

Point: TypeAlias = tuple[float, float]
```

The annotation `: TypeAlias` says "this line defines a type name". This also helps checkers in tricky cases such as forward references:

```python
Json: TypeAlias = "dict[str, Json] | list[Json] | str | int | float | bool | None"
```

### Style C — the `type` statement (3.12+)

```python
type Point = tuple[float, float]
```

The modern syntax. It is lazily evaluated, so recursive and forward-referencing aliases just work:

```python
type Json = dict[str, Json] | list[Json] | str | int | float | bool | None
```

At runtime this creates a special object:

```python
type Point = tuple[float, float]
print(type(Point))          # <class 'typing.TypeAliasType'>
print(Point.__value__)      # tuple[float, float]
```

| Style | Needs Python | Good for |
|-------|--------------|----------|
| `Point = tuple[float, float]` | any (with 3.9+ generics) | quick, simple |
| `Point: TypeAlias = ...` | 3.10+ | clear intent, works with strings |
| `type Point = ...` | 3.12+ | new code, recursive aliases |

Pick the newest style your project's minimum Python allows.

---

## 3. An alias does not create a new type

```python
Point = tuple[float, float]

p: Point = (1.0, 2.0)
q: tuple[float, float] = p        # ✅ identical type, no conversion needed
```

If you want to treat two otherwise-identical things as **different** (say a `UserId` and an `OrderId`, both ints), a plain alias will not help. Use `NewType`.

---

## 4. `NewType` — a distinct type for the checker

```python
from typing import NewType

UserId = NewType("UserId", int)
OrderId = NewType("OrderId", int)

def load_user(uid: UserId) -> str:
    return f"user {uid}"

u = UserId(5)
o = OrderId(5)

load_user(u)          # ✅
load_user(o)          # ❌ checker: OrderId is not UserId
load_user(5)          # ❌ checker: int is not UserId
```

This prevents classic mix-ups, such as passing an order number where a user number is expected, with **zero** runtime cost:

```python
u = UserId(5)
print(u, type(u))               # 5 <class 'int'>
print(UserId.__supertype__)     # <class 'int'>
```

At runtime `UserId(5)` is just the plain `int` 5. `NewType` only exists for the checker.

| | Alias (`X = int`) | `NewType("X", int)` |
|---|---|---|
| Same type as `int` for the checker? | **Yes** | **No** (a subtype; plain `int` rejected) |
| Runtime effect | none | none (call returns the value) |
| Use for | shorter names | preventing mix-ups |

---

## 5. Generic aliases

An alias can have its own type parameters:

```python
from typing import TypeVar

T = TypeVar("T")
Pair = tuple[T, T]

p: Pair[int] = (1, 2)
q: Pair[str] = ("a", "b")
```

With the 3.12+ syntax it is cleaner:

```python
type Pair[T] = tuple[T, T]
type Tree[T] = T | list[Tree[T]]
```

(`TypeVar` and generics are the next-but-two topic. For now, just notice an alias can be reused for many types.)

---

## 6. Naming and placement habits

- Use **CapitalisedNames** for aliases (like classes): `Row`, `Json`, `UserId`.
- Put shared aliases in one module (`types.py`, `aliases.py`), and import them where needed.
- Don't alias something so simple that the name hides more than it reveals (`Number = int` is rarely worth it).
- Name by *meaning*: `Celsius = float` documents intent, even though the checker treats it as `float`. If you want the checker to distinguish them, use `NewType`.

---

## ✅ Takeaways

- A type alias is a short name for a long type; checkers treat the alias and the original as identical.
- Three spellings: plain assignment, `X: TypeAlias = ...` (3.10+), `type X = ...` (3.12+).
- The `type` statement is lazy, so recursive aliases like `Json` work naturally.
- `NewType("UserId", int)` makes a **distinct** type for the checker, with no runtime cost; the value stays a plain `int`.
- Aliases can be generic (`Pair[int]`).

---

## 🎯 Checkpoint 68

**Q1**

```python
from typing import NewType
UserId = NewType("UserId", int)
u = UserId(5)
print(u, type(u).__name__)
print(UserId.__supertype__)
```

**Q2**

```python
type Point = tuple[float, float]
print(type(Point).__name__)
print(Point.__value__)
```

**Q3**

```python
Row = dict[str, int]
r: Row = {"a": 1}
d: dict[str, int] = r
print(r is d)
```

**Q4 — explain in words:** What is the practical difference between `Meters = float` and `Meters = NewType("Meters", float)`?

**Q5 — explain in words:** Why is the `type` statement the best way to write a recursive `Json` alias?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
5 int
<class 'int'>
```

`NewType` returns the value unchanged; only the checker sees a new type.

**Q2**

```text
TypeAliasType
tuple[float, float]
```

**Q3**

```text
True
```

An alias is just a name. Nothing is converted or copied.

**Q4**

With the plain alias, the checker treats `Meters` and `float` as identical, so any float is accepted. With `NewType`, the checker requires you to create values with `Meters(...)`, rejecting a plain `float`, which prevents accidental unit mix-ups.

**Q5**

The `type` statement evaluates its right-hand side lazily, so `Json` can mention itself (`dict[str, Json] | list[Json] | ...`) without quoting or `NameError`.

</details>

**Next: Lesson 69 — `TypedDict`. A dict with a fixed set of keys, each with its own type: the right hint for JSON-shaped data.**

# Lesson 69 — `TypedDict`

JSON from an API, a config file, an SAP OData response: all of them become Python **dicts**. A plain `dict[str, Any]` hint says almost nothing:

```python
def show(movie: dict[str, Any]) -> str:
    return movie["title"].upper()        # is there a "title"? is it a str? who knows
```

What you really want to say is: *"a dict with exactly the keys `title` (a string) and `year` (an int)"*. That is a **`TypedDict`**.

---

## 1. Defining one

```python
from typing import TypedDict

class Movie(TypedDict):
    title: str
    year: int

m: Movie = {"title": "Dune", "year": 2021}
print(m["title"], m["year"])
```

Output:

```text
Dune 2021
```

It looks like a class, but you are describing the **shape of a dict**. You can also create one by calling it:

```python
m2 = Movie(title="Arrival", year=2016)
print(m2)                 # {'title': 'Arrival', 'year': 2016}
print(type(m2))           # <class 'dict'>
```

⚠️ **At runtime a TypedDict instance is a plain `dict`.** There is no `Movie` object.

---

## 2. What the checker catches

```python
class Movie(TypedDict):
    title: str
    year: int

a: Movie = {"title": "Dune"}                          # missing key
b: Movie = {"title": "Dune", "year": "2021"}          # wrong value type
c: Movie = {"title": "Dune", "year": 2021, "rating": 9}   # unknown key
print(a["rating"])                                    # reading an unknown key
```

**mypy says:**

```text
error: Missing key "year" for TypedDict "Movie"  [typeddict-item]
error: Incompatible types (expression has type "str", TypedDict item "year" has type "int")  [typeddict-item]
error: Extra key "rating" for TypedDict "Movie"  [typeddict-unknown-key]
error: TypedDict "Movie" has no key "rating"  [typeddict-item]
```

(The exact wording and the bracketed error codes vary between checker versions; the checker always flags the key.)

Also, the checker knows the type of each key when you read it:

```python
def decade(m: Movie) -> int:
    return m["year"] // 10 * 10      # m["year"] is known to be an int
```

---

## 3. Nothing is enforced at runtime

Take a moment and predict it.

```python
Movie(title="a", year="not an int")
```

Output: it works, returning `{'title': 'a', 'year': 'not an int'}`.

Python builds a dict and moves on. If you need runtime validation (for example for data from the outside world), reach for a library built for that, such as **Pydantic** (a great fit for your Agentic AI work), or write explicit checks.

And you cannot test against a TypedDict:

```python
isinstance({}, Movie)
```

```text
TypeError: TypedDict does not support instance and class checks
```

There is no class to check against, because the instance is just a dict.

---

## 4. Optional keys: `total=False` and `NotRequired`

By default **every** key is required. Two ways to make some optional.

### All optional: `total=False`

```python
class Options(TypedDict, total=False):
    color: str
    size: int

o: Options = {}                    # ✅ fine: nothing is required
o2: Options = {"color": "red"}     # ✅
```

### Mix required and optional: `Required` / `NotRequired` (3.11+)

```python
from typing import NotRequired

class User(TypedDict):
    id: int
    name: str
    email: NotRequired[str]        # may be missing

u: User = {"id": 1, "name": "John"}                   # ✅
u2: User = {"id": 1, "name": "John", "email": "j@x"}  # ✅
```

You can inspect this at runtime:

```python
print(User.__required_keys__)     # frozenset({'id', 'name'})  (order may vary)
print(User.__optional_keys__)     # frozenset({'email'})
print(Options.__total__)          # False
```

When a key is optional, it may be missing at runtime, so guard before reading it:

```python
def email_of(u: User) -> str:
    if "email" in u:
        return u["email"]          # ✅ the key is known to exist here
    return "(none)"

# or:  u.get("email", "(none)")
```

(Some checkers, such as Pyright, flag an unguarded `u["email"]`. mypy in its default settings stays quiet about it, but at runtime it would raise `KeyError` when the key is absent, so guard anyway.)

---

## 5. Nested TypedDicts and JSON-shaped data

```python
class Address(TypedDict):
    city: str
    zip: str

class Customer(TypedDict):
    id: int
    name: str
    address: Address
    tags: list[str]

c: Customer = {
    "id": 1, "name": "ACME",
    "address": {"city": "Chennai", "zip": "600001"},
    "tags": ["gold"],
}
print(c["address"]["city"].upper())      # checker knows every level
```

This is the natural hint for the output of `json.loads` (Lesson 82). `json.loads` itself returns `Any`; you assign the result to your TypedDict-typed variable to *tell* the checker what shape you expect. It is a promise, not a check.

---

## 6. Choosing between `TypedDict`, `dataclass`, and `NamedTuple`

| | `TypedDict` | `dataclass` (Lesson 72) | `NamedTuple` (Lesson 79) |
|---|---|---|---|
| At runtime is | a plain `dict` | a real class instance | a tuple |
| Access | `x["key"]` | `x.attr` | `x.attr` or `x[0]` |
| Methods/behaviour | none | yes | limited |
| JSON friendly | **yes** (it is already a dict) | needs `asdict` | needs `_asdict` |
| Validation | none | none (without `__post_init__`) | none |
| Best for | dict-shaped external data | your own domain objects | small immutable records |

Rule of thumb: **data that already is a dict → `TypedDict`; objects your program owns → `dataclass`.**

---

## ✅ Takeaways

- `TypedDict` describes a dict with a **fixed set of string keys**, each with its own type.
- At runtime it is an ordinary `dict`: no validation, `isinstance` is not allowed.
- The checker flags missing keys, wrong value types and unknown keys.
- All keys are required by default. `total=False` makes all optional; `NotRequired[...]` (3.11+) makes one optional.
- `__required_keys__`, `__optional_keys__` and `__total__` expose the structure.
- It fits JSON/API data. For your own objects with behaviour, use a `dataclass`.

---

## 🎯 Checkpoint 69

**Q1**

```python
from typing import TypedDict
class Movie(TypedDict):
    title: str
    year: int
m = Movie(title="a", year="oops")
print(m, type(m).__name__)
```

**Q2**

```python
from typing import TypedDict
class Movie(TypedDict):
    title: str
try:
    isinstance({}, Movie)
except TypeError as e:
    print(e)
```

**Q3**

```python
from typing import TypedDict, NotRequired
class User(TypedDict):
    id: int
    email: NotRequired[str]

print(sorted(User.__required_keys__), sorted(User.__optional_keys__))
```

**Q4**

```python
class Options(TypedDict, total=False):
    color: str

print(Options.__total__, Options.__required_keys__)
```

**Q5 — explain in words:** If a `TypedDict` is not enforced at runtime, what does it buy you?

**Q6 — explain in words:** When would you choose a `dataclass` over a `TypedDict`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{'title': 'a', 'year': 'oops'} dict
```

Python does not validate; the instance is a plain dict. A type checker would flag the call.

**Q2**

```text
TypedDict does not support instance and class checks
```

**Q3**

```text
['id'] ['email']
```

**Q4**

```text
False frozenset()
```

(With `total=False`, nothing is required.)

**Q5**

Checker support: typo'd keys, missing keys and wrong value types are flagged, and every `m["key"]` has a known type, giving autocomplete and safe code. It documents the expected shape of external data without converting it.

**Q6**

When you want a real object: methods, defaults, `__post_init__` validation, attribute access, immutability (`frozen=True`), ordering. `TypedDict` is only a label on a dict.

</details>

**Next: Lesson 70 — `Protocol`. Describing "anything that has these methods" without forcing a base class.**

---

# Lesson 70 — `Protocol`

In Phase 2 (Lessons 39–40) you met **duck typing**: *"If it walks like a duck and quacks like a duck, it's a duck."* A function does not care what class an object has, only that it has the methods it needs.

```python
def close_all(things):
    for t in things:
        t.close()          # works for ANY object with a close() method
```

That's flexible, but the hint is missing. What type is `things`? Not `list[File]`: sockets, database connections and your own classes also have `.close()`. A **`Protocol`** lets you describe the *shape* ("anything with a `close()` method") and have the checker verify it.

---

## 1. Defining a protocol

```python
from typing import Protocol

class Closeable(Protocol):
    def close(self) -> None: ...
```

The body `...` means "no implementation here; this is just a description".

Now any class with a matching `close` method **automatically** satisfies it. It never has to inherit from `Closeable`:

```python
class Resource:
    def close(self) -> None:
        print("closed Resource")

class Connection:
    def close(self) -> None:
        print("closed Connection")

def shutdown(item: Closeable) -> None:
    item.close()

shutdown(Resource())
shutdown(Connection())
```

Output:

```text
closed Resource
closed Connection
```

Neither class mentions `Closeable`, yet both are accepted by the checker. This is called **structural subtyping**: compatibility is decided by *structure* (what members exist), not by *ancestry* (what you inherit from).

```text
 NOMINAL typing (inheritance)            STRUCTURAL typing (Protocol)
 ────────────────────────────            ────────────────────────────
 class Dog(Animal): ...                  class Dog:                 ← no base class
     "I declare I am an Animal"              def speak(self): ...
 checker: is Dog a subclass of Animal?   checker: does Dog have speak()?
```

---

## 2. A mismatch is caught

```python
class Greeter(Protocol):
    def greet(self, name: str) -> str: ...

class Bad:
    def greet(self) -> str:         # wrong signature: missing the name parameter
        return "hi"

def use(g: Greeter) -> str:
    return g.greet("John")

use(Bad())
```

**mypy says** (shortened):

```text
error: Argument 1 to "use" has incompatible type "Bad"; expected "Greeter"  [arg-type]
note: Following member(s) of "Bad" have conflicts:
note:     Expected:
note:         def greet(self, name: str) -> str
note:     Got:
note:         def greet(self) -> str
```

The checker compares method names **and** signatures, and tells you exactly which member disagrees.

---

## 3. Protocol vs ABC (Phase 2, Lesson 40)

Same goal ("define an interface"), different mechanism:

| | `abc.ABC` | `typing.Protocol` |
|---|---|---|
| Must classes inherit from it? | **Yes** | **No** |
| Enforced when? | At **runtime**, on instantiation of a subclass missing abstract methods | By the **type checker** |
| Works with classes you cannot edit (third-party, built-ins)? | No (cannot add a base class) | **Yes** |
| Can hold shared code for subclasses? | Yes | Possible, but not the main purpose |
| Pick it when | you own the hierarchy and want runtime enforcement | you want flexible, duck-typed interfaces |

Quick feel: **ABC = membership club** (you must sign up). **Protocol = dress code** (meet the requirements and you're in).

---

## 4. Protocols are not enforced at runtime (and can't be instantiated)

```python
class Greeter(Protocol):
    def greet(self) -> str: ...

Greeter()
```

```text
TypeError: Protocols cannot be instantiated
```

And by default you can't use `isinstance`:

```python
class Closeable(Protocol):
    def close(self) -> None: ...

class R:
    def close(self) -> None: ...

isinstance(R(), Closeable)
```

```text
TypeError: Instance and class checks can only be used with @runtime_checkable protocols
```

### `@runtime_checkable`

```python
from typing import runtime_checkable

@runtime_checkable
class Closeable(Protocol):
    def close(self) -> None: ...

print(isinstance(R(), Closeable))     # True
print(isinstance(5, Closeable))       # False
```

⚠️ Runtime checks look **only for the method's presence**, not its signature. `isinstance` says True for any object having an attribute named `close`, even one with the wrong parameters. So a runtime protocol check is a rough "does it have these names" test, not a full type check.

And one more limit: with protocols that include **data attributes** (not only methods), `issubclass` is not allowed:

```python
@runtime_checkable
class Named(Protocol):
    name: str

issubclass(object, Named)
```

```text
TypeError: Protocols with non-method members don't support issubclass(). Non-method members: 'name'.
```

---

## 5. Protocols with attributes and properties

```python
class HasName(Protocol):
    name: str

class User:
    def __init__(self, name: str) -> None:
        self.name = name

def hello(x: HasName) -> str:
    return f"hello {x.name}"

print(hello(User("John")))        # hello John
```

If you want to promise only read access, use a read-only property in the protocol:

```python
class HasName(Protocol):
    @property
    def name(self) -> str: ...
```

Now classes with a plain `name` attribute, a property, or a frozen dataclass field all satisfy it.

---

## 6. Where you've already been using protocols

Python's own library is full of them (called "ABCs" in `collections.abc`, but conceptually protocols):

| Name | Required methods | Examples |
|------|------------------|----------|
| `Iterable` | `__iter__` | list, dict, str, generators |
| `Iterator` | `__next__` (and `__iter__`) | file objects, generators |
| `Sized` | `__len__` | list, str, dict |
| `Hashable` | `__hash__` | str, int, tuples of hashables |
| `SupportsInt` | `__int__` | int, float |

`typing.SupportsInt`, `SupportsFloat`, `SupportsAbs` and friends are real `Protocol`s you can use directly.

---

## 7. A realistic example: pluggable storage

```python
from typing import Protocol

class Storage(Protocol):
    def save(self, key: str, data: bytes) -> None: ...
    def load(self, key: str) -> bytes: ...

class MemoryStorage:
    def __init__(self) -> None:
        self._d: dict[str, bytes] = {}
    def save(self, key: str, data: bytes) -> None:
        self._d[key] = data
    def load(self, key: str) -> bytes:
        return self._d[key]

def backup(store: Storage, key: str, payload: str) -> None:
    store.save(key, payload.encode())

s = MemoryStorage()
backup(s, "k1", "hello")
print(s.load("k1"))        # b'hello'
```

Tomorrow you can write `DiskStorage` or `S3Storage` with the same two methods. `backup` needs no change, and your tests can pass in a tiny fake. This is exactly the shape of clean, swappable design you need when building an agent framework with interchangeable tools or model clients.

---

## ✅ Takeaways

- A `Protocol` describes required methods/attributes. Any class that has them satisfies it, **without inheriting**: structural subtyping.
- The type checker compares names **and** signatures and explains mismatches.
- Protocols can't be instantiated. `isinstance` needs `@runtime_checkable`, and then checks only that the names exist.
- `issubclass` fails on protocols with data members.
- Use `Protocol` for flexible interfaces and third-party classes. Use `ABC` when you want runtime enforcement of a hierarchy you own.
- Python's `Iterable`, `Sized`, `Hashable`... are protocol-like ideas you've used all along.

---

## 🎯 Checkpoint 70

**Q1**

```python
from typing import Protocol
class Greeter(Protocol):
    def greet(self) -> str: ...

try:
    Greeter()
except TypeError as e:
    print(e)
```

**Q2**

```python
from typing import Protocol
class Closeable(Protocol):
    def close(self) -> None: ...

class R:
    def close(self) -> None: ...

try:
    print(isinstance(R(), Closeable))
except TypeError as e:
    print("error")
```

**Q3**

```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class Closeable(Protocol):
    def close(self) -> None: ...

class Weird:
    def close(self, a, b, c):
        return "x"

print(isinstance(Weird(), Closeable))
print(isinstance(5, Closeable))
```

**Q4 — explain in words:** What does "structural subtyping" mean? How is it different from normal inheritance?

**Q5 — explain in words:** You want to accept both a real file and your own `FakeFile` class in a function. Why is a Protocol a better fit than inheriting both from a base class?

**Q6 — explain in words:** Does `@runtime_checkable` make `isinstance` fully validate a protocol? What is checked?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
Protocols cannot be instantiated
```

**Q2**

```text
error
```

Without `@runtime_checkable`, `isinstance` with a protocol raises `TypeError`.

**Q3**

```text
True
False
```

Only the presence of a `close` attribute is tested. The wrong signature is not noticed at runtime. The checker would catch it statically.

**Q4**

An object is compatible with a type because of its **structure** (it has the needed methods/attributes with compatible signatures), not because it declared a relationship by inheriting. Normal inheritance ("nominal" typing) requires an explicit parent class.

**Q5**

A real file belongs to the standard library; you can't make it inherit from your base class. A Protocol describes just what the function needs (say `read()` and `close()`), and both the real file and `FakeFile` match automatically.

**Q6**

No. It enables `isinstance` and checks only that the required names exist on the object. It does not compare signatures or types.

</details>

**Next: Lesson 71 — Generics. Functions and classes that work with *any* type while still telling the checker which one.**

---

# Lesson 71 — Generics

Look at this function:

```python
def first(items):
    return items[0]
```

It works for a list of ints, a list of strings, anything. What's its type hint? If you write `list[int] -> int`, you've limited it. If you write `list[Any] -> Any`, you've thrown away information: the checker no longer knows that `first([1, 2])` is an `int`.

What we want to express: *"it takes a list of **some type T**, and returns a **T**, the same T."* That's a **generic** function, and `T` is a **type variable**.

---

## 1. A type variable

```python
from typing import TypeVar

T = TypeVar("T")

def first(items: list[T]) -> T:
    return items[0]
```

`T` stands for "whichever type the caller ends up using". The checker infers it at each call:

```python
a = first([1, 2, 3])          # T = int  → a is int
b = first(["x", "y"])         # T = str  → b is str
```

You can ask mypy what it figured out with `reveal_type`:

```python
reveal_type(first([1, 2, 3]))      # mypy: Revealed type is "int"
```

(`reveal_type` is understood by checkers only; at runtime on 3.11+ it exists in `typing` and just prints the type and returns the value.)

The key point is that **the same `T` appears twice**, and that links the input and output types:

```text
 first(items: list[T]) -> T
               ▲          ▲
               └─ same T ─┘      list of ints in → int out
                                 list of strs in → str out
```

### Runtime view

```python
from typing import TypeVar
T = TypeVar("T")
print(T)               # ~T
```

A `TypeVar` is a real object, but it only matters to checkers.

---

## 2. A sad example without it

```python
def first_any(items: list) -> object: ...
x = first_any([1, 2, 3])
x + 1          # ❌ checker: object doesn't support +
```

With `T`, `first([1, 2, 3]) + 1` is fine because the result is known to be an `int`.

---

## 3. More than one type variable

```python
K = TypeVar("K")
V = TypeVar("V")

def invert(d: dict[K, V]) -> dict[V, K]:
    return {v: k for k, v in d.items()}

inv = invert({"a": 1, "b": 2})        # dict[int, str]
```

---

## 4. Bounded and constrained type variables

Sometimes "any type" is too loose. You need `<` to work, or `+`.

### `bound=` — T must be this type or a subtype

```python
from typing import TypeVar
from collections.abc import Hashable

H = TypeVar("H", bound=Hashable)

def count(items: list[H]) -> dict[H, int]:
    result: dict[H, int] = {}
    for i in items:
        result[i] = result.get(i, 0) + 1
    return result
```

### Constrained — T must be exactly one of these

```python
Num = TypeVar("Num", int, float)

def double(x: Num) -> Num:
    return x * 2

double(3)        # int  → int
double(2.5)      # float → float
double("ab")     # ❌ checker: str is not one of int, float
```

---

## 5. Generic classes: `Generic[T]`

A container that works for any type:

```python
from typing import Generic, TypeVar

T = TypeVar("T")

class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()

s = Stack[int]()
s.push(1)
s.push(2)
print(s.pop())          # 2
```

The checker enforces the element type for *this* stack:

```python
s.push("x")
```

**mypy says:**

```text
error: Argument 1 to "push" of "Stack" has incompatible type "str"; expected "int"  [arg-type]
```

At runtime, though, `Stack[int]()` is just a `Stack`; the `[int]` is erased:

```python
s = Stack[int]()
print(type(s).__name__)          # Stack
s.push("x")                      # runs fine; nothing checks at runtime
print(Stack.__orig_bases__)      # (typing.Generic[~T],)
```

Same theme as the whole phase: hints guide tools; Python itself stays flexible.

You can also let the checker infer the type from the constructor:

```python
class Box(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value = value

b1 = Box(3)         # Box[int]
b2 = Box("x")       # Box[str]   (mypy reveals: m2.Box[str])
```

---

## 6. The new syntax: PEP 695 (Python 3.12+)

You don't need to import `TypeVar` or inherit from `Generic`. Put the type parameter in square brackets:

```python
class Box[V]:
    def __init__(self, value: V) -> None:
        self.value = value

def first[K](items: list[K]) -> K | None:
    return items[0] if items else None

type Tree[T] = T | list[Tree[T]]

print(Box.__type_params__)         # (V,)
```

Bounds and constraints use `:` :

```python
def longest[S: str](a: S, b: S) -> S:       # S must be a str (or subtype)
    return a if len(a) >= len(b) else b

def add[N: (int, float)](a: N, b: N) -> N:  # N is exactly int or float
    return a + b
```

The new syntax is cleaner and scopes `T` to the function/class, so there are no module-level `T = TypeVar("T")` lines. If your minimum Python is below 3.12, use the older `TypeVar` style.

---

## 7. Generic functions that take functions: `Callable`

```python
from collections.abc import Callable

def apply[A, B](f: Callable[[A], B], x: A) -> B:
    return f(x)

n = apply(len, "hello")          # A = str, B = int  → n is int
```

If the types don't line up, the checker explains:

```python
apply(len, 1)
```

**mypy says** (shortened):

```text
error: Argument 1 to "apply" has incompatible type "Callable[[Sized], int]"; expected "Callable[[int], int]"  [arg-type]
```

(The exact way the types are described varies between versions of mypy.)

---

## 8. Generators and iterators have hints too

```python
from collections.abc import Iterator, Generator

def count_to(n: int) -> Iterator[int]:
    for i in range(n):
        yield i

def echo() -> Generator[int, str, None]:      # yields int, receives str via .send(), returns None
    received = yield 1
    ...
```

Most of the time `Iterator[int]` (or `Iterable[int]`) is all you need. Return type `Iterator[int]` for a function that uses `yield`. If you yield the wrong type, the checker complains: `Incompatible types in "yield" (actual type "str", expected type "int")`.

---

## 9. When do I actually need generics?

- You write **reusable containers or helpers** (Stack, Cache, Result, Repository).
- You write functions where the **output type depends on the input type** (`first`, `invert`, `apply`).
- You write decorators that must **preserve the wrapped function's signature** (this uses `ParamSpec`, a more advanced cousin of `TypeVar`; just know it exists).

If a plain `int | str` or a `Protocol` describes the need, you don't need a generic.

---

## ✅ Takeaways

- A **type variable** `T` links types: "the same type in as out". Without it, you'd be forced to use `Any` and lose information.
- `TypeVar("T")` is the classic way; `def f[T](...)` / `class C[T]` is the 3.12+ way.
- `bound=` (or `[S: str]`) says "T must be this or a subtype"; listing types says "exactly one of these".
- `Generic[T]` (or `class Box[T]`) makes a generic class; `Stack[int]()` is erased at runtime.
- The checker enforces `T` consistently; Python ignores it.
- `Callable[[A], B]` lets generic functions accept functions.
- Use `Iterator[T]` as the return hint for generator functions.

---

## 🎯 Checkpoint 71

**Q1**

```python
from typing import TypeVar
T = TypeVar("T")
print(T)
```

**Q2**

```python
from typing import Generic, TypeVar
T = TypeVar("T")

class Stack(Generic[T]):
    def __init__(self):
        self.items = []
    def push(self, x: T):
        self.items.append(x)

s = Stack[int]()
s.push("text")
print(s.items, type(s).__name__)
```

**Q3**

```python
class Box[V]:
    def __init__(self, value: V):
        self.value = value

print(Box.__type_params__)
print(Box("x").value)
```

**Q4**

```python
def first[K](items: list[K]) -> K | None:
    return items[0] if items else None

print(first([3, 4]), first([]))
```

**Q5 — explain in words:** Why is `def first(items: list[T]) -> T` better than `def first(items: list[Any]) -> Any`?

**Q6 — explain in words:** What is the difference between `TypeVar("N", int, float)` and `TypeVar("N", bound=float)`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
~T
```

**Q2**

```text
['text'] Stack
```

Runs without complaint; the `[int]` is erased. A type checker would flag `s.push("text")`.

**Q3**

```text
(V,)
x
```

**Q4**

```text
3 None
```

**Q5**

With `T`, the checker knows the returned item has the same type as the list's elements (`first([1, 2])` is an `int`). With `Any`, that link is lost and the result is effectively unchecked.

**Q6**

`TypeVar("N", int, float)` is **constrained**: N is exactly `int` or exactly `float` (a subclass of int is treated as `int`). `bound=float` says N can be `float` or **any subtype** of it (and keeps that precise subtype).

</details>

**Next: Lesson 72 — `dataclass`. Stop hand-writing `__init__`, `__repr__` and `__eq__`; let Python generate them from your annotations.**

# Lesson 72 — `dataclass`

Here's a class you have written many times: a plain bundle of data.

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point(x={self.x!r}, y={self.y!r})"

    def __eq__(self, other):
        if other.__class__ is not self.__class__:
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)
```

Three methods of pure boilerplate for two fields. Add a third field and you must edit all three methods, and forget one and you get a silent bug.

A **dataclass** writes that boilerplate for you, from the type annotations you already learned in Lessons 65–71.

---

## 1. The basics

```python
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

p = Point(1, 2)
print(p)                 # Point(x=1, y=2)
print(p.x, p.y)          # 1 2
print(p == Point(1, 2))  # True
```

`@dataclass` is a **decorator** (Phase 3, Lesson 43). It reads the class's annotations (`x: int`, `y: int`) and generates:

| Method | What it does |
|--------|--------------|
| `__init__(self, x, y)` | stores the arguments as attributes |
| `__repr__` | `Point(x=1, y=2)` |
| `__eq__` | compares **field by field** |

```text
 You write:                       Python generates:
 ─────────────────────            ─────────────────────────────────
 @dataclass                       __init__(self, x, y)
 class Point:                     __repr__  → "Point(x=1, y=2)"
     x: int                       __eq__    → compare (x, y) tuples
     y: int
```

Note the annotations are doing **real work** now, not only labelling: the *names* decide the fields. The *types* are still not enforced:

```python
print(Point("x", None))      # Point(x='x', y=None)   ← accepted; no runtime check
```

---

## 2. Equality, and why a plain dataclass is unhashable

```python
a = Point(1, 2)
b = Point(1, 2)
print(a == b)                # True  (same field values)
print(a is b)                # False (two different objects)
print(a == (1, 2))           # False (a Point is not a tuple)
```

Now try to use it as a dict key or in a set:

```python
print(hash(a))
```

```text
TypeError: unhashable type: 'Point'
```

Why? Python's rule (Phase 2): when you define `__eq__` and not `__hash__`, `__hash__` becomes `None`. A mutable object whose equality depends on its contents shouldn't be hashable, because changing a field would change its hash while it sits inside a set. The dataclass follows that rule. If you need hashability, see `frozen=True` in section 6.

---

## 3. Defaults and `field()`

```python
@dataclass
class User:
    name: str
    active: bool = True
    role: str = "viewer"

print(User("John"))
print(User("Asha", role="admin"))
```

Output:

```text
User(name='John', active=True, role='viewer')
User(name='Asha', active=True, role='admin')
```

⚠️ **Fields with defaults must come after fields without.**

```python
@dataclass
class Bad:
    a: int = 1
    b: int          # ❌
```

```text
TypeError: non-default argument 'b' follows default argument 'a'
```

This is the same rule as ordinary function parameters.

### The mutable-default trap

Remember the notorious `def f(x=[])` bug from Phase 1? The dataclass refuses to let you walk into it:

```python
@dataclass
class Cart:
    items: list = []
```

```text
ValueError: mutable default <class 'list'> for field items is not allowed: use default_factory
```

Use `field(default_factory=...)`, which calls a function to build a **fresh** list for every instance:

```python
from dataclasses import dataclass, field

@dataclass
class Cart:
    items: list[str] = field(default_factory=list)

a = Cart()
b = Cart()
a.items.append("pen")
print(a.items, b.items)      # ['pen'] []   ← separate lists
```

### `field()` options worth knowing

```python
@dataclass
class Account:
    id: int
    owner: str
    password: str = field(repr=False)                    # hide from repr (secrets!)
    created: float = field(default=0.0, compare=False)   # ignore in ==
    cache: dict = field(default_factory=dict, init=False)  # not an __init__ parameter
```

| Option | Effect |
|--------|--------|
| `default=` / `default_factory=` | the default value / a function building one |
| `repr=False` | leave out of `__repr__` |
| `compare=False` | leave out of `==` (and ordering) |
| `init=False` | not an `__init__` argument (set it yourself) |
| `kw_only=True` | this field is keyword-only (3.10+) |

---

## 4. Ordering

By default dataclasses support `==` but not `<`. Add `order=True`:

```python
@dataclass(order=True)
class Version:
    major: int
    minor: int

print(Version(1, 2) < Version(1, 10))          # True
print(sorted([Version(2, 0), Version(1, 5), Version(1, 2)]))
```

Output:

```text
True
[Version(major=1, minor=2), Version(major=1, minor=5), Version(major=2, minor=0)]
```

Comparison goes field by field, in the order the fields are declared, like comparing tuples.

---

## 5. `__post_init__`: validation and computed fields

The generated `__init__` stores the values and then calls `self.__post_init__()` if you defined it.

```python
@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)

    def __post_init__(self):
        if self.width <= 0 or self.height <= 0:
            raise ValueError("sides must be positive")
        self.area = self.width * self.height

print(Rectangle(3, 4))          # Rectangle(width=3, height=4, area=12)

try:
    Rectangle(-1, 5)
except ValueError as e:
    print(e)                    # sides must be positive
```

This is where you add the **runtime checks** that annotations don't give you.

### `InitVar` — a value for `__init__` that is not stored

```python
from dataclasses import dataclass, InitVar

@dataclass
class Login:
    user: str
    password: InitVar[str]            # accepted by __init__, NOT a field
    hashed: str = ""

    def __post_init__(self, password):
        self.hashed = "hash:" + password[::-1]

print(Login("john", "secret"))        # Login(user='john', hashed='hash:terces')
```

(Real code would use a proper hashing library; this just shows how `InitVar` flows into `__post_init__`.)

---

## 6. `frozen=True`: immutable (and hashable)

```python
@dataclass(frozen=True)
class Coord:
    lat: float
    lon: float

c = Coord(1.0, 2.0)
c.lat = 5.0
```

```text
dataclasses.FrozenInstanceError: cannot assign to field 'lat'
```

A frozen dataclass is also **hashable**, so it works in sets and as a dict key:

```python
seen = {Coord(1.0, 2.0), Coord(1.0, 2.0)}
print(len(seen))           # 1
```

| Settings | `__eq__` | `__hash__` |
|----------|----------|-----------|
| default | field-based | **None** (unhashable) |
| `frozen=True` | field-based | field-based |
| `unsafe_hash=True` | field-based | field-based (even though mutable — you accept the risk) |

Prefer `frozen=True` for value objects (coordinates, money, IDs, config). Immutability prevents a whole class of bugs.

---

## 7. `slots=True` and `kw_only=True` (3.10+)

```python
@dataclass(slots=True)
class P:
    x: int
    y: int

p = P(1, 2)
print(hasattr(p, "__dict__"))     # False — no per-instance dict, less memory
p.z = 3                           # AttributeError: 'P' object has no attribute 'z' and no __dict__ ...
```

`slots=True` saves memory and blocks accidental new attributes. (Phase 2 covered `__slots__`.)

```python
@dataclass(kw_only=True)
class Job:
    name: str
    retries: int = 3

Job(name="sync")          # ✅
Job("sync")               # ❌ TypeError: Job.__init__() takes 1 positional argument but 2 were given
```

`kw_only=True` forces callers to name every argument. That's clearer for classes with many fields, and it also removes the "defaults must come last" restriction, since keyword arguments have no order. You can also mark just some fields with `field(kw_only=True)`, or use a `KW_ONLY` marker:

```python
from dataclasses import dataclass, KW_ONLY

@dataclass
class Conn:
    host: str
    _: KW_ONLY
    port: int = 5432
    ssl: bool = True

Conn("db", port=5433)
```

Everything after `_: KW_ONLY` is keyword-only.

---

## 8. Helper functions

```python
from dataclasses import dataclass, asdict, astuple, replace, fields, is_dataclass

@dataclass
class Item:
    name: str
    qty: int

@dataclass
class Order:
    id: int
    items: list[Item]

o = Order(1, [Item("pen", 2), Item("ink", 1)])

print(asdict(o))
print(astuple(Item("pen", 2)))
print(replace(o.items[0], qty=10))
print([f.name for f in fields(o)])
print(is_dataclass(o), is_dataclass(Order))
```

Output:

```text
{'id': 1, 'items': [{'name': 'pen', 'qty': 2}, {'name': 'ink', 'qty': 1}]}
('pen', 2)
Item(name='pen', qty=10)
['id', 'items']
True True
```

| Function | Purpose |
|----------|---------|
| `asdict(obj)` | convert to a dict, **recursively** (handy for `json.dumps`, Lesson 82) |
| `astuple(obj)` | convert to a tuple, recursively |
| `replace(obj, **changes)` | make a **copy** with some fields changed (the way to "edit" a frozen instance) |
| `fields(obj)` | tuple of `Field` objects (name, type, default...) |
| `is_dataclass(x)` | is it a dataclass (class or instance)? |

---

## 9. Inheritance

Fields from base classes come first, then the subclass's fields.

```python
@dataclass
class Animal:
    name: str

@dataclass
class Dog(Animal):
    breed: str = "mixed"

print(Dog("Rex"))              # Dog(name='Rex', breed='mixed')
print([f.name for f in fields(Dog)])      # ['name', 'breed']
```

⚠️ Defaults and inheritance collide: if the base class has a field **with** a default and the subclass adds one **without**, you get the "non-default follows default" error. `kw_only=True` is the escape hatch.

---

## 10. Dataclasses and `match` / `ClassVar`

Dataclasses generate `__match_args__`, so they work in positional `match` patterns (Lesson 74):

```python
print(Point.__match_args__)       # ('x', 'y')
```

A `ClassVar` annotation is **not** a field:

```python
from typing import ClassVar

@dataclass
class Counter:
    total: ClassVar[int] = 0     # shared by the class, not in __init__ / __repr__
    n: int = 0
```

---

## 11. Dataclass vs the alternatives

| You need | Use |
|----------|-----|
| a mutable record, defaults, validation, methods | `@dataclass` |
| an immutable value object | `@dataclass(frozen=True)` |
| a tiny, immutable, tuple-like record | `NamedTuple` (Lesson 79) |
| data that is already a dict | `TypedDict` (Lesson 69) |
| runtime validation / parsing of untrusted input | Pydantic (third party), or `__post_init__` checks |

---

## ✅ Takeaways

- `@dataclass` reads annotations and generates `__init__`, `__repr__`, and `__eq__`.
- Types are **not** enforced; add checks in `__post_init__` if you need them.
- Default `__hash__` is `None`; `frozen=True` gives immutability **and** hashing.
- Mutable defaults must use `field(default_factory=...)`.
- Fields with defaults must come after fields without (or use `kw_only=True`).
- `order=True` adds `<`, `>`, etc.; `slots=True` saves memory; `kw_only=True` forces named arguments.
- `asdict`, `astuple`, `replace`, `fields`, `is_dataclass` are the helpers.
- `ClassVar` annotations are excluded from fields; `InitVar` is `__init__`-only.

---

## 🎯 Checkpoint 72

**Q1**

```python
from dataclasses import dataclass

@dataclass
class P:
    x: int
    y: int = 0

print(P(1))
print(P(1) == P(1, 0))
print(P(1) == (1, 0))
```

**Q2**

```python
@dataclass
class P:
    x: int

try:
    hash(P(1))
except TypeError as e:
    print(e)
```

**Q3**

```python
@dataclass(frozen=True)
class P:
    x: int

p = P(1)
try:
    p.x = 5
except Exception as e:
    print(type(e).__name__)
print({P(1), P(1)})
```

**Q4**

```python
from dataclasses import dataclass, field

@dataclass
class C:
    items: list = field(default_factory=list)

a, b = C(), C()
a.items.append(1)
print(a.items, b.items)
```

**Q5**

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class P:
    x: int
    y: int

p = P(1, 2)
q = replace(p, y=9)
print(p, q)
```

**Q6**

```python
from dataclasses import dataclass, field

@dataclass
class R:
    w: int
    h: int
    area: int = field(init=False)

    def __post_init__(self):
        self.area = self.w * self.h

print(R(3, 4))
```

**Q7 — explain in words:** Why does a plain `@dataclass` refuse `items: list = []`?

**Q8 — explain in words:** What do the type annotations do in a dataclass, and what do they *not* do?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
P(x=1, y=0)
True
False
```

**Q2**

```text
unhashable type: 'P'
```

**Q3**

```text
FrozenInstanceError
{P(x=1)}
```

Two equal frozen instances collapse into one set element.

**Q4**

```text
[1] []
```

**Q5**

```text
P(x=1, y=2) P(x=1, y=9)
```

`replace` builds a new object; the original is unchanged.

**Q6**

```text
R(w=3, h=4, area=12)
```

**Q7**

A single list object would be shared by every instance (the classic mutable-default bug). The dataclass raises `ValueError: mutable default <class 'list'> for field items is not allowed: use default_factory`. `field(default_factory=list)` builds a fresh list per instance.

**Q8**

The annotations decide **which names are fields** (and their order), and the type information is available to tools. They do **not** make Python validate or convert values at runtime; `P("a", None)` is accepted. Use `__post_init__` or a validation library for that.

</details>

**Next: Lesson 73 — `Enum`. A fixed set of named constants, done properly.**

---

# Lesson 73 — `Enum`

Imagine an order status stored as a string:

```python
status = "shipped"
if status == "shiped":          # typo — silently False
    ...
```

Plain strings and numbers as "magic constants" break easily: typos, invalid values, no list of valid options. An **`Enum`** defines a fixed set of named values.

---

## 1. The basics

```python
from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3

print(Color.RED)             # Color.RED
print(repr(Color.RED))       # <Color.RED: 1>
print(Color.RED.name)        # RED
print(Color.RED.value)       # 1
print(type(Color.RED))       # <enum 'Color'>
```

Each line inside the class creates a **member**: an object with a `name` ("RED") and a `value` (1).

Looking members up:

```python
print(Color(2))              # Color.GREEN   ← by value
print(Color["BLUE"])         # Color.BLUE    ← by name
```

Bad lookups fail loudly, which is the whole point:

```python
Color(9)
```

```text
ValueError: 9 is not a valid Color
```

```python
Color["PINK"]
```

```text
KeyError: 'PINK'
```

---

## 2. Members are singletons; compare with `is` or `==`

```python
a = Color.RED
b = Color(1)
print(a is b)                # True — there is exactly one RED object
print(a == b)                # True
print(Color.RED == 1)        # False — a member is NOT its value
```

⚠️ **A plain `Enum` member is not equal to its raw value.** `Color.RED == 1` is False. (If you need that, `IntEnum` and `StrEnum` below.)

Ordering with `<` is also not available:

```python
Color.RED < Color.GREEN
```

```text
TypeError: '<' not supported between instances of 'Color' and 'Color'
```

---

## 3. Iterating and membership

```python
for c in Color:
    print(c.name, c.value)
```

Output:

```text
RED 1
GREEN 2
BLUE 3
```

```python
print(list(Color))                 # [<Color.RED: 1>, <Color.GREEN: 2>, <Color.BLUE: 3>]
print(len(Color))                  # 3
print(Color.RED in Color)          # True
print(Color.__members__.keys())    # dict_keys(['RED', 'GREEN', 'BLUE'])
```

Members appear in definition order.

---

## 4. Members can't be changed or duplicated

```python
Color.RED = 5
```

```text
AttributeError: cannot reassign member 'RED'
```

Duplicate names are errors too:

```python
class Bad(Enum):
    A = 1
    A = 2
```

```text
TypeError: 'A' already defined as 1
```

### Aliases: duplicate values

Two names with the **same value** are allowed; the second is an *alias* of the first:

```python
class Alias(Enum):
    A = 1
    B = 1          # alias of A

print(Alias.B)                 # Alias.A
print(Alias.B is Alias.A)      # True
print(list(Alias))             # [<Alias.A: 1>]  ← aliases are skipped when iterating
print(list(Alias.__members__)) # ['A', 'B']      ← but they show up here
```

If aliases would be a mistake in your enum, forbid them with `@unique`:

```python
from enum import Enum, unique

@unique
class U2(Enum):
    A = 1
    B = 1
```

```text
ValueError: duplicate values found in <enum 'U2'>: B -> A
```

---

## 5. `auto()`: let Python pick the values

```python
from enum import Enum, auto

class Level(Enum):
    LOW = auto()
    MEDIUM = auto()
    HIGH = auto()

print([m.value for m in Level])      # [1, 2, 3]
```

Use `auto()` when you don't care about the actual values.

---

## 6. `IntEnum` and `StrEnum` — members that *are* ints / strings

```python
from enum import IntEnum, StrEnum

class Status(IntEnum):
    LOW = 1
    MID = 2
    HIGH = 3

print(Status.LOW == 1)         # True
print(Status.HIGH + 1)         # 4
print(Status.LOW < Status.HIGH)    # True
print(sorted([Status.HIGH, Status.LOW]))
```

```python
class Mode(StrEnum):           # 3.11+
    READ = "r"
    WRITE = "w"

print(Mode.READ == "r")        # True
print(f"{Mode.READ}")          # r
print(Mode.READ.upper())       # R
```

| Class | Behaves like | Use when |
|-------|--------------|----------|
| `Enum` | a unique named object | you want strictness (default choice) |
| `IntEnum` | an `int` | values must interoperate with ints (protocol codes, DB ints) |
| `StrEnum` | a `str` | values must interoperate with strings (JSON, HTTP verbs) |

⚠️ `IntEnum`'s convenience can hide bugs: `Status.LOW == 1` and even `Status.LOW == SomeOtherIntEnum.X` can be True. Prefer plain `Enum` unless you need int/str behaviour.

---

## 7. Printing and f-strings (a small trap)

```python
class Color(Enum):
    RED = 1

print(str(Color.RED))         # Color.RED
print(f"{Color.RED}")         # Color.RED
print(f"{Color.RED.value}")   # 1
```

Python 3.11 changed some of these details for mixed-in enums such as `IntEnum`: `f"{Status.LOW}"` prints `1`, whereas the plain `Enum` prints `Color.RED`. When you need the value in a string, say `.value` or `.name` explicitly.

---

## 8. `Flag`: combine options with `|`

```python
from enum import Flag, auto

class Perm(Flag):
    R = auto()
    W = auto()
    X = auto()

rw = Perm.R | Perm.W
print(rw)                      # Perm.R|W
print(Perm.R in rw)            # True
print(Perm.X in rw)            # False
print(rw & Perm.W)             # Perm.W
```

`Flag` members are bit flags, so they combine with `|` (union), `&` (intersection) and `in`. Typical for permissions, feature switches, and file modes.

---

## 9. Enums with extra data and behaviour

An enum is a class, so it can have methods, properties, and computed values.

```python
from enum import Enum

class Planet(Enum):
    MERCURY = (3.303e+23, 2.4397e6)
    EARTH   = (5.976e+24, 6.37814e6)

    def __init__(self, mass, radius):
        self.mass = mass
        self.radius = radius

    @property
    def gravity(self):
        return 6.67300e-11 * self.mass / (self.radius ** 2)

print(round(Planet.EARTH.gravity, 2))      # 9.8
```

A classmethod can add custom lookups:

```python
class Status(Enum):
    ACTIVE = "A"
    CLOSED = "C"

    @classmethod
    def from_code(cls, code: str) -> "Status":
        for m in cls:
            if m.value == code:
                return m
        raise ValueError(f"unknown status code {code!r}")
```

And `_missing_` customises what `Color(value)` does for unknown values:

```python
class Size(Enum):
    S = "s"
    M = "m"

    @classmethod
    def _missing_(cls, value):
        if isinstance(value, str):
            return cls(value.lower())        # accept "S" as "s"
        return None

print(Size("M"))               # Size.M
```

---

## 10. Enums in dicts, JSON and `match`

Members are hashable, so they make excellent dict keys:

```python
handlers = {Color.RED: "stop", Color.GREEN: "go"}
```

JSON needs care:

```python
import json
json.dumps({"c": Color.RED})
```

```text
TypeError: Object of type Color is not JSON serializable
```

Options: dump `.value` yourself, use `StrEnum`/`IntEnum` (they *are* strings/ints, so `json.dumps` works), or give `json.dumps` a `default=` function (Lesson 82).

In `match` statements, enum members are matched with a **dotted name** (Lesson 74):

```python
match color:
    case Color.RED:
        ...
```

And with type hints, `Literal[Color.RED, Color.GREEN]` restricts a parameter to certain members. A checker can also verify you handled **every** member in an `if/elif` chain using `assert_never` (Lesson 74).

---

## 11. Enum vs `Literal` vs constants

| | Module constants (`RED = 1`) | `Literal["r", "w"]` | `Enum` |
|---|---|---|---|
| Listable / iterable | no | via `get_args` | **yes** (`for m in Enum`) |
| Invalid values rejected | no | only by the checker | **yes, at runtime** (`ValueError`) |
| Methods and extra data | no | no | **yes** |
| Overhead | none | none | a small class |

---

## ✅ Takeaways

- An `Enum` is a fixed set of named members, each with a `.name` and `.value`.
- Look up by value (`Color(2)`) or by name (`Color["BLUE"]`); invalid lookups raise `ValueError` / `KeyError`.
- Members are singletons: compare with `is` or `==`. A plain Enum member does **not** equal its raw value.
- Duplicate names are errors; duplicate values create **aliases**; `@unique` forbids aliases.
- `auto()` picks values; `IntEnum` / `StrEnum` act like ints/strings; `Flag` combines with `|`.
- Enums can have methods, properties, tuple values with `__init__`, `_missing_`.
- A plain Enum is not JSON serialisable; use `.value`, `StrEnum`, or a `default=` hook.
- Prefer Enums over magic strings/numbers whenever there is a closed set of options.

---

## 🎯 Checkpoint 73

**Q1**

```python
from enum import Enum
class C(Enum):
    RED = 1
    GREEN = 2

print(C.RED, C.RED.name, C.RED.value)
print(C(2), C["RED"])
print(C.RED == 1)
```

**Q2**

```python
try:
    C(9)
except ValueError as e:
    print(e)
```

**Q3**

```python
class A(Enum):
    X = 1
    Y = 1
    Z = 2

print(list(A))
print(A.Y)
```

**Q4**

```python
from enum import IntEnum
class S(IntEnum):
    LOW = 1
    HIGH = 3

print(S.LOW == 1, S.HIGH + 1, S.LOW < S.HIGH)
```

**Q5**

```python
from enum import Flag, auto
class P(Flag):
    R = auto()
    W = auto()
    X = auto()

rw = P.R | P.W
print(P.W in rw, P.X in rw)
```

**Q6**

```python
import json
from enum import Enum, StrEnum

class E(Enum):
    A = "a"

class T(StrEnum):
    A = "a"

print(json.dumps({"t": T.A}))
try:
    json.dumps({"e": E.A})
except TypeError as e:
    print("TypeError")
```

**Q7 — explain in words:** Why use an `Enum` instead of constants like `ACTIVE = "A"` at module level?

**Q8 — explain in words:** What is an alias in an Enum, and how do you forbid it?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
C.RED RED 1
C.GREEN C.RED
False
```

**Q2**

```text
9 is not a valid C
```

**Q3**

```text
[<A.X: 1>, <A.Z: 2>]
A.X
```

`Y` is an alias of `X`.

**Q4**

```text
True 4 True
```

**Q5**

```text
True False
```

**Q6**

```text
{"t": "a"}
TypeError
```

**Q7**

An Enum gives a closed, listable set of options; invalid values raise errors immediately; typos like `Status.ACTVE` raise `AttributeError` instead of silently comparing False; members can carry methods and data; checkers can verify exhaustiveness.

**Q8**

An alias is a second name with the same value as an earlier member; it refers to the same member object and is skipped when iterating. `@enum.unique` raises `ValueError` if any aliases exist.

</details>

**Next: Lesson 74 — Structural pattern matching. `match` / `case`: far more than a `switch`.**

---

# Lesson 74 — Structural Pattern Matching

Python 3.10 added `match` / `case`. If you know `switch` from JavaScript, resist the comparison: Python's version doesn't just compare values. It can **take apart the shape of data** (tuples, lists, dicts, objects) and **bind variables** to the pieces in one step.

---

## 1. The simplest form: literals

```python
def http_status(code):
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500 | 502 | 503:           # | means "or"
            return "Server error"
        case _:                         # _ is the wildcard: matches anything
            return "Unknown"

print(http_status(200))     # OK
print(http_status(503))     # Server error
print(http_status(418))     # Unknown
```

Cases are tried **top to bottom**; the first that matches runs, and the rest are skipped (no fall-through, no `break`). `_` is the catch-all.

---

## 2. Capture patterns: binding names

A bare name in a pattern doesn't compare; it **captures**:

```python
def describe(point):
    match point:
        case (0, 0):
            return "origin"
        case (x, 0):
            return f"on the x-axis at {x}"
        case (0, y):
            return f"on the y-axis at {y}"
        case (x, y):
            return f"at {x},{y}"

print(describe((0, 0)))     # origin
print(describe((5, 0)))     # on the x-axis at 5
print(describe((3, 4)))     # at 3,4
```

`(x, 0)` means: "a 2-sequence whose second item equals 0, and bind the first item to `x`".

```text
 value (5, 0)
         │  │
 pattern (x, 0)
          │  └─ must equal literal 0   ✔
          └──── captured into x = 5
```

### ⚠️ The big gotcha: a plain name is a capture, not a comparison

Take a moment and predict it.

```python
RED = 1
GREEN = 2

def f(color):
    match color:
        case RED:
            return "red"
        case GREEN:
            return "green"
```

This is a **SyntaxError**:

```text
SyntaxError: name capture 'RED' makes remaining patterns unreachable
```

`case RED:` doesn't compare to the constant `RED`. It means "match anything and call it `RED`", which swallows every value, so the next `case` could never run. Python rejects it to protect you.

The fix is to use a **dotted name**, which is treated as a value to compare against:

```python
from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2

def f(color):
    match color:
        case Color.RED:
            return "red"
        case Color.GREEN:
            return "green"
```

Rule: **bare name = capture, dotted name = value, literal = value.** This is why enums (Lesson 73) pair so well with `match`.

---

## 3. Sequence patterns

```python
def process(cmd):
    match cmd:
        case []:
            return "empty"
        case ["quit"]:
            return "bye"
        case ["go", direction]:
            return f"going {direction}"
        case ["drop", *items]:             # *items collects the rest
            return f"dropping {items}"
        case _:
            return "?"

print(process([]))                      # empty
print(process(["go", "north"]))         # going north
print(process(["drop", "a", "b", "c"])) # dropping ['a', 'b', 'c']
```

`[...]` and `(...)` both mean "any sequence of that shape". `*name` collects the remaining items into a list.

⚠️ **Strings are not treated as sequences** in patterns:

```python
match "ab":
    case [a, b]:
        print("matched")
    case _:
        print("no")        # ← this prints; str and bytes are excluded on purpose
```

Otherwise `"hi"` would match `[a, b]`, which would be surprising.

---

## 4. Mapping patterns (dicts)

```python
def handle(event):
    match event:
        case {"type": "click", "pos": (x, y)}:
            return f"click at {x},{y}"
        case {"type": "key", "key": k}:
            return f"key {k}"
        case {"type": t}:
            return f"other event {t}"

print(handle({"type": "click", "pos": (3, 4), "extra": 1}))   # click at 3,4
print(handle({"type": "key", "key": "a"}))                    # key a
print(handle({"type": "scroll"}))                             # other event scroll
```

The mapping pattern checks that **those keys exist** with matching values. Extra keys in the data are allowed. To capture the leftovers, use `**rest`:

```python
match {"a": 1, "b": 2, "c": 3}:
    case {"a": 1, **rest}:
        print(rest)        # {'b': 2, 'c': 3}
```

This is excellent for handling JSON-shaped data from APIs, LLM tool calls, and message payloads.

---

## 5. Class patterns

Match on the type **and** pull out attributes:

```python
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

def where(p):
    match p:
        case Point(x=0, y=0):
            return "origin"
        case Point(x=0):
            return "on y-axis"
        case Point(x, 0):               # positional: uses __match_args__
            return f"on x-axis at {x}"
        case Point():
            return "somewhere else"
        case _:
            return "not a point"

print(where(Point(0, 0)))       # origin
print(where(Point(5, 0)))       # on x-axis at 5
print(where(Point(1, 2)))       # somewhere else
print(where("hello"))           # not a point
```

- `Point(x=0, y=0)` checks `isinstance(p, Point)` and then those attributes.
- `Point(x, 0)` uses **positional** sub-patterns. That works because dataclasses generate `__match_args__ = ('x', 'y')` (Lesson 72). For your own classes, define `__match_args__` yourself.
- `Point()` alone means "any Point".

Built-in types work the same way:

```python
def kind(v):
    match v:
        case int() | float():
            return "number"
        case str() as s:
            return f"text of length {len(s)}"
        case list():
            return "list"
        case _:
            return "other"

print(kind(3))          # number
print(kind("abc"))      # text of length 3
```

---

## 6. Guards: `if` after a pattern

```python
def sign(n):
    match n:
        case int(v) if v > 0:
            return "positive"
        case int(v) if v < 0:
            return "negative"
        case int():
            return "zero"
        case _:
            return "not an int"

print(sign(5), sign(-2), sign(0), sign("x"))
```

Output:

```text
positive negative zero not an int
```

The `if` runs only after the pattern matched, so it can use the captured names.

---

## 7. `as` — keep the whole value too

```python
match (1, 2):
    case (a, b) as whole:
        print(a, b, whole)       # 1 2 (1, 2)

match 5:
    case 1 | 2 | 3 as small:
        print("small", small)
    case int() as other:
        print("other", other)    # other 5
```

---

## 8. Nested patterns

Patterns compose to any depth:

```python
def total(order):
    match order:
        case {"items": [{"price": p}, *rest]}:
            return p + total({"items": rest})
        case {"items": []}:
            return 0

print(total({"items": [{"price": 10}, {"price": 5}]}))      # 15
```

This is the real strength: **declare the shape you expect and name the parts you need**, instead of a pyramid of `if isinstance(...)`, indexing and `.get()`.

Compare with the `if`-chain you'd write otherwise:

```python
if isinstance(cmd, list) and len(cmd) == 2 and cmd[0] == "go":
    direction = cmd[1]
```

versus

```python
case ["go", direction]:
```

---

## 9. Exhaustiveness with enums and `assert_never`

Combine `match`, `Enum`, and a type checker:

```python
from enum import Enum
from typing import assert_never

class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3

def name(c: Color) -> str:
    match c:
        case Color.RED:
            return "red"
        case Color.GREEN:
            return "green"
        case _:
            assert_never(c)       # checker: "all members handled here?" — no!
```

**mypy says** (shortened):

```text
error: Argument 1 to "assert_never" has incompatible type "Literal[Color.BLUE]"; expected "Never"  [arg-type]
```

You forgot `BLUE`; the checker found it. If you later add a member to the enum, every such `match` lights up. At runtime `assert_never` raises `AssertionError` if actually reached.

---

## 10. `match` is a *soft keyword*

`match` and `case` are keywords **only** where a match statement begins, so old code survives:

```python
match = 5            # still fine
print(match)         # 5
```

---

## 11. When to use `match` vs `if`

| Situation | Better tool |
|-----------|-------------|
| one or two simple tests | `if / elif` |
| mapping a value to another value | `dict` lookup |
| branching on the **shape** of data (tuples, dicts, objects, variant types) | `match` |
| parsing commands, tokens, AST nodes, API payloads | `match` |
| exhaustive handling of enums | `match` + `assert_never` |

---

## ✅ Takeaways

- `match subject:` followed by `case pattern:` blocks; the first match wins; `_` matches anything.
- A **bare name captures**; a **dotted name** (`Color.RED`) or literal compares. `case RED:` with a plain name is a classic bug (and a `SyntaxError` when it makes later cases unreachable).
- Patterns: literals, `|` (or), sequences `[a, *rest]`, mappings `{"k": v, **rest}`, classes `Point(x, y)` / `Point(x=0)`.
- `str` and `bytes` are not matched as sequences.
- Mapping patterns allow extra keys; sequence patterns need exact length unless you use `*`.
- Guards (`case ... if cond`) and `as` add flexibility.
- Dataclasses work positionally thanks to `__match_args__`.
- Combine with `Enum` and `assert_never` for exhaustive checks.

---

## 🎯 Checkpoint 74

**Q1**

```python
def f(x):
    match x:
        case 1 | 2:
            return "low"
        case 3:
            return "mid"
        case _:
            return "other"

print(f(2), f(3), f(10))
```

**Q2**

```python
def g(v):
    match v:
        case (a, 0):
            return f"A{a}"
        case [a, b, *rest]:
            return f"B{a}{b}{rest}"
        case _:
            return "C"

print(g((7, 0)), g([1, 2, 3, 4]), g([1]))
```

**Q3**

```python
def h(s):
    match s:
        case [a, b]:
            return "seq"
        case _:
            return "no"

print(h("ab"), h(["x", "y"]))
```

**Q4**

```python
def k(d):
    match d:
        case {"type": "ok", "value": v}:
            return v
        case {"type": t}:
            return f"unknown {t}"

print(k({"type": "ok", "value": 5, "x": 1}))
print(k({"type": "weird"}))
```

**Q5**

```python
from dataclasses import dataclass

@dataclass
class P:
    x: int
    y: int

def w(p):
    match p:
        case P(0, 0):
            return "origin"
        case P(x, 0):
            return f"x={x}"
        case P():
            return "other"
        case _:
            return "not P"

print(w(P(0, 0)), w(P(4, 0)), w(P(1, 1)), w(5))
```

**Q6**

```python
def n(v):
    match v:
        case int(i) if i > 0:
            return "pos"
        case int():
            return "non-pos"
        case _:
            return "?"

print(n(3), n(-1), n("a"))
```

**Q7 — explain in words:** Why does the following raise a `SyntaxError`, and how do you fix it?

```python
RED = 1
match x:
    case RED:
        ...
    case _:
        ...
```

**Q8 — explain in words:** How does a mapping pattern treat keys in the data that the pattern doesn't mention? What about a sequence pattern of a different length?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
low mid other
```

**Q2**

```text
A7 B12[3, 4] C
```

`g([1])` doesn't fit `(a, 0)` (wrong length) or `[a, b, *rest]` (needs at least two items).

**Q3**

```text
no seq
```

A string is not matched as a sequence.

**Q4**

```text
5
unknown weird
```

**Q5**

```text
origin x=4 other not P
```

**Q6**

```text
pos non-pos ?
```

**Q7**

`case RED:` is a *capture pattern*: it matches anything and binds it to the name `RED`. It makes `case _` unreachable, hence the error (`name capture 'RED' makes remaining patterns unreachable`). Use a dotted name such as `Color.RED` (an Enum member) or a literal like `case 1:`.

**Q8**

Extra keys in the data are ignored (use `**rest` to capture them). A sequence pattern requires the same length, unless it contains a `*name` that absorbs the extras.

</details>

**Next: Lesson 75 — Modern Python syntax and features. The newer conveniences you'll see in current code.**

# Lesson 75 — Modern Python Syntax and Features

Python has changed a lot since 3.6. This lesson is a guided tour of the newer conveniences you will meet in real, current code. Some you have used already; the point is to know every one **by name** so none of them surprises you when reading someone else's code.

Each section is marked with the Python version that introduced it, so you know what your project's minimum version allows.

---

## 1. The walrus operator `:=` (3.8)

It **assigns and uses** a value in one expression. (It looks like a walrus lying on its side.)

Without it:

```python
data = [1, 5, 8, 12]
n = len(data)
if n > 3:
    print(f"{n} items")
```

With it:

```python
if (n := len(data)) > 3:
    print(f"{n} items")          # 4 items
```

Good uses:

```python
# 1. Read in a loop until empty
import io
f = io.StringIO("a\nb\n\n")
while (line := f.readline().strip()):
    print("line", line)           # line a / line b

# 2. Reuse an expensive result inside a comprehension
print([y for x in [1, 5, 8, 12] if (y := x * x) > 20])    # [25, 64, 144]

# 3. Keep the match from a regex test
import re
if (m := re.search(r"\d+", "abc 42")):
    print(m.group())              # 42
```

⚠️ Always wrap the walrus in parentheses unless it is the whole `if` condition, and don't overuse it. If a plain two-line version is clearer, keep it.

---

## 2. Positional-only `/` and keyword-only `*` parameters (3.8)

In a signature, a `/` says "everything **before** me must be passed by position". A `*` says "everything **after** me must be passed by keyword".

```python
def pos(a, b, /, c):
    return (a, b, c)

print(pos(1, 2, 3))           # (1, 2, 3)
print(pos(1, 2, c=3))         # (1, 2, 3)
pos(a=1, b=2, c=3)
```

```text
TypeError: pos() got some positional-only arguments passed as keyword arguments: 'a, b'
```

```python
def kw(a, *, b):
    return (a, b)

kw(1, b=2)         # ✅
kw(1, 2)           # ❌
```

```text
TypeError: kw() takes 1 positional argument but 2 were given
```

You can combine them:

```python
def both(a, /, b, *, c):         # a: position only, b: either, c: keyword only
    return (a, b, c)

print(both(1, 2, c=3))           # (1, 2, 3)
print(both(1, b=2, c=3))         # (1, 2, 3)
```

```text
 def both( a , / , b , * , c ):
           └─┬─┘   └┬┘   └┬┘
        position  either  keyword
          only    way      only
```

**Why use them?**

- `/` lets you rename parameters later without breaking callers (names aren't part of the public API). Many built-ins use it (`len(obj, /)`).
- `*` forces readable calls for flags: `connect(host, *, timeout=5, ssl=True)` can't be called as `connect("db", 5, True)`.

---

## 3. Star unpacking (3.0 onward, extended in 3.5)

```python
first, *mid, last = [1, 2, 3, 4, 5]
print(first, mid, last)          # 1 [2, 3, 4] 5

a, (b, *c) = 1, (2, 3, 4)
print(a, b, c)                   # 1 2 [3, 4]

print([*range(3), *"ab"])        # [0, 1, 2, 'a', 'b']
print({**{"a": 1}, **{"b": 2}, "a": 9})     # {'a': 9, 'b': 2}  later keys win
```

`*` unpacks into lists/tuples/calls; `**` unpacks dicts. (Phase 1 covered the basics; the point here is that `[*x, *y]` and `{**d1, **d2}` are the idiomatic ways to combine.)

---

## 4. Dictionary merge operators `|` and `|=` (3.9)

```python
d1 = {"a": 1, "b": 2}
d2 = {"b": 3, "c": 4}

print(d1 | d2)        # {'a': 1, 'b': 3, 'c': 4}   right side wins
print(d2 | d1)        # {'b': 2, 'c': 4, 'a': 1}

d1 |= d2              # in-place update
print(d1)             # {'a': 1, 'b': 3, 'c': 4}
```

`d1 | d2` makes a **new** dict; `d1 |= d2` updates `d1` (like `update`). On a key clash the **right-hand** value wins.

Handy for config layering: `settings = defaults | file_config | cli_args`.

---

## 5. Underscores in numbers (3.6)

```python
print(1_000_000)          # 1000000
print(0b1010_1010)        # 170
print(0xFF_FF)            # 65535
```

Pure readability. The underscores vanish.

---

## 6. Handy new built-in methods

```python
print((255).bit_count())                       # 8     number of 1 bits (3.10)

print("test_file.py".removesuffix(".py"))      # test_file   (3.9)
print("test_file.py".removeprefix("test_"))    # file.py
print("abc".removeprefix("x"))                 # abc  (nothing to remove: unchanged)
```

⚠️ `removeprefix` removes a **whole prefix once**; it is not the same as `lstrip("test_")`, which strips *any of those characters* repeatedly.

```python
import math
print(math.isqrt(17))          # 4   integer square root (3.8)
print(math.prod([2, 3, 4]))    # 24  (3.8)
print(math.comb(5, 2))         # 10  "5 choose 2" (3.8)
print(math.lcm(4, 6))          # 12  (3.9)
```

`itertools.pairwise` (3.10) and `itertools.batched` (3.12) arrive in Lesson 78.

---

## 7. `zip(strict=True)` (3.10)

`zip` silently stops at the shortest input, which can hide a data bug:

```python
print(list(zip([1, 2, 3], [4, 5])))      # [(1, 4), (2, 5)]  ← the 3 vanished
```

Ask for a loud failure when lengths must match:

```python
list(zip([1, 2, 3], [4, 5], strict=True))
```

```text
ValueError: zip() argument 2 is shorter than argument 1
```

---

## 8. Dictionaries remember order; `reversed()` works on them (3.8)

```python
print(list(reversed({"a": 1, "b": 2})))      # ['b', 'a']
```

Dicts keep insertion order (guaranteed since 3.7).

---

## 9. Parenthesised context managers (3.10, officially)

```python
with (
    open("in.txt") as src,
    open("out.txt", "w") as dst,
):
    dst.write(src.read())
```

Parentheses let you spread several `with` items over several lines, with no backslashes.

---

## 10. Better error messages and `ExceptionGroup` (3.10–3.11)

Python's tracebacks now point to the exact sub-expression that failed, and typos in names get suggestions ("Did you mean...?"). You get this for free.

`ExceptionGroup` and the `except*` syntax (3.11) handle **several errors at once**, which matters with concurrent code (Phase 5):

```python
try:
    raise ExceptionGroup("batch", [ValueError("v"), TypeError("t")])
except* ValueError as eg:
    print("V", eg.exceptions)       # V (ValueError('v'),)
except* TypeError as eg:
    print("T", eg.exceptions)       # T (TypeError('t'),)
```

Each `except*` handles the matching part of the group; both run here.

---

## 11. `tomllib` — read TOML config files (3.11)

TOML is the format of `pyproject.toml` (Phase 3, Lesson 63). The standard library can now read it:

```python
import tomllib
print(tomllib.loads('a = 1\n[t]\nb = "x"'))      # {'a': 1, 't': {'b': 'x'}}
```

It reads only (no writing). For files, open them in **binary** mode: `tomllib.load(open("x.toml", "rb"))`.

---

## 12. Checking the Python version

```python
import sys
print(sys.version_info >= (3, 10))     # True on 3.10+
print(sys.version_info[:2])            # e.g. (3, 13)
```

Compare tuples, not strings: `"3.9" > "3.10"` is `True` as text, which is the wrong answer.

---

## 13. Nested quotes inside f-strings (3.12)

```python
words = ["a", "b"]
print(f"{", ".join(words)}")        # a, b   ← same quote type inside: only on 3.12+
```

Before 3.12 you had to use different quotes inside and outside. See Lesson 76.

---

## 14. `type` statement and new generic syntax (3.12)

You saw these in Lessons 68 and 71:

```python
type IntList = list[int]
def total[T: (int, float)](xs: list[T]) -> T:
    return sum(xs)
```

---

## 15. Safety limit when converting huge numbers to strings (3.11)

```python
int("9" * 5000)
```

```text
ValueError: Exceeds the limit (4300 digits) for integer string conversion: value has 5000 digits; use sys.set_int_max_str_digits() to increase the limit
```

A security measure (very long digit strings made conversions extremely slow). `sys.get_int_max_str_digits()` shows the limit (4300 by default). You will rarely hit it.

---

## 16. Quick map: which version gives me what?

| Feature | Version |
|---------|---------|
| f-strings | 3.6 |
| `_` in numbers | 3.6 |
| walrus `:=`, positional-only `/` | 3.8 |
| `math.isqrt`, `prod`, `comb` | 3.8 |
| `dict \| dict`, `removeprefix`, `list[int]` | 3.9 |
| `match`, `int \| str`, `zip(strict=)`, `bit_count`, `X: TypeAlias` | 3.10 |
| `ExceptionGroup`, `except*`, `tomllib`, `Self`, `NotRequired`, `StrEnum` | 3.11 |
| `type X = ...`, `class C[T]`, nested f-string quotes, `itertools.batched` | 3.12 |

If your project must support an older Python (SAP-adjacent environments often lag), check this table before using a feature. Your `pyproject.toml` `requires-python` (Phase 3, Lesson 63) records the minimum.

---

## ✅ Takeaways

- Walrus `:=` assigns inside an expression; parenthesise it and use it sparingly.
- `/` makes parameters positional-only, `*` makes the rest keyword-only.
- `[*a, *b]` and `{**d1, **d2}` combine; `d1 | d2` and `d1 |= d2` merge dicts (right side wins).
- `1_000_000` underscores, `str.removeprefix/removesuffix`, `int.bit_count`, `math.isqrt/prod/comb/lcm`.
- `zip(..., strict=True)` turns silent truncation into a `ValueError`.
- `except*` and `ExceptionGroup` handle several simultaneous errors; `tomllib` reads TOML.
- Compare Python versions with tuples, never strings.
- Know the version each feature arrived in before depending on it.

---

## 🎯 Checkpoint 75

**Q1**

```python
data = [3, 7, 9]
if (n := len(data)) > 2:
    print(n)
print(n)
```

**Q2**

```python
def f(a, b, /, c, *, d):
    return (a, b, c, d)

print(f(1, 2, 3, d=4))
print(f(1, 2, c=3, d=4))
```

Then: what happens with `f(1, b=2, c=3, d=4)`? And `f(1, 2, 3, 4)`?

**Q3**

```python
a = {"x": 1, "y": 2}
b = {"y": 20, "z": 30}
print(a | b)
print(b | a)
```

**Q4**

```python
print(list(zip("abc", [1, 2])))
print(list(zip("abc", [1, 2], strict=True)))
```

**Q5**

```python
print("test_data.csv".removeprefix("test_"))
print("test_data.csv".lstrip("test_"))
```

**Q6 — explain in words:** Why might an API designer put `/` in a function signature?

**Q7 — explain in words:** Why is `sys.version_info >= (3, 10)` safer than comparing `sys.version` strings?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
3
3
```

`n` stays assigned after the `if` because the walrus assigns in the surrounding scope.

**Q2**

```text
(1, 2, 3, 4)
(1, 2, 3, 4)
```

`f(1, b=2, c=3, d=4)` raises `TypeError` because `b` is positional-only. `f(1, 2, 3, 4)` raises `TypeError` because `d` is keyword-only (too many positional arguments).

**Q3**

```text
{'x': 1, 'y': 20, 'z': 30}
{'y': 2, 'z': 30, 'x': 1}
```

**Q4**

```text
[('a', 1), ('b', 2)]
```

then `ValueError: zip() argument 2 is shorter than argument 1` for the strict version.

**Q5**

```text
data.csv
data.csv
```

Both print `data.csv` here, but for different reasons: `removeprefix` removes the exact prefix `test_` once, while `lstrip` removes any leading characters from the set `t, e, s, _`. They differ for something like `"test_test_x".lstrip("test_")` (which becomes `x`, because it keeps stripping any of those characters) versus `"test_test_x".removeprefix("test_")` (which becomes `test_x`, because the prefix is removed only once).

**Q6**

Positional-only parameters have names that aren't part of the public API, so the author can rename them later without breaking callers, and callers can't depend on them. It also avoids clashes with `**kwargs` names.

**Q7**

A tuple compares numerically element by element, so `(3, 10) > (3, 9)` is True. Strings compare character by character, so `"3.9" > "3.10"` is wrongly True.

</details>

**Next: Lesson 76 — f-strings and advanced formatting. You know `f"{x}"`; now learn the format mini-language.**

---

# Lesson 76 — `f` Strings and Advanced Formatting

You have used `f"Hello {name}"` since Phase 1. This lesson is about everything *after the colon*: the **format specification mini-language** that controls width, alignment, number of decimals, thousands separators, percentages, binary, dates and more.

The shape is always:

```text
 f"{ expression  !conversion  :format_spec }"
      ───┬─────   ────┬─────   ─────┬─────
   any Python     r, s or a    how to display
   expression     (optional)   the result
```

---

## 1. Numbers: decimals and precision

```python
import math
pi = math.pi

print(f"{pi:.2f}")        # 3.14        two decimals
print(f"{pi:10.3f}")      #      3.142  width 10, three decimals
print(f"{pi:<10.1f}|")    # 3.1       |  left-aligned
print(f"{pi:^10.1f}|")    #    3.1    |  centred
print(f"{pi:>10.1f}|")    #        3.1|  right-aligned
```

Read `10.3f` as: **width 10 · `.3` three digits after the point · `f` fixed-point**.

---

## 2. Alignment and fill

```python
name = "John"
print(f"{name:>8}|")      #     John|
print(f"{name:<8}|")      # John    |
print(f"{name:^8}|")      #   John  |
print(f"{name:*^9}|")     # **John***|   fill with *
print(f"{name:-<8}|")     # John----|
```

Format: `[fill][align][width]` where align is `<` left, `>` right, `^` centre.

⚠️ **Defaults:** strings align **left**, numbers align **right**.

```python
print(f"{'x':5}|{5:5}|")      # x    |    5|
```

### Making a table

```python
width = 8
print(f"{'Item':<{width}}{'Qty':>5}{'Price':>10}")
for item, qty, price in [("pen", 2, 1.5), ("notebook", 10, 12.25)]:
    print(f"{item:<{width}}{qty:>5}{price:>10.2f}")
```

Output:

```text
Item      Qty     Price
pen         2      1.50
notebook   10     12.25
```

Note `{width}` **inside** the spec: specs can be nested (see section 8).

---

## 3. Thousands separators, scientific notation, percentages

```python
big = 1234567.891

print(f"{big:,.2f}")      # 1,234,567.89
print(f"{big:_.1f}")      # 1_234_567.9
print(f"{12345678:,}")    # 12,345,678
print(f"{big:e}")         # 1.234568e+06
print(f"{big:.3g}")       # 1.23e+06     general format, 3 significant digits
print(f"{0.2563:.1%}")    # 25.6%        multiplies by 100 and adds %
print(f"{1:.0%}")         # 100%
```

`%` is a **format code** (not an operator here): it multiplies by 100 and shows a percent sign. Use it for ratios.

---

## 4. Signs, zero-padding and number bases

```python
n = 255

print(f"{n:b}")           # 11111111       binary
print(f"{n:o}")           # 377            octal
print(f"{n:x}")           # ff             hex
print(f"{n:X}")           # FF
print(f"{n:#x}")          # 0xff           with prefix
print(f"{n:#b}")          # 0b11111111
print(f"{n:08b}")         # 11111111       zero-padded to width 8
print(f"{n:#010x}")       # 0x000000ff     prefix + zero-padded to width 10
```

```python
print(f"{5:+d}")          # +5       always show sign
print(f"{-5:+d}")         # -5
print(f"{5: d}")          #  5       space for positive numbers (aligns with negatives)
print(f"{5:05d}")         # 00005    zero padding
print(f"{-5:05d}")        # -0005    sign stays on the left
```

---

## 5. Conversions: `!r`, `!s`, `!a`

```python
name = "John"
print(f"{name}")          # John        (str())
print(f"{name!r}")        # 'John'      (repr(): shows quotes; great for debugging)
print(f"{name!s}")        # John
print(f"{'é'!a}")         # '\xe9'      (ascii(): escapes non-ASCII)
print(f"{name!r:>10}")    #     'John'  conversion first, then spec
```

`!r` is the single most useful one: when debugging, `f"{value!r}"` reveals hidden whitespace or whether something is a string or a number.

---

## 6. Self-documenting expressions: `{x=}` (3.8)

```python
x = 42
name = "John"
pi = 3.14159

print(f"{x=}")            # x=42
print(f"{x*2=}")          # x*2=84
print(f"{name=}")         # name='John'     (uses !r by default)
print(f"{pi=:.2f}")       # pi=3.14         (add a spec after)
```

A debugging gift: it prints the expression **and** its value. No more `print("x =", x)`.

---

## 7. Dates and times

`datetime` objects understand their own format codes (Lesson 80 explains them in full):

```python
import datetime
now = datetime.datetime(2026, 10, 9, 14, 5)

print(f"{now:%Y-%m-%d %H:%M}")     # 2026-10-09 14:05
print(f"{now:%d %B %Y}")           # 09 October 2026
print(f"{now:%I:%M %p}")           # 02:05 PM
```

The spec after the colon is handed to the object's `__format__` method. That's the general mechanism: **the object decides what its format spec means**.

---

## 8. Nested replacement fields

You can put `{...}` inside the format spec to make width or precision dynamic:

```python
pi, w, p = 3.14159, 12, 3
print(f"[{pi:{w}.{p}f}]")           # [       3.142]
print(f"[{'John':>{w}}]")           # [        John]
```

---

## 9. Escaping braces and multi-line f-strings

```python
name = "John"
print(f"{{literal}} {{{name}}}")     # {literal} {John}
```

`{{` gives a literal `{`; `}}` gives a literal `}`. So `{{{name}}}` is "literal `{`, then the value, then literal `}`".

For long text, f-strings work with triple quotes and can be combined with `r` (raw) for regex-like patterns:

```python
msg = f"""Dear {name},
Your order is ready."""
pattern = rf"\d+{name}"             # raw f-string: backslashes kept as typed
```

---

## 10. Any expression is allowed (with care)

```python
name = "John"
x = 4
print(f"{name.upper()}|{len(name)}|{[c for c in name]}")      # JOHN|4|['J', 'o', 'h', 'n']
print(f"{3 if x > 1 else 4}")                                 # 3
d = {"k": "v"}
print(f"{d['k']}")                                            # v
print(f"{d["k"]}")                                            # v   (3.12+: same quotes inside)
```

Keep the expressions short. If it needs thought, compute it on the line above and put a variable in the f-string. A readable f-string is a good f-string.

---

## 11. Writing your own `__format__`

Give your classes their own mini-languages:

```python
class Money:
    def __init__(self, amount):
        self.amount = amount

    def __format__(self, spec):
        if spec == "short":
            return f"${self.amount:.0f}"
        if not spec:
            return f"${self.amount:,.2f}"
        return f"${self.amount:{spec}}"

    def __repr__(self):
        return f"Money({self.amount})"

m = Money(1234.5)
print(f"{m}")           # $1,234.50
print(f"{m:short}")     # $1234
print(f"{m:.1f}")       # $1234.5
print(f"{m!r}")         # Money(1234.5)
```

Notice `!r` bypasses `__format__` and calls `repr`.

---

## 12. When the spec doesn't fit the type

```python
f"{'text':d}"
```

```text
ValueError: Unknown format code 'd' for object of type 'str'
```

```python
f"{3.5:d}"
```

```text
ValueError: Unknown format code 'd' for object of type 'float'
```

```python
f"{'John':.2f}"
```

```text
ValueError: Unknown format code 'f' for object of type 'str'
```

The format code must suit the type: `d` for ints, `f`/`e`/`g`/`%` for floats, `s` (or nothing) for strings.

For strings, `.N` means **truncate to N characters**:

```python
print(f"{'abcdef':.3}")      # abc
print(f"{1/3:.3}")           # 0.333     (3 significant digits for a float with no type letter)
print(f"{12345.678:.3}")     # 1.23e+04
```

---

## 13. Rounding surprises

```python
print(round(2.675, 2))       # 2.67   (not 2.68!)
print(f"{2.675:.2f}")        # 2.67
print(f"{2.5:.0f}")          # 2
print(f"{3.5:.0f}")          # 4
print(f"{0.1 + 0.2}")        # 0.30000000000000004
print(f"{0.1 + 0.2:.2f}")    # 0.30
```

Two separate effects:

1. `2.675` isn't stored exactly in binary; the actual stored value is slightly below 2.675, so it rounds down.
2. `2.5` → `2` and `3.5` → `4`: Python rounds exact halves **to the nearest even digit** ("banker's rounding"), the same as the `round()` function.

For money, use `decimal.Decimal` (a standard library module) rather than `float`.

---

## 14. The older formatting styles (you'll still see them)

```python
# str.format()
print("{} is {}".format("a", 1))                    # a is 1
print("{0} {1} {0}".format("a", "b"))               # a b a
print("{name:>6}".format(name="x"))                 #      x
print("{:.2f}".format(3.14159))                     # 3.14
print("{:,}".format(10**6))                         # 1,000,000

# printf-style %
print("%s is %d and %.2f" % ("a", 3, 3.14159))      # a is 3 and 3.14
print("%(a)s-%(b)d" % {"a": "x", "b": 2})           # x-2
```

The mini-language after the colon in `.format()` is the **same** as in f-strings. `%` formatting is older and has its own codes; you'll meet it in logging calls (`logger.info("user %s", name)`, Phase 3, Lesson 64), where it is deliberately kept because it defers formatting until the message is actually emitted.

| Style | When to use |
|-------|-------------|
| f-string | default for everything |
| `.format()` | when the template is stored separately and filled in later (translations, config) |
| `%` | logging calls, legacy code |

---

## 15. Quick cheat sheet of format specs

```text
 [[fill]align][sign][#][0][width][grouping][.precision][type]

 align     <  >  ^  =
 sign      +  -  (space)
 grouping  ,  _
 type      s d b o x X c f e g %
```

| Want | Spec |
|------|------|
| 2 decimals | `.2f` |
| comma thousands | `,` or `,.2f` |
| percent | `.1%` |
| pad with zeros to width 5 | `05d` |
| right-align in 10 columns | `>10` |
| centre with dashes | `-^20` |
| binary, 8 bits | `08b` |
| hex with prefix | `#x` |
| always show sign | `+` |
| date | `%Y-%m-%d` |

---

## ✅ Takeaways

- Everything after the colon is the **format spec**: `[fill][align][sign][#][0][width][,][.precision][type]`.
- `<` `>` `^` align; strings default left, numbers default right.
- `.2f`, `,`, `_`, `e`, `g`, and `%` handle decimals, separators, scientific and percentage output.
- `b o x X` give binary/octal/hex; `#` adds the prefix; `0` pads with zeros; `+` shows the sign.
- `!r`, `!s`, `!a` convert before formatting; `{x=}` prints the expression and its value.
- A spec can contain `{...}` for dynamic widths; `{{` and `}}` are literal braces.
- The object's `__format__` interprets its own spec (that's how `datetime` supports `%Y-%m-%d`).
- Rounding follows binary floats and round-half-even; use `Decimal` for money.
- `.format()` shares the mini-language; `%` is mainly for logging.

---

## 🎯 Checkpoint 76

**Q1**

```python
x = 1234567.891
print(f"{x:,.1f}")
print(f"{0.256:.1%}")
```

**Q2**

```python
n = 10
print(f"{n:05d}|{n:>5}|{n:<5}|{n:^5}|{n:+d}")
```

**Q3**

```python
print(f"{255:b}|{255:#x}|{255:08b}")
```

**Q4**

```python
name = "Asha"
print(f"{name!r}")
print(f"{name=}")
```

**Q5**

```python
w, p = 8, 2
print(f"[{3.14159:{w}.{p}f}]")
```

**Q6**

```python
print(f"{{x}}")
print(f"{{{1+1}}}")
```

**Q7**

```python
print(f"{2.5:.0f}|{3.5:.0f}|{2.675:.2f}")
```

**Q8 — explain in words:** What is wrong with `f"{'text':d}"`, and what would a correct format code for a string look like?

**Q9 — explain in words:** Why is `logger.info("user %s", name)` preferred in logging over `logger.info(f"user {name}")`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
1,234,567.9
25.6%
```

**Q2**

```text
00010|   10|10   | 10  |+10
```

**Q3**

```text
11111111|0xff|11111111
```

**Q4**

```text
'Asha'
name='Asha'
```

**Q5**

```text
[    3.14]
```

**Q6**

```text
{x}
{2}
```

**Q7**

```text
2|4|2.67
```

Halves round to even; `2.675` is stored slightly below 2.675.

**Q8**

`d` is for integers, so a `str` raises `ValueError: Unknown format code 'd' for object of type 'str'`. For a string, use no type letter, or `s`, optionally with width/alignment/precision, for example `f"{'text':>10}"` or `f"{'text':.2}"`.

**Q9**

With `%s` and separate arguments, the logging library only builds the message if that log level is actually enabled, so disabled debug messages cost almost nothing. An f-string formats the message eagerly, every time, even if it is discarded. It also lets logging tools group messages by their template.

</details>

**Next: Lesson 77 — `functools`. The standard library's toolbox for functions: caching, partial application, dispatch and more.**

# Lesson 77 — `functools`

`functools` is the standard library's toolbox for **working with functions**. You have already met pieces of it:

- `reduce` — Phase 1, Lesson 6 (folding a list into one value)
- `wraps` — Phase 3, Lesson 45 (keeping a decorated function's identity)
- `lru_cache` — Phase 3, Lesson 43 (a taste of caching)
- `cached_property` and `singledispatch` — hinted at in Phase 2

This lesson finishes the job and adds the rest of the toolbox.

```python
import functools
from functools import reduce, partial, lru_cache, cache, cached_property, wraps
```

---

## 1. `reduce` — fold a sequence into one value

```python
from functools import reduce
import operator

print(reduce(lambda a, b: a + b, [1, 2, 3, 4]))     # 10
print(reduce(operator.mul, [1, 2, 3, 4], 10))       # 240
print(reduce(max, [3, 9, 2]))                       # 9
```

How it works:

```text
 reduce(f, [1, 2, 3, 4])

   step 1:   f(1, 2)        = 3
   step 2:   f(3, 3)        = 6
   step 3:   f(6, 4)        = 10   ← the answer

 With an initial value 10:   f(10,1) → f(.,2) → f(.,3) → f(.,4)
```

The **initial value** (third argument) starts the accumulator. It also protects you from an empty sequence:

```python
reduce(operator.add, [])
```

```text
TypeError: reduce() of empty iterable with no initial value
```

```python
print(reduce(operator.add, [], 0))         # 0
```

`reduce` can build any structure, not just numbers:

```python
print(reduce(lambda acc, w: acc + [w[::-1]], ["ab", "cd"], []))     # ['ba', 'dc']
```

**Honest advice:** for sums use `sum`, for min/max use `min`/`max`, for "all/any" use `all`/`any`. Reach for `reduce` only when no built-in matches. A plain `for` loop is often clearer than a clever `reduce`.

`operator` (`operator.add`, `operator.mul`, `operator.itemgetter`) gives function versions of the operators, which pairs nicely with `reduce`, `sorted(key=...)` and `map`.

---

## 2. `partial` — pre-fill some arguments

```python
from functools import partial

def power(base, exp):
    return base ** exp

square = partial(power, exp=2)
cube   = partial(power, exp=3)

print(square(5))        # 25
print(cube(2))          # 8
```

`partial(power, exp=2)` creates a **new function** with `exp` already fixed. You can inspect it:

```python
print(square.func.__name__)    # power
print(square.args)             # ()
print(square.keywords)         # {'exp': 2}
```

More real-world examples:

```python
print(partial(int, base=2)("1010"))                 # 10  (parse binary)
print(list(map(partial(pow, 2), [1, 2, 3])))        # [2, 4, 8]   (2**1, 2**2, 2**3)

log = partial(print, "LOG:", sep="|")
log("a", "b")                                       # LOG:|a|b
```

Where `partial` shines: **callbacks and APIs that want a function taking exactly N arguments** (threads, UI handlers, `map`, `sorted(key=...)`), when your function needs extra settings. It is the tidy alternative to a throwaway `lambda`:

```python
lambda x: power(x, 2)        # works, but loses name and introspection
partial(power, exp=2)         # same idea, with .func/.args/.keywords
```

⚠️ Positional arguments are filled **from the left**. To fix a later positional parameter, use a keyword (as above with `exp=2`).

---

## 3. `lru_cache` and `cache` — remember results

Some functions are slow and called repeatedly with the same inputs. Cache their results (**memoization**):

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(30))               # 832040
print(fib.cache_info())      # CacheInfo(hits=28, misses=31, maxsize=None, currsize=31)
```

Without the cache, `fib(30)` makes about 2.7 million calls. With it, exactly **31** (one per distinct input).

```text
 call fib(5)
    ├─ fib(4) ── computed once, stored
    │    ├─ fib(3) ── computed once, stored
    │    └─ fib(2) ── from cache next time
    └─ fib(3) ── ⚡ cache hit! no recomputation
```

`cache_info()` shows `hits` (answered from memory), `misses` (had to compute), `maxsize`, `currsize`. `fib.cache_clear()` empties it.

### `maxsize` and the "LRU" part

LRU = **least recently used**. With a limit, the cache throws away the entry that hasn't been used for the longest time:

```python
@lru_cache(maxsize=2)
def sq(n):
    print("computing", n)
    return n * n

sq(1); sq(2); sq(1); sq(3); sq(2)
print(sq.cache_info())
```

Output:

```text
computing 1
computing 2
computing 3
computing 2
CacheInfo(hits=1, misses=4, maxsize=2, currsize=2)
```

Trace it: `sq(1)` miss, `sq(2)` miss, `sq(1)` **hit** (now 2 is the oldest), `sq(3)` miss and evicts 2, `sq(2)` miss again.

### `@cache` — the unlimited shortcut (3.9)

```python
from functools import cache

@cache
def f(n):
    return n if n < 2 else f(n - 1) + f(n - 2)

print(f(80))           # 23416728348467685
```

`@cache` is `lru_cache(maxsize=None)`. Convenient, but the cache grows forever; avoid it for functions with endless distinct inputs.

### The rules and traps

1. **Arguments must be hashable** (they become dict keys):

   ```python
   @lru_cache
   def tot(xs):
       return sum(xs)

   tot([1, 2])
   ```

   ```text
   TypeError: unhashable type: 'list'
   ```

   Pass a tuple instead: `tot((1, 2))` → `3`.

2. **The function should be pure**: same inputs → same output, no side effects that matter. A cached function that reads the clock or a database returns stale answers.

3. **How you call it matters.** These count as *different* cache keys:

   ```python
   @lru_cache
   def g(a, b=0): return a + b

   g(1); g(1, 2); g(1, b=2); g(a=1)
   print(g.cache_info())      # CacheInfo(hits=0, misses=4, maxsize=128, currsize=4)
   ```

   Positional vs keyword spelling produces different keys, so you get four misses for what is logically only two distinct calls (`g(1)` and `g(a=1)` are the same call; so are `g(1, 2)` and `g(1, b=2)`).

4. **Mutable results are shared.** If the function returns a list and the caller mutates it, the *cached* list is changed for everyone.

5. **Methods keep instances alive.** Caching a method puts `self` into the cache key, so the cache holds a reference to every instance it has seen:

   ```python
   import gc, weakref
   class Svc:
       @lru_cache(maxsize=None)
       def calc(self, n): return n

   s = Svc(); s.calc(1)
   r = weakref.ref(s)
   del s; gc.collect()
   print("alive after del:", r() is not None)      # alive after del: True  ← leak!
   ```

   For per-instance caching, prefer `cached_property` (next section) or store the cache on the instance.

6. `typed=True` caches `1` and `1.0` separately; by default they share an entry.

7. The original function is available as `fib.__wrapped__`.

---

## 4. `cached_property` — compute once per instance

(Phase 2 Lesson 42 showed it is a **descriptor**.) The value is computed on first access and stored on the instance, so later reads are free.

```python
from functools import cached_property

class Circle:
    def __init__(self, r):
        self.r = r

    @cached_property
    def area(self):
        print("computing")
        return 3.14159 * self.r ** 2

c = Circle(2)
print(c.area)              # computing / 12.56636
print(c.area)              # 12.56636  (no "computing" this time)
print("area" in vars(c))   # True  ← stored in the instance's __dict__
```

To force a recompute, delete it: `del c.area` (the next access recomputes).

| | `@property` | `@cached_property` |
|---|---|---|
| Computes | every access | once per instance |
| Stored | nowhere | instance `__dict__` |
| Settable | only with a setter | yes (it's just an attribute after first use) |
| Needs `__dict__` | no | **yes** (doesn't work with `__slots__` classes) |
| Stale if data changes | never | **yes** (you must `del` it) |

---

## 5. `total_ordering` — define two, get six

To support `<`, `<=`, `>`, `>=`, `==` you normally write six methods. With `@total_ordering`, write `__eq__` and **one** of `__lt__`, `__le__`, `__gt__`, `__ge__`, and the rest are generated:

```python
from functools import total_ordering

@total_ordering
class V:
    def __init__(self, n):
        self.n = n
    def __eq__(self, o):
        return self.n == o.n
    def __lt__(self, o):
        return self.n < o.n

print(V(1) < V(2), V(2) >= V(1), V(3) > V(2), V(1) <= V(1))     # True True True True
```

(Dataclasses with `order=True`, Lesson 72, are usually an even simpler answer.)

---

## 6. `cmp_to_key` — old-style comparison functions

Python's `sorted(key=...)` wants a **key**. Some code instead has a comparison function `cmp(a, b)` returning negative, zero or positive. Adapt it:

```python
from functools import cmp_to_key

def cmp(a, b):
    return len(a) - len(b)

print(sorted(["ccc", "a", "bb"], key=cmp_to_key(cmp)))      # ['a', 'bb', 'ccc']
```

Rare in new code, but you will meet it when porting older programs or when the ordering rule depends on **comparing two items together**.

---

## 7. `singledispatch` — overload by type

Python has no function overloading, but `singledispatch` gives you a form of it: one function name, different implementations depending on the **type of the first argument**.

```python
from functools import singledispatch

@singledispatch
def show(x):                          # the default
    return f"object {x}"

@show.register
def _(x: int):                        # the type comes from the annotation
    return f"int {x}"

@show.register(list)                  # or pass the type explicitly
def _(x):
    return f"list of {len(x)}"

@show.register
def _(x: str | bytes):                # union types register both
    return f"text/bytes {x!r}"

print(show(1))        # int 1
print(show([1, 2]))   # list of 2
print(show("a"))      # text/bytes 'a'
print(show(b"b"))     # text/bytes b'b'
print(show(2.5))      # object 2.5      → falls back to the default
print(show(True))     # int True        → bool is a subclass of int
print(show(None))     # object None
```

Dispatch follows the **class hierarchy**: `bool` inherits from `int`, so `True` uses the `int` version. This replaces long `if isinstance(...) elif isinstance(...)` chains and lets *other* modules register support for their own types without editing your function.

For **methods**, use `singledispatchmethod`:

```python
from functools import singledispatchmethod

class Cal:
    @singledispatchmethod
    def run(self, x):
        return "default"

    @run.register
    def _(self, x: int):
        return "int"

print(Cal().run(1))        # int
print(Cal().run("s"))      # default
```

Note: it dispatches on the first argument **after** `self`.

---

## 8. `partialmethod` — `partial` for methods

```python
from functools import partialmethod

class Thing:
    def set_color(self, color):
        self.color = color

    set_red = partialmethod(set_color, "red")

t = Thing()
t.set_red()
print(t.color)          # red
```

Use it when you want pre-filled variants of a method inside a class body.

---

## 9. `wraps` — the decorator essential (recap)

```python
from functools import wraps

def deco(fn):
    @wraps(fn)
    def w(*a, **k):
        return fn(*a, **k)
    return w

@deco
def hello():
    "doc"
    return 1

print(hello.__name__, hello.__doc__)        # hello doc
print(hello.__wrapped__.__name__)           # hello   ← original is reachable
```

`wraps` copies the name, docstring and other metadata, and sets `__wrapped__`. Every decorator you write should use it (Phase 3, Lesson 45).

---

## 10. Cheat sheet: which one when?

| Need | Tool |
|------|------|
| fold a sequence into one value | `reduce` (or `sum`/`max`/`all` if they fit) |
| fix some arguments of a function | `partial` |
| fix some arguments of a method | `partialmethod` |
| remember results of a pure function | `lru_cache` / `cache` |
| compute an attribute once per object | `cached_property` |
| get all comparisons from two methods | `total_ordering` |
| use an old `cmp(a, b)` function as a sort key | `cmp_to_key` |
| different behaviour by argument type | `singledispatch` / `singledispatchmethod` |
| keep decorated function's identity | `wraps` |

---

## ✅ Takeaways

- `reduce(f, seq, initial)` folds a sequence; always give an initial value if the sequence might be empty.
- `partial(f, ...)` makes a new function with some arguments fixed (`.func`, `.args`, `.keywords`).
- `lru_cache(maxsize)` / `cache` memoize **pure** functions; arguments must be hashable; `cache_info()` and `cache_clear()` help you inspect and reset.
- Positional vs keyword calls make different cache keys; caching methods keeps instances alive.
- `cached_property` computes once per instance and stores it in `__dict__`; `del` to recompute.
- `total_ordering` fills in comparisons; `cmp_to_key` adapts old comparators.
- `singledispatch` selects an implementation by the first argument's type (respecting inheritance).
- `wraps` is mandatory for well-behaved decorators.

---

## 🎯 Checkpoint 77

**Q1**

```python
from functools import reduce
import operator
print(reduce(operator.mul, [1, 2, 3, 4]))
print(reduce(operator.add, [], 100))
```

**Q2**

```python
from functools import reduce
try:
    reduce(lambda a, b: a + b, [])
except TypeError as e:
    print(e)
```

**Q3**

```python
from functools import partial

def greet(greeting, name):
    return f"{greeting}, {name}!"

hi = partial(greet, "Hi")
print(hi("Asha"))
print(hi.args)
```

**Q4**

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def f(n):
    print("run", n)
    return n * 2

f(1); f(1); f(2)
print(f.cache_info().hits, f.cache_info().misses)
```

**Q5**

```python
@lru_cache
def total(xs):
    return sum(xs)

try:
    total([1, 2])
except TypeError as e:
    print(e)
```

**Q6**

```python
from functools import singledispatch

@singledispatch
def kind(x): return "other"

@kind.register
def _(x: int): return "int"

@kind.register
def _(x: list): return "list"

print(kind(1), kind([1]), kind(True), kind(2.0))
```

**Q7**

```python
from functools import cached_property

class A:
    @cached_property
    def v(self):
        print("calc")
        return 7

a = A()
print(a.v)
print(a.v)
```

**Q8 — explain in words:** Why is it a bad idea to put `@lru_cache` on a function that reads the current time, or on one that returns a list callers will modify?

**Q9 — explain in words:** What's the difference between `@property` and `@cached_property`, and what's the risk of the second?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
24
100
```

**Q2**

```text
reduce() of empty iterable with no initial value
```

**Q3**

```text
Hi, Asha!
('Hi',)
```

**Q4**

```text
run 1
run 2
1 2
```

(`f(1)` first time: miss; `f(1)` again: hit; `f(2)`: miss. The "run" lines print before the final print.)

**Q5**

```text
unhashable type: 'list'
```

**Q6**

```text
int list int other
```

`True` is an `int` (subclass), so it uses the `int` version.

**Q7**

```text
calc
7
7
```

**Q8**

A cache returns the *stored* result for the same arguments, so a time-dependent function would keep returning an old time, and a cached list is the same object every time: a caller who mutates it changes what all later callers receive. Cache only pure functions that return immutable (or never-mutated) results.

**Q9**

`@property` recomputes on every access; `@cached_property` computes once and stores the value in the instance `__dict__`. The risk: the stored value goes **stale** if the underlying data changes, and it needs a `__dict__` (it won't work with `__slots__`).

</details>

**Next: Lesson 78 — `itertools`. Building blocks for fast, memory-friendly loops.**

---

# Lesson 78 — `itertools`

In Phase 3 you learned that generators produce values **lazily**: one at a time, on demand. `itertools` is a library of ready-made lazy iterators for the most common loop patterns, written in C and very fast.

```python
import itertools
from itertools import count, cycle, repeat, chain, islice
```

Almost everything here returns an **iterator**, not a list. Wrap it in `list(...)` to see the values (careful with the infinite ones!).

---

## 1. Infinite iterators

```python
from itertools import count, cycle, repeat, islice

print(list(islice(count(10, 5), 4)))      # [10, 15, 20, 25]   10, 15, 20, ...
print(list(islice(cycle("ab"), 5)))       # ['a', 'b', 'a', 'b', 'a']
print(list(repeat("x", 3)))               # ['x', 'x', 'x']
```

| Function | Produces |
|----------|----------|
| `count(start, step)` | start, start+step, ... forever |
| `cycle(iterable)` | the items over and over, forever |
| `repeat(x, n)` | `x` n times (forever if n omitted) |

⚠️ Never call `list()` on an infinite iterator. Pair them with `islice` or `zip`:

```python
from itertools import count
print(list(zip(count(1), "abc")))         # [(1, 'a'), (2, 'b'), (3, 'c')]   a poor man's enumerate
print(dict(zip("abc", count(1))))         # {'a': 1, 'b': 2, 'c': 3}
```

---

## 2. `islice` — slicing for any iterator

Lists support `xs[2:8:2]`, but generators and files don't. `islice` does the same for any iterator:

```python
from itertools import islice

print(list(islice(range(100), 2, 8, 2)))   # [2, 4, 6]
print(list(islice("abcdef", 3)))           # ['a', 'b', 'c']     first three
print(list(islice("abcdef", 4, None)))     # ['e', 'f']          from index 4 onwards
```

It **consumes** the iterator as it goes:

```python
nxt = iter([1, 2, 3, 4])
print(list(islice(nxt, 2)))      # [1, 2]
print(list(islice(nxt, 2)))      # [3, 4]  ← continues where the last one stopped
```

(Negative indexes are not supported: an iterator can't know its length in advance.)

---

## 3. Joining: `chain` and `chain.from_iterable`

```python
from itertools import chain

print(list(chain([1, 2], (3,), "ab")))                 # [1, 2, 3, 'a', 'b']
print(list(chain.from_iterable([[1, 2], [3], []])))    # [1, 2, 3]   flatten one level
```

`chain(a, b, c)` walks `a`, then `b`, then `c`, **without building a combined list**. `from_iterable` takes one iterable *of* iterables (handy for flattening a list of lists).

---

## 4. Filtering and slicing by condition

```python
from itertools import takewhile, dropwhile, filterfalse, compress

nums = [1, 3, 5, 2]
print(list(takewhile(lambda x: x < 4, nums)))     # [1, 3]      stop at the first failure
print(list(dropwhile(lambda x: x < 4, nums)))     # [5, 2]      skip while true, then keep everything
print(list(filterfalse(str.isdigit, "a1b2")))     # ['a', 'b']  opposite of filter()
print(list(compress("ABCD", [1, 0, 1, 0])))       # ['A', 'C']  pick by a selector list
```

`takewhile` and `dropwhile` stop checking after the first change. They are **not** the same as `filter`:

```text
 [1, 3, 5, 2]      predicate: x < 4
 filter:       1 3 _ 2      →  [1, 3, 2]
 takewhile:    1 3 ⛔       →  [1, 3]       (stops at 5, never looks at 2)
 dropwhile:    _ _ 5 2      →  [5, 2]       (drops until first failure, keeps the rest)
```

---

## 5. Combining sequences side by side

```python
from itertools import zip_longest, starmap

print(list(zip_longest("ab", [1, 2, 3])))                  # [('a', 1), ('b', 2), (None, 3)]
print(list(zip_longest("ab", [1, 2, 3], fillvalue="-")))   # [('a', 1), ('b', 2), ('-', 3)]
print(list(starmap(pow, [(2, 3), (3, 2)])))                # [8, 9]
```

- `zip` stops at the shortest; `zip_longest` pads the shorter ones.
- `starmap(f, rows)` calls `f(*row)` for each row. It is `map` for argument tuples.

---

## 6. Running totals: `accumulate`

```python
from itertools import accumulate
import operator

print(list(accumulate([1, 2, 3, 4])))                  # [1, 3, 6, 10]       running sum
print(list(accumulate([1, 2, 3, 4], operator.mul)))    # [1, 2, 6, 24]       running product
print(list(accumulate([3, 1, 4, 1, 5], max)))          # [3, 3, 4, 4, 5]     running maximum
print(list(accumulate([1, 2, 3], initial=100)))        # [100, 101, 103, 106]
print(list(accumulate([100, -30, 50, -20], initial=0)))# [0, 100, 70, 120, 100]   account balance!
```

`accumulate` is `reduce` that **keeps every step**. Perfect for running balances and cumulative stats.

---

## 7. `pairwise` and `batched`

```python
from itertools import pairwise, batched      # pairwise: 3.10, batched: 3.12

print(list(pairwise("abcd")))           # [('a', 'b'), ('b', 'c'), ('c', 'd')]
print(list(batched(range(7), 3)))       # [(0, 1, 2), (3, 4, 5), (6,)]
```

- `pairwise` yields overlapping neighbours: great for differences, "did the value change?", trend detection.
- `batched` yields chunks (tuples) of at most n items; the last may be shorter. Ideal for sending API calls in batches of 100.

Before 3.12 you could write the batch helper yourself:

```python
from itertools import islice

def chunks(seq, n):
    it = iter(seq)
    while chunk := list(islice(it, n)):       # the walrus from Lesson 75
        yield chunk

print(list(chunks(range(7), 3)))              # [[0, 1, 2], [3, 4, 5], [6]]
```

---

## 8. `groupby` — group *consecutive* items

```python
from itertools import groupby

data = sorted([("fruit", "apple"), ("veg", "kale"), ("fruit", "fig"), ("veg", "leek")])
for key, group in groupby(data, key=lambda t: t[0]):
    print(key, [x[1] for x in group])
```

Output:

```text
fruit ['apple', 'fig']
veg ['kale', 'leek']
```

Two big traps (the reason `groupby` confuses everyone at first):

### Trap 1 — it only groups items that are *next to each other*

```python
unsorted = ["a1", "b1", "a2"]
print([(k, list(g)) for k, g in groupby(unsorted, key=lambda s: s[0])])
```

```text
[('a', ['a1']), ('b', ['b1']), ('a', ['a2'])]
```

The two `a` items are separated by a `b`, so you get **two** `a` groups. **Sort by the same key first.**

### Trap 2 — each group is a lazy view, consumed when you advance

```python
groups = [g for _, g in groupby("aabb")]       # collect groups first...
print([list(g) for g in groups])               # ...then read them
```

```text
[[], []]
```

Advancing the outer `groupby` invalidates the previous group. Always consume each group **before** moving on (convert to a list inside the loop).

Counting runs is a classic use:

```python
print([(k, len(list(g))) for k, g in groupby("aaabbc")])      # [('a', 3), ('b', 2), ('c', 1)]
```

For grouping *unsorted* data into a dict, `defaultdict(list)` (Lesson 79) is usually simpler.

---

## 9. Combinatorics

```python
from itertools import product, permutations, combinations, combinations_with_replacement

print(list(product("ab", [1, 2])))
# [('a', 1), ('a', 2), ('b', 1), ('b', 2)]            every pairing (cartesian product)

print(len(list(product(range(3), repeat=2))))         # 9       3 x 3

print(list(permutations("abc", 2)))
# [('a','b'), ('a','c'), ('b','a'), ('b','c'), ('c','a'), ('c','b')]     order matters

print(list(combinations("abcd", 2)))
# [('a','b'), ('a','c'), ('a','d'), ('b','c'), ('b','d'), ('c','d')]     order does not matter

print(list(combinations_with_replacement("ab", 2)))
# [('a','a'), ('a','b'), ('b','b')]                   items may repeat
```

| Function | Order matters? | Repeats allowed? | Count for `n` items, pick `r` |
|----------|:--------------:|:----------------:|------------------------------|
| `product(x, repeat=r)` | yes | yes | n^r |
| `permutations(x, r)` | yes | no | n!/(n-r)! |
| `combinations(x, r)` | no | no | n!/(r!(n-r)!) |
| `combinations_with_replacement(x, r)` | no | yes | (n+r-1)!/(r!(n-1)!) |

⚠️ They are lazy, but the number of results explodes. `len(list(combinations(range(20), 3)))` is 1140; with `range(100)` and `r=10` you'll never finish. Use `math.comb(n, r)` to **count** without generating.

`product` replaces nested loops: `for a, b in product(xs, ys)` is `for a in xs: for b in ys`.

---

## 10. `tee` — several independent copies of one iterator

```python
from itertools import tee

a, b = tee(iter([1, 2, 3]))
print(list(a), list(b))          # [1, 2, 3] [1, 2, 3]
```

⚠️ After `tee`, **never use the original iterator again**:

```python
src = iter([1, 2, 3])
x, y = tee(src)
print(next(x))        # 1
print(list(src))      # [2, 3]    ← src was advanced by tee; y will now miss 2 and 3
```

`tee` buffers items in memory for whichever copy is behind, so if one copy runs far ahead of the other, a `list` is better.

---

## 11. Recipes built from these pieces

**Sliding window:**

```python
from collections import deque
from itertools import islice

def window(seq, n):
    it = iter(seq)
    w = deque(islice(it, n), maxlen=n)
    if len(w) == n:
        yield tuple(w)
    for e in it:
        w.append(e)
        yield tuple(w)

print(list(window("abcde", 3)))     # [('a','b','c'), ('b','c','d'), ('c','d','e')]
```

**First item that satisfies a condition from an infinite stream:**

```python
from itertools import count
print(next(filter(lambda n: n % 7 == 0 and n % 5 == 0, count(1))))     # 35
```

**Dict of grouped values from sorted pairs:**

```python
import operator
pairs = [(1, "a"), (1, "b"), (2, "c")]
print({k: [v for _, v in g] for k, g in groupby(pairs, key=operator.itemgetter(0))})
# {1: ['a', 'b'], 2: ['c']}
```

---

## 12. Quick chooser

| Want | Use |
|------|-----|
| endless numbers / repetition | `count`, `cycle`, `repeat` |
| slice a generator or file | `islice` |
| join many iterables | `chain`, `chain.from_iterable` |
| keep / drop by condition | `takewhile`, `dropwhile`, `filterfalse`, `compress` |
| zip with padding | `zip_longest` |
| apply a function to argument tuples | `starmap` |
| running totals | `accumulate` |
| neighbours / chunks | `pairwise`, `batched` |
| group runs | `groupby` (sort first!) |
| nested loops / all pairings | `product` |
| arrangements / selections | `permutations`, `combinations` |
| reuse one iterator | `tee` (or just make a list) |

---

## ✅ Takeaways

- `itertools` provides lazy, fast building blocks; results are iterators (wrap with `list` to see them).
- Infinite iterators (`count`, `cycle`, `repeat`) need `islice`, `zip` or a `break`.
- `islice` slices any iterator and consumes it as it goes.
- `chain` / `chain.from_iterable` join or flatten; `zip_longest` pads; `starmap` unpacks argument tuples.
- `accumulate` is `reduce` that keeps every step (running sum/product/max).
- `pairwise` (3.10) and `batched` (3.12) give neighbours and chunks.
- `groupby` groups only **adjacent** equal keys (sort first) and each group must be consumed before advancing.
- `product`, `permutations`, `combinations`, `combinations_with_replacement` generate arrangements; counts grow explosively.
- `tee` copies an iterator; don't touch the original afterwards.

---

## 🎯 Checkpoint 78

**Q1**

```python
from itertools import count, islice
print(list(islice(count(5, 2), 4)))
```

**Q2**

```python
from itertools import chain
print(list(chain("ab", [1], (2, 3))))
print(list(chain.from_iterable([[1], [2, 3]])))
```

**Q3**

```python
from itertools import takewhile, dropwhile
nums = [1, 2, 7, 3]
print(list(takewhile(lambda x: x < 5, nums)))
print(list(dropwhile(lambda x: x < 5, nums)))
print([x for x in nums if x < 5])
```

**Q4**

```python
from itertools import accumulate
print(list(accumulate([2, 3, 4])))
print(list(accumulate([2, 3, 4], initial=10)))
```

**Q5**

```python
from itertools import groupby
print([(k, len(list(g))) for k, g in groupby("aabaa")])
```

**Q6**

```python
from itertools import combinations, permutations, product
print(len(list(combinations("abcd", 2))))
print(len(list(permutations("abcd", 2))))
print(len(list(product("ab", repeat=3))))
```

**Q7**

```python
from itertools import zip_longest
print(list(zip_longest([1, 2], "abc", fillvalue=0)))
```

**Q8 — explain in words:** Why does `groupby` need sorted input, and why does `[list(g) for _, g in groupby(...)]` work while `[g for _, g in groupby(...)]` followed by reading later does not?

**Q9 — explain in words:** When would you choose `itertools.chain` over `a + b`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[5, 7, 9, 11]
```

**Q2**

```text
['a', 'b', 1, 2, 3]
[1, 2, 3]
```

**Q3**

```text
[1, 2]
[7, 3]
[1, 2, 3]
```

`takewhile` stops at 7; `dropwhile` starts keeping from 7; `filter`-style keeps every match, including the 3 after the 7.

**Q4**

```text
[2, 5, 9]
[10, 12, 15, 19]
```

**Q5**

```text
[('a', 2), ('b', 1), ('a', 2)]
```

Separate runs of `a` are separate groups.

**Q6**

```text
6
12
8
```

**Q7**

```text
[(1, 'a'), (2, 'b'), (0, 'c')]
```

**Q8**

`groupby` starts a new group whenever the key changes, so equal keys that aren't adjacent end up in separate groups; sorting by the same key puts equal keys together. The groups it yields are lazy views onto the same underlying iterator: moving to the next group consumes the previous one. So you must read each group before advancing, which `[list(g) for ...]` does.

**Q9**

`chain` doesn't build a new list, so it uses constant memory and works with any iterables (generators, files, ranges, tuples mixed with lists), whereas `a + b` needs both to be the same concrete type and copies everything.

</details>

**Next: Lesson 79 — `collections`. Specialised containers: counting, grouping, queues, records.**

---

# Lesson 79 — `collections`

The built-in `list`, `dict`, `set` and `tuple` handle most jobs. The `collections` module adds specialised containers for patterns you meet constantly: counting things, grouping, queues, lightweight records, layered settings.

```python
from collections import Counter, defaultdict, deque, namedtuple, ChainMap, OrderedDict
```

---

## 1. `Counter` — count anything

```python
from collections import Counter

c = Counter("mississippi")
print(c)                     # Counter({'i': 4, 's': 4, 'p': 2, 'm': 1})
print(c.most_common(2))      # [('i', 4), ('s', 4)]
print(c["i"])                # 4
print(c["zzz"])              # 0   ← a missing key counts as 0 (and is NOT inserted)
print("zzz" in c)            # False
print(c.total())             # 11  sum of all counts (3.10+)
```

A `Counter` is a `dict` subclass: keys are the items, values are the counts. It accepts any iterable (or a mapping):

```python
print(Counter(["x", "y", "x"]))                  # Counter({'x': 2, 'y': 1})
print(Counter({"p": 2}))                         # Counter({'p': 2})

words = "the cat and the hat and the bat".split()
print(Counter(words).most_common(2))             # [('the', 3), ('and', 2)]
print(Counter(len(w) for w in "a bb cc ddd".split()))    # Counter({2: 2, 1: 1, 3: 1})
```

### Updating and arithmetic

```python
c = Counter("mississippi")
c.update("ss")
print(c["s"])                # 6   update ADDS counts (unlike dict.update)
c.subtract("sss")
print(c["s"])                # 3

a = Counter(a=3, b=1)
b = Counter(a=1, b=2, c=5)
print(a + b)                 # Counter({'c': 5, 'a': 4, 'b': 3})   add counts
print(a - b)                 # Counter({'a': 2})                   subtract, keep positives only
print(a & b)                 # Counter({'a': 1, 'b': 1})           min of each
print(a | b)                 # Counter({'c': 5, 'a': 3, 'b': 2})   max of each
print(sorted(Counter("aab").elements()))     # ['a', 'a', 'b']     expand back to items
```

Operators `+ - & |` **drop zero and negative counts**. Use `subtract` if you want to keep negatives.

Real uses: word frequencies, "top 10 error codes in a log", checking whether two words are anagrams (`Counter(w1) == Counter(w2)`), and finding duplicates.

---

## 2. `defaultdict` — dicts with automatic starting values

The problem:

```python
groups = {}
for k, v in [("a", 1), ("b", 2), ("a", 3)]:
    if k not in groups:
        groups[k] = []          # the annoying "create it first" step
    groups[k].append(v)
```

The fix: give the dict a **factory** that creates a default value for missing keys.

```python
from collections import defaultdict

g = defaultdict(list)
for k, v in [("a", 1), ("b", 2), ("a", 3)]:
    g[k].append(v)

print(dict(g))                # {'a': [1, 3], 'b': [2]}
```

Counting with `int` (it produces `0`):

```python
cnt = defaultdict(int)
for w in "a b a".split():
    cnt[w] += 1
print(cnt)                    # defaultdict(<class 'int'>, {'a': 2, 'b': 1})
```

Nesting:

```python
nd = defaultdict(lambda: defaultdict(int))
nd["x"]["y"] += 1
print({k: dict(v) for k, v in nd.items()})        # {'x': {'y': 1}}
```

The factory can be `list`, `set`, `int`, `dict`, or any zero-argument callable (`lambda: "N/A"`).

### ⚠️ Reading a missing key *creates* it

```python
dd = defaultdict(list)
print(dd["missing"])         # []
print("missing" in dd)       # True    ← it was inserted just by looking!
print(len(dd))               # 1
```

Even a lookup grows the dictionary. Use `key in dd` or `dd.get(key)` to test without inserting (`get` doesn't trigger the factory).

If the factory is `None` (the default), a `defaultdict` behaves like a regular dict for missing keys:

```python
d0 = defaultdict()
d0["k"]
```

```text
KeyError: 'k'
```

A classic: grouping anagrams.

```python
anagrams = defaultdict(list)
for w in ["eat", "tea", "tan", "ate", "nat"]:
    anagrams["".join(sorted(w))].append(w)
print(list(anagrams.values()))      # [['eat', 'tea', 'ate'], ['tan', 'nat']]
```

---

## 3. `deque` — a fast double-ended queue

A `list` is fast at the **end** (`append`, `pop`) and slow at the **front**: removing item 0 shifts every other item. A `deque` ("deck") is fast at **both** ends.

```python
from collections import deque

dq = deque([1, 2, 3])
dq.appendleft(0)         # deque([0, 1, 2, 3])
dq.pop()                 # 3   → deque([0, 1, 2])
dq.popleft()             # 0   → deque([1, 2])
print(dq)                # deque([1, 2])
```

```text
 list : [ a b c d e ]   pop(0) → shifts every remaining element left
 deque: ⟷ a b c d e ⟷   popleft() → just moves a pointer: O(1)
```

For a queue of 100,000 items, draining from the front with `list.pop(0)` is dramatically slower than `deque.popleft()` (the cost grows with the length of the list).

### Rotating

```python
dq = deque([1, 2])
dq.rotate(1);   print(dq)       # deque([2, 1])    right by 1
dq.rotate(-1);  print(dq)       # deque([1, 2])    left by 1
dq.extendleft([9, 8]);  print(dq)   # deque([8, 9, 1, 2])   note: reversed order!
```

### `maxlen`: automatic "last N" behaviour

```python
dq = deque([1, 2, 3], maxlen=3)
dq.append(4)
print(dq)                 # deque([2, 3, 4], maxlen=3)    1 fell off the left
dq.appendleft(0)
print(dq)                 # deque([0, 2, 3], maxlen=3)    4 fell off the right
```

Perfect for "keep only the last N log lines / readings / messages", sliding windows (Lesson 78), and undo history.

```python
last3 = deque(maxlen=3)
for i in range(6):
    last3.append(i)
print(list(last3))        # [3, 4, 5]
```

### Limits

```python
deque([1, 2, 3])[1]            # 2  (indexing works, slower in the middle)
deque([1, 2, 3])[0:2]
```

```text
TypeError: sequence index must be integer, not 'slice'
```

```python
deque().pop()
```

```text
IndexError: pop from an empty deque
```

Use `deque` as a **queue** (BFS, task queues, buffers). Use `list` when you need slicing and random access. (For multi-threaded queues, `queue.Queue` in Phase 5 adds locking.)

---

## 4. `namedtuple` — lightweight, readable records

A tuple is compact but cryptic (`row[2]` — what is index 2?). A `namedtuple` gives positions **names**:

```python
from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])        # or "x y"
p = Point(1, 2)

print(p)                 # Point(x=1, y=2)
print(p.x, p[1])         # 1 2       name or index
x, y = p                 # still unpacks like a tuple
print(p == (1, 2))       # True      it IS a tuple
```

Helpful methods (underscore-named so they never clash with your field names):

```python
print(p._asdict())            # {'x': 1, 'y': 2}
print(p._replace(x=9))        # Point(x=9, y=2)     new copy (tuples are immutable)
print(Point._fields)          # ('x', 'y')
print(Point._make([5, 6]))    # Point(x=5, y=6)     build from an iterable
```

**Immutable:**

```python
p.x = 5
```

```text
AttributeError: can't set attribute
```

(The exact message varies between Python versions, but it is always an `AttributeError`.)

Defaults:

```python
P3 = namedtuple("P3", "a b c", defaults=[0])     # defaults apply to the RIGHTMOST fields
print(P3(1, 2))                                   # P3(a=1, b=2, c=0)
```

### The modern spelling: `typing.NamedTuple`

Class syntax, type hints, defaults, methods:

```python
from typing import NamedTuple

class Emp(NamedTuple):
    name: str
    age: int = 30

    def greet(self):
        return f"hi {self.name}"

e = Emp("Asha")
print(e)                    # Emp(name='Asha', age=30)
print(e.greet())            # hi Asha
print(e._asdict())          # {'name': 'Asha', 'age': 30}
```

### `namedtuple` vs `dataclass` vs `TypedDict`

| Need | Use |
|------|-----|
| tiny, immutable, tuple-compatible record (unpacking, as dict keys, return values) | `NamedTuple` |
| mutable record with defaults, validation, methods | `@dataclass` (Lesson 72) |
| the data is already a dict (JSON) | `TypedDict` (Lesson 69) |

---

## 5. `ChainMap` — layered lookups

Several dictionaries searched in order, **without merging or copying** them. The classic fit is configuration with priorities:

```python
from collections import ChainMap

defaults = {"a": 1, "b": 2}
override = {"b": 20}
cm = ChainMap(override, defaults)       # search override first, then defaults

print(cm["a"])         # 1      found in defaults
print(cm["b"])         # 20     override wins
print(dict(cm))        # {'a': 1, 'b': 20}
print(cm.maps)         # [{'b': 20}, {'a': 1, 'b': 2}]
print(len(cm))         # 2      distinct keys
```

**Writes go to the first mapping only:**

```python
cm["c"] = 3
print(override)        # {'b': 20, 'c': 3}     ← the first dict changed
```

`cm.new_child({"z": 0})` adds a new top layer, a neat model for **nested scopes** (how Python itself resolves variable names, from Phase 1 Lesson 4!).

Typical layering: `ChainMap(command_line_args, environment_vars, config_file, defaults)`.

---

## 6. `OrderedDict` — mostly historical

Regular dicts remember insertion order since Python 3.7, so `OrderedDict` is rarely needed. Two differences remain:

```python
from collections import OrderedDict

od = OrderedDict(a=1, b=2)
od.move_to_end("a")                 # reorder explicitly
print(od)                           # OrderedDict({'b': 2, 'a': 1})
print(od.popitem(last=False))       # ('b', 2)    pop from the FRONT

print(OrderedDict(a=1, b=2) == OrderedDict(b=2, a=1))   # False  ← order matters here
print({"a": 1, "b": 2} == {"b": 2, "a": 1})             # True   ← plain dicts ignore order
```

`move_to_end` and order-sensitive equality are the reasons to still pick it, for example when building a simple LRU cache by hand.

---

## 7. `UserDict`, `UserList`, `UserString` — safe subclassing

Subclassing the built-in `dict` has a surprise: some methods **bypass** the ones you override.

```python
class BadDict(dict):
    def __setitem__(self, k, v):
        super().__setitem__(k.lower(), v)

bd = BadDict()
bd.update({"XyZ": 2})
print(dict(bd))                 # {'XyZ': 2}   ← our __setitem__ was NOT used by update()!
```

`UserDict` is built in pure Python and routes everything through your override:

```python
from collections import UserDict

class Lower(UserDict):
    def __setitem__(self, k, v):
        super().__setitem__(k.lower(), v)

ld = Lower()
ld["AbC"] = 1
ld.update({"XyZ": 2})
print(ld.data)                  # {'abc': 1, 'xyz': 2}
```

Use `UserDict` / `UserList` when you customise container behaviour. (`collections.abc`, Phase 2 Lesson 40, is the other route.)

---

## 8. Chooser

| Task | Tool |
|------|------|
| count occurrences, top-N | `Counter` |
| group values by key / count with default 0 | `defaultdict` |
| queue, "last N", fast appends/pops at both ends | `deque` |
| small immutable record | `namedtuple` / `NamedTuple` |
| layered configuration / scopes | `ChainMap` |
| reorder a dict / order-sensitive equality | `OrderedDict` |
| subclass a dict/list safely | `UserDict` / `UserList` |

---

## ✅ Takeaways

- `Counter` counts items; missing keys read as 0; `most_common(n)`, `update` (adds), `subtract`, and `+ - & |` (which keep only positive counts).
- `defaultdict(factory)` creates missing values automatically; **even reading a missing key inserts it**.
- `deque` is a fast two-ended queue; `maxlen` keeps only the last N; it doesn't support slicing.
- `namedtuple` / `NamedTuple` are immutable records with named fields, `_asdict`, `_replace`, `_fields`, `_make`.
- `ChainMap` stacks dicts for lookups (writes go to the first); good for config priority.
- `OrderedDict` still has `move_to_end` and order-sensitive equality.
- Subclass `UserDict` instead of `dict` when overriding methods.

---

## 🎯 Checkpoint 79

**Q1**

```python
from collections import Counter
c = Counter("banana")
print(c)
print(c["z"], "z" in c)
print(c.most_common(1))
```

**Q2**

```python
from collections import Counter
a = Counter(x=3, y=1)
b = Counter(x=1, y=4)
print(a - b)
print(a + b)
```

**Q3**

```python
from collections import defaultdict
d = defaultdict(list)
print(d["a"])
print("a" in d, "b" in d)
```

**Q4**

```python
from collections import deque
dq = deque(maxlen=2)
for i in range(5):
    dq.append(i)
print(dq)
```

**Q5**

```python
from collections import namedtuple
P = namedtuple("P", "x y")
p = P(1, 2)
q = p._replace(y=10)
print(p, q)
x, y = q
print(x + y)
```

**Q6**

```python
from collections import ChainMap
base = {"a": 1}
top = {"a": 100}
cm = ChainMap(top, base)
cm["b"] = 2
print(cm["a"], base, top)
```

**Q7 — explain in words:** Why is `deque.popleft()` better than `list.pop(0)` for a queue?

**Q8 — explain in words:** The dictionary `d = defaultdict(int)` is used as `if d[key] > 0:` just to check for a key. What's wrong with that?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
Counter({'a': 3, 'n': 2, 'b': 1})
0 False
[('a', 3)]
```

**Q2**

```text
Counter({'x': 2})
Counter({'y': 5, 'x': 4})
```

In `a - b`, `x` is 3 − 1 = 2 (kept) and `y` is 1 − 4 = −3 (dropped, because the operators keep only positive counts). In `a + b`, `x` is 4 and `y` is 5.

**Q3**

```text
[]
True False
```

The lookup `d["a"]` inserted the key.

**Q4**

```text
deque([3, 4], maxlen=2)
```

**Q5**

```text
P(x=1, y=2) P(x=1, y=10)
11
```

**Q6**

```text
100 {'a': 1} {'a': 100, 'b': 2}
```

Writes go to the first map (`top`); `base` is untouched.

**Q7**

`list.pop(0)` shifts every remaining element one place left, so each pop takes time proportional to the length. A `deque` removes from the left end in constant time, so draining a big queue is far faster.

**Q8**

Reading `d[key]` on a `defaultdict` **creates** the key with value 0, so merely checking grows the dictionary with junk keys. Use `key in d` or `d.get(key, 0)` instead.

</details>

**Next: Lesson 80 — `datetime`. Dates, times, durations and time zones, and the traps hiding in all of them.**

# Lesson 80 — `datetime`

Dates and times look simple until you try to do arithmetic with them. *"What is 30 days after today?" "How long between these two timestamps?" "What time is 9 AM Chennai in New York?"* The `datetime` module answers all of these, and hides a handful of nasty traps. This lesson gives you the mental model first, then the traps.

```python
from datetime import date, time, datetime, timedelta, timezone
```

---

## 1. The five types

| Type | Holds | Example |
|------|-------|---------|
| `date` | year, month, day | `date(2026, 10, 9)` |
| `time` | hour, minute, second, microsecond | `time(14, 30)` |
| `datetime` | a date **and** a time | `datetime(2026, 10, 9, 14, 5)` |
| `timedelta` | a **duration** (a length of time) | `timedelta(days=1, hours=2)` |
| `timezone` / `tzinfo` | an offset from UTC | `timezone.utc` |

```text
 date  ──┐
         ├──►  datetime ──► (optionally) + timezone  = "aware" datetime
 time  ──┘
 timedelta  =  the difference BETWEEN two points in time
```

---

## 2. Creating dates and times

```python
d = date(2026, 10, 9)
print(d)                    # 2026-10-09
print(repr(d))              # datetime.date(2026, 10, 9)
print(d.year, d.month, d.day)         # 2026 10 9
print(d.weekday(), d.isoweekday())    # 4 5      Monday=0 ... Sunday=6   |   Monday=1 ... Sunday=7
print(d.isoformat())        # 2026-10-09

n = datetime(2026, 10, 9, 14, 5, 9, 123456)
print(n)                    # 2026-10-09 14:05:09.123456
print(n.date(), n.time())   # 2026-10-09 14:05:09.123456
print(n.hour, n.microsecond)          # 14 123456

print(time(14, 30))                   # 14:30:00
```

`weekday()` counts from Monday = 0, so 2026-10-09 (a Friday) gives 4. `isoweekday()` counts Monday = 1, so Friday gives 5.

"Right now" and "today":

```python
datetime.now()             # current local date and time (a NAIVE datetime, see section 7)
date.today()               # today's date
```

Invalid values fail immediately:

```python
date(2026, 2, 30)
```

```text
ValueError: day is out of range for month
```

```python
date(2026, 13, 1)
```

```text
ValueError: month must be in 1..12
```

```python
time(25, 0)
```

```text
ValueError: hour must be in 0..23
```

---

## 3. `timedelta`: durations

```python
from datetime import timedelta

print(timedelta(days=1, hours=2))     # 1 day, 2:00:00
print(timedelta(seconds=90))          # 0:01:30
print(timedelta(weeks=1, days=2, hours=3))     # 9 days, 3:00:00
```

A `timedelta` stores **days, seconds, microseconds** (normalised). Now an important trap:

```python
td = timedelta(hours=36)
print(td.days)             # 1
print(td.seconds)          # 43200     ← only the leftover seconds AFTER whole days!
print(td.total_seconds())  # 129600.0  ← the real total
```

⚠️ **`.seconds` is not "total seconds".** It is the remainder after the days. For the full length use `total_seconds()`.

Negative durations normalise in a surprising way:

```python
neg = timedelta(days=-1)
print(neg)                 # -1 day, 0:00:00
print(neg.days, neg.seconds)          # -1 0
print(abs(neg))            # 1 day, 0:00:00
```

You can multiply, divide and compare:

```python
print(timedelta(minutes=90) * 2)                       # 3:00:00
print(timedelta(minutes=90) / timedelta(minutes=30))   # 3.0   (ratio)
print(timedelta(days=1) > timedelta(hours=23))         # True
```

---

## 4. Arithmetic

```python
d = date(2026, 10, 9)

print(d + timedelta(days=30))              # 2026-11-08
print(d - timedelta(days=9))               # 2026-09-30
print(date(2026, 12, 25) - d)              # 77 days, 0:00:00     ← a timedelta
print((date(2026, 12, 25) - d).days)       # 77

n = datetime(2026, 10, 9, 14, 5, 9, 123456)
print(n - datetime(2026, 10, 9, 10, 0))    # 4:05:09.123456
print(n + timedelta(hours=10))             # 2026-10-10 00:05:09.123456
```

The rules, summarised:

| Expression | Result |
|------------|--------|
| `date - date` | `timedelta` |
| `date ± timedelta` | `date` |
| `datetime - datetime` | `timedelta` |
| `datetime ± timedelta` | `datetime` |
| `date + date`, `date + 5` | **`TypeError`** (adding two dates is meaningless) |

```python
d + 5
```

```text
TypeError: unsupported operand type(s) for +: 'datetime.date' and 'int'
```

Comparison and sorting just work:

```python
print(d < date(2026, 12, 1))                             # True
print(sorted([date(2026, 5, 1), date(2025, 1, 1)]))      # [datetime.date(2025, 1, 1), datetime.date(2026, 5, 1)]
```

Dates are hashable, so they work as dict keys and in sets.

---

## 5. Replacing parts, and the "end of month" trap

```python
n = datetime(2026, 10, 9, 14, 5, 9)
print(n.replace(day=1, hour=0, minute=0, second=0))     # 2026-10-01 00:00:00
```

`replace` returns a **new** object (dates and datetimes are immutable).

`timedelta` has no "months" because months have different lengths. Adding a month by hand is a minefield:

```python
date(2026, 1, 31).replace(month=2)
```

```text
ValueError: day is out of range for month
```

A correct helper clamps the day to the month's length:

```python
import calendar
from datetime import date

def add_months(d, n):
    y, m = divmod(d.month - 1 + n, 12)
    y += d.year
    m += 1
    return d.replace(year=y, month=m, day=min(d.day, calendar.monthrange(y, m)[1]))

print(add_months(date(2026, 1, 31), 1))     # 2026-02-28
print(add_months(date(2026, 11, 30), 3))    # 2027-02-28
print(add_months(date(2024, 2, 29), 12))    # 2025-02-28
```

(The third-party `dateutil.relativedelta` does this for you, but the standard-library version above is enough to understand the problem.)

Useful `calendar` helpers:

```python
import calendar
print(calendar.monthrange(2026, 2))     # (calendar.SUNDAY, 28)  first weekday of month, number of days
                                        # (older Pythons show 6 instead of calendar.SUNDAY)
print(calendar.isleap(2024))            # True
print(calendar.month_name[10])          # October
```

ISO week numbers:

```python
print(date(2026, 10, 9).isocalendar())          # IsoCalendarDate(year=2026, week=41, weekday=5)
print(date(2026, 10, 9).isocalendar().week)     # 41
```

---

## 6. Converting to and from text

### `strftime` — datetime → string ("format time")

```python
n = datetime(2026, 10, 9, 14, 5, 9, 123456)

print(n.strftime("%Y-%m-%d %H:%M:%S"))    # 2026-10-09 14:05:09
print(n.strftime("%d %b %Y"))             # 09 Oct 2026
print(n.strftime("%A, %B %d"))            # Friday, October 09
print(n.strftime("%I:%M %p"))             # 02:05 PM
print(n.strftime("%y%m%d"))               # 261009
print(n.strftime("%j"))                   # 282      day of the year
print(n.strftime("%f"))                   # 123456   microseconds
```

| Code | Meaning | Code | Meaning |
|------|---------|------|---------|
| `%Y` | 4-digit year | `%H` | hour 00–23 |
| `%y` | 2-digit year | `%I` | hour 01–12 |
| `%m` | month 01–12 | `%M` | minute |
| `%d` | day 01–31 | `%S` | second |
| `%b` / `%B` | Oct / October | `%p` | AM / PM |
| `%a` / `%A` | Fri / Friday | `%f` | microseconds |
| `%j` | day of year | `%z` / `%Z` | UTC offset / zone name |

Two shortcuts: `n.isoformat()` and the f-string form `f"{n:%Y-%m-%d}"` (Lesson 76).

⚠️ **Windows note.** Codes that remove zero padding, like `%-d` (day without a leading zero), work on Linux/macOS but **not** on Windows (where the equivalent is `%#d`). To stay portable, build the part yourself: `f"{n.day} {n:%b}"`.

Month and weekday *names* depend on the **locale** of the machine.

### `strptime` — string → datetime ("parse time")

```python
p = datetime.strptime("2026-10-09 14:05", "%Y-%m-%d %H:%M")
print(p)                  # 2026-10-09 14:05:00
```

The format must match the text exactly:

```python
datetime.strptime("09/10/2026", "%Y-%m-%d")
```

```text
ValueError: time data '09/10/2026' does not match format '%Y-%m-%d'
```

### ISO 8601: the format to prefer

```python
print(n.isoformat())                         # 2026-10-09T14:05:09.123456
print(n.isoformat(timespec="seconds"))       # 2026-10-09T14:05:09
print(datetime.fromisoformat("2026-10-09T14:05:09"))          # 2026-10-09 14:05:09
print(date.fromisoformat("2026-10-09"))                       # 2026-10-09
print(datetime.fromisoformat("2026-10-09T14:05:09+05:30"))    # 2026-10-09 14:05:09+05:30
```

ISO 8601 (`2026-10-09T14:05:09+05:30`) is unambiguous and sortable as plain text. Use it for storing and exchanging dates (JSON, APIs, logs). Since Python 3.11, `fromisoformat` accepts most ISO 8601 spellings, including a trailing `Z`; older versions are stricter.

Bad input:

```python
datetime.fromisoformat("09/10/2026")
```

```text
ValueError: Invalid isoformat string: '09/10/2026'
```

---

## 7. Naive vs aware: the most important idea in this lesson

A `datetime` can be one of two kinds:

| | Has a time zone? | Meaning |
|---|---|---|
| **naive** | no (`tzinfo is None`) | "some clock reading, zone unknown" |
| **aware** | yes | "a specific instant in time" |

```python
naive = datetime(2026, 10, 9, 12, 0)
aware = datetime(2026, 10, 9, 12, 0, tzinfo=timezone.utc)

print(naive.tzinfo)         # None
print(aware.tzinfo)         # UTC
print(aware.utcoffset())    # 0:00:00
```

**Mixing them fails loudly, on purpose:**

```python
naive < aware
```

```text
TypeError: can't compare offset-naive and offset-aware datetimes
```

```python
aware - naive
```

```text
TypeError: can't subtract offset-naive and offset-aware datetimes
```

(Equality `naive == aware` doesn't raise; it is just `False`.)

Why does Python refuse? Because "12:00" with no zone could be any of 24+ real instants. Guessing would silently give wrong answers.

### `datetime.now()` is naive!

```python
print(datetime.now().tzinfo)               # None   ← naive local time
print(datetime.now(timezone.utc).tzinfo)   # UTC    ← aware
```

⚠️ **Rule of thumb for real applications:**

1. Store and compute in **UTC, aware** datetimes.
2. Convert to a local zone **only for display**.
3. Never use `datetime.utcnow()`. It returns a *naive* datetime pretending to be UTC, and is deprecated:

   ```text
   DeprecationWarning: datetime.datetime.utcnow() is deprecated and scheduled for removal in a future version. Use timezone-aware objects to represent datetimes in UTC: datetime.datetime.now(datetime.UTC).
   ```

   Write `datetime.now(timezone.utc)` (or `datetime.now(datetime.UTC)` on 3.11+).

---

## 8. Time zones with `zoneinfo`

```python
from zoneinfo import ZoneInfo

ist = ZoneInfo("Asia/Kolkata")
ny  = ZoneInfo("America/New_York")

a = datetime(2026, 10, 9, 12, 0, tzinfo=ist)
print(a)                                     # 2026-10-09 12:00:00+05:30
print(a.astimezone(timezone.utc))            # 2026-10-09 06:30:00+00:00
print(a.astimezone(ny))                      # 2026-10-09 02:30:00-04:00
print(a == a.astimezone(ny))                 # True  ← same instant, different clock reading
print(a - a.astimezone(ny))                  # 0:00:00
```

- `ZoneInfo("Region/City")` uses the IANA time zone database (the standard names like `Asia/Kolkata`).
- `.astimezone(tz)` **converts** an aware datetime to another zone (same instant, new clock reading).
- `replace(tzinfo=...)` or passing `tzinfo=` **attaches** a zone to a clock reading without converting. Don't mix them up.
- A fixed offset (no daylight-saving rules) can be made with `timezone(timedelta(hours=5, minutes=30))`.

> **Windows note.** Windows doesn't ship the IANA time zone database. If `ZoneInfo("Asia/Kolkata")` fails with `ZoneInfoNotFoundError`, install the data package into your virtual environment with CMD: `python -m pip install tzdata`. (This is a known requirement on Windows; it isn't needed on Linux/macOS.)

### Daylight saving time: wall clock vs real time

Arithmetic on aware datetimes uses the **wall clock**, which can mislead you across a DST change:

```python
before = datetime(2026, 3, 8, 1, 30, tzinfo=ny)      # 1:30 AM on the day clocks "spring forward"
print(before + timedelta(hours=1))
# 2026-03-08 02:30:00-05:00     ← 2:30 AM doesn't exist in New York that day!
```

At 2:00 AM clocks jump to 3:00 AM. The result `02:30 -05:00` is a nonexistent wall-clock time. For exact durations, go through UTC:

```python
print(before.astimezone(timezone.utc) + timedelta(hours=1))
# 2026-03-08 07:30:00+00:00     ← unambiguous
```

The other direction: when clocks fall back, a time like 1:30 AM happens **twice**. `fold` picks which one:

```python
print(datetime(2026, 11, 1, 1, 30, tzinfo=ny).utcoffset())            # -1 day, 20:00:00  (-4 hours, first occurrence)
print(datetime(2026, 11, 1, 1, 30, fold=1, tzinfo=ny).utcoffset())    # -1 day, 19:00:00  (-5 hours, second occurrence)
```

Lesson: **do arithmetic in UTC, display in local.**

---

## 9. Timestamps (seconds since 1970)

```python
ts = 1_760_000_000
print(datetime.fromtimestamp(ts, tz=timezone.utc))                # 2025-10-09 08:53:20+00:00
print(datetime(2026, 10, 9, tzinfo=timezone.utc).timestamp())     # 1791504000.0
```

Always pass `tz=` to `fromtimestamp`; without it you get a naive local time.

For **measuring elapsed time** in code, don't use `datetime.now()`. Use the monotonic clock, which never jumps backwards when the system clock is adjusted:

```python
import time
start = time.perf_counter()
# ... work ...
elapsed = time.perf_counter() - start     # float seconds
```

---

## 10. Dates in JSON and databases

JSON has no date type (Lesson 82). The usual contract is an **ISO 8601 string**:

```python
payload = {"created": datetime(2026, 10, 9, 12, 0, tzinfo=timezone.utc).isoformat()}
# {'created': '2026-10-09T12:00:00+00:00'}
back = datetime.fromisoformat(payload["created"])
```

SAP and many databases store dates as plain strings like `20261009` or `2026-10-09`. Parse them with `strptime(s, "%Y%m%d")` at the boundary and keep real `date` objects inside your program.

---

## ✅ Takeaways

- `date`, `time`, `datetime`, `timedelta`, plus time zones; `datetime - datetime` gives a `timedelta`.
- `timedelta.seconds` is the *remainder* after days; use `total_seconds()` for the full length.
- No "months" in `timedelta`: month arithmetic needs care (`replace(month=2)` on Jan 31 fails).
- `strftime` formats, `strptime` parses, `isoformat`/`fromisoformat` are the portable, preferred pair.
- **Naive** datetimes have no zone; **aware** ones do; mixing them in comparisons or subtraction raises `TypeError`.
- `datetime.now()` is naive; use `datetime.now(timezone.utc)`; avoid the deprecated `utcnow()`.
- `ZoneInfo` gives real time zones (on Windows install `tzdata`); `astimezone` converts, `replace(tzinfo=)` only attaches.
- DST makes wall-clock arithmetic risky; compute in UTC and convert for display.
- Store dates in JSON/databases as ISO 8601 strings.

---

## 🎯 Checkpoint 80

**Q1**

```python
from datetime import date, timedelta
d = date(2026, 3, 1)
print(d - timedelta(days=1))
print(date(2026, 12, 25) - date(2026, 12, 1))
```

**Q2**

```python
from datetime import timedelta
td = timedelta(hours=30)
print(td.days, td.seconds, td.total_seconds())
```

**Q3**

```python
from datetime import datetime
d = datetime(2026, 10, 9, 14, 5)
print(d.strftime("%d/%m/%Y %I:%M %p"))
print(datetime.strptime("2026-10-09", "%Y-%m-%d"))
```

**Q4**

```python
from datetime import datetime, timezone
a = datetime(2026, 1, 1, 12, 0)
b = datetime(2026, 1, 1, 12, 0, tzinfo=timezone.utc)
try:
    print(a < b)
except TypeError as e:
    print(e)
print(a == b)
```

**Q5**

```python
from datetime import datetime, timezone, timedelta
ist = timezone(timedelta(hours=5, minutes=30))
t = datetime(2026, 10, 9, 17, 30, tzinfo=ist)
print(t.astimezone(timezone.utc))
print(t.replace(tzinfo=timezone.utc))
```

**Q6**

```python
from datetime import date
print(date(2026, 10, 9).weekday(), date(2026, 10, 9).isoweekday())
try:
    date(2026, 2, 30)
except ValueError as e:
    print(e)
```

**Q7 — explain in words:** Why is `datetime.now()` risky in code that runs on servers in more than one country, and what do you use instead?

**Q8 — explain in words:** What is the difference between `dt.astimezone(tz)` and `dt.replace(tzinfo=tz)`?

**Q9 — explain in words:** Why are ISO 8601 strings the recommended way to move dates between systems?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
2026-02-28
24 days, 0:00:00
```

**Q2**

```text
1 21600 108000.0
```

30 hours = 1 day + 6 hours = 1 day + 21600 seconds.

**Q3**

```text
09/10/2026 02:05 PM
2026-10-09 00:00:00
```

**Q4**

```text
can't compare offset-naive and offset-aware datetimes
False
```

Ordering raises; equality quietly returns `False`.

**Q5**

```text
2026-10-09 12:00:00+00:00
2026-10-09 17:30:00+00:00
```

`astimezone` converts (17:30 at +05:30 is 12:00 UTC). `replace(tzinfo=...)` keeps the clock reading and just labels it UTC, a *different instant*.

**Q6**

```text
4 5
day is out of range for month
```

**Q7**

`now()` returns a **naive** local time with no zone information, so the same value means different instants in different places and breaks comparisons or storage. Use aware UTC datetimes: `datetime.now(timezone.utc)`, convert to a local zone only for display.

**Q8**

`astimezone` converts the *same instant* to another zone, changing the clock reading. `replace(tzinfo=...)` keeps the clock reading and swaps the label, which changes which instant it represents. Use `replace` only to attach a zone to a naive value you know belongs to that zone.

**Q9**

It is unambiguous (year first, 24-hour clock, explicit offset), language-neutral, and sorts correctly as plain text. Every major language and database can parse it.

</details>

**Next: Lesson 81 — `pathlib`. Paths as objects instead of fragile strings.**

---

# Lesson 81 — `pathlib`

File paths used to be strings glued together with `+` and `os.path.join`. That breaks on the first Windows/Linux difference (`\` vs `/`). `pathlib` (3.4+) turns a path into an **object** with methods, and it works the same on every operating system.

```python
from pathlib import Path
```

---

## 1. Building paths with `/`

```python
p = Path("projects") / "demo" / "data.csv"
print(p)                      # projects/demo/data.csv   (on Windows: projects\demo\data.csv)
print(Path("a", "b"))         # a/b
```

The `/` operator joins path pieces, using the right separator for your operating system. No more `"folder" + "\\" + "file"`.

⚠️ **If the right-hand side is an absolute path, it replaces everything before it:**

```python
print(Path("a") / "/abs")     # /abs      ← the "a" is thrown away
```

That is the same behaviour as `os.path.join`, and a classic source of bugs when joining user-supplied input. Never join untrusted input to a base directory without checking where the result ends up.

Common starting points:

```python
Path.cwd()                          # current working directory
Path.home()                         # the user's home folder
Path(__file__).resolve().parent     # the folder containing THIS script
```

The last one is the reliable way to find files that sit **next to your script**, regardless of where you ran it from.

---

## 2. Taking a path apart

Use `PureWindowsPath` to see Windows-style results on any machine:

```python
from pathlib import PureWindowsPath

pw = PureWindowsPath(r"C:\Users\John\proj\data.tar.gz")

print(pw.name)        # data.tar.gz       last component
print(pw.stem)        # data.tar          name without the LAST suffix
print(pw.suffix)      # .gz               last suffix
print(pw.suffixes)    # ['.tar', '.gz']   all suffixes
print(pw.parent)      # C:\Users\John\proj
print(pw.parts)       # ('C:\\', 'Users', 'John', 'proj', 'data.tar.gz')
print(pw.drive)       # C:
print(pw.anchor)      # C:\
```

```text
 C:\Users\John\proj\data.tar.gz
 ├──┘ │               │    │
 │    │               │    └── .suffix  = ".gz"
 │    │               └─────── .stem    = "data.tar"
 │    └─────────────────────── .parent  = C:\Users\John\proj
 └──────────────────────────── .drive / .anchor
```

Edge cases worth knowing:

```python
print(Path("file.tar.gz").suffix, Path("file.tar.gz").suffixes)   # .gz ['.tar', '.gz']
print(Path(".bashrc").suffix == "", Path(".bashrc").stem)          # True .bashrc   (a leading dot is not a suffix)
print(Path("x/").name)                                             # x   (trailing slash ignored)
print(Path(""))                                                    # .   (empty path means current dir)
```

Going up the tree:

```python
from pathlib import PurePosixPath

pp = PurePosixPath("/home/john/file.txt")
print(pp.parents[0])          # /home/john
print(pp.parents[1])          # /home
print(list(pp.parents))       # [/home/john, /home, /]
print(pp.relative_to("/home"))   # john/file.txt
print(pp.is_absolute())       # True
```

### Pure vs concrete paths

| Class | Touches the disk? | Use for |
|-------|:----------------:|---------|
| `PurePath`, `PurePosixPath`, `PureWindowsPath` | no | manipulating path **strings** (any OS rules) |
| `Path` (becomes `PosixPath` or `WindowsPath`) | **yes** | the real thing: read, write, list |

On your Windows machine `Path(...)` is a `WindowsPath`, which matches Windows rules: case-insensitive, backslash separators, drive letters.

```python
print(PureWindowsPath("A.TXT") == PureWindowsPath("a.txt"))     # True   Windows ignores case
print(PurePosixPath("A.TXT") == PurePosixPath("a.txt"))         # False  Linux is case-sensitive
```

---

## 3. Changing parts (returns a new path)

```python
print(Path("report.csv").with_suffix(".json"))        # report.json
print(pw.with_suffix(".zip"))                         # C:\Users\John\proj\data.tar.zip   (replaces only the LAST suffix)
print(pw.with_name("x.txt"))                          # C:\Users\John\proj\x.txt
print(Path("a/b/c.txt").parent.parent)                # a
print(Path("a/b/c/").is_relative_to("a"))             # True   (3.9+)
print(Path("a/b/c").relative_to("a"))                 # b/c
print(PureWindowsPath(r"C:\a\b").as_posix())          # C:/a/b
```

Paths are **immutable**; every "change" gives a new object. They are also hashable and comparable, so they work as dict keys.

---

## 4. Reading and writing files

```python
f = Path("notes.txt")

n = f.write_text("hello\nworld\n", encoding="utf-8")
print(n)                                               # 12   characters written
print(f.read_text(encoding="utf-8").splitlines())      # ['hello', 'world']

Path("data.bin").write_bytes(b"\x00\x01")
print(Path("data.bin").read_bytes())                   # b'\x00\x01'
```

⚠️ **Always pass `encoding="utf-8"`.** If you leave it out, Python uses the machine's default text encoding, which on Windows is often *not* UTF-8, and accented or non-English text can come out wrong (or fail) when the same program runs on another machine.

For large files, or to append, use `open()`:

```python
with f.open("a", encoding="utf-8") as fh:
    fh.write("more\n")
```

`write_text` and `read_text` read/write the whole file at once; fine for small files, wasteful for gigabytes. (The `with` statement is Phase 3, Lesson 51.)

`Path` objects are accepted by `open()` and by most of the standard library.

---

## 5. Asking questions about a path

```python
f = Path("notes.txt")

print(f.exists())          # True/False
print(f.is_file())         # True if it is a file
print(f.is_dir())          # True if it is a directory
print(f.stat().st_size)    # size in bytes
print(f.stat().st_mtime)   # last modified (seconds since 1970)
print(f.resolve())         # absolute path with .. and . cleaned up
```

`resolve()` also normalises `..`:

```python
print(Path("/tmp/x/../y").resolve())     # /tmp/y   (on Linux)
```

⚠️ `exists()` followed by an action has a tiny race: another program can delete the file in between. Often it is simpler (and safer) to just try the action and catch `FileNotFoundError`, the "EAFP" style from Phase 3.

---

## 6. Folders: create, list, search

```python
base = Path("demo")

(base / "sub" / "deep").mkdir(parents=True)       # creates demo, demo/sub, demo/sub/deep
```

| Argument | Effect |
|----------|--------|
| `parents=True` | create missing parent folders too (like `mkdir -p`) |
| `exist_ok=True` | don't fail if it already exists |

```python
(base / "sub").mkdir()
```

```text
FileExistsError: [Errno 17] File exists: 'demo/sub'
```

```python
(base / "sub").mkdir(exist_ok=True)        # ✅ quietly does nothing
```

The idiom you will type most often: `path.mkdir(parents=True, exist_ok=True)`.

### Listing

```python
(base / "notes.txt").write_text("x")
(base / "sub" / "a.py").write_text("x")
(base / "sub" / "deep" / "b.py").write_text("y")

print(sorted(p.name for p in base.iterdir()))              # ['notes.txt', 'sub']   one level only
print(sorted(p.name for p in base.glob("*.txt")))          # ['notes.txt']
print(sorted(str(p.relative_to(base)) for p in base.rglob("*.py")))
# ['sub/a.py', 'sub/deep/b.py']      (Windows shows sub\a.py ...)
```

| Method | Searches |
|--------|----------|
| `iterdir()` | the immediate contents of a folder |
| `glob("*.txt")` | one folder, by pattern |
| `rglob("*.py")` | the folder **and all subfolders** (same as `glob("**/*.py")`) |

⚠️ The order of `iterdir()`/`glob()` results is arbitrary, so wrap them in `sorted(...)` if order matters. All three return lazy iterators.

---

## 7. Renaming and deleting

```python
g = f.with_name("renamed.txt")
f.rename(g)             # move/rename
g.replace(f)            # rename, overwriting any existing target

f.unlink()              # delete a file
f.unlink(missing_ok=True)       # 3.8+: no error if it's already gone
```

```python
f.unlink()            # when the file does not exist
```

```text
FileNotFoundError: [Errno 2] No such file or directory: 'notes.txt'
```

`rmdir()` removes only **empty** folders:

```python
(base / "sub").rmdir()       # folder not empty
```

```text
OSError: [Errno 39] Directory not empty: 'demo/sub'
```

(On Windows the numbers and text differ, for example `[WinError 145] The directory is not empty`, but the error class is the same `OSError`.)

To delete a whole tree, use the standard library's `shutil`:

```python
import shutil
shutil.rmtree(base)
```

⚠️ `rmtree` is permanent: there is no recycle bin. Double-check the path before running it.

In CMD you would do the equivalent with `rmdir /s /q demo`.

---

## 8. A small real example

Count the lines of Python code in a project:

```python
from pathlib import Path

root = Path(".")
total = 0
for py in root.rglob("*.py"):
    if ".venv" in py.parts:          # skip the virtual environment
        continue
    total += len(py.read_text(encoding="utf-8").splitlines())
print("lines of Python:", total)
```

`py.parts` is a tuple of path components, which makes "is this under `.venv`?" a clean test.

---

## 9. Windows details to remember

1. **Backslashes in string literals** are escape characters:

   ```python
   "C:\new\table.txt"       # ❌ \n is a newline, \t is a tab
   r"C:\new\table.txt"      # ✅ raw string
   Path("C:/new/table.txt") # ✅ forward slashes work on Windows too
   ```

2. Drive letters, UNC paths (`\\server\share`) and case-insensitivity are handled by `WindowsPath`.
3. Maximum path length (260 characters by default) can bite deep project trees.
4. Always use `/` or `Path` objects in your code and let pathlib produce the separators.

---

## 10. `os.path` equivalents

You'll still see older code. Rough translation:

| Old (`os` / `os.path`) | `pathlib` |
|------------------------|-----------|
| `os.path.join(a, b)` | `Path(a) / b` |
| `os.path.basename(p)` | `Path(p).name` |
| `os.path.dirname(p)` | `Path(p).parent` |
| `os.path.splitext(p)` | `Path(p).stem` / `.suffix` |
| `os.path.exists(p)` | `Path(p).exists()` |
| `os.path.isfile(p)` | `Path(p).is_file()` |
| `os.listdir(p)` | `Path(p).iterdir()` |
| `os.makedirs(p, exist_ok=True)` | `Path(p).mkdir(parents=True, exist_ok=True)` |
| `os.getcwd()` | `Path.cwd()` |
| `os.remove(p)` | `Path(p).unlink()` |
| `glob.glob("*.py")` | `Path(".").glob("*.py")` |

Any API wanting a plain string accepts `os.fspath(path)` or `str(path)`.

---

## ✅ Takeaways

- `Path("a") / "b"` joins paths portably; an absolute right-hand side replaces the left.
- Know the parts: `.name`, `.stem`, `.suffix`, `.suffixes`, `.parent`, `.parts`, `.drive`; use `with_suffix`, `with_name`, `relative_to`.
- `Path` touches the disk; `PurePath` classes only manipulate path text. Windows paths ignore case; Linux paths don't.
- `read_text` / `write_text` / `read_bytes` / `write_bytes`: always specify `encoding="utf-8"` for text.
- `mkdir(parents=True, exist_ok=True)`; `iterdir`, `glob`, `rglob` list lazily and in arbitrary order.
- `unlink(missing_ok=True)`, `rmdir()` (empty only), `shutil.rmtree` (everything, permanently).
- On Windows use raw strings or forward slashes in literals.
- `Path(__file__).resolve().parent` finds files next to your script.

---

## 🎯 Checkpoint 81

**Q1**

```python
from pathlib import PurePosixPath
p = PurePosixPath("/data/reports/q3.final.csv")
print(p.name, p.stem, p.suffix)
print(p.suffixes)
print(p.parent)
```

**Q2**

```python
from pathlib import PurePosixPath
print(PurePosixPath("a") / "b" / "c.txt")
print(PurePosixPath("a") / "/etc")
```

**Q3**

```python
from pathlib import PurePosixPath
print(PurePosixPath("report.csv").with_suffix(".json"))
print(PurePosixPath("a.tar.gz").with_suffix(".zip"))
```

**Q4**

```python
from pathlib import PureWindowsPath, PurePosixPath
print(PureWindowsPath("A.TXT") == PureWindowsPath("a.txt"))
print(PurePosixPath("A.TXT") == PurePosixPath("a.txt"))
```

**Q5**

```python
from pathlib import Path
p = Path("nope.txt")
print(p.exists())
try:
    p.read_text(encoding="utf-8")
except FileNotFoundError:
    print("missing")
```

**Q6 — explain in words:** What does `Path("out/logs/2026").mkdir(parents=True, exist_ok=True)` do, and why are both arguments useful?

**Q7 — explain in words:** Why should you give `encoding="utf-8"` to `read_text`/`write_text`?

**Q8 — explain in words:** What's the difference between `glob("*.py")` and `rglob("*.py")`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
q3.final.csv q3.final .csv
['.final', '.csv']
/data/reports
```

**Q2**

```text
a/b/c.txt
/etc
```

**Q3**

```text
report.json
a.tar.zip
```

Only the last suffix is replaced.

**Q4**

```text
True
False
```

**Q5**

```text
False
missing
```

**Q6**

It creates `out`, `out/logs` and `out/logs/2026` as needed. `parents=True` creates missing intermediate folders; `exist_ok=True` makes it succeed quietly if the folder is already there, so the line is safe to run repeatedly.

**Q7**

Without it, Python uses the machine's default encoding (often not UTF-8 on Windows), so non-ASCII text can be corrupted or fail, and behaviour differs between machines. Being explicit makes the program behave identically everywhere.

**Q8**

`glob("*.py")` searches only the given folder; `rglob("*.py")` also searches all subfolders recursively (equivalent to `glob("**/*.py")`).

</details>

**Next: Lesson 82 — `json`. Turning Python data into text for APIs and files, and back.**

---

# Lesson 82 — `json`

JSON (JavaScript Object Notation) is the language of web APIs, config files, logs, and LLM tool calls. You know it from JavaScript. Python's `json` module converts between **JSON text** and **Python objects**.

```python
import json
```

---

## 1. The four main functions

| Function | Direction | Works with |
|----------|-----------|------------|
| `json.dumps(obj)` | Python → JSON | returns a **str** ("dump **s**tring") |
| `json.loads(text)` | JSON → Python | takes a **str** ("load **s**tring") |
| `json.dump(obj, file)` | Python → JSON | writes to an open **file** |
| `json.load(file)` | JSON → Python | reads from an open **file** |

The mnemonic: the **s** means *string*. Without the s, it's a file.

```python
obj = {"name": "John", "age": 30, "tags": ["a", "b"], "ok": True, "none": None, "pi": 3.14}

s = json.dumps(obj)
print(s)
print(type(s))
```

Output:

```text
{"name": "John", "age": 30, "tags": ["a", "b"], "ok": true, "none": null, "pi": 3.14}
<class 'str'>
```

Notice what changed on the way out: `True` → `true`, `None` → `null`, and strings use **double quotes**. Now back:

```python
back = json.loads(s)
print(back == obj)          # True
print(back is obj)          # False   a brand-new object
```

---

## 2. The type mapping

```text
  Python                    JSON
  ───────────────           ─────────
  dict                 ↔    object   { }
  list, tuple          →    array    [ ]       (JSON arrays load back as list)
  str                  ↔    string
  int, float           ↔    number
  True / False         ↔    true / false
  None                 ↔    null
```

| Python → JSON → Python | You get back |
|------------------------|--------------|
| `{"a": 1}` | `{"a": 1}` ✅ |
| `(1, 2)` | `[1, 2]` — **tuple becomes list** |
| `{1: "a"}` | `{"1": "a"}` — **int key becomes str** |
| `{True: "x", None: "n", 2.5: "f"}` | keys become `"true"`, `"null"`, `"2.5"` |
| `1.0` | `1.0` ✅ (stays a float) |
| `{1, 2}` (set) | ❌ error |
| `datetime(...)` | ❌ error |

```python
print(json.dumps((1, 2)))              # [1, 2]
print(json.loads("[1, 2]"))            # [1, 2]            a list, not a tuple
print(json.loads(json.dumps({1: "a"})))    # {'1': 'a'}     the key is now a string!
print(json.dumps({True: "x", None: "n", 2.5: "f"}))   # {"true": "x", "null": "n", "2.5": "f"}
```

⚠️ **JSON object keys are always strings.** A dict with int keys does not survive a round trip with the same keys.

What JSON text produces on the Python side:

```python
print(json.loads('{"a": 1, "b": [true, false, null], "c": 1.5e2, "d": "é"}'))
# {'a': 1, 'b': [True, False, None], 'c': 150.0, 'd': 'é'}

print(json.loads("5"), json.loads('"str"'), json.loads(" [1 , 2 ] "))     # 5 str [1, 2]
```

Any JSON value is valid at the top level, not only objects. Numbers without a decimal point or exponent become `int` (arbitrarily large ones too: `json.loads("12345678901234567890")` is exact); numbers with `.` or `e` become `float`.

---

## 3. Making JSON readable: `indent`, `sort_keys`, `separators`

```python
print(json.dumps(obj, indent=2))
```

```text
{
  "name": "John",
  "age": 30,
  "tags": [
    "a",
    "b"
  ],
  "ok": true,
  "none": null,
  "pi": 3.14
}
```

```python
print(json.dumps(obj, sort_keys=True, separators=(",", ":")))
# {"age":30,"name":"John","none":null,"ok":true,"pi":3.14,"tags":["a","b"]}
```

| Option | Effect |
|--------|--------|
| `indent=2` | pretty-print with 2-space indents (great for files you read) |
| `sort_keys=True` | alphabetical keys (stable output; good for diffs and hashing) |
| `separators=(",", ":")` | compact output with no spaces (smaller payloads) |

---

## 4. Non-ASCII text: `ensure_ascii`

```python
print(json.dumps("é"))                        # "\u00e9"
print(json.dumps("é", ensure_ascii=False))    # "é"
print(json.dumps("a\nb\"c"))                  # "a\nb\"c"     special characters are escaped
```

By default non-ASCII characters are written as `\uXXXX` escapes. Valid JSON, but unreadable. Pass `ensure_ascii=False` when you want real characters (and write the file with `encoding="utf-8"`).

---

## 5. Files

```python
data = {"name": "John", "scores": [1, 2, 3]}

with open("data.json", "w", encoding="utf-8") as fh:
    json.dump(data, fh, indent=2, ensure_ascii=False)

with open("data.json", encoding="utf-8") as fh:
    loaded = json.load(fh)

print(loaded == data)          # True
```

With `pathlib` (Lesson 81), it's shorter:

```python
from pathlib import Path
Path("data.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
loaded = json.loads(Path("data.json").read_text(encoding="utf-8"))
```

Windows tip: always give `encoding="utf-8"`. JSON files are UTF-8 by standard.

---

## 6. Bad JSON: `JSONDecodeError`

```python
json.loads("{'a': 1}")             # single quotes
```

```text
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```

```python
json.loads('{"a": 1,}')            # trailing comma
```

```text
json.decoder.JSONDecodeError: Illegal trailing comma before end of object: line 1 column 8 (char 7)
```

```python
json.loads("")                     # empty input
```

```text
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
```

(The wording of these messages varies a little between Python versions.)

`JSONDecodeError` is a subclass of `ValueError` (Phase 3, Lesson 53) and carries details:

```python
try:
    json.loads('{"a": 1,}')
except json.JSONDecodeError as e:
    print(e.msg, e.lineno, e.colno, e.pos)       # Illegal trailing comma before end of object 1 8 7
    print(isinstance(e, ValueError))             # True
```

JSON is stricter than Python or JavaScript literals:

| Valid in Python | Valid in JSON? |
|-----------------|:--------------:|
| `'single quotes'` | ❌ must be `"double"` |
| trailing commas | ❌ |
| comments | ❌ |
| `True`, `None` | ❌ must be `true`, `null` |
| `{1: "a"}` (int keys) | ❌ keys must be strings |

Duplicated keys are not an error: the **last one wins**:

```python
print(json.loads('{"a":1,"a":2}'))      # {'a': 2}
```

Always wrap parsing of *external* text in `try/except json.JSONDecodeError`.

---

## 7. What can't be serialised (and how to fix it)

```python
json.dumps({1, 2})
```

```text
TypeError: Object of type set is not JSON serializable
```

```python
from datetime import datetime
json.dumps({"d": datetime(2026, 1, 1)})
```

```text
TypeError: Object of type datetime is not JSON serializable
```

JSON only knows the basic types. For everything else you teach `dumps` what to do with the `default=` hook: a function called **only for objects it can't handle**:

```python
from datetime import date, datetime

def enc(o):
    if isinstance(o, (datetime, date)):
        return o.isoformat()
    if isinstance(o, set):
        return sorted(o)
    raise TypeError(f"not serializable: {type(o).__name__}")

print(json.dumps({"d": date(2026, 1, 1), "s": {3, 1}}, default=enc))
# {"d": "2026-01-01", "s": [1, 3]}
```

Always `raise TypeError` for unknown types (don't silently return something), or bugs will hide.

The quick and dirty `default=str` works too (`{"d": "2026-01-01 00:00:00"}`) but loses control over the format.

A reusable alternative is a custom encoder class:

```python
class Enc(json.JSONEncoder):
    def default(self, o):
        if isinstance(o, set):
            return list(o)
        return super().default(o)         # lets the base class raise TypeError

print(json.dumps({"s": {1}}, cls=Enc))    # {"s": [1]}
```

### Dataclasses and Enums

```python
from dataclasses import dataclass, asdict

@dataclass
class U:
    name: str
    age: int

print(json.dumps(asdict(U("a", 1))))                    # {"name": "a", "age": 1}
print(U(**json.loads('{"name": "b", "age": 2}')))       # U(name='b', age=2)
```

`asdict` (Lesson 72) converts a dataclass into a dict, and `U(**dict)` turns a dict back into the dataclass. `StrEnum`/`IntEnum` members (Lesson 73) serialise directly; plain `Enum` members don't, so dump `.value`.

---

## 8. Reading JSON into richer Python objects

`loads` can transform values as they are parsed:

```python
from decimal import Decimal

print(json.loads("[1.1]", parse_float=Decimal))       # [Decimal('1.1')]   exact decimals for money
```

`object_hook` is called on every JSON object (as a dict) and can return anything:

```python
obj = json.loads('{"x": 1}', object_hook=lambda d: type("O", (), d)())
print(obj.x)                  # 1
```

---

## 9. Special values: NaN and Infinity

```python
print(json.dumps(float("nan")))              # NaN          ← NOT valid standard JSON!
print(json.loads("NaN"))                     # nan
```

Python's `json` writes `NaN`/`Infinity`, which strict parsers in other languages (including browsers' `JSON.parse`) reject. To be safe:

```python
json.dumps(float("nan"), allow_nan=False)
```

```text
ValueError: Out of range float values are not JSON compliant: nan
```

Replace `NaN` with `None` before sending data to other systems.

---

## 10. JSON Lines (`.jsonl`)

For logs and large datasets, store **one JSON object per line** so a file can be streamed without loading it all:

```python
lines = [json.dumps({"i": i}) for i in range(3)]
print("\n".join(lines))
# {"i": 0}
# {"i": 1}
# {"i": 2}
print([json.loads(l)["i"] for l in lines])      # [0, 1, 2]
```

Reading a big `.jsonl` file: `for line in open(...): record = json.loads(line)`.

---

## 11. Typed JSON and validation

`json.loads` returns plain dicts and lists with no checking. To describe the *expected* shape, annotate with a `TypedDict` (Lesson 69). To actually **validate and convert** untrusted JSON, use a validation library such as **Pydantic** (Phase 6), which builds on the type hints you learned in this phase.

---

## ✅ Takeaways

- `dumps`/`loads` work with **strings**; `dump`/`load` work with **files**.
- Mapping: dict↔object, list/tuple→array, str, int/float, `True`→`true`, `None`→`null`.
- Round-trip surprises: tuples become lists, int keys become strings, sets and datetimes fail.
- `indent`, `sort_keys`, `separators`, `ensure_ascii=False` control the output.
- Invalid input raises `json.JSONDecodeError` (a `ValueError`); always guard external JSON.
- Use `default=` (or a `JSONEncoder` subclass) to serialise custom types; raise `TypeError` for unknown ones.
- `asdict(dataclass)` ↔ `U(**dict)`; use `.value` for plain Enums.
- `NaN` is accepted by Python but isn't standard JSON; `allow_nan=False` catches it.
- Use ISO 8601 strings for dates, UTF-8 for files, JSON Lines for streams.

---

## 🎯 Checkpoint 82

**Q1**

```python
import json
print(json.dumps({"ok": True, "n": None, "t": (1, 2)}))
```

**Q2**

```python
print(json.loads(json.dumps({1: "a", 2: "b"})))
```

**Q3**

```python
print(json.loads('[1, 2.0, "x", null, true]'))
```

**Q4**

```python
try:
    json.loads("{'a': 1}")
except json.JSONDecodeError:
    print("bad json")
```

**Q5**

```python
print(json.dumps({"b": 1, "a": 2}, sort_keys=True))
print(json.dumps("é"))
print(json.dumps("é", ensure_ascii=False))
```

**Q6**

```python
from datetime import date

def enc(o):
    if isinstance(o, date):
        return o.isoformat()
    raise TypeError("nope")

print(json.dumps({"d": date(2026, 1, 1)}, default=enc))
```

**Q7**

```python
print(json.loads('{"a": 1, "a": 2}'))
```

**Q8 — explain in words:** What's the difference between `json.dump` and `json.dumps`?

**Q9 — explain in words:** A dict `{1: "a"}` goes through `dumps` and then `loads`. What do you get back and why?

**Q10 — explain in words:** Why must the `default=` function end with `raise TypeError(...)` rather than returning `None` for unknown types?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{"ok": true, "n": null, "t": [1, 2]}
```

**Q2**

```text
{'1': 'a', '2': 'b'}
```

JSON object keys are always strings.

**Q3**

```text
[1, 2.0, 'x', None, True]
```

**Q4**

```text
bad json
```

**Q5**

```text
{"a": 2, "b": 1}
"\u00e9"
"é"
```

**Q6**

```text
{"d": "2026-01-01"}
```

**Q7**

```text
{'a': 2}
```

The last duplicate wins.

**Q8**

`dumps` returns a JSON **string**; `dump` writes JSON to an open **file object** (and returns nothing). The `s` stands for string.

**Q9**

`{'1': 'a'}`: the key becomes the string `"1"`, because JSON object keys must be strings, and `loads` returns what the text contains.

**Q10**

Returning `None` would silently write `null` for any unsupported object, hiding bugs and losing data. Raising `TypeError` makes unsupported types fail loudly, exactly like the built-in behaviour.

</details>

**Next: Lesson 83 — `re`. Regular expressions: searching and rewriting text by pattern.**

---

# Lesson 83 — `re`

String methods (`in`, `split`, `startswith`, `replace`) handle fixed text. A **regular expression** (regex) describes a *pattern*: "a 4-digit year", "something that looks like an email", "a log line with an IP address and a status code". The `re` module searches, extracts and rewrites text by pattern.

```python
import re
```

⚠️ Regex is powerful and easy to overuse. If `"shipped" in line` or `line.split(",")` solves it, use that. Reach for `re` when the structure of the text is the point.

---

## 1. Always use raw strings for patterns

Compare these:

```python
print("\b" == "\x08")        # True   ← in a normal string, \b is a BACKSPACE character!
print(r"\b")                 # \b     ← raw string: backslash kept as typed
print(len(r"\d"), len("\n")) # 2 1
```

Regex has its own backslash codes (`\d`, `\b`, `\w`, `\s`). A normal string would interpret some of them first (`\b` → backspace, `\n` → newline). Prefix with `r` so the backslashes reach the regex engine untouched:

```python
print(re.findall(r"\bcat\b", "cat"))          # ['cat']   ✅
print(re.findall("\bcat\b", "cat"))           # []        ❌ it searched for backspace+cat+backspace
```

**Habit: every regex pattern is written `r"..."`.**

---

## 2. The three search functions: `match`, `search`, `fullmatch`

```python
s = "Order 123 shipped to Chennai on 2026-10-09; order 456 pending."

print(re.match(r"Order", s))
print(re.match(r"shipped", s))
print(re.search(r"shipped", s))
print(re.fullmatch(r"\d+", "123"))
print(re.fullmatch(r"\d+", "123a"))
```

Output:

```text
<re.Match object; span=(0, 5), match='Order'>
None
<re.Match object; span=(10, 17), match='shipped'>
<re.Match object; span=(0, 3), match='123'>
None
```

| Function | Matches |
|----------|---------|
| `re.match(p, s)` | only at the **start** of the string |
| `re.search(p, s)` | **anywhere** (first occurrence) |
| `re.fullmatch(p, s)` | the **entire** string |

Each returns a **match object** on success, or `None`. This is the single biggest beginner trap:

```python
re.match("a", "b").group()
```

```text
AttributeError: 'NoneType' object has no attribute 'group'
```

Always test for `None` first. The walrus (Lesson 75) is perfect here:

```python
if (m := re.search(r"(\d+)", "abc 42")):
    print(int(m.group(1)))        # 42
```

---

## 3. The match object

```python
m = re.search(r"(\d+) shipped", s)

print(m.group())       # 123 shipped     the whole match (same as group(0))
print(m.group(1))      # 123             the first (...) group
print(m.groups())      # ('123',)        all groups
print(m.start(), m.end(), m.span())     # 6 17 (6, 17)
```

A group index that doesn't exist raises `IndexError: no such group`.

---

## 4. The pattern language, part 1: characters

| Pattern | Matches |
|---------|---------|
| `abc` | exactly those characters |
| `.` | any one character (except newline) |
| `\d` / `\D` | a digit / a non-digit |
| `\w` / `\W` | a "word" character (letter, digit, underscore) / its opposite |
| `\s` / `\S` | whitespace / non-whitespace |
| `[abc]` | any one of a, b, c |
| `[a-z0-9]` | a range |
| `[^0-9]` | anything **except** digits |
| `\.` | a literal dot (escape special characters with `\`) |

```python
print(re.findall(r"[A-Za-z]+", "ab12cd"))        # ['ab', 'cd']
print(re.findall(r"[^0-9]+", "ab12cd"))          # ['ab', 'cd']
print(re.findall(r"colou?r", "color colour"))    # ['color', 'colour']
```

## 5. The pattern language, part 2: how many

| Pattern | Meaning |
|---------|---------|
| `?` | 0 or 1 |
| `*` | 0 or more |
| `+` | 1 or more |
| `{3}` | exactly 3 |
| `{2,4}` | 2 to 4 |
| `{2,}` | 2 or more |

```python
print(re.findall(r"\d+", s))              # ['123', '2026', '10', '09', '456']
print(re.findall(r"\d{4}-\d{2}-\d{2}", s))   # ['2026-10-09']
```

## 6. The pattern language, part 3: positions

| Pattern | Meaning |
|---------|---------|
| `^` | start of string (or line with `re.M`) |
| `$` | end of string (or line with `re.M`) |
| `\b` | a word boundary (between `\w` and non-`\w`) |
| `\B` | not a word boundary |

```python
print(re.findall(r"\bcat\b", "cat concat cat."))     # ['cat', 'cat']   whole word only
print(re.findall(r"\Bcat", "cat concat"))            # ['cat']          "cat" inside a word
```

⚠️ **`$` also matches just before a trailing newline:**

```python
print(re.search(r"^\d+$", "12\n") is not None)       # True   ← surprise!
print(re.search(r"^\d+\Z", "12\n"))                  # None   \Z = the true end
print(re.fullmatch(r"\d+", "12\n"))                  # None   fullmatch is exact
```

For validating a whole string, prefer `fullmatch`.

---

## 7. Groups: capture parts of the match

Parentheses `(...)` capture.

```python
print(re.findall(r"(\d{4})-(\d{2})-(\d{2})", s))      # [('2026', '10', '09')]
```

`findall` has a rule you must memorise:

| Pattern has... | `findall` returns |
|----------------|-------------------|
| no groups | list of the **whole matches** |
| one group | list of that group's text |
| several groups | list of **tuples** of the groups |

### Named groups: much more readable

```python
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", s)
print(m.group("year"), m["month"])       # 2026 10
print(m.groupdict())                     # {'year': '2026', 'month': '10', 'day': '09'}
```

### Non-capturing groups `(?:...)`

Group for repetition **without** capturing:

```python
print(re.findall(r"(?:ab)+", "ababab ab"))     # ['ababab', 'ab']
print(re.findall(r"(ab)+", "ababab ab"))       # ['ab', 'ab']      ← findall returns the group, not the whole match!
```

### Optional groups and defaults

```python
m = re.match(r"(a)?(b)", "b")
print(m.groups())                    # (None, 'b')
print(m.groups(default="-"))         # ('-', 'b')
```

### Back-references: match the same text again

```python
print(re.search(r"(\w+) \1", "hello hello world").group())    # hello hello
print(re.search(r"(?P<w>\w+) (?P=w)", "go go").group())       # go go
print(re.findall(r"(\w)\1", "aabbcd"))                        # ['a', 'b']   doubled letters
```

---

## 8. Greedy vs lazy

By default `+`, `*`, `?` are **greedy**: they grab as much as they can.

```python
html = "<b>bold</b> and <i>it</i>"

print(re.findall(r"<.+>", html))        # ['<b>bold</b> and <i>it</i>']   one giant match!
print(re.findall(r"<.+?>", html))       # ['<b>', '</b>', '<i>', '</i>']  lazy: as little as possible
print(re.findall(r"<[^>]+>", html))     # ['<b>', '</b>', '<i>', '</i>']  explicit: "anything but >"
```

```text
 <.+>  on  <b>bold</b> and <i>it</i>
       greedy: the .+ runs to the END, then backs off just enough to find a ">"
 <.+?> on  <b>bold</b> ...
       lazy: grows one character at a time and stops at the FIRST ">"
```

Add `?` after a quantifier to make it lazy: `+?`, `*?`, `??`, `{2,3}?`. Often `[^>]+` ("not the closing character") is even clearer and faster.

```python
print(re.findall(r"a{2,3}", "aaaaaaa"))     # ['aaa', 'aaa']
print(re.findall(r"a{2,3}?", "aaaaaaa"))    # ['aa', 'aa', 'aa']
print(re.findall(r"\d*", "a12"))            # ['', '12', '']   * can match EMPTY text
```

---

## 9. Alternatives and lookarounds

`|` means "or":

```python
print(re.findall(r"cat|dog", "cat dog bird"))       # ['cat', 'dog']
```

**Lookaround** checks surrounding text without consuming it:

| Syntax | Meaning |
|--------|---------|
| `(?=...)` | followed by ... |
| `(?!...)` | **not** followed by ... |
| `(?<=...)` | preceded by ... |
| `(?<!...)` | **not** preceded by ... |

```python
print(re.findall(r"\d+(?= USD)", "10 USD 20 EUR"))     # ['10']     numbers followed by " USD"
print(re.findall(r"(?<=\$)\d+", "$10 20"))             # ['10']     numbers preceded by "$"
print(re.findall(r"\d+(?! USD)", "10 USD 20 EUR"))     # ['1', '20']  ← careful! see below
print(re.findall(r"(?<!\$)\b\d+", "$10 20"))           # ['20']
```

Note the third result: `\d+(?! USD)` matched just `1` from `10`, because `1` isn't followed by " USD" (the `0` is). Regex tries the shorter backtracked match. Lesson: when negative lookahead gives odd results, add `\b` (a word boundary) to anchor.

---

## 10. Flags

Flags change how a pattern behaves. Combine with `|`.

```python
print(re.findall(r"^\w+", "one\ntwo"))               # ['one']
print(re.findall(r"^\w+", "one\ntwo", re.M))         # ['one', 'two']    MULTILINE: ^ and $ per line
print(re.search(r"a.b", "a\nb"))                     # None
print(re.search(r"a.b", "a\nb", re.S))               # matches    DOTALL: . also matches newline
print(re.match(r"HELLO", "hello", re.I))             # matches    IGNORECASE
```

| Flag | Short | Effect |
|------|-------|--------|
| `re.IGNORECASE` | `re.I` | case-insensitive |
| `re.MULTILINE` | `re.M` | `^`/`$` match at each line |
| `re.DOTALL` | `re.S` | `.` matches newlines |
| `re.VERBOSE` | `re.X` | allow whitespace and comments in the pattern |
| `re.ASCII` | `re.A` | `\w`, `\d` match ASCII only |

`re.VERBOSE` makes long patterns readable:

```python
p = re.compile(r"""
    (?P<area>\d{3})   # area code
    [-.\s]?           # optional separator
    (?P<num>\d{4})    # number
""", re.X)
print(p.search("call 555-1234 now").groupdict())     # {'area': '555', 'num': '1234'}
```

By default `\w` and `\d` match **Unicode** letters and digits too:

```python
print(re.findall(r"\w+", "café ñ"))               # ['café', 'ñ']
print(re.findall(r"\w+", "café", re.A))           # ['caf']    ASCII-only
print(re.findall(r"\d", "٣4"))                    # ['٣', '4']   Arabic-Indic digit counts!
print(re.findall(r"\d", "٣4", re.A))              # ['4']
```

If you need ASCII digits only (validating IDs), use `re.A` or `[0-9]`.

You can also put the flag inline: `(?i)hello`.

---

## 11. Finding all matches: `findall` vs `finditer`

```python
print(re.findall(r"\d+", s))
# ['123', '2026', '10', '09', '456']

print([m.group() for m in re.finditer(r"\d+", s)])
print([m.span() for m in re.finditer(r"\d+", s)])
# [(6, 9), (32, 36), (37, 39), (40, 42), (50, 53)]
```

`finditer` gives match **objects** (with positions and named groups), one at a time, lazily. Use it when you need positions or group names; use `findall` for a quick list of strings.

---

## 12. Substituting: `sub`, `subn`

```python
print(re.sub(r"\d+", "#", s))
# Order # shipped to Chennai on #-#-#; order # pending.

print(re.sub(r"\d+", "#", s, count=1))          # replace only the first match
print(re.subn(r"\d+", "#", s)[1])               # 5     subn also returns the count
```

Use groups in the replacement with `\1`, `\2` or `\g<name>`:

```python
print(re.sub(r"(\d+)", r"<\1>", "Order 123"))
# Order <123>

print(re.sub(r"(?P<y>\d{4})-(?P<m>\d{2})-(?P<d>\d{2})", r"\g<d>/\g<m>/\g<y>", "on 2026-10-09"))
# on 09/10/2026
```

The replacement can be a **function** receiving the match, which is extremely handy:

```python
print(re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "a 10 b 25"))     # a 20 b 50
print(re.sub(r"(?P<w>\b\w)", lambda m: m.group("w").upper(), "hello big world"))   # Hello Big World
```

A few cleaning one-liners:

```python
print(re.sub(r"\s+", " ", "a   b \n c").strip())        # a b c       collapse whitespace
print(re.sub(r"[^\w\s]", "", "Hi, there!"))              # Hi there    strip punctuation
print(re.sub(r"(?<=\d)(?=(\d{3})+$)", ",", "1234567"))   # 1,234,567   thousands separator (f"{n:,}" is simpler!)
```

An invalid back-reference in the replacement raises `re.error`:

```python
re.sub("a", r"\1", "a")
```

```text
re.PatternError: invalid group reference 1 at position 1
```

(In Python versions before 3.13 this class is called `re.error`; `re.error` still works as an alias on 3.13.)

---

## 13. Splitting: `re.split`

```python
print(re.split(r"[;,]\s*", "a; b,c;d"))        # ['a', 'b', 'c', 'd']
print(re.split(r"(,)", "a,b"))                  # ['a', ',', 'b']      groups keep the separators
print(re.split(r",", "a,b,c", maxsplit=1))      # ['a', 'b,c']
print(re.split(r"(?<=[.!?])\s+", "Hi. How? Fine!"))     # ['Hi.', 'How?', 'Fine!']   split sentences
```

Compare whitespace splitting:

```python
print(re.split(r"\s+", "  a  b "))     # ['', 'a', 'b', '']   leading/trailing empties!
print("  a  b ".split())                # ['a', 'b']           str.split() is smarter
```

---

## 14. `compile`: reuse a pattern

```python
pat = re.compile(r"\d+")

print(pat.findall("a1b22"))      # ['1', '22']
print(pat.sub("N", "a1b22"))     # aNbN
print(pat.match("12a").group())  # 12
```

A compiled pattern has the same methods as the `re` functions. Compile when you reuse a pattern in a hot loop or want to name it. (Python caches recently used patterns internally, so the speed benefit is smaller than people expect, but the readability benefit is real.)

---

## 15. Escaping user input: `re.escape`

If a pattern is built from text you didn't write (a search box, a filename), special characters like `.` or `*` change its meaning:

```python
user = "a.b"
print(re.findall("a.b", "a.b axb"))                 # ['a.b', 'axb']   . matches ANY character!
print(re.findall(re.escape("a.b"), "a.b axb"))      # ['a.b']          escaped: a literal dot
print(re.escape("a.b*c?"))                          # a\.b\*c\?
```

For plain substring search, `"a.b" in text` needs no regex at all.

---

## 16. Errors in patterns

```python
re.compile("(abc")
```

```text
re.PatternError: missing ), unterminated subpattern at position 0
```

```python
re.compile("*a")
```

```text
re.PatternError: nothing to repeat at position 0
```

```python
re.match(b"a", "a")
```

```text
TypeError: cannot use a bytes pattern on a string-like object
```

(`re.PatternError` is the 3.13 name of what older versions call `re.error`. Catch `re.error`, which works on all versions.)

Don't mix `bytes` patterns with `str` text.

---

## 17. Catastrophic backtracking: the danger

Some patterns take **exponentially** longer as the input grows. Nested repetition like `(a+)+$` is the textbook case:

```python
import time
for n in (18, 22, 24):
    t0 = time.perf_counter()
    re.match(r"(a+)+$", "a" * n + "b")
    print(n, round(time.perf_counter() - t0, 3))
```

On one machine this printed:

```text
18 0.013
22 0.197
24 0.751
```

Each 2 extra characters made it roughly 4× slower. At 40 characters it would run for hours. Compare a safe version:

```python
re.match(r"a+$", "a" * 5000 + "b")      # 0.0002 seconds — linear
```

Why it happens: when the match fails at the final `b`, the engine tries *every* way of splitting the `a`s between the inner `+` and the outer `+`.

Rules to stay safe:

1. Avoid nested quantifiers on overlapping content: `(a+)+`, `(.*)*`, `(\w+\s?)*`.
2. Be especially careful when the input is **untrusted** (a web request): a malicious string can freeze your program ("ReDoS").
3. Anchor patterns and prefer specific character classes (`[^>]+`) to `.*`.

---

## 18. A realistic example: parsing a log line

```python
line = '127.0.0.1 - - [09/Oct/2026:14:05:09 +0530] "GET /api/items?id=5 HTTP/1.1" 200 512'

pattern = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[(?P<ts>[^\]]+)\] '
    r'"(?P<method>[A-Z]+) (?P<path>\S+) [^"]+" '
    r'(?P<status>\d{3}) (?P<size>\d+)'
)

m = pattern.match(line)
print(m.groupdict())
```

Output:

```text
{'ip': '127.0.0.1', 'ts': '09/Oct/2026:14:05:09 +0530', 'method': 'GET', 'path': '/api/items?id=5', 'status': '200', 'size': '512'}
```

And a tiny tokenizer:

```python
tok = re.compile(r"\s*(?:(\d+)|(.))")
print([(m.group(1) or m.group(2)) for m in tok.finditer("12 + 3*4")])
# ['12', '+', '3', '*', '4']
```

Notice how named groups plus `re.compile` make the first pattern readable; split long patterns into adjacent raw strings with a comment for each part.

---

## 19. When *not* to use regex

- **Parsing HTML/XML:** use a real parser (`html.parser`, BeautifulSoup, `xml.etree`).
- **Parsing JSON:** use `json` (Lesson 82).
- **Validating emails fully:** the rules are far too complex; use a simple check or a library, and confirm by sending an email.
- **Simple things:** `str.startswith`, `in`, `split`, `partition`, `removeprefix` are clearer.

---

## ✅ Takeaways

- Write patterns as **raw strings** `r"..."`.
- `match` anchors at the start, `search` finds anywhere, `fullmatch` needs the whole string; failure returns `None`, so test before calling `.group()`.
- Building blocks: `\d \w \s . [] [^] ? * + {n,m} ^ $ \b`, groups `( )`, named groups `(?P<name>)`, non-capturing `(?: )`, alternation `|`, lookarounds, back-references.
- `findall` returns whole matches, a group's text, or tuples depending on the number of groups; `finditer` yields match objects.
- Quantifiers are greedy; add `?` to make them lazy, or use `[^x]+`.
- `sub` supports `\1`, `\g<name>`, and function replacements; `split` can keep separators with groups.
- Flags: `re.I`, `re.M`, `re.S`, `re.X`, `re.A`; `\d`/`\w` are Unicode-aware by default.
- `re.escape` for untrusted pieces; `re.compile` for reuse and readability.
- Beware catastrophic backtracking from nested quantifiers.

---

## 🎯 Checkpoint 83

**Q1**

```python
import re
print(re.match(r"\d+", "abc123"))
print(re.search(r"\d+", "abc123").group())
print(re.fullmatch(r"\d+", "123abc"))
```

**Q2**

```python
print(re.findall(r"\d+", "a1 b22 c333"))
print(re.findall(r"([a-z])(\d+)", "a1 b22"))
```

**Q3**

```python
m = re.search(r"(?P<user>\w+)@(?P<host>\w+)\.com", "mail john@site.com now")
print(m.group("user"), m["host"], m.span())
print(m.groupdict())
```

**Q4**

```python
html = "<b>x</b><i>y</i>"
print(re.findall(r"<.+>", html))
print(re.findall(r"<.+?>", html))
```

**Q5**

```python
print(re.sub(r"(\d+)-(\d+)", r"\2-\1", "10-20 and 3-4"))
print(re.sub(r"\d+", lambda m: str(int(m.group()) + 1), "a1 b9"))
```

**Q6**

```python
print(re.split(r"[,;]\s*", "a, b;c ,d"))
print(re.findall(r"\bcat\b", "cat concat cat."))
```

**Q7**

```python
print(re.findall(r"^\w+", "one\ntwo"))
print(re.findall(r"^\w+", "one\ntwo", re.M))
```

**Q8 — explain in words:** What is the difference between `re.match`, `re.search` and `re.fullmatch`?

**Q9 — explain in words:** Why write regex patterns as raw strings? Give a concrete example of what goes wrong without it.

**Q10 — explain in words:** What is catastrophic backtracking and how can you avoid it?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
None
123
None
```

`match` only checks the start, where there's no digit; `fullmatch` needs the whole string to match.

**Q2**

```text
['1', '22', '333']
[('a', '1'), ('b', '22')]
```

**Q3**

```text
john site (5, 18)
{'user': 'john', 'host': 'site'}
```

**Q4**

```text
['<b>x</b><i>y</i>']
['<b>', '</b>', '<i>', '</i>']
```

Greedy `.+` runs to the last `>`; lazy `.+?` stops at the first.

**Q5**

```text
20-10 and 4-3
a2 b10
```

**Q6**

```text
['a', 'b', 'c ', 'd']
['cat', 'cat']
```

The separator `[,;]\s*` consumes whitespace *after* the separator, so the space before the comma stays attached to `c `.

**Q7**

```text
['one']
['one', 'two']
```

**Q8**

`match` succeeds only if the pattern matches at the **start** of the string; `search` finds the first match **anywhere**; `fullmatch` requires the pattern to match the **entire** string. All return a match object or `None`.

**Q9**

Python processes backslash escapes in normal strings before `re` sees them. `"\bcat\b"` turns `\b` into a backspace character, so the search finds nothing; `r"\bcat\b"` passes `\b` (word boundary) through to the regex engine.

**Q10**

It happens when a failing match makes the engine try an exponential number of ways to split the text among nested repetitions such as `(a+)+$`. Avoid nested quantifiers over overlapping characters, use specific character classes and anchors, and be extra careful with untrusted input.

</details>

**Next: the Phase 4 capstone challenges. Time to combine type hints, dataclasses, enums, matching and the toolkit in real tasks.**

---

# 🏁 Phase 4 Capstone Challenges

These combine ideas from several lessons. Try each one **before** opening the hints. Run your code; don't just read it. For the typed ones, install mypy (see *How to Study*) and run `python -m mypy yourfile.py`.

### Challenge 1 — A typed settings loader (Lessons 65–69, 82)

Define a `TypedDict` called `ServerConfig` with `host: str`, `port: int`, `env` (only `"dev"`, `"test"` or `"prod"`) and an **optional** `timeout: float`. Write `load_settings(raw_json: str) -> ServerConfig` that parses JSON, applies defaults (`port` 8000, `env` `"dev"`), rejects an invalid `env` with `ValueError`, and `describe(cfg)` that prints something like `prod://sap.local:8000 (timeout 2.0s)`. Then write a second file with **deliberate** mistakes and read mypy's complaints.

### Challenge 2 — A pluggable notifier (Lesson 70)

Define a `Notifier` protocol with `send(message: str) -> bool`. Write a console notifier and a fake email notifier that stores messages in a list (no inheritance from the protocol). Write `broadcast(targets, message)` returning how many succeeded. Add `@runtime_checkable`, check `isinstance`, then write a class whose `send` has the wrong signature and see what mypy says.

### Challenge 3 — A generic LRU cache (Lessons 71, 79)

Write `LRUCache[K, V]` with capacity, `get(key) -> V | None`, `put(key, value)` and `__len__`. A `get` must count as a "use". Use `OrderedDict`. Prove with `reveal_type` that `LRUCache[str, int]().get("a")` is `int | None`, and that mypy rejects `put(1, "x")`.

### Challenge 4 — An order model with dataclasses (Lessons 72, 82)

Write a frozen `Item` dataclass (`sku`, `price`, `qty=1`) that validates in `__post_init__`, with a computed `subtotal` property, and an `Order` dataclass with a **list** of items (safe default) and a `total`. Convert an order to JSON with `asdict`. Show that frozen items compare by value, can live in a set, and refuse modification.

### Challenge 5 — An order status machine (Lessons 73–74)

Create an `Enum` `Status` (`NEW`, `PAID`, `SHIPPED`, `CANCELLED`), a table of allowed transitions, `move(current, new)` that rejects illegal moves, and `label(status)` written with `match` and `assert_never`, so a forgotten status is caught by the type checker. Demonstrate a legal path and an illegal move.

### Challenge 6 — A command parser with `match` (Lesson 74)

Write `run(command: str)` that handles: empty input, `quit`/`exit`, `go <direction>` (valid directions only, a different message for any other word), `take <one or more items>` (but **not** `take` alone), `say <words>` (echo in upper case) and an unknown-command fallback. Then write `handle(event: dict)` using mapping patterns for `click` events with `pos: (x, y)`, `key` events, and a catch-all that reports the extra keys.

### Challenge 7 — A formatted report (Lesson 76)

Given rows of `(name, qty, unit_price)`, print an aligned table with a dynamic name column width, thousands separators, 2 decimals, each row's **share of the total** as a percentage, a total row, and finally `total=4,485.00` using the `=` specifier.

### Challenge 8 — A functional pipeline (Lessons 77–78)

(a) Memoise `fib` and show `fib(60)`; (b) use `partial` to make a `vat` function from a two-argument `fee(rate, amount)`; (c) given transactions, total them **per day** with `groupby` (remember to sort), print a running balance with `accumulate`, compute 5! with `reduce`, and split `range(1, 8)` into batches of 3.

### Challenge 9 — Log analysis with regex and collections (Lessons 79, 83)

Parse web-server log lines with one compiled regex using **named groups** into a `namedtuple`. Skip lines that don't match (and count them). Report: how many parsed/skipped, a `Counter` of status codes, a `defaultdict` of paths per IP (query strings removed), the last 2 error responses (status ≥ 400) using a `deque`, and the total bytes (a `-` means 0).

### Challenge 10 — Date toolkit (Lesson 80)

Write `business_days(start, end)` (Monday–Friday, end excluded), `add_months(date, n)` that clamps the day (Jan 31 + 1 month → Feb 28), and `convert(iso_string, zone_name)` that converts an **aware** timestamp to another zone and **refuses naive input**. Test across a day boundary and with a 30-day offset in UTC.

### Challenge 11 — A folder report (Lessons 80–82)

In a temporary folder, create a few `.txt` files (one in a subfolder) and a `.log` file. Write `scan(root)` that returns a typed report (generated time in UTC ISO format, count, and for each `.txt` file its relative POSIX path, size and modified time). Save it as JSON, then write `load(path)` that gives clear errors for a missing file (`SystemExit`), invalid JSON (`ValueError` whose cause is the `JSONDecodeError`), and missing keys.

<details>
<summary><b>Show hints and answers</b></summary>

**Challenge 1**

`settings.py`:

```python
import json
from typing import Literal, NotRequired, TypeAlias, TypedDict

Env: TypeAlias = Literal["dev", "test", "prod"]

class ServerConfig(TypedDict):
    host: str
    port: int
    env: Env
    timeout: NotRequired[float]

def load_settings(raw: str) -> ServerConfig:
    data = json.loads(raw)
    cfg: ServerConfig = {
        "host": data["host"],
        "port": int(data.get("port", 8000)),
        "env": data.get("env", "dev"),
    }
    if "timeout" in data:
        cfg["timeout"] = float(data["timeout"])
    if cfg["env"] not in ("dev", "test", "prod"):
        raise ValueError(f"bad env: {cfg['env']!r}")
    return cfg

def describe(cfg: ServerConfig) -> str:
    timeout = cfg.get("timeout")
    t = f"{timeout:.1f}s" if timeout is not None else "default"
    return f"{cfg['env']}://{cfg['host']}:{cfg['port']} (timeout {t})"

print(describe(load_settings('{"host": "sap.local", "env": "prod", "timeout": 2}')))
print(describe(load_settings('{"host": "localhost"}')))
try:
    load_settings('{"host": "x", "env": "staging"}')
except ValueError as e:
    print("error:", e)
```

```text
prod://sap.local:8000 (timeout 2.0s)
dev://localhost:8000 (timeout default)
error: bad env: 'staging'
```

A second file with deliberate mistakes:

```python
from c1 import ServerConfig, describe
bad: ServerConfig = {"host": "x", "port": "80", "env": "staging"}
describe({"host": "x"})
```

```text
c1_bad.py:2: error: Incompatible types (expression has type "str", TypedDict item "port" has type "int")  [typeddict-item]
c1_bad.py:2: error: Incompatible types (expression has type "Literal['staging']", TypedDict item "env" has type "Literal['dev', 'test', 'prod']")  [typeddict-item]
c1_bad.py:3: error: Missing keys ("env", "port") for TypedDict "ServerConfig"  [typeddict-item]
Found 3 errors in 1 file (checked 1 source file)
```

Things to notice: `Literal` limits `env`; `NotRequired` makes `timeout` optional, so `describe` uses `.get` and checks for `None`; `json.loads` returns untyped data, so the explicit `env` validation is still needed at runtime; the checker only guarantees what happens in code *it* can see.

**Challenge 2**

```python
from collections.abc import Iterable
from typing import Protocol, runtime_checkable

@runtime_checkable
class Notifier(Protocol):
    def send(self, message: str) -> bool: ...

class ConsoleNotifier:
    def send(self, message: str) -> bool:
        print(f"[console] {message}")
        return True

class FakeEmail:
    def __init__(self) -> None:
        self.outbox: list[str] = []
    def send(self, message: str) -> bool:
        self.outbox.append(message)
        return True

def broadcast(targets: Iterable[Notifier], message: str) -> int:
    return sum(1 for t in targets if t.send(message))

mail = FakeEmail()
print(broadcast([ConsoleNotifier(), mail], "deploy finished"))
print(mail.outbox)
print(isinstance(mail, Notifier), isinstance(object(), Notifier))
```

```text
[console] deploy finished
2
['deploy finished']
True False
```

The wrong-signature class:

```python
from c2 import broadcast
class Wrong:
    def send(self) -> bool:
        return True
broadcast([Wrong()], "x")
```

```text
c2_bad.py:5: error: List item 0 has incompatible type "Wrong"; expected "Notifier"  [list-item]
c2_bad.py:5: note: Following member(s) of "Wrong" have conflicts:
c2_bad.py:5: note:     Expected:
c2_bad.py:5: note:         def send(self, message: str) -> bool
c2_bad.py:5: note:     Got:
c2_bad.py:5: note:         def send(self) -> bool
Found 1 error in 1 file (checked 1 source file)
```

`isinstance(object(), Notifier)` is `False` because `object` has no `send`; a runtime check cannot see signatures, which is why the static check matters.

**Challenge 3**

```python
from collections import OrderedDict

class LRUCache[K, V]:
    def __init__(self, capacity: int) -> None:
        self._cap = capacity
        self._data: OrderedDict[K, V] = OrderedDict()

    def get(self, key: K) -> V | None:
        if key not in self._data:
            return None
        self._data.move_to_end(key)
        return self._data[key]

    def put(self, key: K, value: V) -> None:
        self._data[key] = value
        self._data.move_to_end(key)
        if len(self._data) > self._cap:
            self._data.popitem(last=False)

    def __len__(self) -> int:
        return len(self._data)

c = LRUCache[str, int](2)
c.put("a", 1); c.put("b", 2)
c.get("a")
c.put("c", 3)
print(c.get("a"), c.get("b"), c.get("c"), len(c))
```

```text
1 None 3 2
```

```python
from c3 import LRUCache
c = LRUCache[str, int](2)
reveal_type(c.get("a"))
c.put(1, "x")
```

```text
c3_check.py:3: note: Revealed type is "int | None"
c3_check.py:4: error: Argument 1 to "put" of "LRUCache" has incompatible type "int"; expected "str"  [arg-type]
c3_check.py:4: error: Argument 2 to "put" of "LRUCache" has incompatible type "str"; expected "int"  [arg-type]
Found 2 errors in 1 file (checked 1 source file)
```

`move_to_end` marks a key as most recently used; `popitem(last=False)` removes the oldest. Since `get("a")` refreshed `a`, the entry that was evicted was `b`. The `class LRUCache[K, V]` syntax needs Python 3.12; on older versions use `TypeVar` and `Generic[K, V]`.

**Challenge 4**

```python
import json
from dataclasses import asdict, dataclass, field

@dataclass(frozen=True)
class Item:
    sku: str
    price: float
    qty: int = 1

    def __post_init__(self) -> None:
        if self.price < 0:
            raise ValueError("price must be >= 0")
        if self.qty < 1:
            raise ValueError("qty must be >= 1")

    @property
    def subtotal(self) -> float:
        return self.price * self.qty

@dataclass
class Order:
    id: int
    items: list[Item] = field(default_factory=list)

    @property
    def total(self) -> float:
        return sum(i.subtotal for i in self.items)

o = Order(1)
o.items.append(Item("pen", 1.5, 4))
o.items.append(Item("ink", 12.25))
print(o)
print(o.total)
print(json.dumps(asdict(o)))
print(Item("pen", 1.5, 4) == o.items[0], len({o.items[0], Item("pen", 1.5, 4)}))
try:
    Item("x", -1)
except ValueError as e:
    print("error:", e)
try:
    o.items[0].qty = 9
except Exception as e:
    print(type(e).__name__)
```

```text
Order(id=1, items=[Item(sku='pen', price=1.5, qty=4), Item(sku='ink', price=12.25, qty=1)])
18.25
{"id": 1, "items": [{"sku": "pen", "price": 1.5, "qty": 4}, {"sku": "ink", "price": 12.25, "qty": 1}]}
True 1
error: price must be >= 0
FrozenInstanceError
```

`frozen=True` gives immutability and a value-based hash, so equal items collapse in a set. The list of items uses `default_factory`, so each order gets its own list. (mypy also reports `Property "qty" ... is read-only` on the last assignment. That is exactly the point: both the checker and the runtime refuse it.)

**Challenge 5**

```python
from enum import Enum, auto
from typing import assert_never

class Status(Enum):
    NEW = auto()
    PAID = auto()
    SHIPPED = auto()
    CANCELLED = auto()

ALLOWED: dict[Status, set[Status]] = {
    Status.NEW: {Status.PAID, Status.CANCELLED},
    Status.PAID: {Status.SHIPPED, Status.CANCELLED},
    Status.SHIPPED: set(),
    Status.CANCELLED: set(),
}

def move(current: Status, new: Status) -> Status:
    if new not in ALLOWED[current]:
        raise ValueError(f"cannot go from {current.name} to {new.name}")
    return new

def label(s: Status) -> str:
    match s:
        case Status.NEW:
            return "waiting for payment"
        case Status.PAID:
            return "ready to ship"
        case Status.SHIPPED:
            return "on its way"
        case Status.CANCELLED:
            return "cancelled"
        case _:
            assert_never(s)

s = Status.NEW
for nxt in (Status.PAID, Status.SHIPPED):
    s = move(s, nxt)
    print(s.name, "-", label(s))
try:
    move(s, Status.NEW)
except ValueError as e:
    print("error:", e)
print(Status["PAID"], Status(1))
```

```text
PAID - ready to ship
SHIPPED - on its way
error: cannot go from SHIPPED to NEW
Status.PAID Status.NEW
```

Try deleting the `Status.CANCELLED` case from `label` and run mypy: it reports `Argument 1 to "assert_never" has incompatible type "Literal[Status.CANCELLED]"; expected "Never"`. Dotted names (`Status.NEW`) are required in `case`; a bare `NEW` would be a capture pattern (Lesson 74).

**Challenge 6**

```python
def run(command: str) -> str:
    match command.split():
        case []:
            return "say something"
        case ["quit" | "exit"]:
            return "bye"
        case ["go", ("north" | "south" | "east" | "west") as d]:
            return f"walking {d}"
        case ["go", d]:
            return f"you can't go {d}"
        case ["take", *items] if items:
            return "taking " + ", ".join(items)
        case ["say", *words]:
            return " ".join(words).upper()
        case _:
            return "unknown command"

for c in ["", "quit", "go north", "go up", "take lamp rope", "take", "say hello world", "dance"]:
    print(repr(c), "->", run(c))

def handle(event: dict) -> str:
    match event:
        case {"type": "click", "pos": (x, y)}:
            return f"click {x},{y}"
        case {"type": "key", "key": str(k)}:
            return f"key {k}"
        case {"type": t, **rest}:
            return f"other {t} with {sorted(rest)}"
        case _:
            return "invalid"

print(handle({"type": "click", "pos": (3, 4)}))
print(handle({"type": "key", "key": "a", "mods": []}))
print(handle({"type": "scroll", "dy": 2, "dx": 0}))
print(handle([1, 2]))
```

```text
'' -> say something
'quit' -> bye
'go north' -> walking north
'go up' -> you can't go up
'take lamp rope' -> taking lamp, rope
'take' -> unknown command
'say hello world' -> HELLO WORLD
'dance' -> unknown command
click 3,4
key a
other scroll with ['dx', 'dy']
invalid
```

`take` alone falls through to the default because the guard `if items` fails (an empty list is falsy). Order matters: `["go", ("north"|...) as d]` must come before the general `["go", d]`. The extra keys in `handle` come from `**rest`. (mypy complains about the final `handle([1, 2])`, since the parameter is a `dict`; the call is deliberate to show the `"invalid"` fallback.)

**Challenge 7**

```python
rows = [
    ("Notebook", 12, 49.5),
    ("Pen (blue)", 150, 1.25),
    ("Stapler", 3, 1234.5),
]
total = sum(q * p for _, q, p in rows)
width = max(len(n) for n, _, _ in rows)
print(f"{'Item':<{width}} {'Qty':>5} {'Price':>10} {'Amount':>12} {'Share':>7}")
print("-" * (width + 5 + 10 + 12 + 7 + 4))
for name, qty, price in rows:
    amount = qty * price
    print(f"{name:<{width}} {qty:>5} {price:>10,.2f} {amount:>12,.2f} {amount / total:>7.1%}")
print("-" * (width + 5 + 10 + 12 + 7 + 4))
print(f"{'TOTAL':<{width}} {'':>5} {'':>10} {total:>12,.2f} {1:>7.0%}")
print(f"{total=:,.2f}")
```

```text
Item         Qty      Price       Amount   Share
------------------------------------------------
Notebook      12      49.50       594.00   13.2%
Pen (blue)   150       1.25       187.50    4.2%
Stapler        3   1,234.50     3,703.50   82.6%
------------------------------------------------
TOTAL                           4,485.00    100%
total=4,485.00
```

The name width is computed once (`max(len(...))`) and injected with nested fields `{name:<{width}}`. `{amount / total:>7.1%}` multiplies by 100 and appends `%`. `{total=:,.2f}` prints the expression text and the formatted value.

**Challenge 8**

```python
import operator
from dataclasses import dataclass
from functools import lru_cache, partial, reduce
from itertools import accumulate, batched, groupby

@lru_cache(maxsize=None)
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(60), fib.cache_info().currsize)

def fee(rate: float, amount: float) -> float:
    return round(amount * rate, 2)

vat = partial(fee, 0.18)
print(vat(200), vat(49.99))

@dataclass
class Tx:
    day: str
    amount: float

txs = [Tx("Mon", 100), Tx("Tue", -30), Tx("Mon", 50), Tx("Tue", -20), Tx("Wed", 10)]
txs.sort(key=lambda t: t.day)   # groupby needs sorted data
by_day = {day: sum(t.amount for t in g) for day, g in groupby(txs, key=lambda t: t.day)}
print(by_day)
print(list(accumulate((t.amount for t in sorted(txs, key=lambda t: t.day)), initial=0)))
print(reduce(operator.mul, range(1, 6)))
print([list(b) for b in batched(range(1, 8), 3)])
```

```text
1548008755920 61
36.0 9.0
{'Mon': 150, 'Tue': -50, 'Wed': 10}
[0, 100, 150, 120, 100, 110]
120
[[1, 2, 3], [4, 5, 6], [7]]
```

Without the sort, `groupby` would split a day into several groups (Lesson 78). `fib.cache_info().currsize` is 61 because inputs 0 to 60 are each stored once. `accumulate(..., initial=0)` includes the starting balance.

**Challenge 9**

```python
import re
from collections import Counter, defaultdict, deque, namedtuple

Hit = namedtuple("Hit", "ip method path status size")
LINE = re.compile(
    r'(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) \S+ \S+ \[[^\]]+\] '
    r'"(?P<method>[A-Z]+) (?P<path>\S+) [^"]+" (?P<status>\d{3}) (?P<size>\d+|-)'
)

log = [
    '10.0.0.1 - - [09/Oct/2026:10:00:01 +0530] "GET /home HTTP/1.1" 200 512',
    '10.0.0.2 - - [09/Oct/2026:10:00:02 +0530] "GET /api/items?id=5 HTTP/1.1" 500 17',
    'garbage line',
    '10.0.0.1 - - [09/Oct/2026:10:00:03 +0530] "POST /api/items HTTP/1.1" 201 -',
    '10.0.0.3 - - [09/Oct/2026:10:00:04 +0530] "GET /api/items?id=9 HTTP/1.1" 404 0',
    '10.0.0.2 - - [09/Oct/2026:10:00:05 +0530] "GET /api/items?id=6 HTTP/1.1" 500 17',
]

hits: list[Hit] = []
bad = 0
for line in log:
    if m := LINE.match(line):
        d = m.groupdict()
        hits.append(Hit(d["ip"], d["method"], d["path"].split("?")[0], int(d["status"]),
                        0 if d["size"] == "-" else int(d["size"])))
    else:
        bad += 1

print(len(hits), "parsed,", bad, "skipped")
print(Counter(h.status for h in hits).most_common())
by_ip: defaultdict[str, list[str]] = defaultdict(list)
for h in hits:
    by_ip[h.ip].append(h.path)
print(dict(by_ip))
recent_errors: deque[Hit] = deque(maxlen=2)
for h in hits:
    if h.status >= 400:
        recent_errors.append(h)
print([(h.ip, h.status) for h in recent_errors])
print(sum(h.size for h in hits))
```

```text
5 parsed, 1 skipped
[(500, 2), (200, 1), (201, 1), (404, 1)]
{'10.0.0.1': ['/home', '/api/items'], '10.0.0.2': ['/api/items', '/api/items'], '10.0.0.3': ['/api/items']}
[('10.0.0.3', 404), ('10.0.0.2', 500)]
546
```

`m := LINE.match(line)` combines the test and the capture. Named groups make `d["ip"]` self-explanatory. The `deque(maxlen=2)` keeps only the two most recent errors. Remember `\S+` stops at whitespace, so `d["path"].split("?")[0]` drops the query string.

**Challenge 10**

```python
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo
import calendar

def business_days(start: date, end: date) -> int:
    """Weekdays in [start, end), Monday-Friday."""
    days = (end - start).days
    return sum(1 for i in range(days) if (start + timedelta(days=i)).weekday() < 5)

def add_months(d: date, n: int) -> date:
    y, m = divmod(d.month - 1 + n, 12)
    y += d.year
    m += 1
    return d.replace(year=y, month=m, day=min(d.day, calendar.monthrange(y, m)[1]))

def convert(iso: str, zone: str) -> str:
    dt = datetime.fromisoformat(iso)
    if dt.tzinfo is None:
        raise ValueError("timestamp must include a UTC offset")
    return dt.astimezone(ZoneInfo(zone)).isoformat(timespec="minutes")

print(business_days(date(2026, 10, 5), date(2026, 10, 12)))
print(business_days(date(2026, 10, 9), date(2026, 10, 12)))
print(add_months(date(2026, 1, 31), 1), add_months(date(2026, 12, 15), 2))
print(convert("2026-10-09T09:00:00+05:30", "America/New_York"))
print(convert("2026-10-09T09:00:00+05:30", "UTC"))
try:
    convert("2026-10-09T09:00:00", "UTC")
except ValueError as e:
    print("error:", e)
a = datetime(2026, 10, 9, 12, tzinfo=timezone.utc)
print(a + timedelta(days=30))
print((datetime(2026, 12, 31, tzinfo=timezone.utc) - a).days)
```

```text
5
1
2026-02-28 2027-02-15
2026-10-08T23:30-04:00
2026-10-09T03:30+00:00
error: timestamp must include a UTC offset
2026-11-08 12:00:00+00:00
82
```

09:00 at +05:30 is 03:30 UTC, which is 23:30 on the *previous day* in New York (daylight time, -04:00). The check `dt.tzinfo is None` rejects naive input, which is exactly the safeguard from Lesson 80. On Windows, `ZoneInfo("America/New_York")` needs `python -m pip install tzdata`.

**Challenge 11**

```python
import json
import sys
import tempfile
from datetime import date, datetime, timezone
from pathlib import Path
from typing import TypedDict

class FileInfo(TypedDict):
    path: str
    size: int
    modified: str

class Report(TypedDict):
    generated: str
    count: int
    files: list[FileInfo]

def scan(root: Path, pattern: str = "*.txt") -> Report:
    files: list[FileInfo] = []
    for p in sorted(root.rglob(pattern)):
        st = p.stat()
        files.append({
            "path": p.relative_to(root).as_posix(),
            "size": st.st_size,
            "modified": datetime.fromtimestamp(st.st_mtime, tz=timezone.utc).isoformat(timespec="seconds"),
        })
    return {"generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "count": len(files), "files": files}

def load(path: Path) -> Report:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SystemExit(f"no such report: {path.name}")
    except json.JSONDecodeError as e:
        raise ValueError(f"{path.name} is not valid JSON (line {e.lineno})") from e
    missing = {"generated", "count", "files"} - data.keys()
    if missing:
        raise ValueError(f"missing keys: {sorted(missing)}")
    return data

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    (root / "a").mkdir()
    (root / "a" / "one.txt").write_text("hello", encoding="utf-8")
    (root / "two.txt").write_text("hello world", encoding="utf-8")
    (root / "skip.log").write_text("x", encoding="utf-8")
    out = root / "report.json"
    out.write_text(json.dumps(scan(root), indent=2), encoding="utf-8")
    rep = load(out)
    print(rep["count"], [(f["path"], f["size"]) for f in rep["files"]])
    out.write_text('{"count": 1,}', encoding="utf-8")
    try:
        load(out)
    except ValueError as e:
        print("error:", e, "| cause:", type(e.__cause__).__name__)
    out.write_text('{"count": 1}', encoding="utf-8")
    try:
        load(out)
    except ValueError as e:
        print("error:", e)
    try:
        load(root / "nope.json")
    except SystemExit as e:
        print("exit:", e)
```

```text
2 [('a/one.txt', 5), ('two.txt', 11)]
error: report.json is not valid JSON (line 1) | cause: JSONDecodeError
error: missing keys: ['files', 'generated']
exit: no such report: nope.json
```

`rglob` finds the nested file; `.as_posix()` keeps the stored paths portable between Windows and Linux; `datetime.fromtimestamp(..., tz=timezone.utc)` produces aware UTC times; `raise ValueError(...) from e` preserves the original cause (Phase 3, Lesson 56); `tempfile.TemporaryDirectory` cleans up after itself. The typed `Report` is a promise: `load` still validates the keys because JSON from disk is untrusted.

</details>

---

# ✅ Phase 4 Exit Checklist

Tick each item only when you can **explain it aloud** and **write a small example without looking**.

**Part 1 — Types**
- [ ] 65. I can annotate parameters, returns and variables; I know hints are stored in `__annotations__` but never enforced at runtime; I can run mypy and read its messages.
- [ ] 66. I can use `X | Y`, `Optional`, `Literal`; I know `Optional` means "may be `None`", not "may be omitted"; I handle `None` by narrowing.
- [ ] 67. I use `list[int]`-style hints, I know `List[int]` is the older spelling, and I pick `Iterable`/`Sequence`/`Mapping` for read-only parameters.
- [ ] 68. I can write type aliases (assignment, `TypeAlias`, `type`) and know `NewType` creates a distinct type for the checker only.
- [ ] 69. I can describe dict-shaped data with `TypedDict` (`total=False`, `NotRequired`) and I know it is a plain `dict` at runtime.
- [ ] 70. I can write a `Protocol`, explain structural vs nominal typing, and say what `@runtime_checkable` does and does not check.
- [ ] 71. I can write generic functions and classes with `TypeVar` or the `[T]` syntax, with bounds and constraints.

**Part 2 — Data, enums, matching**
- [ ] 72. I can use `@dataclass` (defaults, `field(default_factory=...)`, `frozen`, `order`, `slots`, `kw_only`, `__post_init__`) and its helpers (`asdict`, `replace`, `fields`).
- [ ] 73. I can define and use `Enum`, `IntEnum`, `StrEnum`, `Flag`, `auto`; I know aliases, lookup by name/value, and JSON handling.
- [ ] 74. I can write `match` with literal, capture, sequence, mapping and class patterns, guards and `as`, and I know why `case NAME:` is a capture.

**Part 3 — Syntax and formatting**
- [ ] 75. I can use the walrus operator, `/` and `*` parameters, `|` for dicts, `zip(strict=True)`, `except*`, and I know roughly which version introduced each.
- [ ] 76. I can format numbers, strings, dates and widths with the format mini-language, and use `!r`, `{x=}`, nested specs and `__format__`.

**Part 4 — Standard-library toolkit**
- [ ] 77. I can use `reduce`, `partial`, `lru_cache`/`cache`, `cached_property`, `total_ordering`, `singledispatch`, and I know the caching traps.
- [ ] 78. I can use the main `itertools` tools, including `islice`, `chain`, `accumulate`, `groupby` (and its two traps), and the combinatoric functions.
- [ ] 79. I can choose between `Counter`, `defaultdict`, `deque`, `namedtuple`, `ChainMap`, `OrderedDict`, and `UserDict`.
- [ ] 80. I can do date arithmetic, format and parse with `strftime`/`strptime`/ISO, and I understand naive vs aware datetimes, time zones and DST.
- [ ] 81. I can use `pathlib` to build, inspect, read, write, create, list and delete paths, and I know the Windows specifics.
- [ ] 82. I can use `dumps`/`loads`/`dump`/`load`, handle `JSONDecodeError`, and serialise custom types with `default=`.
- [ ] 83. I can write regexes with groups, named groups, greedy/lazy quantifiers, lookarounds and flags; use `sub` with functions; and avoid catastrophic backtracking.

**Phase 4 is complete when every box is ticked and Capstone Challenges 1–11 run correctly.**

---

# 📌 Phase 4 Quick Reference

### Type hints in one screen

```python
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from typing import Any, Literal, NotRequired, Optional, Protocol, TypeAlias, TypedDict, TypeVar

def f(a: int, b: str | None = None, *args: float, **kw: Any) -> list[str]: ...

Mode = Literal["r", "w"]                       # exact values
type Json = dict[str, Json] | list[Json] | str | int | float | bool | None     # 3.12+
Point: TypeAlias = tuple[float, float]         # 3.10+

class Movie(TypedDict):                        # dict with fixed keys
    title: str
    year: int
    rating: NotRequired[float]

class Closeable(Protocol):                     # anything with close()
    def close(self) -> None: ...

T = TypeVar("T")
def first(xs: Sequence[T]) -> T | None: ...    # same T in and out
def first2[T](xs: Sequence[T]) -> T | None: ...    # 3.12+ syntax
```

| Want | Write |
|------|-------|
| may be `None` | `str \| None` |
| one of several types | `int \| str` |
| exact constants | `Literal["a", "b"]` |
| function type | `Callable[[int], str]` |
| read-only list-like / dict-like / loopable | `Sequence[T]` / `Mapping[K, V]` / `Iterable[T]` |
| generator function return | `Iterator[T]` |
| class itself | `type[Foo]` |
| distinct id type | `NewType("UserId", int)` |

```bat
python -m pip install mypy
python -m mypy file.py
python -m mypy --strict file.py
```

### dataclass

```python
from dataclasses import dataclass, field, asdict, replace

@dataclass(frozen=True, order=True, slots=True, kw_only=True)   # all optional
class Item:
    name: str
    qty: int = 1
    tags: list[str] = field(default_factory=list)   # never `= []`

    def __post_init__(self) -> None:
        if self.qty < 1:
            raise ValueError("qty must be >= 1")
```

### Enum

```python
from enum import Enum, IntEnum, StrEnum, Flag, auto

class Color(Enum):
    RED = auto()
    GREEN = auto()

Color(1); Color["RED"]; Color.RED.name; Color.RED.value; list(Color)
```

### match

```python
match value:
    case 0 | 1: ...                          # literals, or
    case [x, y, *rest]: ...                  # sequence
    case {"type": "click", "pos": (x, y)}: ...   # mapping (extra keys allowed)
    case Point(x=0, y=0): ...                # class pattern (keywords)
    case Point(x, 0): ...                    # class pattern (positional)
    case int(n) if n > 10: ...               # guard
    case Color.RED: ...                      # dotted name = value
    case _: ...                              # wildcard
# bare NAME in a case is a CAPTURE, not a comparison!
```

### Modern syntax

```python
if (n := len(xs)) > 3: ...                   # walrus
def f(a, b, /, c, *, d): ...                 # positional-only / keyword-only
merged = d1 | d2                             # dict merge (right wins)
list(zip(a, b, strict=True))                 # error on length mismatch
name.removeprefix("x_"); n.bit_count()
```

### f-string format spec

```text
 f"{value!r:[[fill]align][sign][#][0][width][,|_][.precision][type]}"
 f"{x:.2f}" f"{x:,}" f"{x:>10}" f"{x:^10}" f"{x:*<10}" f"{x:05d}" f"{x:.1%}"
 f"{n:b}" f"{n:#x}" f"{n:08b}" f"{dt:%Y-%m-%d}" f"{x=}" f"{x:{width}.{prec}f}"
```

### functools / itertools / collections

```python
from functools import reduce, partial, lru_cache, cache, cached_property, singledispatch, wraps
reduce(op, seq, init);  partial(f, 1, k=2)

@lru_cache(maxsize=None)
def slow(n): ...

from itertools import count, cycle, islice, chain, takewhile, accumulate, pairwise, batched
from itertools import groupby, product, permutations, combinations, zip_longest, tee
groupby(sorted(xs, key=k), key=k)            # sort FIRST; consume each group immediately

from collections import Counter, defaultdict, deque, namedtuple, ChainMap, OrderedDict
Counter(xs).most_common(3);  defaultdict(list);  deque(maxlen=3);  namedtuple("P", "x y")
```

### datetime

```python
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo                       # Windows: python -m pip install tzdata

now = datetime.now(timezone.utc)                    # aware UTC, never utcnow()
local = now.astimezone(ZoneInfo("Asia/Kolkata"))    # convert
datetime.fromisoformat("2026-10-09T14:05:09+05:30")
dt.isoformat(); dt.strftime("%Y-%m-%d %H:%M"); datetime.strptime(s, "%Y-%m-%d")
(d2 - d1).days;  td.total_seconds()                 # NOT td.seconds
```

| Code | Meaning | Code | Meaning |
|------|---------|------|---------|
| `%Y %m %d` | year month day | `%H %M %S` | hour(24) minute second |
| `%b %B` | Oct / October | `%I %p` | hour(12) AM/PM |
| `%a %A` | Fri / Friday | `%z %f` | offset / microseconds |

### pathlib

```python
from pathlib import Path

p = Path("data") / "in.csv"
p.name; p.stem; p.suffix; p.parent; p.parts; p.with_suffix(".json")
p.exists(); p.is_file(); p.is_dir(); p.stat().st_size; p.resolve()
p.read_text(encoding="utf-8"); p.write_text(s, encoding="utf-8")
p.parent.mkdir(parents=True, exist_ok=True)
sorted(Path(".").rglob("*.py"));  p.unlink(missing_ok=True)
Path(__file__).resolve().parent                    # folder of this script
```

### json

```python
import json
s = json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False, default=custom)
obj = json.loads(s)                                  # str  <-> Python
json.dump(obj, fh);  json.load(fh)                   # file <-> Python
# errors: json.JSONDecodeError (a ValueError)
# tuple -> list, int keys -> str, set/datetime -> TypeError (use default=)
```

### re

```python
import re
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})", text)    # raw strings always
if m: m.group("year"), m.groupdict(), m.span()
re.findall(r"\d+", text);  re.finditer(...);  re.fullmatch(r"\d+", s)
re.sub(r"(\d+)", r"<\1>", text);  re.sub(r"\d+", lambda m: ..., text)
re.split(r"[;,]\s*", text);  pat = re.compile(r"...", re.I | re.M)
re.escape(user_text)
```

| Pattern | Meaning | Pattern | Meaning |
|---------|---------|---------|---------|
| `\d \w \s` | digit, word char, space | `? * + {n,m}` | 0-1, 0+, 1+, range |
| `. [] [^]` | any, set, not-set | `+? *?` | lazy versions |
| `^ $ \b` | start, end, word edge | `(?:...)` | non-capturing group |
| `(...)` `(?P<n>...)` | group, named group | `(?=...)` `(?<=...)` | lookahead, lookbehind |

### Common mistakes

| Mistake | Fix |
|---------|-----|
| Expecting hints to be enforced at runtime | use a type checker; validate external data yourself |
| `Optional[int]` thinking "may be omitted" | add `= None` for omittable parameters |
| `def f(x: str = None)` | `x: str \| None = None` |
| `isinstance(x, list[int])` | `isinstance(x, list)` |
| `items: list = []` in a dataclass | `field(default_factory=list)` |
| Plain `@dataclass` used as a dict key | `frozen=True` |
| `case RED:` (bare name) | `case Color.RED:` |
| `Color.RED == 1` | compare members, or use `IntEnum` |
| `lru_cache` on a function with list arguments | pass tuples |
| `lru_cache` on a method | per-instance cache or `cached_property` |
| `groupby` on unsorted data | sort by the same key first |
| `[g for _, g in groupby(...)]` read later | consume each group in the loop |
| Reading a missing `defaultdict` key to test existence | `key in d` |
| `td.seconds` as total length | `td.total_seconds()` |
| `datetime.now()` / `utcnow()` for stored times | `datetime.now(timezone.utc)` |
| Mixing naive and aware datetimes | make everything aware (UTC) |
| `"C:\new\file"` in a string | raw string or `Path("C:/new/file")` |
| `read_text()` without encoding | `read_text(encoding="utf-8")` |
| Regex pattern without `r""` | always raw strings |
| `re.match` result used without checking | `if m := re.match(...)` |
| `.*` swallowing too much | `.*?` or `[^x]*` |
| `(a+)+` style nested quantifiers | simplify; anchor |
| `json.dumps(set)` / dates | `default=` hook |
| `json.loads` of untrusted text without a guard | `try/except json.JSONDecodeError` |

---

# 🌉 Bridge to Phase 5

Phase 4 gave you the **modern, well-typed, batteries-included** Python used in real codebases: type hints that document and verify your intent, dataclasses and enums for clean models, pattern matching for branching on data shape, and a toolkit (`functools`, `itertools`, `collections`, `datetime`, `pathlib`, `json`, `re`) for the everyday jobs.

Phase 5 (**Concurrency & Performance**, Lessons 84–99) is about doing *more at once* and doing it *faster*, and it leans on Phase 4 more than you might expect:

- **Processes vs threads, the GIL, CPU-bound vs I/O-bound** (#84–86): the mental model that decides whether threads, processes or `async` is the right answer.
- **`threading`, `multiprocessing`, `concurrent.futures`** (#87–89): you will pass `partial` objects as tasks, collect results in `deque`s and `Counter`s, and use context managers (Phase 3) for pools.
- **`asyncio`, `async` / `await`, coroutines, tasks, the event loop** (#90–94): async generators and async context managers (#95–96) are the asynchronous cousins of the generators and `with` statements you already know. Type hints for coroutines (`Awaitable`, `Coroutine`) extend Lesson 71.
- **Common async mistakes, when async helps, performance fundamentals** (#97–99): profiling, avoiding repeated work with `lru_cache` (Lesson 77), choosing data structures (Lesson 79), and lazy iteration with `itertools` (Lesson 78).

Looking further ahead, Phase 6 (**Pydantic**, FastAPI and friends) is the runtime-validation counterpart of this phase: it reads the same type hints, `TypedDict`-style shapes and `dataclass`-like models, and *enforces* them, which is the missing piece that Python itself deliberately doesn't provide.

> **Next:** Lesson 84 — Processes vs threads, once you have ticked every box in the checklist above.

---
*End of Phase 4.*
