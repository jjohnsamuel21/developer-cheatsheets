# 🐍 Python Learning Plan — Phase 2: Python's Object Model

> Study notes for **Lessons 23 – 42**. Every lesson number matches its topic number in the Master Curriculum Index, so Lesson 23 is index topic #23, Lesson 24 is #24, and so on.
>
> These notes are written to be read slowly. Each lesson builds the idea step by step, shows the code, explains *why* it behaves that way, walks through the edge cases, and ends with a checkpoint so you can test yourself.

---

## 📖 How to Study This File

1. **Read one lesson at a time, in order.** Later lessons lean on earlier ones. Lesson 33 is much easier once Lesson 24 and Lesson 31 are clear.
2. **Predict before you read the answer.** Whenever a lesson says *"Take a moment and predict it"*, stop and actually do it. Being wrong and finding out why is where most of the learning happens.
3. **Run the code yourself.** Save a snippet as `test.py` and run it from CMD:

   ```bat
   python test.py
   ```

   For a one-liner, use double quotes on the outside in CMD:

   ```bat
   python -c "a = [1]; b = a; print(a is b)"
   ```

4. **Use the checkpoints.** Each lesson ends with questions. Try them first, then open the *Show answers* block.
5. **Tick the exit checklist** at the end of the file once you can explain each item out loud.

> **A note on Python versions.** Every output shown in these notes was produced by running the code on **Python 3.13**. A few things (exact wording of error messages, garbage-collector thresholds) differ slightly between versions. Where that matters, the lesson says so.

---

## 🧱 Reading Classes Before Lesson 31

The index teaches classes properly in Lesson 31, but a few earlier lessons (garbage collection, `__repr__`, dunder methods) need small classes to make their point. If you have never seen one, this is all you need to read those examples:

```python
class Point:                      # define a new kind of object
    def __init__(self, x, y):     # runs automatically when you create a Point
        self.x = x                # store data on this particular object
        self.y = y

    def total(self):              # a method: a function that belongs to the class
        return self.x + self.y


p = Point(3, 4)                   # create an object (an "instance")
print(p.x)                        # 3
print(p.total())                  # 7
```

- `class Point:` defines a new kind of object.
- `self` means *"the particular object this method is working on."*
- `p = Point(3, 4)` creates an object and runs `__init__` for you.
- `p.x` reads an attribute stored on that object.

That is enough to follow everything until Lesson 31 explains it all in detail.

---

## 🗺️ Phase 2 Roadmap

```text
Phase 1 (names, objects, mutation, functions, iteration)
        ↓
PART 1 — How objects live in memory                       Lessons 23 – 28
   references → is vs == → id() → copies → nested data → garbage collection
        ↓
PART 2 — How objects describe themselves and behave       Lessons 29 – 30
   __str__ / __repr__ → dunder methods
        ↓
PART 3 — Building your own objects                        Lessons 31 – 35
   classes → method kinds → class vs instance attributes → classmethod/staticmethod → __new__
        ↓
PART 4 — Relationships between classes                    Lessons 36 – 41
   inheritance → overriding → polymorphism → duck typing → ABCs → composition
        ↓
PART 5 — Controlling attribute access                     Lesson 42
   properties and descriptors
        ↓
Phase 3 → Decorators, generators, context managers, exceptions
```

---

## ✅ Phase 2 Progress Tracker

**Legend:** ✅ Studied · 🟡 In progress · ⬜ Not started

Update the status column as you finish each lesson.

| Lesson | Topic                                              | Status | Builds on                          |
|:------:|----------------------------------------------------|:------:|------------------------------------|
| 23     | Objects and references                             | ⬜ | Phase 1, Lesson 1                  |
| 24     | `is` vs `==`                                       | ⬜ | 23                                 |
| 25     | `id()`                                             | ⬜ | 23, 24                             |
| 26     | Shallow copy vs deep copy                          | ⬜ | 23, 25                             |
| 27     | Nested mutable structures                          | ⬜ | 26                                 |
| 28     | Garbage collection and reference counting          | ⬜ | 23, 25                             |
| 29     | `__str__`, `__repr__`                              | ⬜ | 28 (objects), class primer above   |
| 30     | Dunder methods                                     | ⬜ | 24, 29                             |
| 31     | Classes and objects                                | ⬜ | 23, 29, 30                         |
| 32     | Instance / class / static methods                  | ⬜ | 31                                 |
| 33     | Class attributes vs instance attributes            | ⬜ | 31, Phase 1 Lesson 4 (LEGB)        |
| 34     | `classmethod` vs `staticmethod` vs instance method | ⬜ | 32, 33                             |
| 35     | Constructors and `__new__`                         | ⬜ | 30, 31                             |
| 36     | Inheritance                                        | ⬜ | 31, 33                             |
| 37     | Method overriding                                  | ⬜ | 36                                 |
| 38     | Polymorphism                                       | ⬜ | 30, 37                             |
| 39     | Duck typing                                        | ⬜ | 30, 38                             |
| 40     | Abstract base classes                              | ⬜ | 37, 39                             |
| 41     | Composition vs inheritance                         | ⬜ | 36, 40                             |
| 42     | Properties and descriptors                         | ⬜ | 32, 33, 34                         |

---


# Lesson 23 — Objects and References

In Lesson 1 we learned that a name is bound to an object. That was the first look at the idea.

This lesson goes one level deeper, because almost everything else in Phase 2 depends on it: copies, garbage collection, classes, inheritance, even properties. If you know exactly **what an object is**, **what a reference is**, and **where references can hide**, those topics stop feeling like separate rules and start feeling like one idea seen from different angles.

---

## 1. Every object has three things

Whenever Python creates an object, that object has:

```text
identity   →  who it is        (never changes during its life)
type       →  what kind it is  (int, str, list, ...)
value      →  what it holds    (may change, but only if the type is mutable)
```

You can inspect all three:

```python
x = [10, 20]

print(id(x))      # identity  → some integer, e.g. 140245678123456
print(type(x))    # type      → <class 'list'>
print(x)          # value     → [10, 20]
```

Now think about what each one means when the list is changed:

```python
x.append(30)
```

- The **value** changed: `[10, 20, 30]`.
- The **type** did not: still a `list`.
- The **identity** did not: it is still the same object.

That last point is the heart of mutation. A mutable object can change its value **while remaining the same object**. An immutable object cannot: "changing" it really means making a different object and rebinding the name (Lesson 1, sections 5 and 6).

---

## 2. A name is a key in a namespace

In Lesson 1 we drew names as arrows. Here is what the arrow really is.

Python keeps each scope's names in a **dictionary**. The key is the name (a string) and the value is the object.

```python
x = 10

print("x" in globals())    # True
print(globals()["x"])      # 10
```

`globals()` is the actual dictionary holding every module-level name.

```text
globals()   (a dict)
┌──────────┬────────────┐
│  "x"     │ ───────► 10
│  "name"  │ ───────► "John"
│  "items" │ ───────► [1, 2, 3]
└──────────┴────────────┘
```

So when Lesson 4 said Python searches **L → E → G → B**, it was literally looking up a key in the local dictionary, then the enclosing one, then `globals()`, then the built-ins.

And this gives us a precise definition:

> **A variable is a name (a key in a namespace) bound to an object.**
> **Assignment adds or updates that key. It never copies the object.**

---

## 3. More things than `=` bind names

Assignment is only one way to create a name. All of these bind a name to an object:

```python
import math              # binds "math" to the module object

def greet():             # binds "greet" to a function object
    pass

class User:              # binds "User" to a class object
    pass

for item in [1, 2, 3]:   # binds "item" on every iteration
    pass

with open("notes.txt", "w") as f:   # binds "f" to the file object
    pass

try:
    int("abc")
except ValueError as err:           # binds "err" to the exception object
    pass

def add(a, b):           # calling add(1, 2) binds "a" and "b" to the arguments
    return a + b
```

The pattern is always the same: *a name now points to an object*. Nothing is copied.

---

## 4. Containers hold references, not objects

This is the idea that unlocks the next four lessons.

A list does not *contain* its elements the way a box contains marbles. A list contains **references** to objects.

```python
a = [1, 2]
container = [a, a]
```

What does that look like?

```text
a ────────────┐
              ▼
          [1, 2]  ◄──────┐
              ▲          │
container ───► [ • , • ]─┘
                 │
                 └──────► (same list)
```

`container` has two slots, and **both slots point to the same list**.

Take a moment and predict what this prints before reading further:

```python
a = [1, 2]
container = [a, a]

print(container[0] is container[1])

a.append(3)
print(container)
```

Answer:

```text
True
[[1, 2, 3], [1, 2, 3]]
```

Why?

- `container[0]` and `container[1]` are two references to **one** list, so `is` is `True`.
- `a.append(3)` mutates that one list.
- Every route to it, whether through the name `a`, `container[0]` or `container[1]`, shows the change.

Nothing was duplicated. There was only ever one list.

---

## 5. Dictionary values and attributes are references too

The same rule applies everywhere an object can be stored:

```python
shared = [1, 2, 3]

settings = {"allowed": shared}
other = {"backup": shared}

settings["allowed"].append(4)

print(shared)          # [1, 2, 3, 4]
print(other["backup"]) # [1, 2, 3, 4]
```

Three different places (a name, a dict value, another dict value) refer to the same list. This is called **aliasing**: one object reachable through several routes.

When we reach classes, you will see that an object's attributes (`self.items`) are references in exactly the same way.

---

## 6. Aliasing: the good and the bad

Aliasing is not a bug. It is how Python avoids copying large objects. Passing a 10-million-row list to a function costs nothing, because only a reference is passed (Lesson 2).

But it becomes a bug the moment you *forget* it is happening:

```python
default_settings = {"theme": "dark", "tags": []}

user_settings = default_settings        # not a copy!
user_settings["theme"] = "light"

print(default_settings["theme"])        # light  ← the "default" has changed
```

Here a "personal" setting silently rewrote the shared default. The cure is knowing, at every assignment, whether you created a new object or just added another name for the same one. Lesson 26 shows how to make real copies.

---

## 7. Chained assignment

```python
a = b = []
```

This reads as *"bind both names to the **same** new list."* It evaluates `[]` once.

```python
a = b = []
a.append(1)
print(b)           # [1]
```

Compare it with:

```python
a, b = [], []
a.append(1)
print(b)           # []
```

Here `[]` is evaluated **twice**, creating two different lists.

```text
a = b = []              a, b = [], []

a ──┐                   a ───► [ ]
    ├──► [ ]            b ───► [ ]
b ──┘
```

For immutable values (`a = b = 0`) chained assignment is harmless, because nobody can mutate `0`. For mutable ones, it is a classic source of surprise.

---

## 8. An immutable container can hold mutable objects

Now a subtle one. A tuple is immutable, but what exactly is immutable about it?

```python
t = ([1, 2], 3)

t[0].append(99)
print(t)
```

Predict the result.

```text
([1, 2, 99], 3)
```

The tuple was "modified"? Not really.

```text
t ───► ( • , • )
         │   │
         │   └──► 3
         ▼
       [1, 2, 99]
```

What a tuple promises is that **its own slots will never point somewhere else**. It does *not* promise that the objects in those slots are frozen. The slot still points to the same list; the list itself changed.

If you try to change the slot, Python refuses:

```python
t[0] = [5, 6]     # TypeError: 'tuple' object does not support item assignment
```

This also explains something from Lesson 22: a tuple containing a list cannot be a dictionary key, because its hash would depend on a value that can change.

```python
hash(([1], 2))    # TypeError: unhashable type: 'list'
```

> **Rule:** immutability is about the **references an object holds**, not about everything reachable through those references.

---

## 9. A list can contain itself

Because lists hold references, nothing stops a list from holding a reference to itself:

```python
a = []
a.append(a)

print(a)           # [[...]]
print(a[0] is a)   # True
```

```text
a ───► [ • ]
         │
         └──► (back to the same list)
```

Python prints `[...]` as a placeholder instead of looping forever. This is a good demonstration that the list really does store references: a list that "contained" a full copy of itself would be impossible.

We will meet this shape again in Lesson 28, because objects pointing at each other in a loop cause an interesting memory problem.

---

## 10. `del` removes a name, not an object

```python
a = [1, 2, 3]
b = a

del a

print(b)          # [1, 2, 3]
print(a)          # NameError: name 'a' is not defined
```

`del a` removes the key `"a"` from the namespace dictionary. The list is untouched, because `b` still refers to it.

```text
Before:   a ──┐
              ├──► [1, 2, 3]
          b ──┘

After:        ┌──► [1, 2, 3]
          b ──┘          (name "a" no longer exists)
```

The object is only destroyed when **nothing at all** refers to it any more. That is the subject of Lesson 28.

---

## 11. Returning a reference exposes the original

A function that returns an internal object hands out a *reference*, not a copy:

```python
_cache = {"hits": 0}

def get_cache():
    return _cache

c = get_cache()
c["hits"] = 999

print(_cache)       # {'hits': 999}
```

The caller never touched `_cache` by name, yet changed it. In real services this is how internal state gets corrupted by code far away.

Two common defences:

```python
def get_cache():
    return dict(_cache)          # return a (shallow) copy

def get_hits():
    return _cache["hits"]        # return only the immutable piece
```

---

## 12. Which operations create new objects?

When you read code, ask one question at every line: *"Is a new object created here, or is an existing one just being referenced?"*

| Creates a **new** object                    | Gives back an **existing** object          |
|---------------------------------------------|--------------------------------------------|
| literals: `[]`, `{}`, `"abc"`               | assignment: `b = a`                        |
| `a + b` on lists, `a[:]`, `list(a)`         | indexing: `a[0]` (the stored reference)    |
| comprehensions                              | `d["key"]`, `d.get("key")`                 |
| `sorted(x)`, `x.copy()`                     | a function that does `return param`        |
| calling a class: `User()`                   | `x.attr` (the stored reference)            |
| `copy.deepcopy(x)`                          | `for item in container` (each stored item) |

Mutation methods (`append`, `extend`, `update`, `sort`) belong to neither column. They **change an existing object in place** and return `None`.

---

## ✅ Takeaways

- Every object has an **identity**, a **type** and a **value**; mutable objects can change value while keeping identity.
- Names are keys in namespace dictionaries. Assignment adds or updates a key and **never copies** the object.
- Containers, dictionaries and attributes all hold **references**.
- Aliasing is normal and efficient, but you must always know when it is happening.
- `del` removes a name, not an object.
- Immutability protects the *references an object holds*, not the objects behind them.

---

## 🎯 Checkpoint 23

Don't run these. Predict, then check.

**Q1**

```python
a = [1, 2]
b = [a, a]
b[0].append(3)
print(b)
print(b[0] is b[1])
```

**Q2**

```python
a = b = []
a.append(1)
print(b)

a, b = [], []
a.append(1)
print(b)
```

**Q3**

```python
t = ([1], [2])
t[0].append(10)
print(t)
t[1] = [20]
```

**Q4**

```python
x = [1, 2, 3]
y = x
del x
print(y)
print(x)
```

**Q5**

```python
def f(d):
    d["n"] = 1
    return d

original = {}
result = f(original)
print(result is original)
print(original)
```

**Q6 — explain in words:** `a = []` then `a.append(a)` prints `[[...]]`. What does this tell you about how a list stores its elements?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[[1, 2, 3], [1, 2, 3]]
True
```

`b[0]` and `b[1]` are the same list, so appending through `b[0]` shows up in both slots.

**Q2**

```text
[1]
[]
```

`a = b = []` makes one list with two names. `a, b = [], []` makes two lists.

**Q3**

```text
([1, 10], [2])
TypeError: 'tuple' object does not support item assignment
```

The first line mutates a list inside the tuple (allowed). The second line tries to change what a tuple slot points to (not allowed).

**Q4**

```text
[1, 2, 3]
NameError: name 'x' is not defined
```

`del x` removes only the name `x`. The list lives on through `y`.

**Q5**

```text
True
{'n': 1}
```

The function received a reference, mutated the dictionary and returned that same dictionary.

**Q6**

A list stores **references** to objects, not copies of them. Because the stored reference can point back at the list itself, you get a self-containing structure. `[...]` is Python's marker to avoid printing forever.

</details>

---

**Next: `is` vs `==`.** We have used both operators since Lesson 1. Now we will pin down exactly what each one asks, why `is` gives surprising answers with numbers and strings, and the specific situations where `is` is exactly the right tool.

---

# Lesson 24 — `is` vs `==`

We met these two operators in Lesson 1 and used them again in Lesson 22. You already know the headline: `==` compares values, `is` compares identity.

This lesson goes beyond the headline, because the details are where real bugs and many interview questions live.

---

## 1. Two different questions

```text
a == b   →  "Do a and b have equal value?"
a is b   →  "Are a and b literally the same object?"
```

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)    # True   equal contents
print(a is b)    # False  two separate lists
print(a is c)    # True   same list, two names
```

```text
a ───► [1, 2, 3]       b ───► [1, 2, 3]       c ──► (same as a)

a == b → True          a is b → False         a is c → True
```

How are they implemented?

| Operator | What Python actually does                                         | Can you customise it? |
|----------|-------------------------------------------------------------------|-----------------------|
| `a == b` | calls `a.__eq__(b)`                                               | **Yes**               |
| `a is b` | compares the two object identities (like `id(a) == id(b)`)        | **No**                |

That last column is the whole story. `is` always tells the truth about identity. `==` tells you whatever the class author decided.

---

## 2. Same object implies equal; equal does not imply same

```text
          ┌───────────────────────────────┐
          │     equal values  (==)        │
          │   ┌───────────────────────┐   │
          │   │   same object  (is)   │   │
          │   └───────────────────────┘   │
          └───────────────────────────────┘
```

If two names refer to the same object, they are equal (with one famous exception in section 9). But two *different* objects can easily be equal. This is why `a == b` can be `True` while `a is b` is `False`.

---

## 3. `==` can lie, `is` cannot

Here is a small class. (See the class primer at the top of this file if `__eq__` is new. It is the method Python calls for `==`.)

```python
class AlwaysEqual:
    def __eq__(self, other):
        return True


obj = AlwaysEqual()

print(obj == 5)        # True
print(obj == "hello")  # True
print(obj == None)     # True
print(obj is None)     # False
```

The author said "I am equal to everything", so `==` agrees. But `obj is None` is `False`, because `is` does not ask the object anything. It just compares identity.

This is the real reason for the rule from Lesson 1:

```python
if value is None:      # ✅ cannot be fooled
    ...

if value == None:      # ❌ depends on value.__eq__
    ...
```

(Libraries such as NumPy also redefine `==` to compare element by element, so `array == None` does not return a single yes/no.)

---

## 4. The small-integer surprise

You have seen this since Lesson 1:

```python
a = 10
b = 10
print(a is b)       # True
```

Now try values that are built at runtime, so the compiler can't merge them:

```python
a = int("256"); b = int("256")
print(a is b)       # True

a = int("257"); b = int("257")
print(a is b)       # False
```

Same operation, different answer, just because the number is different.

CPython keeps a pre-built cache of the integers **-5 to 256**. Any time such an integer is needed, the same object is reused. Outside that range, each computation creates a fresh object.

```python
a = int("-5");  b = int("-5")
print(a is b)       # True

a = int("-6");  b = int("-6")
print(a is b)       # False
```

Now the part that confuses people. Put this in a script:

```python
a = 257
b = 257
print(a is b)       # True  (in a script!)
```

Why `True` here? Because both `257` values are **constants written in the same piece of source code**, and the compiler merges identical constants into one object before the program even runs. Type the same two lines into the interactive prompt one at a time and you will usually get `False`.

So the result depends on the cache range, on whether the compiler merged constants, and on the Python version. That is exactly why:

> **Never use `is` to compare numbers.** Use `==`.

Python even warns you if you try. Writing `x is 10` gives a `SyntaxWarning` saying you probably meant `==`.

---

## 5. Strings behave the same way

```python
a = "hello"
b = "hello"
print(a is b)          # True
```

Literal strings written in your code are often shared. CPython also **interns** (caches) some strings, mainly ones that look like identifiers. But strings built while the program runs are separate objects:

```python
s1 = "".join(["he", "llo"])    # built at runtime
s2 = "hello"

print(s1 == s2)                # True
print(s1 is s2)                # False
```

You can force sharing with `sys.intern`:

```python
import sys
print(sys.intern(s1) is sys.intern(s2))    # True
```

A literal with a space, like `"hello world"`, isn't interned as an identifier, yet two copies written in the same file still come out as one object because of the same constant merging we saw for `257`.

> **Rule:** use `==` for strings. Whether two equal strings happen to be the same object is an implementation detail.

---

## 6. When `is` is exactly right

`is` has a small number of correct, common uses. They all involve objects that are **guaranteed to exist only once**.

**1. The singletons: `None`, `True`, `False`**

```python
if result is None:
    ...
```

There is only one `None` object in a running program (Lesson 22, Part B13), so `is None` is both correct and fast.

For booleans, prefer plain truthiness:

```python
if flag:           # normal
    ...

if flag is True:   # only when you must tell True apart from 1 or "yes"
    ...
```

**2. Your own sentinel object**

What if `None` is a legitimate value and you still need to know whether an argument was supplied? Create a unique object that nobody else can accidentally pass:

```python
_MISSING = object()          # a brand-new, unique object


def get_value(data, key, default=_MISSING):
    if key in data:
        return data[key]
    if default is _MISSING:          # caller gave no default at all
        raise KeyError(key)
    return default


print(get_value({"a": None}, "a"))             # None  (the stored value)
print(get_value({}, "a", default=None))        # None  (the default we passed)
print(get_value({}, "a"))                      # KeyError: 'a'
```

Using `default=None` would not work here, because we could not tell "no default" from "the caller wants `None`". The sentinel solves it, and it only works because `is` checks identity, so nothing can equal `_MISSING` except `_MISSING` itself.

This pattern appears in real libraries. Remember it.

---

## 7. Comparing different types with `==`

```python
print(1 == 1.0)       # True   numbers compare by value
print(True == 1)      # True   bool is a subclass of int
print("1" == 1)       # False  different types, no relationship
```

```python
a = 1
b = 1.0
print(a == b)         # True
print(a is b)         # False  an int and a float can never be the same object
```

For built-in types, `==` between unrelated types is normally `False`, not an error. Numeric types are the exception: they are designed to compare by value.

---

## 8. Nested structures compare recursively

```python
print([[1, 2], [3]] == [[1, 2], [3]])     # True
print({"a": [1, 2]} == {"a": [1, 2]})     # True
```

`==` on a container compares element by element, calling `==` on each pair. The two outer lists are different objects and so are the inner ones, but `==` doesn't care.

---

## 9. ⚠️ The NaN edge case: equal-to-itself is not guaranteed

There is one value that is not equal to itself:

```python
nan = float("nan")      # "not a number"
print(nan == nan)       # False
```

That's the floating-point standard, not a Python quirk. Now look at this:

```python
x = float("nan")

print(x == x)           # False
print([x] == [x])       # True   ← !
print(x in [x])         # True
```

Why would the list comparison say `True` when `x == x` is `False`?

Because **container operations check identity first**. When a list compares two elements, it effectively does:

```text
is the same object?  →  yes → treat as equal
otherwise            →  use ==
```

Both lists hold the very same `x`, so the shortcut says "equal" without ever calling `==`. Two different NaN objects give the expected answer:

```python
print([float("nan")] == [float("nan")])    # False
```

Why does Python do this? Speed, and because it guarantees `x in [x]` is true for every object, which would otherwise be broken for NaN. It is a great example of `is` and `==` giving different answers on the same data.

---

## 10. Custom objects without `__eq__`

If a class does not define `__eq__`, Python's default `==` falls back to identity:

```python
class User:
    def __init__(self, name):
        self.name = name


print(User("Asha") == User("Asha"))     # False
u = User("Asha")
print(u == u)                           # True
```

Two users with identical data are "different" because the default `==` behaves like `is`. To make them compare by value you define `__eq__` yourself. That is covered in Lesson 30.

---

## 11. Quick decision guide

| You want to know…                                | Use              |
|--------------------------------------------------|------------------|
| Is this value `None`?                            | `is None`        |
| Is this the unique sentinel I made?              | `is`             |
| Do two numbers, strings, lists, dicts match?     | `==`             |
| Are these two names the same object (debugging)? | `is`             |
| Is it `True`, specifically, not just truthy?     | `is True` (rare) |
| Anything else                                    | `==`             |

---

## ✅ Takeaways

- `==` asks "equal value?" and can be customised through `__eq__`. `is` asks "same object?" and cannot.
- Use `is` for `None` and for your own sentinels. Use `==` for everything else.
- `is` with numbers and strings depends on caching and compiler details. Never rely on it.
- Containers check identity before equality, which is why `[nan] == [nan]` can be `True` for the same NaN object.
- A class without `__eq__` compares by identity.

---

## 🎯 Checkpoint 24

**Q1**

```python
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a == b, a is b)
print(a == c, a is c)
```

**Q2**

```python
x = float("nan")
print(x == x)
print([x] == [x])
print(x in [x])
```

**Q3**

```python
a = 1
b = 1.0
print(a == b, a is b)
```

**Q4**

```python
class AlwaysEqual:
    def __eq__(self, other):
        return True

obj = AlwaysEqual()
print(obj == None)
print(obj is None)
```

**Q5**

```python
_MISSING = object()

def get_value(data, key, default=_MISSING):
    if key in data:
        return data[key]
    if default is _MISSING:
        raise KeyError(key)
    return default

print(get_value({"a": None}, "a"))
print(get_value({}, "a", default=None))
print(get_value({}, "a"))
```

**Q6 — explain in words:** Why is `if value == None:` considered risky, while `if value is None:` is not?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
True True
True False
```

`b` is another name for the list, so equal and identical. `c` is a separate list with the same contents, so equal but not identical.

**Q2**

```text
False
True
True
```

`x == x` uses the real NaN rule. The list comparison and `in` check identity first, find the same object, and stop.

**Q3**

```text
True False
```

An int and a float compare equal by value, but they are always different objects.

**Q4**

```text
True
False
```

The class claims to equal everything, so `==` says `True`. `is` can't be fooled.

**Q5**

```text
None
None
KeyError: 'a'
```

First: key exists, returns the stored `None`. Second: key missing, but a default was supplied (`None`). Third: key missing and no default was given, so `default is _MISSING` and it raises.

**Q6**

`==` runs the object's own `__eq__`, which can be written to return `True` for almost anything, including `None`. `is None` compares identity and only the real `None` object passes.

</details>

---

**Next: `id()`.** We've been using it as a quiet debugging tool. Let's look at exactly what it promises, and what it does not.

---

# Lesson 25 — `id()`

`id()` has been in the background since Lesson 1. We have used it to show that two names point to the same object, or that a mutation kept the same object.

Now we examine what it actually guarantees, because it is easy to over-trust.

---

## 1. What `id()` returns

```python
x = [1, 2, 3]

print(id(x))           # e.g. 140245678123456
print(hex(id(x)))      # e.g. 0x7f8d2c3b5a80
```

`id(obj)` returns an integer that identifies the object. In CPython (the standard implementation) this integer happens to be the **memory address** of the object, which is why `hex(id(x))` looks like the `0x...` you see in default object printouts:

```python
class Point:
    pass

p = Point()
print(p)               # <__main__.Point object at 0x7f8d2c3b5a80>
print(hex(id(p)))      # 0x7f8d2c3b5a80   ← the same number
```

---

## 2. What is *guaranteed*

The language promises exactly this and no more:

> During an object's lifetime, its `id` is **unique** and **never changes**.

Two consequences:

- Two objects that exist at the same time never share an `id`.
- Therefore `a is b` means exactly `id(a) == id(b)`.

```python
a = [1]
b = a
c = [1]

print(id(a) == id(b))     # True
print(id(a) == id(c))     # False
```

---

## 3. ⚠️ What is *not* guaranteed: ids can be reused

The promise only covers an object's **lifetime**. Once an object is gone, its `id` can be handed to a new object.

Predict this:

```python
print(id([1, 2, 3]) == id([4, 5, 6]))
```

Two different lists, so `False`?

On CPython it is usually:

```text
True
```

Here's the sequence:

```text
1. Python creates the list [1, 2, 3] at some address.
2. id() reads that address.
3. Nothing else refers to the list, so it is immediately freed.
4. Python creates the list [4, 5, 6]. The just-freed address is available, so it lands there.
5. id() reads the same address.
```

The two lists never existed at the same time, so no rule was broken. But it shows why you should never treat an `id` as a permanent label for "that object". Once the object dies, the number means nothing.

---

## 4. Using `id()` to see mutation versus rebinding

This is where `id()` is genuinely useful: as a learning and debugging tool. If the id stays the same, the object was changed **in place**. If it changes, you got a **new object**.

```python
a = [1]
original = id(a)

a.append(2)
print(id(a) == original)      # True   mutated in place

a += [3]
print(id(a) == original)      # True   += on a list mutates in place

a = a + [4]
print(id(a) == original)      # False  built a brand-new list and rebound a
```

The same test on immutable types:

```python
t = (1, 2)
original = id(t)
t += (3,)
print(id(t) == original)      # False  tuples can't change; a new tuple was made

n = 500
original = id(n)
n += 1
print(id(n) == original)      # False  a different int object
```

This lines up exactly with Lesson 22 (Part C7): `+=` mutates a list in place but rebinds for tuples and numbers.

> One caution about strings: when a string is built up with `+=` and nothing else refers to it, CPython sometimes resizes it in place as an optimisation. So `id` may stay the same even though strings are immutable. Don't build conclusions about strings from `id`.

---

## 5. Everything has an `id`

```python
def greet():
    pass

print(id(greet))       # functions are objects
print(id(int))         # classes are objects
print(id(len))         # built-in functions too
import math
print(id(math))        # modules too
```

This is Lesson 22's point again: in Python everything you can name is an object, and everything has an identity.

---

## 6. Seeing the mutable default argument

Remember the trap from Lesson 12?

```python
def add_item(item, items=[]):
    print(id(items))
    items.append(item)
    return items


add_item(1)
add_item(2)
add_item(3)
```

All three calls print the **same number**. That confirms the default list is created once, when `def` runs, and every call without an explicit list reuses it.

```python
def f(x=[]):
    return id(x)

mine = []
print(f() == f())             # True   same default list each time
print(f(mine) == id(mine))    # True   we passed our own list
print(f() == id(mine))        # False  the default is a different list
```

---

## 7. Seeing shared rows in a grid

The grid trap from Lesson 22 becomes obvious with ids:

```python
grid = [[0] * 3] * 3

print(id(grid[0]) == id(grid[1]) == id(grid[2]))    # True
```

All three rows are the same list. With a comprehension:

```python
grid = [[0] * 3 for _ in range(3)]

print(id(grid[0]) == id(grid[1]))                   # False
```

---

## 8. Using `id()` from CMD

A quick experiment without creating a file:

```bat
python -c "a = [1]; b = a; c = [1]; print(id(a) == id(b), id(a) == id(c))"
```

Output:

```text
True False
```

Remember: double quotes outside, single quotes inside, if you need a string literal.

---

## 9. Common misuses

**1. Using `id` as a permanent key.**

```python
registry = {}
registry[id(obj)] = "details"      # ❌ the object may die and its id be reused
```

If `obj` is freed, another object can later receive the same id and silently inherit the old entry. If you need to associate data with an object, store the object itself (if it is hashable) or use a `weakref` structure (Lesson 28).

**2. Printing ids and comparing between runs.** The numbers differ every run and between machines.

**3. Assuming `id` is a memory address everywhere.** It is in CPython. In other implementations such as PyPy, `id` is simply a unique number. The language only promises uniqueness during a lifetime.

**4. Using `id` where `is` is clearer.** `id(a) == id(b)` is just a long way of writing `a is b`.

---

## ✅ Takeaways

- `id(obj)` is a unique, constant integer for as long as the object lives. In CPython it is the memory address.
- `a is b` is the same as `id(a) == id(b)`.
- Ids of dead objects can be reused, so never treat them as permanent identifiers.
- An unchanged id after an operation means in-place mutation. A changed id means a new object.
- The shared default list and the shared grid rows are both easy to see through ids.

---

## 🎯 Checkpoint 25

**Q1**

```python
a = [1, 2]
b = a
print(id(a) == id(b))

b += [3]
print(id(a) == id(b))

b = b + [4]
print(id(a) == id(b))
print(a)
```

**Q2**

```python
x = 1000
y = x
y += 1
print(id(x) == id(y))
print(x, y)
```

**Q3**

```python
def f(x=[]):
    return id(x)

mine = []
print(f() == f())
print(f(mine) == id(mine))
print(f() == id(mine))
```

**Q4 — explain in words:** `id([1]) == id([2])` is often `True`, even though they are two different lists. How is that possible, and does it break the promise that ids are unique?

**Q5 — explain in words:** Why is `cache[id(obj)] = result` a risky way to cache results per object?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
True
True
False
[1, 2, 3]
```

`b = a` shares the list. `b += [3]` mutates it in place, so the id is unchanged, and `a` sees `[1, 2, 3]`. `b = b + [4]` builds a new list, so `b` gets a new id, and `a` remains `[1, 2, 3]`.

**Q2**

```text
False
1000 1001
```

`y += 1` makes a new int object (1001) and rebinds `y`. `x` is untouched.

**Q3**

```text
True
True
False
```

The default list is created once and reused. Passing `mine` uses our own list, so its id matches `id(mine)`. The default is a different list from `mine`.

**Q4**

The first list is created, its id is read, and then it is freed because nothing refers to it. The second list is created afterwards and can reuse that freed address. They never existed at the same time, so uniqueness (which only covers simultaneously living objects) is not broken.

**Q5**

When `obj` is destroyed, its id becomes available again. A different, newly created object can receive the same id and would then wrongly find the old object's cached result.

</details>

---

**Next: shallow copy versus deep copy.** We've seen repeatedly that `b = a` does not copy. Next we learn how to really copy, and why even a "real" copy can still share data.

---

# Lesson 26 — Shallow Copy vs Deep Copy

Since Lesson 1 we have kept repeating the same warning: `b = a` does **not** copy. So what does?

This lesson answers that, and then reveals a second surprise: even a genuine copy can still share data with the original. Understanding when that happens is one of the most practical skills in this phase.

---

## 1. The problem

```python
a = [1, 2, 3]
b = a            # not a copy: two names, one list
b.append(4)
print(a)         # [1, 2, 3, 4]
```

If you want an independent list, you must ask for one explicitly.

---

## 2. Ways to make a shallow copy

For the built-in containers, there are several equivalent spellings:

| Type   | Ways to copy                                         |
|--------|------------------------------------------------------|
| `list` | `a.copy()`  ·  `a[:]`  ·  `list(a)`  ·  `copy.copy(a)` |
| `dict` | `d.copy()`  ·  `dict(d)`  ·  `{**d}`  ·  `copy.copy(d)` |
| `set`  | `s.copy()`  ·  `set(s)`  ·  `copy.copy(s)`           |

```python
import copy

a = [1, 2, 3]
b = a.copy()

b.append(4)
print(a)          # [1, 2, 3]
print(b)          # [1, 2, 3, 4]
print(a is b)     # False
```

Great, `a` is safe. But now watch what happens with a *nested* list.

---

## 3. What "shallow" really means

```python
a = [[1, 2], [3, 4]]
b = a.copy()

b[0].append(99)

print(a)
print(b)
```

Take a moment and predict the output.

Answer:

```text
[[1, 2, 99], [3, 4]]
[[1, 2, 99], [3, 4]]
```

`a` changed even though we "copied" it. Why?

A shallow copy creates **one new outer container**, but fills it with the **same references** that the original held.

```text
Before the copy:

a ───► [ ref0 , ref1 ]
          │       │
          ▼       ▼
        [1, 2]  [3, 4]


After  b = a.copy():

a ───► [ ref0 , ref1 ]
          │       │
          ▼       ▼
        [1, 2]  [3, 4]
          ▲       ▲
          │       │
b ───► [ ref0 , ref1 ]      ← a NEW outer list, but its slots point at the SAME inner lists
```

So `b[0].append(99)` reaches through `b` to the shared inner list `[1, 2]` and mutates it. Both outer lists see the change.

---

## 4. Replacing a slot is different from mutating what is in it

This distinction removes most of the confusion. Using the same `a` and `b`:

```python
a = [[1, 2], [3, 4]]
b = a.copy()

b[0] = [9, 9]           # replace slot 0 of b's OWN outer list
print(a)                # [[1, 2], [3, 4]]       a unaffected

b[1].append(5)          # mutate the inner list that BOTH share
print(a)                # [[1, 2], [3, 4, 5]]    a affected
```

- `b[0] = ...` rebinds a slot belonging only to `b`.
- `b[1].append(...)` follows the reference into an object shared by both.

This is Lesson 1's *rebinding vs mutation* again, now happening inside a container.

---

## 5. When a shallow copy is enough

A shallow copy is perfectly safe when the contents are **immutable**: numbers, strings, tuples of immutable things.

```python
prices = [10, 20, 30]
backup = prices.copy()

prices[0] = 99
print(backup)            # [10, 20, 30]
```

Nobody can mutate `10`, so sharing it is harmless. Replacing `prices[0]` only changes `prices`' own slot.

> **Rule of thumb:** if the elements are immutable, shallow is enough. If the elements are mutable and you plan to mutate them, you need more than shallow.

---

## 6. Deep copy

`copy.deepcopy` copies the container **and everything reachable inside it**, recursively.

```python
import copy

a = [[1, 2], [3, 4]]
c = copy.deepcopy(a)

c[0].append(100)

print(a)       # [[1, 2], [3, 4]]
print(c)       # [[1, 2, 100], [3, 4]]
```

```text
a ───► [ ref0 , ref1 ]
          │       │
          ▼       ▼
        [1, 2]  [3, 4]


c ───► [ ref0', ref1' ]
          │        │
          ▼        ▼
        [1, 2]'  [3, 4]'      ← every level duplicated
```

Now `c` is completely independent of `a`.

---

## 7. How deepcopy handles shared references and cycles

You might wonder: if two slots point to the same inner list, does `deepcopy` copy that list twice?

```python
import copy

x = [1]
a = [x, x]               # both slots hold the same list

b = copy.deepcopy(a)

print(b[0] is b[1])      # True    sharing is preserved
print(b[0] is x)         # False   but it is a new list, not x
```

`deepcopy` keeps a record (a **memo**) of every object it has already copied during the call. When it meets `x` a second time, it reuses the copy it already made, so the structure of the copy mirrors the structure of the original.

The same memo makes it safe on cycles:

```python
cyc = []
cyc.append(cyc)

dup = copy.deepcopy(cyc)

print(dup)               # [[...]]
print(dup[0] is dup)     # True
```

A naive recursive copier would loop forever here. `deepcopy` does not.

Compare with `copy.copy`, which doesn't copy inner objects at all:

```python
b2 = copy.copy(a)
print(b2[0] is x)        # True    still the same inner list
```

---

## 8. Immutable objects are not really copied

```python
import copy

t = (1, 2)

print(copy.copy(t) is t)         # True
print(copy.deepcopy(t) is t)     # True
print(t[:] is t)                 # True
```

Copying something that can never change is pointless, so Python returns the very same object.

But a tuple that contains a mutable object has to be genuinely copied by `deepcopy`:

```python
u = ([1], 2)
print(copy.deepcopy(u) is u)     # False
```

And a list slice always makes a new list:

```python
lst = [1, 2]
print(lst[:] is lst)             # False
```

---

## 9. A real backend pattern: default configuration

This bug appears in real code constantly:

```python
DEFAULTS = {"theme": "dark", "tags": []}

user_settings = DEFAULTS.copy()             # shallow copy
user_settings["theme"] = "light"            # fine, replaces a slot
user_settings["tags"].append("admin")       # mutates the SHARED list

print(DEFAULTS)
# {'theme': 'dark', 'tags': ['admin']}      ← the defaults are polluted
```

`DEFAULTS.copy()`, `dict(DEFAULTS)` and `{**DEFAULTS}` are all shallow, so they share the `tags` list.

Fix 1, a deep copy:

```python
user_settings = copy.deepcopy(DEFAULTS)
```

Fix 2, build the new structure explicitly:

```python
user_settings = {**DEFAULTS, "tags": list(DEFAULTS["tags"])}
```

---

## 10. Copy only what you will change

`deepcopy` is a blunt tool. A cleaner habit is to rebuild just the part you are changing and share the rest:

```python
user = {"name": "Asha", "tags": ["a"]}

updated = {**user, "tags": [*user["tags"], "b"]}

print(user)       # {'name': 'Asha', 'tags': ['a']}
print(updated)    # {'name': 'Asha', 'tags': ['a', 'b']}
```

`name` is shared (it is an immutable string, so that's fine). `tags` is a new list. You never needed `deepcopy`.

For a grid you will mutate cell by cell, copy each row:

```python
g = [[1, 2], [3, 4]]
g2 = [row[:] for row in g]

g2[0][0] = 99
print(g)          # [[1, 2], [3, 4]]
print(g2)         # [[99, 2], [3, 4]]
```

This also repairs the `[[0] * 3] * 3` trap from Lesson 22:

```python
grid = [[0] * 3 for _ in range(3)]
```

---

## 11. Copying custom objects

`copy.copy` and `copy.deepcopy` work on instances of your own classes too. A shallow copy makes a new object whose attributes point at the same things.

```python
import copy

class Basket:
    def __init__(self):
        self.items = ["apple"]


b1 = Basket()

b2 = copy.copy(b1)           # new Basket, SAME items list
b2.items.append("pear")
print(b1.items)              # ['apple', 'pear']

b3 = copy.deepcopy(b1)       # new Basket, NEW items list
b3.items.append("fig")
print(b1.items)              # ['apple', 'pear']
```

A class can customise this with the special methods `__copy__` and `__deepcopy__`. You'll rarely need to, but it's good to know the hooks exist.

---

## 12. Limits and costs

**Some objects cannot be deep-copied** because they represent something outside Python's memory:

```python
import copy, threading

copy.deepcopy(threading.Lock())
# TypeError: cannot pickle '_thread.lock' object
```

The same goes for open files, sockets and database connections.

**It is slow on large structures**, because it visits every object. For big payloads, prefer rebuilding only what changed (section 10).

**The JSON round-trip trick** copies JSON-compatible data deeply:

```python
import json

data = {"a": [1, 2], "b": {"c": 3}}
clone = json.loads(json.dumps(data))
```

but it quietly changes things: tuples become lists, non-string keys become strings, and `datetime` objects raise an error. Use it only for plain JSON-like data. (`json` itself is covered in Phase 4.)

---

## ✅ Takeaways

- Assignment never copies. Use `.copy()`, `[:]`, `list()`, `dict()` or `copy.copy()` for a **shallow** copy.
- A shallow copy makes a new outer container that shares the inner objects. Replacing a slot is safe; mutating a shared inner object is not.
- `copy.deepcopy` duplicates everything reachable, preserves shared structure, and handles cycles.
- Immutable objects are returned as-is, not duplicated.
- Often the best fix is to rebuild only the part you change.
- Locks, files and sockets can't be deep-copied.

---

## 🎯 Checkpoint 26

**Q1**

```python
a = [[1, 2], [3, 4]]
b = a.copy()
b[0].append(99)
b[1] = [30, 40]
print(a)
print(b)
```

**Q2**

```python
import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
b[0].append(99)
b[1] = [30, 40]
print(a)
print(b)
```

**Q3**

```python
import copy

t = (1, 2, 3)
print(copy.copy(t) is t)

u = ([1], 2)
print(copy.deepcopy(u) is u)
```

**Q4**

```python
import copy

x = [1]
a = [x, x]
b = copy.deepcopy(a)
b[0].append(2)
print(b)
print(x)
```

**Q5**

```python
defaults = {"tags": []}
user = {**defaults}
user["tags"].append("admin")
print(defaults)
```

**Q6 — explain in words:** Why can `copy.deepcopy` copy a list that contains itself, while a hand-written recursive copier might never finish?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[[1, 2, 99], [3, 4]]
[[1, 2, 99], [30, 40]]
```

`b[0].append(99)` mutates a list shared by both. `b[1] = [30, 40]` only replaces a slot in `b`'s own outer list.

**Q2**

```text
[[1, 2], [3, 4]]
[[1, 2, 99], [30, 40]]
```

With a deep copy, nothing is shared, so `a` never changes.

**Q3**

```text
True
False
```

A tuple of immutable numbers is returned as-is. A tuple holding a list must be genuinely copied.

**Q4**

```text
[[1, 2], [1, 2]]
[1]
```

`deepcopy` preserves the fact that both slots were the same list, so one append appears in both slots of `b`. The original `x` is untouched.

**Q5**

```text
{'tags': ['admin']}
```

`{**defaults}` is a shallow copy. The `tags` list is shared, so the "defaults" were modified.

**Q6**

`deepcopy` remembers every object it has already copied (the memo). When it meets the list again through the cycle, it reuses the existing copy instead of recursing again. A naive copier has no memory and follows the cycle forever.

</details>

---

**Next: nested mutable structures.** Real data such as API responses, configuration and database rows is nested. Everything in Lessons 23 to 26 combines here.

---

# Lesson 27 — Nested Mutable Structures

Real programs rarely deal with one flat list. They deal with a dictionary of lists of dictionaries: an API response, a configuration tree, the state of an agent, a batch of database records.

Every idea from the last four lessons applies at every level of such a structure. This lesson is about reading, building, copying and changing nested data without being surprised.

---

## 1. What a nested structure looks like

```python
data = {
    "team": "Platform",
    "users": [
        {"name": "Asha", "tags": ["admin", "dev"]},
        {"name": "Ravi", "tags": ["dev"]},
    ],
}
```

Draw it as a tree of references:

```text
data ───► { "team", "users" }
              │        │
              ▼        ▼
         "Platform"  [ • , • ]
                       │   │
                       ▼   ▼
                  {name,tags} {name,tags}
                       │            │
                       ▼            ▼
                 ["admin","dev"]  ["dev"]
```

Every arrow is a reference. Every box that can hold something is either mutable (list, dict) or immutable (string, tuple).

---

## 2. Reading is a chain of lookups

```python
print(data["users"][0]["tags"][1])      # dev
```

Each `[...]` works on the **result of the one before it**:

```text
data["users"]        →  the list of users
   [0]               →  the first user dict
   ["tags"]          →  that user's tags list
   [1]               →  the string "dev"
```

You can always break a long chain into named steps, which helps readability and debugging:

```python
users = data["users"]
first = users[0]
tags = first["tags"]
print(tags[1])                           # dev
```

---

## 3. A name inside the structure is not a copy

Here is where Lesson 23 pays off:

```python
first = data["users"][0]       # a reference to the dict inside data

first["name"] = "Asha K"
print(data["users"][0]["name"])    # Asha K
```

`first` is not a duplicate. It is another route to the same dictionary. Change it and `data` changes.

Now rebind the name instead of mutating:

```python
first = {"name": "Someone else"}
print(data["users"][0]["name"])    # Asha K   (data is unaffected)
```

Rebinding `first` only moves the name; it does not touch `data`. Mutation versus rebinding, yet again.

---

## 4. Building nested structures correctly

### 4.1 The shared-row trap

```python
row = [0, 0, 0]
grid = [row, row, row]

grid[1][1] = 5
print(grid)         # [[0, 5, 0], [0, 5, 0], [0, 5, 0]]
```

All three entries are the same list. The same happens with `[[0] * 3] * 3`. Build separate rows:

```python
grid = [[0] * 3 for _ in range(3)]
grid[1][1] = 5
print(grid)         # [[0, 0, 0], [0, 5, 0], [0, 0, 0]]
```

### 4.2 The `dict.fromkeys` trap

```python
d = dict.fromkeys(["a", "b"], [])
d["a"].append(1)

print(d)            # {'a': [1], 'b': [1]}
```

Predict why before reading on. `dict.fromkeys(keys, value)` evaluates `[]` **once** and uses that single object as the value for every key. Both keys refer to the same list.

Use a comprehension, which runs `[]` once per key:

```python
d = {k: [] for k in ["a", "b"]}
d["a"].append(1)

print(d)            # {'a': [1], 'b': []}
```

`dict.fromkeys` is safe with immutable values such as `0`, `None` or `""`, which no one can mutate.

---

## 5. Building a tree on demand with `setdefault`

You met `setdefault` in Lesson 22. It also builds nested structures without checking whether keys exist:

```python
tree = {}

tree.setdefault("a", {}).setdefault("b", []).append(1)
tree.setdefault("a", {}).setdefault("b", []).append(2)

print(tree)         # {'a': {'b': [1, 2]}}
```

Read it left to right: ensure `tree["a"]` exists as a dict, ensure `["b"]` exists as a list, then append. (`collections.defaultdict` does this more elegantly. It is part of Phase 4, topic #79.)

---

## 6. Reading safely when parts may be missing

Real data is messy. Keys are missing and lists are shorter than expected. A direct chain such as `data["users"][5]["name"]` raises an error if anything along the way is absent.

Here is a small helper. It uses `try` / `except`, which is covered fully in Phase 3. For now read it as *"try this; if one of these specific errors happens, return the default instead."*

```python
def deep_get(data, *keys, default=None):
    current = data
    for key in keys:
        try:
            current = current[key]
        except (KeyError, IndexError, TypeError):
            return default
    return current


print(deep_get(data, "users", 0, "name"))                    # Asha
print(deep_get(data, "users", 0, "tags", 1))                 # dev
print(deep_get(data, "users", 5, "name"))                    # None
print(deep_get(data, "users", 0, "email", default="n/a"))    # n/a
```

Notice that it uses `*keys` and a keyword-only `default` from Lesson 3.

---

## 7. How deep must you copy?

The answer depends on **how many levels you will mutate**:

| What you will do                                  | Copy needed                               |
|---------------------------------------------------|-------------------------------------------|
| Replace entries at the top level only             | Shallow copy                              |
| Mutate lists/dicts one level down                 | Copy those inner containers too           |
| Mutate at unknown depth                           | `copy.deepcopy`                           |
| Never mutate, only read                           | No copy at all                            |

Two-level copy of a dictionary of lists:

```python
a = {"k": [[1], [2]]}

b = dict(a)                                              # shallow: shares everything below
c = {key: [row[:] for row in rows] for key, rows in a.items()}   # copies two levels

b["k"][0].append(9)      # reaches the shared structure
c["k"][1].append(8)      # touches only c's own rows

print(a)                 # {'k': [[1, 9], [2]]}
print(c)                 # {'k': [[1], [2, 8]]}
```

---

## 8. Functions that change nested data

A function receives references (Lesson 2), so it can change a caller's nested data without returning anything:

```python
def add_tag(user, tag):          # mutates the caller's dict
    user["tags"].append(tag)
```

That is convenient but can surprise callers. A safer style returns a new structure and leaves the input alone:

```python
def with_tag(user, tag):         # leaves the input untouched
    return {**user, "tags": [*user["tags"], tag]}
```

```python
u = {"name": "Asha", "tags": ["dev"]}

v = with_tag(u, "admin")
print(u)       # {'name': 'Asha', 'tags': ['dev']}
print(v)       # {'name': 'Asha', 'tags': ['dev', 'admin']}
```

Neither style is always right. The important thing is to **choose deliberately and document it**, so a caller is never surprised.

---

## 9. Comparing nested structures

`==` is recursive (Lesson 24, section 8), so you can compare whole trees:

```python
a = {"users": [{"name": "Asha", "tags": ["dev"]}]}
b = {"users": [{"name": "Asha", "tags": ["dev"]}]}

print(a == b)       # True
print(a is b)       # False
```

This is very handy for tests: build an expected structure and compare it to the real one with a single `==`.

---

## 10. Changing nested data while iterating

The rule from Lesson 22 still holds: **do not change the collection you are looping over**.

```python
users = [
    {"name": "A", "active": True},
    {"name": "B", "active": False},
]

# ❌ risky: removing while iterating skips elements
for u in users:
    if not u["active"]:
        users.remove(u)

# ✅ build the result you want
users = [u for u in users if u["active"]]
```

Changing the *contents* of each element is fine, as long as you don't change the list you are iterating:

```python
for u in users:
    u["seen"] = True              # mutates each dict, not the list itself
```

---

## 11. When depth is unknown: recursion

If you do not know how deep a structure goes, a loop with a fixed number of levels will not work. A function that calls itself will:

```python
def flatten(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))     # go deeper
        else:
            result.append(item)
    return result


print(flatten([1, [2, [3, 4]], 5]))          # [1, 2, 3, 4, 5]
```

Recursion is a DSA topic later (D11). For now, notice the shape: *handle one level, and delegate the deeper levels to yourself.*

---

## 12. Using nested data as keys

Lists cannot be dictionary keys or set members. When you need a grid or other nested list as a key, for example to remember states you have already visited, convert it into nested tuples:

```python
grid = [[1, 2], [3, 4]]

# {grid}           # TypeError: unhashable type: 'list'

key = tuple(map(tuple, grid))
print(key)          # ((1, 2), (3, 4))

seen = {key}
print(key in seen)  # True
```

This pattern comes up often in puzzle-style and search problems.

---

## ✅ Takeaways

- Nested data is a tree of references. Every level can be shared.
- A name bound to something inside a structure is an **alias**, not a copy.
- Build separate rows with comprehensions. `[row]*n` and `dict.fromkeys(keys, [])` share one object.
- Copy exactly as deep as you intend to mutate.
- Decide whether functions mutate their input or return new structures, and be consistent.
- Don't change the collection you are iterating over. Build a new one.
- Convert nested lists to nested tuples when you need them as keys.

---

## 🎯 Checkpoint 27

**Q1**

```python
data = {"users": [{"name": "John", "tags": ["a"]}]}
alias = data["users"][0]
alias["tags"].append("b")
alias = {"name": "Sam"}
print(data)
```

**Q2**

```python
d = dict.fromkeys(["x", "y"], [])
d["x"].append(1)
print(d)
print(d["x"] is d["y"])
```

**Q3**

```python
a = {"k": [[1], [2]]}
b = dict(a)
c = {key: [row[:] for row in rows] for key, rows in a.items()}
b["k"][0].append(9)
c["k"][1].append(8)
print(a)
print(c)
```

**Q4**

```python
data = {"users": [{"name": "Asha", "tags": ["a", "b"]}]}
print(deep_get(data, "users", 0, "tags", 1))
print(deep_get(data, "users", 3, "name"))
print(deep_get(data, "users", 0, "email", default="n/a"))
```

(Use the `deep_get` function from section 6.)

**Q5**

```python
print(flatten([1, [2, [3]], 4]))
```

**Q6 — explain in words:** Why does `dict.fromkeys(["a", "b"], 0)` work safely, while `dict.fromkeys(["a", "b"], [])` does not?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{'users': [{'name': 'John', 'tags': ['a', 'b']}]}
```

`alias` pointed to the dictionary inside `data`, so the append was visible through `data`. Rebinding `alias` afterwards only moved the name.

**Q2**

```text
{'x': [1], 'y': [1]}
True
```

`fromkeys` used one list object for both keys.

**Q3**

```text
{'k': [[1, 9], [2]]}
{'k': [[1], [2, 8]]}
```

`b = dict(a)` is shallow, so `b["k"]` is the very same list as `a["k"]`, and the append to its first row shows up in `a`. `c` copied the rows, so `c`'s append stays inside `c`.

**Q4**

```text
b
None
n/a
```

The second call hits an index that doesn't exist, so the default `None` is returned. The third call hits a missing key, so the supplied default is returned.

**Q5**

```text
[1, 2, 3, 4]
```

**Q6**

The value is evaluated once and shared by every key. An integer is immutable, so sharing it can never cause trouble. A list is mutable, so changing it through one key changes it for all keys.

</details>

---

**Next: garbage collection and reference counting.** We have talked about objects being "shared" and "no longer needed". Now we look at what Python does when nothing refers to an object any more.

---

# Lesson 28 — Garbage Collection and Reference Counting

Every example so far has created objects, and we have never once freed one. In C you have to call `free`. In Python you never do. Something else cleans up.

This lesson explains what that something is, when exactly it acts, and the one situation where it can't act immediately. It also explains why a long-running Python service can still run out of memory even though it has "automatic memory management".

> **A note on classes in this lesson.** Some examples use a small class with a `__del__` method so we can *see* the moment an object is destroyed. If classes are new, re-read the class primer at the top of this file. You only need to understand that `__del__` runs when the object is destroyed.

---

## 1. Two cooperating mechanisms

CPython (the standard Python) frees memory using two systems working together:

```text
1. Reference counting   →  immediate, handles almost everything
2. Cyclic garbage collector  →  periodic, handles the cases counting can't
```

We'll take them in order.

---

## 2. Reference counting

Every object carries a number: **how many references currently point at it**.

```python
a = []            # count: 1  (the name a)
b = a             # count: 2  (a and b)
del b             # count: 1
a = None          # count: 0  → the list is freed immediately
```

```text
a = []         a ───► [ ]                     count = 1

b = a          a ──┐
                   ├──► [ ]                  count = 2
               b ──┘

del b          a ───► [ ]                     count = 1

a = None       [ ]   (nothing points here)    count = 0  → destroyed now
```

The moment the count reaches **zero**, CPython destroys the object and reclaims its memory. No waiting, no pause: it happens right there on the line that dropped the last reference.

---

## 3. Seeing the count

`sys.getrefcount` reports the count:

```python
import sys

a = []
print(sys.getrefcount(a))      # 2
```

Why 2 and not 1? Because passing `a` as an argument to `getrefcount` creates a **temporary extra reference** for the duration of the call. So the real count is always one less than what it prints.

Watch it change:

```python
b = a
print(sys.getrefcount(a))      # 3   (a, b, + the temporary)

del b
print(sys.getrefcount(a))      # 2

holder = [a]
print(sys.getrefcount(a))      # 3   (a, the slot in holder, + temporary)

holder.clear()
print(sys.getrefcount(a))      # 2
```

### What changes the count

| Increases the count                         | Decreases the count                          |
|---------------------------------------------|----------------------------------------------|
| `b = a` (another name)                      | `del b`                                      |
| adding it to a list / dict / set            | removing it from a container                 |
| passing it as a function argument           | the function returning (the parameter goes)  |
| storing it as an attribute                  | rebinding a name to something else           |
| a closure capturing it                      | a container holding it being destroyed       |

---

## 4. Seeing destruction happen

Here is a class that announces its own destruction:

```python
class Tracker:
    def __init__(self, name):
        self.name = name

    def __del__(self):
        print(f"   [__del__] {self.name} deleted")
```

**Rebinding drops the last reference:**

```python
t = Tracker("one")
print("rebinding...")
t = None
print("after rebinding")
```

Output:

```text
rebinding...
   [__del__] one deleted
after rebinding
```

The destruction message appears **between** the two prints, exactly on the `t = None` line. That's reference counting at work: the instant the count hit zero, the object was destroyed.

**`del` removes a name, not necessarily the object:**

```python
t1 = Tracker("two")
t2 = t1
del t1
print("still alive:", t2.name)
del t2
print("after del t2")
```

Output:

```text
still alive: two
   [__del__] two deleted
after del t2
```

`del t1` only reduced the count from 2 to 1. The object survived until `del t2` took it to 0.

---

## 5. Immortal objects (Python 3.12 and later)

Try this on a modern Python:

```python
import sys
print(sys.getrefcount(5))        # 4294967295
print(sys.getrefcount(None))     # 4294967295
```

A giant constant means these objects are **immortal**: their count is deliberately never changed and they are never freed. Python does this for objects that live for the whole program (`None`, small integers, interned strings) to avoid wasted work. On older versions you will see large but changing numbers instead.

So `getrefcount` is most informative on **your own objects**, such as lists and instances.

---

## 6. The problem: reference cycles

Reference counting has one weakness. Imagine two objects that point at each other:

```python
class Node:
    def __init__(self, name):
        self.name = name
        self.other = None

    def __del__(self):
        print(f"   [__del__] Node {self.name} freed")


a = Node("A")
b = Node("B")

a.other = b
b.other = a
```

```text
a ───► [ Node A ] ───other───► [ Node B ] ◄─── b
              ▲                     │
              └──────other──────────┘
```

Now delete our names:

```python
del a, b
print("names deleted, nothing freed yet")
```

Output:

```text
names deleted, nothing freed yet
```

No `__del__` message. Why? Look at the counts after `del a, b`:

```text
Node A is still referenced by Node B's .other   → count 1
Node B is still referenced by Node A's .other   → count 1
```

Neither count is zero, yet **nothing else in the program can reach them**. They keep each other alive. Reference counting alone would leak this memory forever.

---

## 7. The cyclic garbage collector

This is why CPython has a second mechanism. Every so often it looks for groups of objects that are only reachable from each other and frees them.

You can trigger it yourself:

```python
import gc

collected = gc.collect()
print(collected > 0)        # True
```

Output, including the messages that were finally printed:

```text
   [__del__] Node A freed
   [__del__] Node B freed
True
```

`gc.collect()` found the unreachable cycle and destroyed it. It returns the number of unreachable objects it found.

### How it decides when to run

The collector is **generational**. New objects start in generation 0, and survivors are promoted to older generations that are checked less often. It runs automatically when the number of new container objects passes a threshold.

```python
import gc
print(gc.get_threshold())       # e.g. (2000, 10, 10) on Python 3.13
```

Older versions commonly showed `(700, 10, 10)`. The numbers have changed between releases, so check your own.

Two useful facts:

- Only objects that can **contain references** (lists, dicts, instances) are tracked. Plain ints and strings can't form cycles and are never tracked.
- You almost never need to call `gc.collect()` yourself. The one common reason to touch the `gc` module is to disable it temporarily for speed in a carefully chosen block of code, and that's an advanced optimisation.

### Where cycles come from in real code

- Parent ↔ child objects (a tree where children know their parent)
- Doubly linked lists
- Callbacks and observers that hold references back to their owner
- Exceptions that hold a traceback that references the frame that caught them

You don't need to avoid these. Just know the cyclic collector exists to clean them up.

---

## 8. Weak references: pointing without keeping alive

Sometimes you want to *refer* to an object without being the reason it stays alive, for example a cache. A **weak reference** does not increase the reference count.

```python
import weakref

obj = Tracker("weak")
r = weakref.ref(obj)

print(r() is obj)       # True   call r() to get the object (or None if it died)

del obj                 # count reaches 0 → destroyed
print(r())              # None
```

Output:

```text
True
   [__del__] weak deleted
None
```

Once the real object died, the weak reference simply returned `None` instead of keeping it alive.

Not every type supports weak references. Built-in `list` and `dict` do not:

```python
weakref.ref([1])
# TypeError: cannot create weak reference to 'list' object
```

but instances of your own classes do.

A handy use is a cache that never keeps unused entries alive:

```python
import weakref

class Report:
    def __init__(self, name):
        self.name = name


cache = weakref.WeakValueDictionary()

r = Report("sales")
cache["sales"] = r
print("sales" in cache)      # True

del r                        # the only strong reference is gone
print("sales" in cache)      # False
```

This also gives us the safe alternative promised in Lesson 25: instead of using `id(obj)` as a key, use a weak structure.

---

## 9. Be careful with `__del__`

`__del__` looks like a convenient "cleanup" hook, but it has real limits:

- Its timing is only predictable in CPython. On implementations that don't use reference counting (for example PyPy) an object may be destroyed much later.
- If `__del__` raises an exception, Python does not propagate it. It prints a warning to the error stream and carries on.
- Objects in a cycle can be destroyed at an unexpected time.
- It runs at interpreter shutdown in an unpredictable order.

> **Rule:** never rely on `__del__` for essential cleanup such as closing files or releasing locks. Use a context manager (`with`, covered in Phase 3, topics #50 to #52) or `try` / `finally`.

---

## 10. "Memory leaks" in a language with garbage collection

If Python frees memory automatically, how can a long-running service still grow until it crashes?

Because the collector only frees objects that are **unreachable**. If your program still *holds* a reference, the object is, by definition, in use, even if you will never need it again.

Typical leaks:

**1. A global cache or log that only grows**

```python
_history = []

def handle_request(payload):
    _history.append(payload)       # grows forever in a long-running service
```

Fix: put a limit on it, for instance `collections.deque(maxlen=1000)` or `functools.lru_cache(maxsize=256)`, or use weak references.

**2. Closures capturing big objects**

```python
def make_handler(huge_data):
    def handler():
        return len(huge_data)       # keeps huge_data alive as long as handler exists
    return handler
```

(Lesson 5: a closure keeps its captured variables alive.)

**3. A mutable default argument** that quietly accumulates (Lesson 12).

**4. Registering callbacks and never unregistering them.**

To investigate real memory growth, the standard library has `tracemalloc`:

```python
import tracemalloc

tracemalloc.start()
data = [str(i) * 10 for i in range(100_000)]
current, peak = tracemalloc.get_traced_memory()
print(f"current: {current / 1_000_000:.1f} MB")
```

The exact number depends on your machine and Python version. The point is that Python can tell you which lines allocated memory.

---

## 11. Other Python implementations

Everything above describes **CPython**. Other implementations make different choices. For example, PyPy uses a tracing garbage collector with no reference counts, so an object may not be destroyed the instant its last name goes away.

This is another reason not to build programs that depend on exactly when `__del__` runs.

---

## ✅ Takeaways

- CPython frees an object **immediately** when its reference count hits zero.
- `del name` removes a name. The object is freed only when its last reference is gone.
- `sys.getrefcount` always shows one extra, for its own temporary argument.
- Reference cycles keep each other alive. The **cyclic garbage collector** finds and frees them periodically.
- Weak references let you refer to an object without keeping it alive.
- Don't rely on `__del__` for essential cleanup.
- "Leaks" in Python are almost always references you forgot you were holding.

---

## 🎯 Checkpoint 28

**Q1**

```python
import sys

a = []
b = a
c = [a, a]
print(sys.getrefcount(a))
```

**Q2**

(Use the `Tracker` class from section 4.)

```python
t = Tracker("x")
u = t
del t
print("A")
u = None
print("B")
```

**Q3**

(Use the `Node` class from section 6.)

```python
import gc

a = Node("A")
b = Node("B")
a.other = b
b.other = a

del a, b
print("collecting")
gc.collect()
print("done")
```

**Q4 — explain in words:** After `del x`, is the object that `x` pointed to always freed? Why or why not?

**Q5 — explain in words:** Your web service slowly uses more and more memory even though Python has garbage collection. Give two realistic causes.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
5
```

References to the list: the name `a`, the name `b`, two slots in `c`, and the temporary reference made by the call to `getrefcount`. That is 1 + 1 + 2 + 1 = 5.

**Q2**

```text
A
   [__del__] x deleted
B
```

`del t` only reduces the count from 2 to 1, so nothing is destroyed before `A` prints. `u = None` drops the last reference and the object is destroyed immediately, before `B`.

**Q3**

```text
collecting
   [__del__] Node A freed
   [__del__] Node B freed
done
```

After `del a, b` the two nodes keep each other alive, so nothing happens. `gc.collect()` finds the unreachable cycle and frees both nodes.

**Q4**

No. `del x` only removes the name and reduces the object's reference count by one. If anything else (another name, a container, a closure) still refers to the object, it stays alive.

**Q5**

Any two of: a global list/dict/cache that only grows; a log or history list that is never trimmed; closures or callbacks that keep large objects alive; callbacks registered and never removed; a mutable default argument accumulating data. In every case the objects are still reachable, so the collector rightly keeps them.

</details>

---

**Next: `__str__` and `__repr__`.** You've now seen how objects live and die. Next we look at how an object presents itself, which is the first of the "special methods" that make your own objects behave like built-in ones.

---

# Lesson 29 — `__str__` and `__repr__`

So far we've been looking at how objects live in memory. From here on we look at how objects **behave**, starting with the simplest behaviour of all: how an object turns itself into text.

This is also your first meeting with Python's **special methods**, the ones with double underscores on both sides. They are the hooks that let your own objects work with `print()`, `len()`, `==` and everything else you've been using. Lesson 30 covers the whole family. This lesson introduces the idea through the two you will use most.

---

## 1. The ugly default

Create a simple object and print it:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y


p = Point(1, 2)
print(p)
```

Output:

```text
<__main__.Point object at 0x7f8d2c3b5a80>
```

That tells you the class and a memory address, and nothing about the data. If you are debugging and see this in a log, it's useless.

Where did that text come from? From a method every object inherits from `object`, called `__repr__`. We can replace it.

---

## 2. Two different audiences

Python has two ways to turn an object into a string, because there are two different readers:

```text
str(x)    →  readable, friendly      →  for the END USER
repr(x)   →  precise, unambiguous    →  for the DEVELOPER
```

Built-in types already follow this:

```python
import datetime
from decimal import Decimal

print(str("a\nb"))                       # a
                                         # b          (two lines)
print(repr("a\nb"))                      # 'a\nb'     (shows the escape and quotes)

print(str(datetime.date(2026, 1, 2)))    # 2026-01-02
print(repr(datetime.date(2026, 1, 2)))   # datetime.date(2026, 1, 2)

print(str(Decimal("1.5")))               # 1.5
print(repr(Decimal("1.5")))              # Decimal('1.5')
```

Look at how each `repr` is **unambiguous**. The quotes tell you it is a string. `datetime.date(2026, 1, 2)` tells you the exact type. `Decimal('1.5')` can't be confused with the float `1.5`.

The design goal for `repr` is:

> If possible, `repr(x)` should look like the Python code that would recreate `x`.

That is literally true for simple built-ins:

```python
value = [1, "a", (2, 3)]
print(repr(value))                  # [1, 'a', (2, 3)]
print(eval(repr(value)) == value)   # True
```

(`eval` runs text as code. We use it here only to demonstrate. Never `eval` text from an untrusted source.)

---

## 3. Writing `__repr__` and `__str__`

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point({self.x!r}, {self.y!r})"

    def __str__(self):
        return f"({self.x}, {self.y})"


p = Point(1, 2)

print(p)            # (1, 2)           → str
print(repr(p))      # Point(1, 2)      → repr
```

You never call these methods directly. You use `print()`, `str()`, `repr()`, and Python calls the right one.

---

## 4. Who calls which?

| Situation                                   | Calls                              |
|---------------------------------------------|------------------------------------|
| `print(p)`                                  | `str(p)`                           |
| `str(p)`                                    | `__str__`, falling back to `__repr__` |
| `repr(p)`                                   | `__repr__`                         |
| `f"{p}"`                                    | same as `str(p)`                   |
| `f"{p!r}"`                                  | `repr(p)`                          |
| `f"{p!s}"`                                  | `str(p)`                           |
| `f"{p=}"`                                   | prints `p=` followed by `repr(p)`  |
| Typing `p` in the interactive prompt        | `repr(p)`                          |
| Showing items **inside** a list, dict, tuple | `repr()` of each item              |
| Logging with `%r`                           | `repr(p)`                          |

The "inside a container" row surprises people:

```python
print(p)            # (1, 2)           ← str
print([p])          # [Point(1, 2)]    ← repr of the element
print(str([p]))     # [Point(1, 2)]
```

Lists always use `repr` for their elements. That's good: `["1", 1]` would otherwise print identically as `[1, 1]`.

And the f-string debugging shorthand:

```python
name = "John"
print(f"{name}")      # John
print(f"{name!r}")    # 'John'
print(f"{name=}")     # name='John'
```

---

## 5. The fallback rule

> If a class defines `__repr__` but not `__str__`, `str()` falls back to `__repr__`.
> The reverse is **not** true.

```python
class OnlyRepr:
    def __repr__(self):
        return "OnlyRepr()"

print(str(OnlyRepr()))     # OnlyRepr()
```

```python
class OnlyStr:
    def __str__(self):
        return "friendly text"

o = OnlyStr()
print(o)                   # friendly text
print([o])                 # [<__main__.OnlyStr object at 0x...>]
```

With only `__str__`, `print(o)` looks fine, but the moment the object appears inside a list, in a log, or in the debugger, you get the ugly default again.

> **Rule:** always write `__repr__`. Write `__str__` only if you want a different, friendlier text for end users.

---

## 6. A good `__repr__` pattern

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"{type(self).__name__}({self.x!r}, {self.y!r})"
```

Two details matter here.

**`type(self).__name__` instead of hard-coding `"Point"`**, so subclasses print correctly:

```python
class Point3(Point):
    pass

print(Point3(1, 2))        # Point3(1, 2)
```

**`!r` on each field**, so values keep their quotes. Without it you cannot tell a string from a number:

```python
class User:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"User(name={self.name})"      # ❌ missing !r


print(User("7"), User(7))
# User(name=7) User(name=7)       ← identical, but one is a string
```

With `{self.name!r}`:

```text
User(name='7') User(name=7)
```

---

## 7. Edge cases

**1. `__str__` and `__repr__` must return a real string.**

```python
class Bad:
    def __str__(self):
        return 5

str(Bad())
# TypeError: __str__ returned non-string (type int)
```

**2. Cycles can crash your `__repr__`.** Built-in containers protect themselves:

```python
c = [1]
c.append(c)
print(c)               # [1, [...]]
```

Your own `__repr__` has no such protection:

```python
class Node:
    def __init__(self):
        self.child = None

    def __repr__(self):
        return f"Node({self.child!r})"


a = Node()
b = Node()
a.child = b
b.child = a

repr(a)
# RecursionError: maximum recursion depth exceeded
```

`a`'s repr calls `b`'s, which calls `a`'s, forever. The standard library offers a guard:

```python
from reprlib import recursive_repr

class Node:
    def __init__(self):
        self.child = None

    @recursive_repr()
    def __repr__(self):
        return f"Node({self.child!r})"
```

Now the loop is cut off and `repr(a)` gives `Node(Node(...))`. (`@recursive_repr()` is a decorator. Decorators are Phase 3.)

**3. Keep `__repr__` safe and quick.** Debuggers, loggers and error messages call it. Don't make it hit the network, read files, or raise exceptions.

**4. Don't leak secrets.** A `repr` is what shows up in logs and tracebacks. Hide sensitive fields:

```python
class Credentials:
    def __init__(self, user, token):
        self.user = user
        self.token = token

    def __repr__(self):
        return f"Credentials(user={self.user!r}, token='***')"
```

---

## 8. A quick look at `__format__`

A format specifier such as `{p:>10}` calls a third method, `__format__`. If your class doesn't define it, Python allows only an empty specifier:

```python
f"{p}"          # works → uses str(p)
f"{p:>10}"      # TypeError: unsupported format string passed to Point.__format__
```

You'd define `__format__` only when your class genuinely needs its own format language, like `datetime` does. For most classes, `__repr__` and `__str__` are all you need.

---

## 9. You often won't write these by hand

In Phase 4 you'll meet `dataclass`, which generates `__init__` and a good `__repr__` for you. Pydantic models (Phase 6) do the same. Knowing what `__repr__` is and why it exists is what lets you judge whether the generated output is good enough.

---

## ✅ Takeaways

- `repr` is for developers: precise and unambiguous. `str` is for users: friendly.
- `print` and f-strings use `str`. The interactive prompt, containers, and `!r` use `repr`.
- `str()` falls back to `__repr__`, but not the other way round. Always write `__repr__`.
- Use `type(self).__name__` and `!r` for subclass-friendly, unambiguous output.
- Both methods must return a string; cyclic references can cause infinite recursion.
- Never put secrets in a `__repr__`.

---

## 🎯 Checkpoint 29

**Q1**

```python
class A:
    def __repr__(self):
        return "A()"

a = A()
print(a)
print([a])
print(str(a))
```

**Q2**

```python
class B:
    def __str__(self):
        return "B-text"

b = B()
print(b)
print([b])
```

(Describe the **shape** of the second output. The exact address will vary.)

**Q3**

```python
name = "Sam"
print(f"{name}", f"{name!r}", f"{name=}")
```

**Q4 — write code:** Add a `__repr__` to this class so that `Money(10, "USD")` prints as `Money(10, 'USD')`, and so a subclass would print its own name.

```python
class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency
```

**Q5 — explain in words:** Why can a hand-written `__repr__` crash with `RecursionError` when two objects reference each other?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
A()
[A()]
A()
```

`str()` falls back to `__repr__`, and the list uses `repr` for its element.

**Q2**

```text
B-text
[<__main__.B object at 0x...>]
```

`print(b)` uses `__str__`. The list uses `repr`, and `B` has no `__repr__`, so you see the ugly default.

**Q3**

```text
Sam 'Sam' name='Sam'
```

**Q4**

```python
class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"{type(self).__name__}({self.amount!r}, {self.currency!r})"
```

**Q5**

Each object's `__repr__` builds its text by calling `repr()` on the other, which calls `repr()` on the first, and so on without end. Built-in containers detect this and print `[...]`. Custom classes need a guard such as `reprlib.recursive_repr`.

</details>

---

**Next: dunder methods.** `__str__` and `__repr__` were two of dozens of special methods. The next lesson shows the whole family, and how to use them to make your own objects feel like built-in ones.

---

# Lesson 30 — Dunder Methods

"Dunder" is short for **d**ouble **under**score. A dunder method is any method named like `__something__`.

You have already met several: `__init__`, `__eq__`, `__repr__`, `__str__`, `__iter__`, `__next__`, `__del__`. They're not random. They form a system that Python calls its **data model**, and understanding it explains how a huge amount of everyday Python actually works.

---

## 1. The big idea: syntax calls methods

When you write this:

```python
len(items)
```

Python quietly turns it into a call to a special method:

```python
type(items).__len__(items)
```

That's the whole trick. **Operators and built-in functions are just notation for calling dunder methods.**

```text
 What you write            What Python calls
 ──────────────            ─────────────────
 len(x)                →   x.__len__()
 x[0]                  →   x.__getitem__(0)
 x + y                 →   x.__add__(y)
 x == y                →   x.__eq__(y)
 str(x)                →   x.__str__()
 for a in x            →   x.__iter__()
```

So a `list` has `__len__` and `__getitem__`, and a `str` has `__add__`, `__len__`, `__iter__`, and so on. If *your* class defines the same methods, your objects can be used with the same syntax.

---

## 2. You almost never call them directly

```python
len(x)         # ✅ do this
x.__len__()    # ❌ don't
```

The one common exception is inside your own classes, where you call a parent's dunder with `super()`, as in `super().__init__()`.

---

## 3. The important dunder methods, by purpose

| Purpose               | Syntax                      | Dunder method(s)                                  |
|-----------------------|-----------------------------|---------------------------------------------------|
| Creating / destroying | `Cls(...)`, end of life     | `__new__`, `__init__`, `__del__`                  |
| Text                  | `str(x)`, `repr(x)`         | `__str__`, `__repr__`, `__format__`               |
| Comparison            | `==  !=  <  <=  >  >=`      | `__eq__`, `__ne__`, `__lt__`, `__le__`, `__gt__`, `__ge__` |
| Hashing               | `hash(x)`, dict key, set member | `__hash__`                                    |
| Truth value           | `bool(x)`, `if x:`          | `__bool__` (falls back to `__len__`)              |
| Arithmetic            | `+  -  *  /  //  %  **`     | `__add__`, `__sub__`, `__mul__`, `__truediv__`, ... |
| Reflected arithmetic  | `2 * x` when `int` can't do it | `__radd__`, `__rmul__`, ...                    |
| In-place arithmetic   | `x += y`                    | `__iadd__`, `__imul__`, ...                       |
| Unary                 | `-x`, `abs(x)`              | `__neg__`, `__abs__`                              |
| Container             | `len(x)`, `x[i]`, `x[i]=v`, `del x[i]`, `i in x`, `for i in x` | `__len__`, `__getitem__`, `__setitem__`, `__delitem__`, `__contains__`, `__iter__` |
| Calling               | `x(...)`                    | `__call__`                                        |
| Context manager       | `with x:`                   | `__enter__`, `__exit__` (Phase 3)                 |
| Attribute access      | `x.name`                    | `__getattribute__`, `__getattr__`, `__setattr__`, `__delattr__` |

We'll build a class that uses many of these.

---

## 4. Building a `Vector` step by step

A two-dimensional vector is a good example because arithmetic on it is natural.

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x!r}, {self.y!r})"
```

### 4.1 Addition: `__add__`

```python
    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)
```

Now `v + w` works:

```python
v = Vector(3, 4)
w = Vector(1, 2)
print(v + w)           # Vector(4, 6)
```

### 4.2 Scaling: `__mul__` and `__rmul__`

```python
    def __mul__(self, k):
        if not isinstance(k, (int, float)):
            return NotImplemented
        return Vector(self.x * k, self.y * k)

    def __rmul__(self, k):
        return self * k
```

```python
print(v * 2)           # Vector(6, 8)
print(2 * v)           # Vector(6, 8)
```

Why do we need `__rmul__`? We'll explain in section 5.

### 4.3 Equality and hashing

```python
    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))
```

```python
print(Vector(3, 4) == Vector(3, 4))     # True
print({Vector(3, 4): "a"}[Vector(3, 4)])  # a
```

### 4.4 Size, truthiness and iteration

```python
    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __bool__(self):
        return bool(self.x or self.y)

    def __len__(self):
        return 2

    def __iter__(self):
        return iter((self.x, self.y))
```

```python
print(abs(v))               # 5.0
print(bool(Vector(0, 0)))   # False
print(len(v))               # 2
x, y = v                    # unpacking works because of __iter__
print(x, y)                 # 3 4
```

Notice how natural it feels. `abs()`, `bool()`, `len()`, `==`, `+`, `*`, and tuple unpacking all work on your own class, and it was nothing more than defining the right methods.

---

## 5. `NotImplemented` and reflected operators

Look at the `isinstance` check in `__add__`:

```python
if not isinstance(other, Vector):
    return NotImplemented
```

`NotImplemented` is a special value meaning *"I don't know how to handle this combination. Please try something else."* Python then tries the other operand's reflected method, and finally raises a `TypeError` if nobody can do it.

Follow `2 * v`:

```text
2 * v
  1. Python asks int:  (2).__mul__(v)    → NotImplemented   (int doesn't know Vectors)
  2. Python asks Vector: v.__rmul__(2)   → Vector(6, 8)     ✓
```

That second step is why `__rmul__` exists. The "r" stands for *right-hand side*.

If nobody can handle it you get a clear error:

```python
v + 5
# TypeError: unsupported operand type(s) for +: 'Vector' and 'int'
```

> **Don't confuse these two.**
> `NotImplemented` is a **value** you *return* from dunder methods to say "not my job".
> `NotImplementedError` is an **exception** you *raise* to say "a subclass must write this method".

Returning `NotImplemented` from `__eq__` is also why `Vector(1, 2) == (1, 2)` quietly gives `False` instead of crashing.

---

## 6. ⚠️ Defining `__eq__` removes `__hash__`

This is one of the most common surprises in this whole topic.

```python
class V:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, V):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)


hash(V(1, 2))
# TypeError: unhashable type: 'V'
print(V.__hash__)        # None
```

When you define `__eq__` without `__hash__`, Python sets `__hash__` to `None` and the class becomes unhashable. It does this on purpose, to protect you from a dangerous inconsistency.

The rule behind it (you saw it in Lesson 22, section F7):

> **Objects that compare equal must have equal hashes.**

If two equal objects hashed differently, a set or dict could hold both as separate entries. So Python refuses to guess. If you want equal-comparing objects to be hashable, define both, as `Vector` did.

One more caution: a hash must **not change while the object is in a set or dict**. Hashing an object whose fields you later mutate is dangerous. For real use, make such objects immutable. Lesson 42 shows how with properties.

---

## 7. Ordering with `__lt__`

```python
class Version:
    def __init__(self, major, minor):
        self.major = major
        self.minor = minor

    def __repr__(self):
        return f"Version({self.major}, {self.minor})"

    def __lt__(self, other):
        return (self.major, self.minor) < (other.major, other.minor)


print(sorted([Version(1, 10), Version(1, 2)]))
# [Version(1, 2), Version(1, 10)]
```

`sorted()`, `min()` and `max()` need only `__lt__`. Even `>` works, because when `a.__gt__(b)` isn't available Python tries the reflected `b.__lt__(a)`:

```python
print(Version(1, 10) > Version(1, 2))     # True
```

For the full set (`<=`, `>=`) you could write all six methods, or use `functools.total_ordering` to generate the rest from `__eq__` and one ordering method. That belongs to Phase 4, topic #77.

---

## 8. Making your own container

A class becomes a sequence by providing `__len__` and `__getitem__`:

```python
class Playlist:
    def __init__(self, songs):
        self._songs = list(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):
        return self._songs[index]


p = Playlist(["a", "b", "c"])

print(len(p))              # 3
print(p[0])                # a
print(p[-1])               # c
print(p[1:])               # ['b', 'c']
print("b" in p)            # True
print(list(reversed(p)))   # ['c', 'b', 'a']

for song in p:
    print(song)            # a, b, c
```

We didn't define `__iter__`, `__contains__` or `__reversed__`, and yet `for`, `in` and `reversed()` work. Python has **fallbacks**: if there is no `__iter__`, it calls `__getitem__` with 0, 1, 2, … until `IndexError`. This is the older sequence protocol, and it ties back to Lesson 7.

Only `__getitem__` (without `__len__`) gives iteration but not `len()`:

```python
class Bag:
    def __init__(self, items):
        self._items = items

    def __getitem__(self, i):
        return self._items[i]


b = Bag([10, 20, 30])
print(list(b))             # [10, 20, 30]
print(20 in b)             # True
len(b)                     # TypeError: object of type 'Bag' has no len()
```

Writing `__iter__` explicitly is cleaner, and it is what Lesson 7's iterator protocol described. To allow assignment and deletion, add `__setitem__` and `__delitem__`.

---

## 9. Truthiness: `__bool__`, then `__len__`

How does Python decide whether an object is truthy?

```text
1. Does the class define __bool__ ?   → use it
2. else, does it define __len__ ?     → truthy if the length is not 0
3. else                               → always truthy
```

```python
class Empty:
    def __len__(self):
        return 0


print(bool(Empty()))        # False
```

```python
class Both:
    def __len__(self):
        return 0

    def __bool__(self):
        return True


print(bool(Both()))         # True    __bool__ wins
```

This is why empty lists, strings and dicts are falsy (Lesson 22, Part B): they have `__len__` returning 0.

---

## 10. Callable objects: `__call__`

Defining `__call__` lets you use an object like a function:

```python
class Counter:
    def __init__(self):
        self.n = 0

    def __call__(self):
        self.n += 1
        return self.n


c = Counter()
c()
print(c())             # 2
print(callable(c))     # True
```

Compare this with the closure-based counter from Lesson 5. Both hold state between calls. The closure is shorter. The class is clearer when there's more than one piece of state or when you want extra methods. You will see callable objects all over frameworks.

---

## 11. In-place operators: `__iadd__`

When you write `x += y`, Python first looks for `__iadd__`. If it isn't defined, it falls back to `x = x + y`.

```python
print(hasattr(list, "__iadd__"))      # True   list += mutates in place
print(hasattr(tuple, "__iadd__"))     # False  tuple += rebuilds and rebinds
```

```python
a = [1]
alias = a
a += [2]
print(alias)           # [1, 2]       the same list was extended
```

This is exactly the explanation behind Lesson 22 (Part C7) and Lesson 25: `+=` mutates lists, but for tuples and numbers it creates a new object and rebinds.

---

## 12. Dunder lookups happen on the type

When Python runs `len(x)`, it looks for `__len__` on the **class** of `x`, not on the instance:

```python
class Plain:
    pass

p = Plain()
p.__len__ = lambda: 5      # attached to this one instance

len(p)
# TypeError: object of type 'Plain' has no len()
```

So you can't add a dunder to a single object after the fact. It has to be defined on the class. (This is a deliberate rule that keeps these lookups fast and predictable.)

---

## 13. Naming conventions: underscore levels

| Name            | Meaning                                                           |
|-----------------|-------------------------------------------------------------------|
| `name`          | public                                                            |
| `_name`         | "internal use" by convention (nothing enforces it)                |
| `__name`        | **name mangling**: Python renames it to `_ClassName__name` (Lesson 31) |
| `__name__`      | a **dunder**: reserved for Python's data model                    |

> Never invent your own `__something__` names. They are reserved for Python and future versions might give them a meaning.

---

## 14. Why this lesson matters

Frameworks lean on this system everywhere:

- NumPy and pandas define `__add__`, `__getitem__` and `__eq__` so arrays and tables behave like numbers and lists.
- Pydantic and ORMs use attribute-access dunders to give you smart fields.
- FastAPI and many libraries rely on `__call__` and the context-manager methods.

Once you see that "special" behaviour is just ordinary methods with agreed names, libraries stop feeling like magic.

---

## ✅ Takeaways

- Operators and built-ins are notation that call dunder methods on the **type**.
- Return `NotImplemented` (the value) to let Python try the other operand; raise `NotImplementedError` (the exception) to say "subclass must implement".
- Defining `__eq__` alone makes a class unhashable. Equal objects must hash equally.
- `__getitem__` + `__len__` make a sequence; `for`, `in` and `reversed()` come free through fallbacks.
- Truthiness checks `__bool__`, then `__len__`.
- `+=` uses `__iadd__` if present (lists), otherwise `__add__` and rebinding (tuples, numbers).
- Don't invent your own dunder names.

---

## 🎯 Checkpoint 30

**Q1 — match each expression with the dunder Python uses:**

```text
len(x)    x[0]    x + y    x == y    bool(x)
x()       str(x)  hash(x)  for a in x    a in x
```

**Q2**

```python
class A:
    def __eq__(self, other):
        return True

print(A() == 1, hash(A()))
```

**Q3**

```python
class Box:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

print(bool(Box([])), bool(Box([0])))
```

**Q4 — explain in words:** Using the `Vector` class, trace what Python does for `3 * Vector(1, 2)`.

**Q5 — explain in words:**

```python
a = (1, 2)
b = a
b += (3,)
print(a)
```

Which dunder methods are involved, and why is `a` unchanged?

**Q6 — write code:** Add `__lt__` to a class `Employee(name, salary)` so that `sorted(employees)` orders by salary.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
len(x)        → __len__
x[0]          → __getitem__
x + y         → __add__  (then y.__radd__)
x == y        → __eq__
bool(x)       → __bool__  (falls back to __len__)
x()           → __call__
str(x)        → __str__  (falls back to __repr__)
hash(x)       → __hash__
for a in x    → __iter__  (falls back to __getitem__)
a in x        → __contains__  (falls back to iterating)
```

**Q2**

`A() == 1` is `True`, but evaluating `hash(A())` raises `TypeError: unhashable type: 'A'`. Because `print` needs both arguments first, **nothing is printed**; the error stops the line. Defining `__eq__` without `__hash__` makes the class unhashable.

**Q3**

```text
False True
```

`Box([])` has length 0, so it's falsy. `Box([0])` has length 1, so it's truthy (the item being `0` doesn't matter).

**Q4**

1. Python calls `(3).__mul__(Vector(1, 2))`. `int` doesn't know about vectors and returns `NotImplemented`.
2. Python then calls `Vector(1, 2).__rmul__(3)`, which returns `self * 3`, giving `Vector(3, 6)`.

**Q5**

Tuples have no `__iadd__`, so `b += (3,)` falls back to `b = b + (3,)`, which calls `__add__`. That creates a **new** tuple and rebinds `b`. The original tuple, still referenced by `a`, is untouched, so `a` stays `(1, 2)`.

**Q6**

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __lt__(self, other):
        return self.salary < other.salary

    def __repr__(self):
        return f"Employee({self.name!r}, {self.salary!r})"
```

</details>

---

**Next: classes and objects.** Lessons 29 and 30 hinted at how classes work. Now we study the class itself properly: what `self` is, where an object's data lives, and what really happens when you create an instance.

---

# Lesson 31 — Classes and Objects

So far we have been using classes the way you use a library: calling them, seeing what they do. Now we open the hood.

A **class** describes a kind of object: what data it holds and what it can do. An **object** (also called an **instance**) is one particular thing of that kind.

```text
class  Dog               →  the idea of a dog (the blueprint)
object Dog("Rex")        →  one specific dog
object Dog("Bella")      →  another specific dog
```

But Python adds a twist that is worth keeping in mind from the start: **the class itself is also an object.** We'll see that in section 8.

---

## 1. The smallest possible class

```python
class Point:
    pass


p = Point()
p.x = 3
p.y = 4

print(p.x, p.y)       # 3 4
```

Even with an empty body you can create instances and hang attributes on them. But writing `p.x = ...` by hand for every object is repetitive and error-prone, so we normally set up attributes in a special method.

---

## 2. `__init__` and `self`

```python
class User:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hi {self.name}"


u = User("Asha")
print(u.name)         # Asha
print(u.greet())      # Hi Asha
```

Two things need explaining.

### `__init__`

When you write `User("Asha")`, Python creates a blank `User` object and then calls `__init__` on it, passing `"Asha"`. Its job is to **initialise** the new object by storing its starting data. (Lesson 35 covers exactly what happens before `__init__` runs.)

### `self`

`self` is just the first parameter. It receives **the object the method is being called on**.

```python
u.greet()          # Python converts this into ↓
User.greet(u)      # the same call; u becomes self
```

Both give exactly the same result:

```python
print(User.greet(u))    # Hi Asha
print(u.greet())        # Hi Asha
```

So `self` isn't special syntax. It's an ordinary parameter that Python fills in for you. (`self` is only a convention, but a universal one. Always use it.)

---

## 3. Methods are functions that become "bound"

```python
print(type(User.greet))    # <class 'function'>
print(type(u.greet))       # <class 'method'>
```

- `User.greet`, reached through the class, is a plain **function** that expects `self`.
- `u.greet`, reached through an instance, is a **bound method**: the function with `u` already attached as `self`.

```text
User.greet     function(self)
u.greet        bound method  =  function + the object u
```

That's why you write `u.greet()` with no arguments. The object is already stored inside the bound method.

---

## 4. Where an object's data lives

Every ordinary instance carries its own dictionary of attributes:

```python
u = User("Asha")
print(vars(u))        # {'name': 'Asha'}
print(u.__dict__)     # same thing
```

```text
u ───► object
         └── __dict__  ───►  { "name": "Asha" }
```

When you write `self.name = name`, you're adding the key `"name"` to that dictionary. Reading `u.name` looks it up. It's the same namespace idea we saw for global names in Lesson 23.

---

## 5. Attributes can be added at any time (and that has a downside)

Python doesn't make you declare attributes in advance:

```python
u.city = "Chennai"
print(vars(u))        # {'name': 'Asha', 'city': 'Chennai'}
```

That flexibility makes typos silent:

```python
u.nmae = "Asha K"            # typo: creates a brand-new attribute
print(vars(u))
# {'name': 'Asha', 'city': 'Chennai', 'nmae': 'Asha K'}
```

No error. The real `name` was not updated. Tools that help: type checkers and linters (Phase 4), and `__slots__` below.

There are three built-in helpers for working with attributes by name:

```python
print(hasattr(u, "name"))            # True
print(getattr(u, "zip", "none"))     # none     (default when missing)
setattr(u, "zip", "600001")
print(u.zip)                         # 600001
```

### `__slots__`: restricting attributes

```python
class Tiny:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


t = Tiny(1, 2)
t.z = 3
# AttributeError: 'Tiny' object has no attribute 'z'
```

`__slots__` replaces the per-object dictionary with fixed storage. That saves memory when you create millions of small objects, and it turns attribute typos into errors. The trade-off is that slotted objects have no `__dict__`, so `vars(t)` doesn't work. You won't need it often.

---

## 6. What really happens when you write `User("Asha")`

```text
User("Asha")
    │
    ├─ 1. create a blank User object            (__new__, Lesson 35)
    ├─ 2. call  __init__(that_object, "Asha")   fills in its attributes
    └─ 3. hand the finished object back to you
```

You only wrote step 2. Python handled the rest.

---

## 7. The class body runs at definition time

Remember from Lesson 22 that `def` is a statement that runs when Python reaches it? So is `class`. Everything directly inside a class body executes immediately, in order:

```python
class Demo:
    print("class body is running")
    x = 1


print("after class")
```

Output:

```text
class body is running
after class
```

Nothing called `Demo()`. The body ran simply because Python reached the `class` statement. The names created inside (`x`, and any `def`s) are collected and become the class's attributes.

---

## 8. A class is an object too

```python
print(type(u))              # <class '__main__.User'>
print(type(User))           # <class 'type'>
print(type(type))           # <class 'type'>
print(User.__name__)        # User
print(u.__class__ is User)  # True
print(isinstance(u, User))  # True
print(isinstance(User, type))   # True
```

- `u` is an instance of `User`.
- `User` itself is an instance of `type`.
- `type` is an instance of itself (the ground floor).

Because a class is an object, you can pass it around like any other value:

```python
maker = User             # another name for the class
v = maker("Ravi")        # same as User("Ravi")
print(v.name)            # Ravi
```

This is the idea behind factories and frameworks that accept a class and create instances for you.

---

## 9. ⚠️ Mutable default arguments again

Lesson 12's trap appears in constructors, and it is just as dangerous:

```python
class Team:
    def __init__(self, members=[]):        # ❌ one list for all teams
        self.members = members


t1 = Team()
t2 = Team()
t1.members.append("Asha")

print(t2.members)       # ['Asha']       ← t2 changed too
```

The default list is created once, when `def` runs, so every `Team()` without arguments shares it. The fix is the same as before:

```python
class Team:
    def __init__(self, members=None):
        self.members = [] if members is None else list(members)
```

`list(members)` also protects against a caller keeping a reference to the list they passed in.

---

## 10. Equality: instances compare by identity unless told otherwise

```python
print(User("Asha") == User("Asha"))      # False
```

Two objects with identical data are still different objects, and the default `==` is identity (Lesson 24, section 10). To compare by value, define `__eq__` (Lesson 30).

---

## 11. Privacy by convention and name mangling

Python has no `private` keyword. It has conventions.

```python
class Mg:
    def __init__(self):
        self._weak = 1        # "please treat as internal"
        self.__secret = 2     # name-mangled
```

A single leading underscore is a message to other programmers. Nothing stops access.

A double leading underscore triggers **name mangling**: Python renames the attribute to include the class name.

```python
m = Mg()
print(sorted(vars(m)))      # ['_Mg__secret', '_weak']

m.__secret
# AttributeError: 'Mg' object has no attribute '__secret'

print(m._Mg__secret)        # 2    still reachable if you really want it
```

The purpose of mangling isn't security. It prevents **accidental name collisions** in subclasses (Lesson 36). Python's attitude is "we're all consenting adults here".

---

## 12. A complete worked example

```python
class Account:
    bank = "Demo Bank"                       # class attribute (Lesson 33)

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount
        return self.balance

    def __repr__(self):
        return f"Account({self.owner!r}, balance={self.balance!r})"


acc = Account("John", 100)
print(acc.deposit(50))         # 150
print(acc)                     # Account('John', balance=150)
```

(`raise` stops the function and signals an error. It's covered fully in Phase 3.)

Notice how the pieces fit together: `__init__` stores state, `deposit` is a method that works on `self`, and `__repr__` makes the object printable.

---

## 13. Objects are references (Lesson 23 applies fully)

```python
def add_bonus(account):
    account.balance += 10


acc = Account("John", 100)
alias = acc

add_bonus(acc)

print(acc.balance)        # 110
print(alias.balance)      # 110
print(alias is acc)       # True
```

`alias` and `acc` are two names for one object, and `add_bonus` received a third route to it. All three see the change. Everything you learned in Lessons 23 to 28 about references, copies and lifetime applies to instances without modification:

- `copy.copy(acc)` and `copy.deepcopy(acc)` work as in Lesson 26.
- When the last reference to `acc` disappears, the object is freed (Lesson 28).

---

## ✅ Takeaways

- A class describes a kind of object. An instance is one particular object of that kind.
- `__init__` initialises a new instance. `self` is simply the instance, passed in automatically: `u.greet()` is `User.greet(u)`.
- Each instance stores its attributes in its own `__dict__`.
- Methods accessed through an instance are **bound methods**.
- The class body runs once, at definition time. A class is itself an object of type `type`.
- Never use a mutable default argument in `__init__`.
- The default `==` is identity. Single underscore is a convention; double underscore triggers name mangling.

---

## 🎯 Checkpoint 31

**Q1**

```python
class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1


c1 = Counter()
c2 = c1
c1.increment()
c2.increment()
print(c1.count, c2.count)
```

**Q2**

```python
Counter.increment(c1)
print(c1.count)
print(type(Counter.increment))
print(type(c1.increment))
```

(Continue from Q1.)

**Q3**

```python
c3 = Counter()
c3.cuont = 5
print(c3.count)
print(vars(c3))
```

**Q4**

```python
class Team:
    def __init__(self, members=[]):
        self.members = members

a = Team()
b = Team()
a.members.append("X")
print(b.members)
```

**Q5**

```python
class Demo:
    print("one")
    def method(self):
        print("two")

print("three")
Demo()
print("four")
```

**Q6 — explain in words:** When you call `c2.increment()`, what does `self` refer to inside the method?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
2 2
```

`c1` and `c2` are the same object, so both increments hit the same counter.

**Q2**

```text
3
<class 'function'>
<class 'method'>
```

Calling through the class and passing the instance explicitly is exactly what `c1.increment()` does. Via the class it is a plain function. Via the instance it is a bound method.

**Q3**

```text
0
{'count': 0, 'cuont': 5}
```

The typo silently created a new attribute `cuont`; `count` was never touched.

**Q4**

```text
['X']
```

The default list is shared by every `Team()` created without arguments.

**Q5**

```text
one
three
four
```

The class body prints `one` when the class is defined. Creating `Demo()` does not run `method`, so `two` is never printed.

**Q6**

`self` is the object `c2` is bound to (which, because `c2 = c1`, is the same single `Counter` object). `c2.increment()` is translated to `Counter.increment(c2)`.

</details>

---

**Next: instance methods, class methods and static methods.** We've only written ordinary methods so far. Python has three kinds, and each receives something different as its first argument.

---

# Lesson 32 — Instance, Class and Static Methods

In Lesson 31 every method we wrote started with `self`. That's the most common kind, but Python has three, and each one receives something different as its first argument.

This lesson introduces all three and how to call them. Lesson 34 then compares them and shows how to choose between them.

---

## 1. One class, three kinds of method

```python
class Employee:
    company = "Acme"          # class attribute
    headcount = 0             # class attribute

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.headcount += 1

    def raise_salary(self, percent):            # instance method
        self.salary += self.salary * percent / 100

    @classmethod
    def from_string(cls, text):                 # class method
        name, salary = text.split(",")
        return cls(name, float(salary))

    @staticmethod
    def is_valid_salary(amount):                # static method
        return amount > 0
```

Using them:

```python
e = Employee("Asha", 50000)
e.raise_salary(10)
print(e.salary)                       # 55000.0

e2 = Employee.from_string("Ravi,60000")
print(e2.name, e2.salary)             # Ravi 60000.0

print(Employee.is_valid_salary(-5))   # False
print(Employee.headcount)             # 2
```

Three methods, three different ways of being called. Let's look at each.

---

## 2. Instance methods: the default

```python
def raise_salary(self, percent):
    self.salary += self.salary * percent / 100
```

- No decorator.
- The first parameter (called `self` by convention) receives **the instance**.
- It can read and change that object's data, and can also reach the class through `self.__class__` or `type(self)`.

Use an instance method when the behaviour depends on **one particular object's data**.

### Calling it through the class

Because `Employee.raise_salary` is just a function that expects `self`, you can call it through the class if you hand over the instance yourself:

```python
Employee.raise_salary(e, 10)       # same as e.raise_salary(10)
```

But forget the instance and look at what happens:

```python
Employee.raise_salary(10)
# TypeError: Employee.raise_salary() missing 1 required positional argument: 'percent'
```

This message surprises people. The `10` was taken as `self`, so the **second** parameter, `percent`, is the one that is missing. When an error blames the wrong parameter, suspect a missing `self`.

(Older Python versions word this error slightly differently, for example `raise_salary() missing ...` without the class name.)

---

## 3. Class methods: `@classmethod`

```python
@classmethod
def from_string(cls, text):
    name, salary = text.split(",")
    return cls(name, float(salary))
```

- Marked with the `@classmethod` decorator. (Decorators are Phase 3. For now read `@classmethod` as "treat the next function as a class method".)
- The first parameter, `cls`, receives **the class itself**, not an instance.
- It can read and change class-level data, and can create instances with `cls(...)`.

The most common use is the **alternative constructor**: a way to build an object from some other kind of input.

```python
e2 = Employee.from_string("Ravi,60000")
```

Python allows only one `__init__` per class, so classmethods are how you offer "create from a string", "create from a dictionary", "create from environment variables", and so on.

Why write `cls(...)` instead of `Employee(...)`? Because `cls` is whatever class the method was called on. If a subclass calls it, it builds a subclass instance. Lesson 34 shows why that matters.

---

## 4. Static methods: `@staticmethod`

```python
@staticmethod
def is_valid_salary(amount):
    return amount > 0
```

- Marked with `@staticmethod`.
- Python passes **nothing** automatically. No `self`, no `cls`.
- It's an ordinary function that happens to live inside the class's namespace.

```python
print(Employee.is_valid_salary(-5))     # False
print(e.is_valid_salary(100))           # True   works via an instance as well
```

Use a static method for a utility that belongs *conceptually* to the class but needs neither an instance nor the class.

---

## 5. Side by side

| Kind            | Decorator        | First argument         | Can use instance data | Can use class data |
|-----------------|------------------|------------------------|:---------------------:|:------------------:|
| Instance method | none             | the instance (`self`)  | ✅                    | ✅ (via `type(self)`) |
| Class method    | `@classmethod`   | the class (`cls`)      | ❌                    | ✅                 |
| Static method   | `@staticmethod`  | nothing                | ❌                    | ❌ (unless named explicitly) |

And how each may be called:

| Called through… | Instance method          | Class method                   | Static method          |
|-----------------|--------------------------|--------------------------------|------------------------|
| an instance `e` | `e.m()` ✅               | `e.m()` ✅ (`cls` = `type(e)`) | `e.m()` ✅             |
| the class `C`   | `C.m(e)` (pass instance) | `C.m()` ✅                     | `C.m()` ✅             |

---

## 6. Seeing the machinery

You can inspect what kind of thing each is:

```python
print(type(Employee.raise_salary))             # <class 'function'>
print(type(e.raise_salary))                    # <class 'method'>   (bound to e)

print(type(Employee.__dict__["from_string"]))  # <class 'classmethod'>
print(type(Employee.__dict__["is_valid_salary"]))  # <class 'staticmethod'>
```

A bound method keeps hold of both the instance and the original function:

```python
m = e.raise_salary

print(m.__self__ is e)                      # True
print(m.__func__ is Employee.raise_salary)  # True
```

```text
e.raise_salary   =   bound method
                       ├── __self__  → e
                       └── __func__  → the function in the class
```

`classmethod` and `staticmethod` are special wrapper objects stored in the class. When you access them, they decide what to hand back. The mechanism behind this (descriptors) is the subject of Lesson 42.

---

## 7. Forgetting `self`

```python
class H:
    def helper():              # forgot self
        return 1


H().helper()
# TypeError: H.helper() takes 0 positional arguments but 1 was given
```

Python bound the instance and passed it in, but the function accepts nothing. Notice that the message says "1 was given", counting the hidden instance. If you want a function that doesn't need the instance, make it explicit with `@staticmethod`.

---

## 8. A class method that tracks class-level state

```python
class Registry:
    items = []

    @classmethod
    def register(cls, item):
        cls.items.append(item)
        return len(cls.items)


Registry.register("a")
print(Registry.register("b"))     # 2
print(Registry.items)             # ['a', 'b']
```

It works on shared, class-level data without ever creating an instance. (Careful with class-level mutable state: Lesson 33 explains why it is shared by everything.)

---

## 9. Not every function needs to be a method

If a function needs neither the instance nor the class, ask whether it should live in the class at all. A plain module-level function is often simpler:

```python
def is_valid_salary(amount):
    return amount > 0
```

Make it a static method when the function is clearly part of the class's story, or when subclasses might want to override it. Lesson 34 expands on this.

---

## ✅ Takeaways

- **Instance method**: no decorator; receives the instance as `self`; works with one object's data.
- **Class method**: `@classmethod`; receives the class as `cls`; used for alternative constructors and class-level data.
- **Static method**: `@staticmethod`; receives nothing automatic; a plain function in the class's namespace.
- Accessed through an instance, a function becomes a **bound method** carrying `__self__` and `__func__`.
- A "missing argument" error that names the wrong parameter often means you passed the arguments without an instance.

---

## 🎯 Checkpoint 32

(Use the `Employee` class from section 1.)

**Q1**

```python
a = Employee("A", 100)
b = Employee.from_string("B,200")
print(type(b).__name__, b.salary)
print(Employee.headcount)
```

**Q2**

```python
print(a.is_valid_salary(0))
print(Employee.is_valid_salary(1))
```

**Q3**

```python
m = a.raise_salary
print(m.__self__ is a)
print(m.__func__ is Employee.raise_salary)
```

**Q4 — what is wrong?**

```python
class Tool:
    def run():
        return "ok"

Tool().run()
```

**Q5 — explain in words:** When would you choose a class method instead of an instance method?

**Q6 — explain in words:** What does `Employee.raise_salary(10)` print, and why does the error mention `percent` and not `self`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
Employee 200.0
2
```

`from_string` calls `cls(name, float(salary))`, so `b` is an `Employee` with a float salary. Two employees have been created, so `headcount` is 2.

**Q2**

```text
False
True
```

A static method works the same whether called on an instance or the class.

**Q3**

```text
True
True
```

**Q4**

`run` takes no parameters, but Python passes the instance automatically, so the call fails with `TypeError: Tool.run() takes 0 positional arguments but 1 was given`. Fix it with `def run(self):` or mark it `@staticmethod`.

**Q5**

When the method doesn't need a particular object, but does need the class: for example, to build an object from a different kind of input (an alternative constructor) or to read or update class-level data.

**Q6**

It raises `TypeError: Employee.raise_salary() missing 1 required positional argument: 'percent'`. Called through the class, no instance is bound, so the `10` fills the first parameter, `self`. That leaves `percent` without a value.

</details>

---

**Next: class attributes versus instance attributes.** We've used both without really comparing them. The difference causes some of the most common bugs in object-oriented Python.

---

# Lesson 33 — Class Attributes vs Instance Attributes

An object's data can live in two different places, and which place you use changes whether the data is **shared** or **private to one object**.

This lesson is where the ideas of namespaces (Lesson 23), mutation versus rebinding (Lesson 1), and LEGB scope (Phase 1, Lesson 4) all come together in one practical rule.

---

## 1. Two places for data

```python
class Dog:
    species = "Canis"                  # class attribute: lives on the class

    def __init__(self, name):
        self.name = name               # instance attribute: lives on one object
```

```text
Dog  (the class object)
 └── __dict__ ──► { "species": "Canis", "__init__": <function>, ... }

d1 = Dog("Rex")
 └── __dict__ ──► { "name": "Rex" }

d2 = Dog("Bella")
 └── __dict__ ──► { "name": "Bella" }
```

- **Class attribute**: one copy, stored on the class, shared by every instance.
- **Instance attribute**: one copy per object, stored in that object's own `__dict__`.

You can see both dictionaries:

```python
print(vars(d1))            # {'name': 'Rex'}
print("species" in Dog.__dict__)   # True
```

---

## 2. Reading: Python searches outward

When you write `d1.species`, the instance doesn't have `species` in its own dictionary. Python then looks on the class.

```text
d1.species
   1. look in d1.__dict__        → not found
   2. look in Dog.__dict__       → found: "Canis"
   3. (then parent classes, Lesson 36)
   4. not found anywhere → AttributeError
```

```python
d1 = Dog("Rex")
print(d1.species)          # Canis    found on the class
```

This is the same search-outward idea as LEGB: the nearest match wins.

---

## 3. Assigning: Python always writes to the instance

Here's the rule that explains almost everything, and you've seen it before:

> **Reading searches outward. Assigning creates or updates the name in the nearest namespace, which for an attribute is the instance.**

Compare with Phase 1, Lesson 4: reading a variable searches L → E → G → B, but assigning creates a *local* unless you say `global`. It's the same pattern in a new place.

```python
d1 = Dog("Rex")
d2 = Dog("Bella")

d1.species = "Wolf"           # creates an INSTANCE attribute on d1

print(Dog.species)            # Canis
print(d1.species)             # Wolf
print(d2.species)             # Canis
print(vars(d1))               # {'name': 'Rex', 'species': 'Wolf'}
```

`d1.species = "Wolf"` didn't change the class. It added a new key to `d1`'s own dictionary that now **shadows** the class value for `d1` only.

Delete the instance attribute and the class value shows through again:

```python
del d1.species
print(d1.species)             # Canis
```

---

## 4. Changing the class attribute

To change the shared value, assign through the class:

```python
Dog.species = "Changed"

print(d1.species, d2.species)     # Changed Changed
```

Every instance that has *not* shadowed it sees the new value immediately, because they all look it up on the class.

---

## 5. ⚠️ Trap 1: a mutable class attribute is shared by everyone

```python
class Team:
    members = []                  # one list, on the class


t1 = Team()
t2 = Team()
t1.members.append("Asha")

print(t2.members)                 # ['Asha']
```

`t1.members.append(...)` reads `members` (found on the class), then **mutates** that single shared list. No assignment to the instance ever happened.

Fix: create per-object data in `__init__`:

```python
class Team:
    def __init__(self):
        self.members = []          # a new list for every Team
```

---

## 6. ⚠️ Trap 2: `+=` on a class attribute through an instance

This one is sneaky:

```python
class A:
    items = []


a1 = A()
a1.items += [1]

print(A.items)            # [1]
print(vars(a1))           # {'items': [1]}
print(a1.items is A.items)   # True
```

Two things happened:

```text
a1.items += [1]   means   a1.items = a1.items.__iadd__([1])

1. a1.items.__iadd__([1])  →  mutates the SHARED class-level list in place
2. a1.items = (that same list) →  creates an instance attribute pointing at it
```

So the shared list was mutated **and** an instance attribute was created that points at the same list. The data is still shared. It just looks less obvious now.

---

## 7. ⚠️ Trap 3: the broken instance counter

Counting how many objects have been created is a classic exercise, and a classic bug:

```python
class C:
    count = 0

    def __init__(self):
        self.count += 1       # ❌ looks like it updates the class counter


c1 = C()
c2 = C()

print(C.count)                # 0
print(c1.count, c2.count)     # 1 1
print(vars(c1))               # {'count': 1}
```

Why? `self.count += 1` expands to `self.count = self.count + 1`:

```text
1. read self.count   → found on the class: 0
2. add 1             → 1
3. assign self.count → creates an INSTANCE attribute count = 1
```

Each instance builds its own `count` and the class counter stays at 0. This is "assigning always goes to the instance" in action.

Fix: assign through the class.

```python
class C:
    count = 0

    def __init__(self):
        C.count += 1          # ✅ updates the class attribute


c1 = C()
c2 = C()

print(C.count)                # 2
print(c1.count)               # 2     read through the class
print(vars(c1))               # {}    no shadowing
```

`type(self).count += 1` also works, but with subclasses it behaves differently. We'll see why in Lesson 34.

---

## 8. Methods are class attributes too

`def` inside a class creates a function stored in the class dictionary:

```python
print("greet" in User.__dict__)       # True
print("greet" in vars(u))             # False
```

That's why every instance can call `greet` without carrying its own copy. Method lookup follows the same rule as any attribute: instance dictionary first, then class.

---

## 9. Subclasses can override class attributes

```python
class Sub(Dog):
    species = "Sub"


print(Sub("x").species)      # Sub
print(Dog("y").species)      # whatever Dog.species currently is
```

The search order goes through the subclass first, then its parents. Lesson 36 covers this fully.

---

## 10. Which one should I use?

| The data is…                                         | Use                           |
|------------------------------------------------------|-------------------------------|
| Different for every object (name, balance, id)       | **instance** attribute        |
| A constant for the whole class (`MAX_RETRIES = 3`)   | **class** attribute           |
| A default value that instances may override          | **class** attribute           |
| A shared registry or counter                         | **class** attribute (assign through the class) |
| A mutable collection that belongs to each object     | **instance** attribute, created in `__init__` |

Naming: constants are written `UPPER_CASE` by convention.

---

## 11. Tools for investigating

```python
vars(obj)            # the instance's own attributes (same as obj.__dict__)
Class.__dict__       # everything defined on the class
dir(obj)             # all attribute names found through the whole lookup chain
```

When an attribute isn't behaving, printing `vars(obj)` and checking `"name" in Class.__dict__` answers "where does this live?" almost every time.

---

## ✅ Takeaways

- Class attributes are shared and stored on the class. Instance attributes belong to one object.
- **Reading** searches instance → class → parents. **Assigning** always writes to the instance.
- `obj.attr = value` shadows a class attribute for that object only; it does not change the class.
- A mutable class attribute is shared by all instances. Create per-object collections in `__init__`.
- `self.count += 1` creates an instance attribute. Update class-level counters through the class.
- Methods are just class attributes holding functions.

---

## 🎯 Checkpoint 33

**Q1**

```python
class Dog:
    species = "Canis"

a = Dog()
b = Dog()
a.species = "Wolf"
Dog.species = "Fox"
print(a.species, b.species)
```

**Q2**

```python
class Team:
    members = []

t1 = Team()
t2 = Team()
t1.members.append("X")
print(t2.members)
```

**Q3**

```python
class C:
    count = 0
    def __init__(self):
        self.count += 1

x = C()
y = C()
print(C.count, x.count, y.count)
```

**Q4 — fix the counter** so that after creating three objects, `C.count` is `3`. Which line changes?

**Q5**

```python
class A:
    items = []

a1 = A()
a2 = A()
a1.items += [1]
print(a2.items)
print("items" in vars(a1), "items" in vars(a2))
```

**Q6 — explain in words:** After `d.species = "Wolf"`, what does `del d.species` do, and why?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
Wolf Fox
```

`a` has its own `species` that shadows the class attribute. `b` reads from the class, which became `"Fox"`.

**Q2**

```text
['X']
```

The list is a class attribute, shared by all instances. `append` mutates it without assigning anything to the instance.

**Q3**

```text
0 1 1
```

Each `self.count += 1` creates an instance attribute with the value 1. The class attribute never changes.

**Q4**

Change `self.count += 1` to `C.count += 1`.

**Q5**

```text
[1]
True False
```

`a2.items` still reads the shared class list, which `a1`'s `+=` mutated. `a1` also gained an instance attribute `items` (pointing at that same list); `a2` did not.

**Q6**

`del d.species` removes the instance attribute from `d.__dict__`. The class attribute was never touched, so lookups on `d` fall through to the class again, and `d.species` returns the class value.

</details>

---

**Next: `classmethod` vs `staticmethod` vs instance method.** Now that you know all three and where attributes live, we can decide which to use, and we'll see how inheritance changes the answer.

---

# Lesson 34 — `classmethod` vs `staticmethod` vs Instance Method

In Lesson 32 we learned what each kind of method *is*. In this lesson we focus on the question you'll face when you write code: **which kind should this method be?**

We'll also look at what happens when inheritance enters the picture, because that's where the differences stop being theoretical.

---

## 1. The one question that decides

Ask: **"What does this method need?"**

```text
needs data from ONE object?  ───────────────►  instance method   (self)

needs the CLASS (to build objects, or  ─────►  class method      (cls)
to touch class-level data)?

needs NEITHER?  ────────────────────────────►  static method     (or a plain function)
```

That one question settles most cases. The rest of the lesson is the exceptions and the traps.

---

## 2. Instance method: it depends on this object

```python
class Account:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):          # needs self.balance
        self.balance += amount
```

If the method reads or changes an object's own state, it's an instance method. This is the default and by far the most common.

---

## 3. Class method: alternative constructors and `cls`

### 3.1 Why `cls(...)` beats hard-coding the class name

```python
class Shape:
    def __init__(self, size):
        self.size = size

    @classmethod
    def from_str(cls, text):
        return cls(int(text))               # ✅ builds whatever class it was called on

    @classmethod
    def bad_from_str(cls, text):
        return Shape(int(text))             # ❌ always builds a Shape


class Square(Shape):
    pass


print(type(Square.from_str("3")).__name__)       # Square
print(type(Square.bad_from_str("3")).__name__)   # Shape
```

`Square.from_str("3")` gives a `Square`, because `cls` is `Square`. The version that hard-codes `Shape` ignores the subclass, which silently breaks inheritance.

> **Rule:** inside a class method, build objects with `cls(...)`, not with the class's own name.

### 3.2 Called on an instance, `cls` is still the class

```python
sq = Square(1)
print(sq.from_str("2").__class__.__name__)       # Square
```

Even when called through an instance, a class method receives the **class** (`type(sq)`), never the instance.

---

## 4. ⚠️ The inheritance trap with class-level state

Take a counter stored on a class and updated in a class method:

```python
class A:
    count = 0

    @classmethod
    def inc(cls):
        cls.count += 1


class B(A):
    pass


B.inc()

print(A.count)                  # 0
print(B.count)                  # 1
print("count" in B.__dict__)    # True
```

Calling `B.inc()` passed `cls = B`. Then `cls.count += 1` expands to `B.count = B.count + 1`:

```text
1. read B.count   → not on B, found on A: 0
2. add 1          → 1
3. assign B.count → creates a NEW class attribute on B
```

So `B` got its own `count`, and `A.count` stayed at 0. This is exactly Lesson 33's "assigning creates a new name on the nearest namespace," applied to classes instead of instances.

Whether that's a bug or a feature depends on your intent:

- If every subclass should have its **own** counter, this is what you want.
- If there should be **one shared** counter, name the base class explicitly (`A.count += 1`) or store the counter somewhere that isn't reassigned (a dictionary or a list, which you mutate).

---

## 5. Static method: no access to the class or instance

```python
class Employee:
    @staticmethod
    def is_valid_salary(amount):
        return amount > 0
```

A static method can't see `self` or `cls`. If it needs the class, either use `@classmethod` or refer to the class by name (but remember the subclass problem from section 3).

### Static method or plain function?

Both work. Prefer a **plain module-level function** when the logic is general and not really about the class. Choose a `@staticmethod` when:

- the function is clearly part of the class's concept and you want it grouped there (`Employee.is_valid_salary`), or
- you want subclasses to be able to **override** it. A module-level function can't be overridden through inheritance.

---

## 6. How they work under the hood (a preview)

```python
class E:
    def greet(self): ...

    @classmethod
    def c(cls): ...

    @staticmethod
    def s(): ...


print(type(E.__dict__["greet"]))     # <class 'function'>
print(type(E.__dict__["c"]))         # <class 'classmethod'>
print(type(E.__dict__["s"]))         # <class 'staticmethod'>
```

The class stores three different kinds of objects. When you access them as `E.c` or `instance.c`, those objects intercept the access and decide what to return: a function bound to the instance, a function bound to the class, or the bare function. They do this through a protocol called the **descriptor protocol**. Lesson 42 explains it, and also shows how `property` uses the same machinery.

---

## 7. A realistic example

A configuration object created from environment variables:

```python
import os


class Config:
    def __init__(self, host, port):
        self.host = host
        self.port = port

    @classmethod
    def from_env(cls):                        # needs the class to build one
        host = os.environ.get("APP_HOST", "localhost")
        port = int(os.environ.get("APP_PORT", "8000"))
        cls.validate_port(port)
        return cls(host, port)

    @staticmethod
    def validate_port(port):                  # needs neither the class nor an object
        if not 1 <= port <= 65535:
            raise ValueError(f"invalid port: {port}")

    def url(self):                            # needs this object's data
        return f"http://{self.host}:{self.port}"
```

All three kinds appear, each for a clear reason. Run it from CMD:

```bat
set APP_PORT=9000
python app.py
```

(`set` creates an environment variable for the current CMD window only.)

```python
cfg = Config.from_env()
print(cfg.url())          # http://localhost:9000
```

---

## 8. Interview-style traps

| Statement                                                         | True or false?                                                  |
|-------------------------------------------------------------------|-----------------------------------------------------------------|
| A static method can read `self.name`                              | False: it receives no instance.                                 |
| A class method called on an instance receives the instance        | False: it receives the **class** of that instance.              |
| A static method called on an instance receives the instance       | False: it receives nothing automatically.                       |
| `cls(...)` and `ClassName(...)` always behave the same            | False: they differ as soon as a subclass is involved.           |
| A class method can't change instance data                         | True: it has no instance (unless you build or are passed one).  |
| Forgetting `self` in an instance method is an error at definition | False: it fails later, when the method is called.               |

---

## 9. Summary table

| Question                                | Instance | Class method | Static |
|-----------------------------------------|:--------:|:------------:|:------:|
| Receives                                | instance | class        | nothing |
| Can read/write one object's data        | ✅       | ❌           | ❌     |
| Can create objects of the right subclass | via `type(self)(...)` | ✅ `cls(...)` | ❌ |
| Typical use                             | behaviour of an object | alternative constructors, class state | utilities |
| Can be overridden by subclasses         | ✅       | ✅           | ✅     |

---

## ✅ Takeaways

- Choose by asking what the method needs: an object (instance), the class (class method), or nothing (static / plain function).
- Always build objects inside class methods with `cls(...)` so subclasses work.
- `cls.count += 1` on a subclass creates a **new** attribute on that subclass; the parent's value is untouched.
- A static method is a function in the class's namespace; prefer a plain function when it isn't really about the class.
- Class methods called through an instance still receive the class.

---

## 🎯 Checkpoint 34

**Q1**

```python
class Shape:
    def __init__(self, s):
        self.s = s

    @classmethod
    def make(cls, s):
        return cls(s)

    @classmethod
    def make_bad(cls, s):
        return Shape(s)

class Circle(Shape):
    pass

print(type(Circle.make(1)).__name__)
print(type(Circle.make_bad(1)).__name__)
```

**Q2**

```python
class A:
    count = 0
    @classmethod
    def inc(cls):
        cls.count += 1

class B(A):
    pass

B.inc()
B.inc()
A.inc()
print(A.count, B.count)
```

**Q3 — which kind?** For each, say instance, class or static:

```text
a) Return a User built from a JSON string
b) Add an item to this particular cart
c) Check whether a string looks like an email address
d) Read how many users exist across the whole class
e) Format this invoice's total for display
```

**Q4 — fix:** make `A.count` the single shared counter for `A` and all its subclasses.

**Q5 — explain in words:** Why is `return Shape(s)` inside a class method usually a mistake?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
Circle
Shape
```

`cls` is the class the method was called on. `make_bad` ignores it and always builds a `Shape`.

**Q2**

```text
1 2
```

`B.inc()` creates `B.count` (starting from the inherited 0), so two calls make `B.count` equal to 2. `A.inc()` adds one to `A.count`, so `A.count` is 1.

**Q3**

```text
a) class method (alternative constructor)
b) instance method
c) static method (needs neither)
d) class method (reads class-level data)
e) instance method
```

**Q4**

Use the base class by name:

```python
@classmethod
def inc(cls):
    A.count += 1
```

(Or keep the counter in a mutable object such as a dict: `A.counts["total"] += 1`, which mutates rather than reassigns.)

**Q5**

It hard-codes the base class, so calling the method on a subclass returns a base-class object instead of a subclass object. `cls(s)` respects the class it was called on.

</details>

---

**Next: constructors and `__new__`.** You know `__init__` fills in a new object. But who creates the object in the first place? That's `__new__`, and it matters more than you would expect.

---

# Lesson 35 — Constructors and `__new__`

Whenever you write `User("Asha")`, an object appears. In Lesson 31 we said `__init__` "creates" it. That wasn't quite true. By the time `__init__` runs, the object already exists.

Creating an object takes **two** steps, handled by two different methods:

```text
__new__    →  creates the blank object        (the real constructor)
__init__   →  fills in the blank object       (the initialiser)
```

Most of the time you only ever write `__init__`. This lesson explains the other half, and when you actually need it.

---

## 1. What happens when you call a class

```text
User("Asha")
    │
    │  Python runs   type.__call__(User, "Asha")
    │
    ├─► 1.  User.__new__(User, "Asha")     creates and returns a blank instance
    │
    └─► 2.  instance.__init__("Asha")      only if the returned object is a User
```

We can watch this happen by adding prints:

```python
class User:
    def __new__(cls, *args, **kwargs):
        print("   __new__ called with", args)
        return super().__new__(cls)

    def __init__(self, name):
        print("   __init__ called with", name)
        self.name = name


u = User("Asha")
```

Output:

```text
   __new__ called with ('Asha',)
   __init__ called with Asha
```

`__new__` runs first, then `__init__`.

Let's look at each.

---

## 2. `__init__`: the initialiser

- Its first parameter is the already-created instance (`self`).
- It sets up attributes.
- It must return `None`.

If it returns anything else, Python refuses:

```python
class BadInit:
    def __init__(self):
        return 5


BadInit()
# TypeError: __init__() should return None, not 'int'
```

This is why `__init__` can't be used to hand back a different object: its return value is checked and rejected.

---

## 3. `__new__`: the creator

- Its first parameter is the **class** (`cls`), not an instance, because no instance exists yet.
- It receives the same arguments as `__init__`.
- It is responsible for **returning an instance**. Normally you get one by calling `super().__new__(cls)`.
- (Technically it's a static method, but Python treats it specially, so you don't decorate it.)

```python
def __new__(cls, *args, **kwargs):
    instance = super().__new__(cls)     # ask object to build the blank instance
    return instance
```

`object.__new__` is the function that actually allocates memory for the new object. That's what ultimately builds every Python object.

---

## 4. Edge case: `__new__` returns the wrong kind of object

Python only runs `__init__` if `__new__` returned an instance **of the class**:

```python
class Other:
    pass


class X:
    def __new__(cls):
        return Other()               # returns a different kind of object

    def __init__(self):
        print("   init called")


obj = X()
print(type(obj).__name__)            # Other
```

Output:

```text
Other
```

`init called` is never printed. `X()` handed back an `Other`, so `__init__` was skipped. This shows that `__new__` has the last word on what a call to the class produces.

---

## 5. Why `__new__` exists: immutable types

Here's the real reason `__new__` isn't just an implementation detail. Suppose you want an integer that must be positive.

You might try `__init__`, but for `int`, `str` and `tuple` the value is fixed **at creation**. By the time `__init__` runs, it's too late: the object already exists with its value, and you can't change it (Lesson 1).

So you customise creation itself:

```python
class PositiveInt(int):
    def __new__(cls, value):
        if value <= 0:
            raise ValueError("must be positive")
        return super().__new__(cls, value)


n = PositiveInt(5)
print(n + 1)                     # 6
print(type(n).__name__)          # PositiveInt
print(isinstance(n, int))        # True

PositiveInt(-1)
# ValueError: must be positive
```

Another example, transforming the value *before* the object is built:

```python
class Upper(str):
    def __new__(cls, value):
        return super().__new__(cls, value.upper())


s = Upper("abc")
print(s)                         # ABC
print(type(s).__name__)          # Upper
print(s == "ABC")                # True
```

Subclassing `int`, `str` or `tuple` and changing how the value is produced is the most legitimate everyday use of `__new__`.

---

## 6. The Singleton pattern, and its trap

A **singleton** is a class that should only ever have one instance. `__new__` can enforce that:

```python
class Single:
    _instance = None

    def __new__(cls, *args):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, value):
        print("   init", value)
        self.value = value


s1 = Single(1)
s2 = Single(2)

print(s1 is s2)          # True
print(s1.value)          # 2
```

Output:

```text
   init 1
   init 2
True
2
```

`s1 is s2` is `True` as promised. But look at the surprise: `__init__` ran **again** for the second call, because `__new__` returned a `Single` instance, so Python dutifully initialised it. `s1.value` became `2`, and the first value was lost.

If you build a singleton this way, guard against repeated initialisation inside `__init__`.

### A simpler, more Pythonic alternative

A module is only executed once, so a module-level object is naturally a singleton:

```python
# settings.py
class Settings:
    def __init__(self):
        self.debug = False

settings = Settings()      # created once, the first time settings.py is imported
```

Everywhere else you write `from settings import settings` and always get the same object. Most Python programmers prefer this to overriding `__new__`.

---

## 7. A gotcha with `object.__new__`

If your class overrides `__new__`, don't forward extra arguments to `object.__new__`:

```python
class Y:
    def __new__(cls, *args):
        return super().__new__(cls, *args)       # ❌ forwards the extra arguments


Y(1)
# TypeError: object.__new__() takes exactly one argument (the type to instantiate)
```

`object.__new__` only accepts the class. Call `super().__new__(cls)` and let `__init__` receive the other arguments.

(If you override *neither* method, Python is lenient. The strictness appears once you override one of them.)

You can even call `object.__new__` yourself to see that a blank instance has no attributes:

```python
class Z:
    def __init__(self, a):
        self.a = a


blank = object.__new__(Z)
print(type(blank).__name__)     # Z
print(vars(blank))              # {}      __init__ has not run
```

---

## 8. Putting it together: `__new__` vs `__init__`

| Question                          | `__new__`                           | `__init__`                     |
|-----------------------------------|-------------------------------------|--------------------------------|
| Runs                              | first                               | second                         |
| First parameter                   | the class (`cls`)                   | the instance (`self`)          |
| Job                               | create and return the instance      | set up the instance            |
| Return value                      | the instance                        | must be `None`                 |
| Called when                       | always                              | only if `__new__` returned an instance of the class |
| You usually write it              | rarely                              | almost always                  |
| Needed for                        | immutable subclasses, singletons, caching, controlling which object is returned | normal setup |

---

## 9. Where this fits in the bigger picture

- **Validation** belongs in `__init__` (raise an error if the arguments are bad).
- **Alternative ways to build an object** belong in class methods (Lesson 34).
- **Controlling which object a call returns, or subclassing immutable types,** belongs in `__new__`.
- Class creation itself is done by `type` (the metaclass). Customising that is advanced and beyond Phase 2.
- Tools like `dataclass` (Phase 4) and Pydantic (Phase 6) **generate** `__init__` for you.

> In day-to-day code, 99% of your constructor logic lives in `__init__`. Know `__new__` exists, and reach for it only in the cases above.

---

## ✅ Takeaways

- Creating an object is two steps: `__new__` creates it, then `__init__` initialises it.
- `__init__` must return `None`. `__new__` must return an instance.
- If `__new__` returns something that isn't an instance of the class, `__init__` is skipped.
- Use `__new__` for subclasses of immutable types (`int`, `str`, `tuple`) and for patterns such as singletons.
- A `__new__`-based singleton re-runs `__init__` on every call. A module-level instance is simpler.
- Never pass extra arguments up to `object.__new__`.

---

## 🎯 Checkpoint 35

**Q1**

```python
class T:
    def __new__(cls, *a):
        print("new")
        return super().__new__(cls)
    def __init__(self, *a):
        print("init")

T(1, 2)
```

**Q2**

```python
class BadInit:
    def __init__(self):
        return 5

BadInit()
```

**Q3**

```python
class X:
    def __new__(cls):
        return "hello"
    def __init__(self):
        print("init")

print(X())
```

**Q4**

(Use the `Single` class from section 6.)

```python
a = Single(10)
b = Single(20)
print(a is b, a.value)
```

**Q5**

```python
class Upper(str):
    def __new__(cls, value):
        return super().__new__(cls, value.upper())

print(Upper("abc"), Upper("abc") == "ABC")
```

**Q6 — explain in words:** Why can't you build a "positive integer" class by checking the value in `__init__`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
new
init
```

**Q2**

```text
TypeError: __init__() should return None, not 'int'
```

**Q3**

```text
hello
```

`__new__` returned a string, which isn't an `X`, so `__init__` is skipped and `X()` evaluates to `"hello"`. Nothing prints `init`.

**Q4**

```text
   init 10
   init 20
True 20
```

Only one instance exists, but `__init__` ran for both calls, so the stored value is `20`.

**Q5**

```text
ABC True
```

**Q6**

For immutable types such as `int`, the value is fixed when the object is created. By the time `__init__` runs, the object already exists with its value, and it can't be changed or replaced. You have to intercept creation in `__new__`, where you can validate (or transform) the value before the object is built.

</details>

---

**Next: inheritance.** With classes, methods, attributes and construction understood, we can finally look at how one class can build on another.

---

# Lesson 36 — Inheritance

We now know how to build a class. Next question: what if you need a second class that is *mostly* like the first, with a few differences? Copy and paste the code? No. Python lets one class **inherit** from another.

Inheritance is powerful and widely over-used. This lesson shows exactly how it works, because once you see the mechanics, it is much easier to decide when to use it (and Lesson 41 will help with when not to).

---

## 1. The basic idea

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"


class Dog(Animal):                  # Dog inherits from Animal
    def fetch(self):
        return f"{self.name} fetches the ball"


d = Dog("Rex")

print(d.speak())      # Rex makes a sound      ← inherited from Animal
print(d.fetch())      # Rex fetches the ball   ← defined in Dog
```

`class Dog(Animal):` means *"Dog is a kind of Animal."*

- `Animal` is the **parent** (also called base class or superclass).
- `Dog` is the **child** (subclass or derived class).
- `Dog` has no `__init__` of its own, so it uses `Animal`'s. That is why `Dog("Rex")` works.

Inheritance should express an **"is-a"** relationship. A dog *is an* animal. A car *is not a* wheel, so a `Car` shouldn't inherit from `Wheel` (a car *has* wheels; that's composition, Lesson 41).

---

## 2. How Python finds an inherited method

Attribute lookup (Lesson 33) now walks up the chain of classes:

```text
d.speak()
   1. look in d.__dict__        (the instance)       → not found
   2. look in Dog               (its class)          → not found
   3. look in Animal            (its parent)         → found ✓
   4. (then object, the root)
```

You can see the chain Python will use:

```python
print(Dog.__mro__)
# (<class '__main__.Dog'>, <class '__main__.Animal'>, <class 'object'>)
```

`__mro__` stands for **method resolution order**. We'll meet it properly in section 6.

Because lookup stops at the first match, a child can **replace** a parent's method just by defining one with the same name. That is *overriding*, the subject of Lesson 37.

One more detail: methods are shared, not copied. When a child doesn't override a method, it uses the very same function object:

```python
print(Dog.speak is Animal.speak)      # True
```

---

## 3. Calling the parent with `super()`

What if the child needs extra data? It writes its own `__init__`, and must also make sure the parent's setup still runs:

```python
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)          # let Animal set up self.name
        self.breed = breed


d = Dog("Rex", "Labrador")
print(d.name, d.breed)       # Rex Labrador
```

`super()` gives you access to the parent's version of a method.

### ⚠️ Forgetting `super().__init__()`

```python
class Dog(Animal):
    def __init__(self, name, breed):
        self.breed = breed              # forgot the parent's __init__


d = Dog("Rex", "Labrador")
print(vars(d))           # {'breed': 'Labrador'}
print(d.name)
# AttributeError: 'Dog' object has no attribute 'name'
```

Python doesn't call the parent's `__init__` for you once you define your own. Instance attributes are not "inherited". They exist only because some `__init__` set them. Forget the call and they never get created.

---

## 4. Checking relationships

```python
print(isinstance(d, Dog))        # True
print(isinstance(d, Animal))     # True    a Dog is an Animal
print(issubclass(Dog, Animal))   # True
print(type(d) is Animal)         # False   its exact type is Dog
print(issubclass(bool, int))     # True    even bool inherits from int!
```

- `isinstance(obj, Class)` is true for the class **and all its parents**. Prefer it.
- `type(obj) is Class` is true only for the exact class.

The last line explains Lesson 22's `True + True == 2`: `bool` is literally a subclass of `int`.

---

## 5. Everything inherits from `object`

```python
class Plain:
    pass


print(Plain.__bases__)          # (<class 'object'>,)
print(Plain.__mro__)            # (<class '__main__.Plain'>, <class 'object'>)
```

Writing `class Plain:` is the same as `class Plain(object):`. The `object` class is the root, and it supplies the defaults you have been relying on: `__repr__`, `__eq__` (identity), `__hash__`, `__init__`, `__new__`, and more.

---

## 6. Multiple inheritance and the MRO

A class can have more than one parent:

```python
class D(B, C):
    ...
```

This creates the famous **diamond**:

```text
        A
       / \
      B   C
       \ /
        D
```

If B and C both override a method from A, and D inherits from both, whose version runs? Python answers with a fixed order, the **MRO**, computed by an algorithm called **C3 linearisation**. Its rules are simple to state:

1. A child comes before its parents.
2. If a class lists several parents, their left-to-right order is preserved.

Let's see it in action:

```python
class A:
    def hi(self):
        print("A")

class B(A):
    def hi(self):
        print("B")
        super().hi()

class C(A):
    def hi(self):
        print("C")
        super().hi()

class D(B, C):
    def hi(self):
        print("D")
        super().hi()


D().hi()
print([cls.__name__ for cls in D.__mro__])
```

Output:

```text
D
B
C
A
['D', 'B', 'C', 'A', 'object']
```

Study this carefully. `B.hi` calls `super().hi()`, and you might expect that to call `A.hi`. But it printed `C`. Why?

> **`super()` does not mean "my parent". It means "the next class after me in the MRO of the object's actual type."**

For an instance of `D`, the order is `D → B → C → A → object`. From inside `B`, the next class is `C`. Each method hands control to the next one, so `A.hi` runs only once, at the end. This cooperative chaining is exactly what the design intends.

### An impossible order raises an error

```python
class A: ...
class B(A): ...

class W(A, B):       # lists the parent BEFORE its own child
    ...
# TypeError: Cannot create a consistent method resolution order (MRO) for bases A, B
```

`A` can't come before `B` (a child must come before its parent) and also be listed first. Python reports the contradiction rather than guessing.

---

## 7. Why `super()` beats naming the parent directly

Calling the parent by name works fine with single inheritance:

```python
class B(A):
    def __init__(self):
        A.__init__(self)
```

but breaks the cooperative chain in a diamond. Here, `B` and `C` each call `A` directly, and `D` calls both:

```python
class A:
    def __init__(self):
        print("A init")

class B(A):
    def __init__(self):
        A.__init__(self)
        print("B init")

class C(A):
    def __init__(self):
        A.__init__(self)
        print("C init")

class D(B, C):
    def __init__(self):
        B.__init__(self)
        C.__init__(self)
        print("D init")


D()
```

```text
A init
B init
A init       ← A ran twice
C init
D init
```

With `super()` throughout, each class runs exactly once:

```python
class A:
    def __init__(self):
        print("A init")

class B(A):
    def __init__(self):
        super().__init__()
        print("B init")

class C(A):
    def __init__(self):
        super().__init__()
        print("C init")

class D(B, C):
    def __init__(self):
        super().__init__()
        print("D init")


D()
```

```text
A init
C init
B init
D init
```

---

## 8. Mixins: small, focused parent classes

Multiple inheritance is easiest to reason about when the extra parents are **mixins**, small classes that add one capability and aren't meant to stand alone.

```python
import json


class JsonMixin:
    def to_json(self):
        return json.dumps(vars(self))


class User(JsonMixin):
    def __init__(self, name):
        self.name = name


print(User("Asha").to_json())      # {"name": "Asha"}
```

Guidelines: a mixin has no `__init__` of its own (or takes only `*args, **kwargs`), doesn't assume much about the class it's mixed into, and has a name ending in `Mixin`.

---

## 9. Name mangling and inheritance

A double-underscore attribute belongs to the class that wrote it (Lesson 31):

```python
class Parent:
    def __init__(self):
        self.__x = 1               # stored as _Parent__x

    def get_x(self):
        return self.__x


class Child(Parent):
    def try_x(self):
        return self.__x            # looks for _Child__x


c = Child()
print(c.get_x())                   # 1
c.try_x()
# AttributeError: 'Child' object has no attribute '_Child__x'
```

That is mangling's purpose: a subclass can use the same name without accidentally clobbering the parent's internal attribute. If you want a subclass to be able to see an attribute, use a single underscore.

---

## 10. Inheritance has costs

Inheritance couples the child tightly to the parent: a change to the parent can break every child, even if the child's own code didn't change. Deep hierarchies are hard to follow, and multiple inheritance needs care.

Use it when:

- there's a real **is-a** relationship,
- the parent is stable and designed to be extended, and
- you want to use children interchangeably (polymorphism, Lesson 38).

Otherwise, strongly consider **composition** (Lesson 41).

---

## ✅ Takeaways

- `class Child(Parent)` makes `Child` a specialised kind of `Parent`. Lookup walks up the chain; the first match wins.
- A child that defines `__init__` must call `super().__init__(...)` or the parent's attributes are never created.
- `isinstance` honours inheritance; `type(x) is C` doesn't.
- Every class inherits from `object`.
- With multiple inheritance, Python follows the MRO (`Class.__mro__`). **`super()` means "next in the MRO", not "my parent".**
- Use `super()` everywhere, not parent names, so a shared ancestor runs once.
- Use inheritance for "is-a", not just to reuse code.

---

## 🎯 Checkpoint 36

**Q1**

```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        self.breed = breed

d = Dog("Rex", "Lab")
print(vars(d))
print(d.name)
```

**Q2**

(Use the diamond `A, B, C, D` classes from section 6.)

```python
D().hi()
print(D.__mro__[1].__name__)
```

**Q3**

```python
class Animal: ...
class Dog(Animal): ...

d = Dog()
print(isinstance(d, Animal))
print(type(d) is Animal)
print(issubclass(Dog, Animal))
print(Dog.__mro__[-1].__name__)
```

**Q4**

```python
print(isinstance(True, int))
print(issubclass(bool, int))
```

**Q5 — explain in words:** In a diamond, `B.hi()` calls `super().hi()` and ends up in `C`, not `A`. Why?

**Q6 — explain in words:** Why can a child class call the parent's `__init__` with `super()`, but doesn't have to call it with `Animal.__init__(self, name)`? Which is better and why?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{'breed': 'Lab'}
AttributeError: 'Dog' object has no attribute 'name'
```

`Dog.__init__` never called the parent's `__init__`, so `name` was never set.

**Q2**

```text
D
B
C
A
B
```

The MRO of `D` is `D, B, C, A, object`, so `D.__mro__[1]` is `B`.

**Q3**

```text
True
False
True
object
```

**Q4**

```text
True
True
```

**Q5**

`super()` means "the next class after the current one in the MRO of the object's real type". For a `D` instance the MRO is `D, B, C, A`, so after `B` comes `C`. Each class passes control along, and `A` runs last.

**Q6**

`super()` is better: it follows the MRO, so in a diamond every class runs exactly once, and it keeps working if the inheritance structure changes. Naming the parent works in single inheritance, but in a diamond it can run a shared ancestor's code twice.

</details>

---

**Next: method overriding.** Inheritance lets a child reuse the parent's methods. Overriding lets it change them.

---

# Lesson 37 — Method Overriding

In Lesson 36 you saw that attribute lookup stops at the first match, searching the child before the parent. That's the whole mechanism of **overriding**: if a child defines a method with the same name as its parent's, the child's version wins for child objects.

The mechanism is trivial. Using it well is not, and that is what this lesson is about.

---

## 1. The basics

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def pay(self):
        return self.salary


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def pay(self):                          # overrides Employee.pay
        return super().pay() + self.bonus


print(Employee("Ravi", 900).pay())          # 900
print(Manager("Asha", 1000, 200).pay())     # 1200
```

Two styles of override are visible here.

**Extend**: do the parent's work and add to it.

```python
def pay(self):
    return super().pay() + self.bonus
```

**Replace**: ignore the parent's version completely.

```python
def pay(self):
    return self.salary * 2
```

Choose deliberately. Extending keeps the parent's logic in one place. Replacing means the child must now keep up with anything the parent's version used to handle.

---

## 2. The child's version is chosen by the object's real type

```python
staff = [Employee("Ravi", 900), Manager("Asha", 1000, 200)]

for person in staff:
    print(person.pay())
# 900
# 1200
```

The loop calls the same `pay()` on both, and each object uses its own version. This is **polymorphism**, the next lesson's topic. It works because lookup happens on the actual object at runtime, not on what the variable "is supposed to be".

---

## 3. Overriding `__init__` without breaking callers

Overriding `__init__` usually means the child takes extra parameters. A clean pattern is to accept what the parent accepts and pass it up unchanged, using `*args` and `**kwargs` (Lesson 3):

```python
class Base:
    def __init__(self, name, *, verbose=False):
        self.name = name
        self.verbose = verbose


class Child(Base):
    def __init__(self, *args, extra=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.extra = extra


c = Child("x", verbose=True, extra=5)
print(c.name, c.verbose, c.extra)       # x True 5
```

If `Base` later gains a new parameter, `Child` keeps working without any change.

---

## 4. ⚠️ The parent calls a method the child overrides

This is subtle and catches experienced programmers. Methods are looked up on the **object's actual class**, even when the call is written inside the parent:

```python
class Base:
    def __init__(self):
        self.setup()                 # calls whichever setup the object has

    def setup(self):
        print("base setup")


class Child(Base):
    def __init__(self):
        super().__init__()
        self.x = 5

    def setup(self):
        print("child setup, x =", self.x)


Child()
# AttributeError: 'Child' object has no attribute 'x'
```

Trace it:

```text
Child()
 └─ Child.__init__
     └─ super().__init__()          → Base.__init__
         └─ self.setup()            → self is a Child, so Child.setup runs
             └─ reads self.x        → but x is assigned AFTER super().__init__() returns
```

Two ways out:

```python
class Child(Base):
    def __init__(self):
        self.x = 5                   # set what setup() needs first
        super().__init__()

    def setup(self):
        print("child setup, x =", self.x)
```

```text
child setup, x = 5
```

or, better, **don't call overridable methods from a constructor** unless that's the documented design. The deliberate version of this idea, where a parent defines the skeleton and children fill in steps, is called the **template method** pattern. It's powerful, but you must remember that children's code can run while the parent is mid-setup.

---

## 5. Overriding must keep the promise (Liskov substitution)

If code works with a parent object, it should also work with any child object. This is the **Liskov substitution principle**.

```python
class Bird:
    def fly(self):
        return "flying"


class Penguin(Bird):
    def fly(self):
        raise NotImplementedError("penguins can't fly")


def release(bird):
    return bird.fly()


release(Bird())       # flying
release(Penguin())    # NotImplementedError
```

The function `release` was written for any `Bird`, and a `Penguin` breaks it. The override changed the *meaning* of the method, not just its details. Signs you may be violating the principle:

- the child raises an error where the parent didn't,
- the child ignores or narrows what the parent accepts,
- the child returns something of a different kind.

When this happens, the inheritance hierarchy is probably wrong. Perhaps `Bird` should not promise `fly`, with a `FlyingBird` subclass that does.

---

## 6. Overriding special methods and class attributes

Everything is overridable, including dunder methods (Lesson 30):

```python
class Base:
    def __repr__(self):
        return "Base()"


class Child(Base):
    def __repr__(self):
        return "Child()"
```

Class attributes can be overridden too (Lesson 33):

```python
class Service:
    timeout = 30

class SlowService(Service):
    timeout = 120
```

### ⚠️ Overriding `__eq__` again removes the inherited `__hash__`

Remember that defining `__eq__` sets `__hash__` to `None` (Lesson 30). That applies to a subclass as well:

```python
class P:
    def __init__(self, x):
        self.x = x

    def __eq__(self, other):
        return self.x == other.x

    def __hash__(self):
        return hash(self.x)


class Q(P):
    def __eq__(self, other):             # overrides __eq__ again
        return self.x == other.x


hash(P(1))     # fine
hash(Q(1))     # TypeError: unhashable type: 'Q'
```

If you override `__eq__` in a subclass, define `__hash__` there too.

---

## 7. Overriding class methods and calling the parent

`super()` works inside class methods as well, and `cls` is still the class actually called on:

```python
class Base:
    @classmethod
    def create(cls):
        return cls()


class Child(Base):
    @classmethod
    def create(cls):
        obj = super().create()
        print("created", type(obj).__name__)
        return obj


Child.create()
# created Child
```

The parent's `create` built a `Child` because `cls` was `Child` all along.

---

## 8. Private (mangled) methods are *not* overridden

Names starting with two underscores get mangled (Lesson 31), so a child's method with the same-looking name is a different method:

```python
class Parent:
    def run(self):
        return self.__helper()

    def __helper(self):
        return "parent"


class Child(Parent):
    def __helper(self):
        return "child"


print(Child().run())        # parent
```

`Parent.run` looks for `_Parent__helper`, not `_Child__helper`, so the child's version is never used. If you intend a method to be overridable, name it with a single underscore (or none).

---

## 9. There is no method overloading

In some languages you can define several methods with the same name and different parameters. Python doesn't. A second `def` simply **replaces** the first:

```python
class S:
    def f(self):
        return 1

    def f(self, x):          # replaces the one above
        return 2


S().f()
# TypeError: S.f() missing 1 required positional argument: 'x'

print(S().f(1))              # 2
```

To get "different behaviour for different arguments" use default values, `*args`, or `functools.singledispatch` (Lesson 38).

---

## 10. Marking intent: `@override`

From Python 3.12 the standard library offers a marker:

```python
from typing import override


class Child(Base):
    @override
    def greet(self):
        ...
```

At runtime it doesn't enforce anything. Its value is for **type checkers** such as mypy and pyright, which report an error if `Base` has no `greet`, catching typos like `gret`. We return to type hints in Phase 4.

---

## 11. "You must override this"

Sometimes a parent defines a method only as a placeholder that children must supply. The old way is to raise `NotImplementedError`. The modern, enforced way is an abstract base class, which is Lesson 40.

---

## ✅ Takeaways

- A child's method with the same name replaces the parent's for child objects, chosen by the object's real type at runtime.
- **Extend** with `super().method()`; **replace** by not calling it. Choose deliberately.
- Pass constructor arguments up with `*args, **kwargs` to survive parent changes.
- A parent's code that calls `self.method()` may run the child's override, even during construction.
- Overrides should keep the parent's promises (Liskov).
- Re-defining `__eq__` in a subclass drops `__hash__` unless you redefine it.
- Mangled (`__name`) methods aren't overridden, and Python has no overloading.

---

## 🎯 Checkpoint 37

**Q1**

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def pay(self):
        return self.salary

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus
    def pay(self):
        return super().pay() + self.bonus

people = [Employee("A", 100), Manager("B", 200, 50)]
print([p.pay() for p in people])
```

**Q2**

```python
class P:
    def run(self):
        return self.__helper()
    def __helper(self):
        return "parent"

class C(P):
    def __helper(self):
        return "child"

print(C().run())
```

**Q3**

```python
class S:
    def f(self):
        return 1
    def f(self, x):
        return 2

print(S().f(0))
S().f()
```

**Q4**

```python
class Base:
    def __init__(self):
        self.setup()
    def setup(self):
        print("base")

class Child(Base):
    def setup(self):
        print("child")

Child()
```

**Q5 — explain in words:** Why does `Penguin(Bird)` that raises an error in `fly()` violate the Liskov principle?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[100, 250]
```

**Q2**

```text
parent
```

`Parent.run` calls `_Parent__helper`, and the child defined a differently named `_Child__helper`.

**Q3**

```text
2
TypeError: S.f() missing 1 required positional argument: 'x'
```

Only the second `f` exists.

**Q4**

```text
child
```

`self.setup()` inside `Base.__init__` finds the child's version, because `self` is a `Child`.

**Q5**

Code written for `Bird` expects `fly()` to work. Substituting a `Penguin` makes that code fail, so a `Penguin` cannot be safely used wherever a `Bird` is expected. The subclass changed the contract instead of just the details.

</details>

---

**Next: polymorphism.** Overriding is the mechanism. Polymorphism is the payoff: writing code that works with many kinds of objects without checking what they are.

---

# Lesson 38 — Polymorphism

*Polymorphism* means "many forms". In programming it describes one simple, very useful idea:

> **The same call does the right thing for different kinds of objects.**

You have been using polymorphism since Phase 1 without naming it.

---

## 1. You already use it

```python
print(1 + 2)           # 3          addition
print("a" + "b")       # ab         concatenation
print([1] + [2])       # [1, 2]     joining lists
print((1,) + (2,))     # (1, 2)     joining tuples
```

One operator, four behaviours. And:

```python
print(len("abc"))          # 3
print(len([1, 2]))         # 2
print(len({"a": 1}))       # 1
print(len(range(5)))       # 5
```

`len()` works on anything that provides `__len__` (Lesson 30). The caller doesn't care what the object is, only that it can answer the question.

---

## 2. Polymorphism through inheritance and overriding

Here's the classic shape example:

```python
import math


class Shape:
    def area(self):
        raise NotImplementedError


class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2


class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h


shapes = [Circle(1), Rectangle(2, 3)]
print(round(sum(s.area() for s in shapes), 2))      # 9.14
```

The expression `s.area()` runs `Circle.area` for the circle and `Rectangle.area` for the rectangle. The loop doesn't know or care which is which.

### The alternative, and why it's worse

```python
def total_area(shapes):                       # ❌ the "if chain"
    total = 0
    for s in shapes:
        if isinstance(s, Circle):
            total += math.pi * s.r ** 2
        elif isinstance(s, Rectangle):
            total += s.w * s.h
    return total
```

Now every time you add a `Triangle`, you must edit `total_area` too (and every other function written like this). With polymorphism you add a new class with an `area` method and **nothing else changes**. The code is *open for extension, closed for modification*.

---

## 3. Polymorphism through operators and dunders

Your own classes join in the moment they define the right special methods (Lesson 30):

```python
v = Vector(3, 4)
w = Vector(1, 2)
print(v + w)       # works because Vector defines __add__
```

`+` is polymorphic over everything that defines `__add__`.

---

## 4. Polymorphism without any shared parent

Here is the part that makes Python different from some other languages. Classes don't need a common parent. They only need the same method:

```python
class EmailNotifier:
    def send(self, message):
        return f"email: {message}"


class SmsNotifier:
    def send(self, message):
        return f"sms: {message}"


def alert(notifier, message):
    return notifier.send(message)


print(alert(EmailNotifier(), "disk full"))     # email: disk full
print(alert(SmsNotifier(), "disk full"))       # sms: disk full
```

`alert` works with anything that has a `send` method. This is called **duck typing**, and it's the next-but-one lesson.

The idea that you pick an interchangeable behaviour and plug it in is known as the **strategy pattern**. The same shape appears wherever a system must run "any of several handlers": payment providers, exporters, parsers, or tools in an agent system, each exposing the same method.

---

## 5. Different behaviour per argument type: `singledispatch`

Python doesn't support method overloading (Lesson 37, section 9). When you really want one function name with different behaviour depending on the argument's type, the standard library provides `functools.singledispatch`:

```python
from functools import singledispatch


@singledispatch
def describe(x):
    return "something"


@describe.register
def _(x: int):
    return "int"


@describe.register
def _(x: str):
    return "str"


print(describe(1))        # int
print(describe("a"))      # str
print(describe(1.5))      # something   (the default)
```

It chooses a version based on the type of the first argument. (`functools` is revisited in Phase 4, topic #77.)

---

## 6. When is `isinstance` fine?

An `isinstance` check isn't always a smell. It's reasonable when:

- you're validating input at a boundary, such as an API entry point;
- you must treat a few specific types specially, such as handling `str` differently from other iterables (Lesson 39);
- you're writing a generic tool that really does need to branch on type.

It's a smell when the same `if isinstance` chain appears in many places and grows each time you add a class. That is a sign the behaviour belongs *inside* the classes.

---

## ✅ Takeaways

- Polymorphism: one call, many behaviours, selected by the object's real type.
- It makes code open to extension: add a class instead of editing every caller.
- Overriding gives you polymorphism through inheritance. Dunder methods give you operator polymorphism. Matching method names give you polymorphism without inheritance.
- Python has no overloading. Use defaults, `*args` or `singledispatch`.
- Repeated `isinstance` chains usually mean the behaviour should move into the classes.

---

## 🎯 Checkpoint 38

**Q1**

```python
class Shape:
    def area(self):
        raise NotImplementedError

class Square(Shape):
    def __init__(self, s):
        self.s = s
    def area(self):
        return self.s ** 2

class Triangle(Shape):
    def __init__(self, b, h):
        self.b = b
        self.h = h
    def area(self):
        return 0.5 * self.b * self.h

print(sum(s.area() for s in [Square(2), Triangle(4, 3)]))
```

**Q2**

```python
class A:
    def send(self, m):
        return "A:" + m

class B:
    def send(self, m):
        return "B:" + m

def go(x):
    return x.send("hi")

print(go(A()), go(B()))
```

**Q3**

```python
from functools import singledispatch

@singledispatch
def describe(x):
    return "something"

@describe.register
def _(x: int):
    return "int"

print(describe(7), describe("7"), describe([7]))
```

**Q4 — explain in words:** What is wrong with the `total_area` function that uses `isinstance` for each shape, when you keep adding new shapes?

**Q5 — design:** You need to export data as CSV, JSON, or XML, and more formats will be added later. Sketch how you'd use polymorphism so adding a format doesn't require editing existing code.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
10.0
```

`Square(2).area()` is 4, `Triangle(4, 3).area()` is `0.5 * 4 * 3 = 6.0`, and `4 + 6.0 = 10.0`.

**Q2**

```text
A:hi B:hi
```

No shared parent needed; both have `send`.

**Q3**

```text
int something something
```

Only `int` has a registered version. `"7"` and `[7]` fall back to the default.

**Q4**

It must be edited every time a new shape class is added, and every other function written the same way must be edited too, which is error-prone. If each class provides its own `area()`, new shapes work without touching existing code.

**Q5**

Give every exporter the same method, for example `export(self, rows)`:

```python
class CsvExporter:
    def export(self, rows): ...

class JsonExporter:
    def export(self, rows): ...

def save(exporter, rows):
    return exporter.export(rows)
```

Adding XML means writing one new class with `export`. `save` and the other exporters don't change. (You could also give them a shared abstract parent; Lesson 40.)

</details>

---

**Next: duck typing.** We just saw two classes with no common parent working in the same function. Now we name that idea and look at its strengths and its risks.

---

# Lesson 39 — Duck Typing

> *"If it walks like a duck and quacks like a duck, then it must be a duck."*

In Python, the question isn't "what **type** is this object?" but **"can this object do what I need?"**

You've been relying on this since Lesson 7: a `for` loop doesn't require a list. It works with *anything* that can produce an iterator. And in Lesson 38 the `alert` function accepted any object with a `send` method.

---

## 1. A concrete example: file-like objects

```python
def count_lines(source):
    return len(source.read().splitlines())
```

This function needs exactly one thing from `source`: a `read()` method that returns text. It will work with a real file:

```python
with open("notes.txt") as f:
    print(count_lines(f))
```

an in-memory text buffer:

```python
import io

print(count_lines(io.StringIO("a\nb\nc")))      # 3
```

and a class you wrote yourself, with no inheritance at all:

```python
class FakeFile:
    def read(self):
        return "a\nb\nc"


print(count_lines(FakeFile()))                  # 3
```

None of these share a parent class. They only share a *behaviour*. This is why testing Python code is pleasant: to test `count_lines` you can pass in a tiny fake instead of creating real files.

---

## 2. Duck typing versus declared types

```text
Declared-interface languages:    "Does this object's CLASS say it implements Reader?"
Python:                           "Does this object HAVE a read() method? Then use it."
```

A function written this way is **more reusable** because it states what it needs rather than what it demands.

---

## 3. The protocols you already know are "ducks"

Many built-in operations are defined by "having the right dunder methods" (Lesson 30):

| To work with…        | The object just needs…                         |
|----------------------|------------------------------------------------|
| `for x in obj`       | `__iter__` (or `__getitem__`)                  |
| `len(obj)`           | `__len__`                                      |
| `obj[i]`             | `__getitem__`                                  |
| `x in obj`           | `__contains__` (or iteration)                  |
| `with obj:`          | `__enter__` and `__exit__`                     |
| `obj()`              | `__call__`                                     |
| `bool(obj)`          | `__bool__` or `__len__`                        |

Each row is a duck-typed interface. You satisfy it by providing the methods, not by declaring anything.

```python
print(callable(len))      # True
print(callable(5))        # False
print(callable(User))     # True   (a class can be called)
```

`callable()` checks "can this be called?" rather than "is this a function?".

---

## 4. EAFP versus LBYL: how Python programmers cope

If you don't check types, how do you stay safe? Python culture has a motto: **EAFP**, *"Easier to Ask Forgiveness than Permission."*

```python
# LBYL — "Look Before You Leap"
if key in data:
    value = data[key]
else:
    value = None

# EAFP — "just try it, handle the failure"
try:
    value = data[key]
except KeyError:
    value = None
```

(`try` / `except` is covered fully in Phase 3. It means: *attempt this; if that specific error occurs, do this instead.*)

Why prefer EAFP?

- It's usually shorter and clearer when the normal case is success.
- It avoids a race: in the LBYL version the key could disappear between the check and the use (for example when another thread or process changes the data or file).
- It fits duck typing: you don't ask "is this a file?", you just call `read()` and respond to failure.

Checking with `hasattr` is the LBYL cousin. It's fine occasionally, but it's often better to call the method and handle `AttributeError` where it makes sense.

---

## 5. The danger: strings are iterable too

Duck typing has a famous trap:

```python
def names(xs):
    return [n for n in xs]


print(names(["Asha", "Ravi"]))     # ['Asha', 'Ravi']
print(names("Asha"))               # ['A', 's', 'h', 'a']
```

A string is a perfectly good iterable, so the function happily iterates over its **characters**. If you meant "a list of names" and someone passes a single name, you get nonsense with no error.

A common defensive pattern is to treat strings as a special case:

```python
def normalize(names):
    if isinstance(names, str):
        names = [names]
    return list(names)


print(normalize("Asha"))               # ['Asha']
print(normalize(["Asha", "Ravi"]))     # ['Asha', 'Ravi']
```

This is one of the few places where an `isinstance` check against a *concrete* type is the right choice (Lesson 38, section 6).

---

## 6. Prefer abstract checks over concrete ones

If you do need to check, avoid over-restrictive tests:

```python
isinstance(x, list)        # ❌ rejects tuples and other sequences that would work fine
```

The module `collections.abc` offers checks based on *capability*:

```python
import collections.abc as cabc

print(isinstance([1], cabc.Sequence))      # True
print(isinstance((1, 2), cabc.Sequence))   # True
print(isinstance({}, cabc.Iterable))       # True
print(isinstance("s", cabc.Iterable))      # True
print(isinstance(5, cabc.Iterable))        # False
```

`Sequence`, `Iterable`, `Mapping`, `Callable` and friends describe behaviours. This is the bridge to the next lesson on abstract base classes.

---

## 7. The cost: errors appear late

Duck typing's weakness is that mistakes show up **at runtime**, often far from the cause:

```python
def process(obj):
    return obj.reed()       # typo: reed instead of read
```

Nothing complains until `process` runs with a real object, and then you see `AttributeError: ... has no attribute 'reed'`.

Ways to guard against this:

- **Tests**, especially with small fake objects as shown above.
- **Type hints plus a checker** (Phase 4), including `typing.Protocol` (topic #70), which lets you describe a duck-typed interface precisely ("anything with a `read() -> str` method") and have a tool verify it without requiring inheritance.
- **Abstract base classes** (Lesson 40), when you want errors at the moment an incomplete class is created.

---

## ✅ Takeaways

- Python cares about **what an object can do**, not what class it has.
- Any object with the right methods can be used wherever those methods are needed: files, in-memory buffers and test fakes alike.
- Built-in syntax (`for`, `len`, `with`, `[]`, `()`) is defined by dunder-method "duck" interfaces.
- EAFP ("try it and handle failure") is the usual style; LBYL checks are the exception.
- Beware that strings are iterable. Prefer capability checks from `collections.abc` over concrete types.
- The trade-off is that mistakes surface at runtime. Tests, type hints and ABCs compensate.

---

## 🎯 Checkpoint 39

**Q1**

```python
def count_lines(source):
    return len(source.read().splitlines())

class FakeFile:
    def read(self):
        return "a\nb\nc\nd"

print(count_lines(FakeFile()))
```

**Q2**

```python
def names(xs):
    return [n for n in xs]

print(names("Ravi"))
```

**Q3**

```python
import collections.abc as cabc

print(isinstance((1, 2), cabc.Sequence))
print(isinstance({}, cabc.Iterable))
print(isinstance(5, cabc.Iterable))
```

**Q4**

```python
print(callable(len), callable(5))
```

**Q5 — explain in words:** What is the difference between the LBYL and EAFP styles? Give one reason EAFP is often preferred.

**Q6 — explain in words:** Why might `isinstance(x, list)` be too strict for a function that only loops over `x`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
4
```

**Q2**

```text
['R', 'a', 'v', 'i']
```

A string is iterable, so the comprehension iterates over its characters.

**Q3**

```text
True
True
False
```

**Q4**

```text
True False
```

**Q5**

LBYL ("Look Before You Leap") checks conditions first (`if key in data:`). EAFP ("Easier to Ask Forgiveness than Permission") just tries the operation and handles the failure with `try` / `except`. EAFP is often preferred because it's shorter in the common success case and avoids the gap between the check and the use, during which the situation could change.

**Q6**

It would reject tuples, ranges, custom sequences and any other iterable that works perfectly well in a loop. Checking for the capability (`collections.abc.Iterable`) or not checking at all is more flexible.

</details>

---

**Next: abstract base classes.** Duck typing is flexible but gives late errors. ABCs give you a way to demand that a class implements specific methods, and to be told immediately if it doesn't.

---

# Lesson 40 — Abstract Base Classes (ABCs)

Duck typing (Lesson 39) is flexible, but it has a weakness: a mistake is only discovered when the broken code finally runs. Sometimes you want the opposite guarantee:

> "Any class that claims to be a `Shape` **must** provide `area()`. Tell me **immediately** if it doesn't."

That is what an **abstract base class** does.

---

## 1. The old way: `NotImplementedError`

In Lessons 37–38 we wrote this:

```python
class Shape:
    def area(self):
        raise NotImplementedError


class Square(Shape):
    pass                        # forgot to write area()


s = Square()                    # ✅ no error here
s.area()                        # ❌ NotImplementedError, much later
```

The mistake (forgetting `area`) is made at class-definition time, but it only shows up when someone calls `area()`. In a big program that could be minutes, hours or one rare code path later.

---

## 2. The better way: `ABC` and `@abstractmethod`

```python
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        ...


class Square(Shape):
    pass


Square()
# TypeError: Can't instantiate abstract class Square without an implementation for abstract method 'area'
```

Now the failure happens **the moment you try to create the object**. (The exact wording of this message varies between Python versions, but it's always a `TypeError` that names the missing methods.)

Fix it by implementing the method:

```python
class Square(Shape):
    def __init__(self, s):
        self.s = s

    def area(self):
        return self.s ** 2


print(Square(3).area())      # 9
```

Also notice that you can't create the abstract class itself:

```python
Shape()
# TypeError: Can't instantiate abstract class Shape without an implementation for abstract method 'area'
```

An abstract class is a **contract**, not something you build objects from.

---

## 3. What exactly happens under the hood

```python
print(Shape.__abstractmethods__)         # frozenset({'area'})
print(Square.__abstractmethods__)        # frozenset()
```

- `ABC` has the metaclass `ABCMeta` (a metaclass is "the class of a class"; we don't need to master that here).
- When a class is created, Python collects every method still marked abstract into `__abstractmethods__`.
- When you create an instance, `object.__new__` (Lesson 35) checks that this set is empty. If not, it raises the `TypeError`.

So the check is made at **instantiation**, not at class definition. A class with missing methods can be *defined*; it just can't be *instantiated*.

---

## 4. Partial implementations stay abstract

```python
class Shape(ABC):
    @abstractmethod
    def area(self): ...

    @abstractmethod
    def perimeter(self): ...


class Half(Shape):
    def area(self):
        return 1


Half()
# TypeError: Can't instantiate abstract class Half without an implementation for abstract method 'perimeter'
```

All abstract methods must be implemented before instantiation works.

---

## 5. Abstract classes can contain real code too

An ABC isn't required to be all-abstract. It can mix required methods with ready-made ones. This is the **template method** idea from Lesson 37, now made safe:

```python
class Exporter(ABC):
    def export(self, rows):                     # concrete: the fixed recipe
        print("--- export ---")
        for row in rows:
            print(self.format_row(row))

    @abstractmethod
    def format_row(self, row):                  # abstract: each child supplies this
        ...


class CsvExporter(Exporter):
    def format_row(self, row):
        return ",".join(str(x) for x in row)


CsvExporter().export([(1, "a"), (2, "b")])
```

```text
--- export ---
1,a
2,b
```

The base class owns the sequence of steps. Each subclass fills in the varying part, and Python guarantees the filling-in was done.

---

## 6. Abstract properties and class/static methods

Abstract members can be properties too (Lesson 42 covers properties). The decorator order matters: `@property` goes on the outside.

```python
class Named(ABC):
    @property
    @abstractmethod
    def name(self):
        ...


class Dog(Named):
    @property
    def name(self):
        return "Rex"


print(Dog().name)       # Rex
```

Putting them the other way round (`@abstractmethod` outside `@property`) doesn't work as intended.

---

## 7. `collections.abc`: ABCs you've been using

The standard library ships a family of ABCs describing behaviours:

| ABC                     | Requires you to implement                    | Gives you for free                                  |
|-------------------------|----------------------------------------------|-----------------------------------------------------|
| `Iterable`              | `__iter__`                                   | works in `for`                                      |
| `Iterator`              | `__next__`                                   | `__iter__` returning itself                         |
| `Sized`                 | `__len__`                                    | `len()`                                             |
| `Container`             | `__contains__`                               | `in`                                                |
| `Sequence`              | `__getitem__`, `__len__`                     | `index`, `count`, `in`, `reversed`, iteration       |
| `Mapping`               | `__getitem__`, `__iter__`, `__len__`         | `get`, `keys`, `items`, `values`, `in`, `==`        |
| `MutableSequence`       | the above + `__setitem__`, `__delitem__`, `insert` | `append`, `extend`, `pop`, `remove`, `+=`…   |

The "gives you for free" column is the real reward. Implement a few core methods, and the ABC fills in the rest:

```python
from collections.abc import Sequence


class Countdown(Sequence):
    def __init__(self, n):
        self.n = n

    def __len__(self):
        return self.n

    def __getitem__(self, i):
        if not 0 <= i < self.n:
            raise IndexError
        return self.n - i


c = Countdown(3)
print(list(c))               # [3, 2, 1]
print(c.index(2))            # 1
print(c.count(3))            # 1
print(2 in c)                # True
print(list(reversed(c)))     # [1, 2, 3]
```

We wrote two methods and got `index`, `count`, `in`, iteration and `reversed`.

---

## 8. Structural checks: classes that never inherit

Some `collections.abc` classes recognise a class **by its methods**, even when it never inherited from them:

```python
from collections.abc import Sized, Iterable


class Bag:
    def __len__(self):
        return 3


print(isinstance(Bag(), Sized))        # True    it has __len__
print(isinstance(Bag(), Iterable))     # False   no __iter__
```

This is done through a hook called `__subclasshook__`. It lets `isinstance` use duck typing: *"has the right methods → counts."* That's why the Lesson 39 check `isinstance(5, Iterable)` gave `False` without 5 inheriting anything.

Note: not all ABCs do this. `Sequence` and `Mapping` require real inheritance or registration (next section), because "has `__getitem__`" doesn't prove something is a sequence rather than a mapping.

---

## 9. Registering a "virtual subclass"

If you can't change a class, you can still declare that it satisfies an ABC:

```python
from abc import ABC


class Drawable(ABC):
    pass


class Legacy:
    pass


Drawable.register(Legacy)

print(isinstance(Legacy(), Drawable))        # True
print(Drawable in Legacy.__mro__)            # False   inheritance wasn't changed
```

`register` only affects `isinstance` / `issubclass`. It does **not** enforce anything or add methods, so the promise is on you.

---

## 10. ABC or Protocol?

| | ABC | `typing.Protocol` (Phase 4, #70) |
|---|---|---|
| Needs inheritance? | Yes (or `register`) | No |
| Checked when? | At instantiation (runtime) | By a type checker, before running |
| Gives shared code? | Yes | No |
| Best for | A base class you own, with shared behaviour | Describing "anything with this shape" for outside code |

Rule of thumb: if you want to share code and force children to fill in blanks, use an ABC. If you only want to describe what a function accepts, use a Protocol.

---

## ✅ Takeaways

- A class inheriting `ABC` with `@abstractmethod` methods **cannot be instantiated** until all are implemented. You get an immediate `TypeError` instead of a late failure.
- The check happens at instantiation. The missing names are in `__abstractmethods__`.
- ABCs can mix abstract members with ready-made ones (template method).
- `collections.abc` offers ready-made ABCs. Implement a few methods and get many for free.
- Some ABCs recognise classes by their methods (`Sized`, `Iterable`), via `__subclasshook__`.
- `register` declares a virtual subclass for `isinstance` only; nothing is enforced.

---

## 🎯 Checkpoint 40

**Q1**

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): ...

class Square(Shape):
    pass

Square()
```

**Q2**

```python
class Shape(ABC):
    @abstractmethod
    def area(self): ...
    @abstractmethod
    def perimeter(self): ...

class Half(Shape):
    def area(self):
        return 1

h = Half()
```

**Q3**

```python
print(Shape.__abstractmethods__ == frozenset({"area", "perimeter"}))
```

**Q4**

```python
from collections.abc import Sequence

class Countdown(Sequence):
    def __init__(self, n):
        self.n = n
    def __len__(self):
        return self.n
    def __getitem__(self, i):
        if not 0 <= i < self.n:
            raise IndexError
        return self.n - i

c = Countdown(4)
print(list(c), c.index(3), 2 in c)
```

**Q5**

```python
from collections.abc import Sized, Iterable

class Bag:
    def __len__(self):
        return 3

print(isinstance(Bag(), Sized), isinstance(Bag(), Iterable))
```

**Q6 — explain in words:** What is the advantage of `ABC` + `@abstractmethod` over raising `NotImplementedError` in the base method?

**Q7 — explain in words:** Why can an abstract class be defined with missing implementations but not instantiated?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
TypeError: Can't instantiate abstract class Square without an implementation for abstract method 'area'
```

**Q2**

```text
TypeError: Can't instantiate abstract class Half without an implementation for abstract method 'perimeter'
```

`Half` is still abstract because `perimeter` is missing.

**Q3**

```text
True
```

**Q4**

```text
[4, 3, 2, 1] 1 True
```

`list(c)` is `[4, 3, 2, 1]`; the value `3` is at index 1; and `2` is in the countdown.

**Q5**

```text
True False
```

**Q6**

With `NotImplementedError` the problem only appears when the method is called, possibly much later. With an ABC the error occurs the moment you try to create an instance of an incomplete class, which makes the mistake obvious and early.

**Q7**

The abstract methods are recorded at class creation in `__abstractmethods__`. The check that this set is empty happens when an instance is created (inside `object.__new__`). So the incomplete class can exist and be subclassed, but cannot produce objects.

</details>

---

**Next: composition vs inheritance.** We now know a lot about inheritance. Time to ask the harder design question: when should you *not* use it?

---

# Lesson 41 — Composition vs Inheritance

We've spent four lessons on inheritance. Now a warning that experienced developers repeat constantly:

> **Favour composition over inheritance.**

Not "never use inheritance", but "don't reach for it first".

---

## 1. The two relationships

```text
Inheritance:   "is-a"     A Dog IS an Animal.
Composition:   "has-a"    A Car HAS an Engine.
```

```python
# Composition: Car holds an Engine and uses it
class Engine:
    def start(self):
        return "engine started"


class Car:
    def __init__(self):
        self.engine = Engine()          # Car HAS an Engine

    def start(self):
        return self.engine.start()
```

`Car` isn't an engine. It *contains* one and **delegates** work to it.

---

## 2. Why inheriting just to reuse code goes wrong

Say you want a stack (last in, first out). A tempting shortcut: "a list already has `append` and `pop`, so inherit from `list`."

```python
class Stack(list):
    def push(self, x):
        self.append(x)


s = Stack()
s.push(1)
s.push(2)
s.insert(0, 99)          # ← a stack should not allow this
print(s)                 # [99, 1, 2]
```

By inheriting, `Stack` also exposes **every** `list` method: `insert`, `sort`, `reverse`, slicing… A stack with `insert` isn't a stack. And you can't remove them later without breaking the "is-a" promise.

Composition lets you expose only what you want:

```python
class Stack:
    def __init__(self):
        self._items = []

    def push(self, x):
        self._items.append(x)

    def pop(self):
        return self._items.pop()

    def __len__(self):
        return len(self._items)


s = Stack()
s.push(1)
s.push(2)
print(s.pop())            # 2
s.insert(0, 99)
# AttributeError: 'Stack' object has no attribute 'insert'
```

A smaller, deliberately designed interface. You can also change the internal list to something else later without affecting anyone.

---

## 3. Composition makes testing and swapping easy

```python
class SmtpSender:
    def send(self, to, text):
        ...                                  # really sends an email


class OrderService:
    def __init__(self, sender):
        self.sender = sender                 # injected, not hard-coded

    def place(self, order):
        self.sender.send(order["email"], "Order received")
        return "placed"
```

In production: `OrderService(SmtpSender())`.

In a test, you pass a tiny fake (duck typing, Lesson 39):

```python
class FakeSender:
    def __init__(self):
        self.sent = []

    def send(self, to, text):
        self.sent.append((to, text))


fake = FakeSender()
service = OrderService(fake)

print(service.place({"email": "a@x.com"}))      # placed
print(fake.sent)                                 # [('a@x.com', 'Order received')]
```

Passing collaborators in from outside is called **dependency injection**. It's just composition plus passing the part into `__init__`. It is also the foundation of how most agent frameworks let you swap models, tools or storage without changing agent logic.

With inheritance, `OrderService(SmtpSender)` would lock the "how to send" decision into the class hierarchy.

---

## 4. Delegating with `__getattr__`

If you want a wrapper to pass *unknown* attribute requests through to the inner object, define `__getattr__`. Python calls it only when normal lookup fails:

```python
class Logged:
    def __init__(self, inner):
        self._inner = inner

    def __getattr__(self, name):
        print("accessing", name)
        return getattr(self._inner, name)


p = Logged(Engine())
print(p.start())
```

```text
accessing start
engine started
```

This **proxy** pattern is how many wrappers, mocks and lazy-loading objects are built. Be careful: a typo'd attribute name is silently forwarded rather than reported by the wrapper, so errors appear from the inner object instead.

---

## 5. ⚠️ Subclassing built-in containers has hidden traps

Built-in `dict`, `list` and friends are implemented in C. Their methods often **don't call each other**, so overriding one doesn't affect the others:

```python
class LoggedDict(dict):
    def __setitem__(self, key, value):
        print("set", key)
        super().__setitem__(key, value)


d = LoggedDict()
d["a"] = 1                     # prints: set a
d.update({"b": 2})             # prints nothing!
d.setdefault("c", 3)           # prints nothing!
LoggedDict(x=9)                # prints nothing!
```

Only the direct `d["a"] = 1` went through your override. `update`, `setdefault` and the constructor bypassed it entirely.

Two safer approaches:

**Use `UserDict`**, which is written in Python and routes everything through `__setitem__`:

```python
from collections import UserDict


class LoggedDict2(UserDict):
    def __setitem__(self, key, value):
        print("set", key)
        super().__setitem__(key, value)


d = LoggedDict2()
d["a"] = 1                     # set a
d.update({"b": 2})             # set b
d.setdefault("c", 3)           # set c
LoggedDict2(x=9)               # set x
```

All four are caught.

**Or use composition**, holding a normal dict inside and exposing only the methods you choose, as with `Stack` above.

---

## 6. When inheritance *is* the right tool

- There's a genuine "is-a" relationship, and the child can be used anywhere the parent can (Liskov, Lesson 37).
- You're building on a class *designed* for extension, such as an ABC with documented hooks, or a framework base class that tells you to subclass it.
- You want shared code across a small family of related types (Lesson 40's `Exporter`).
- Mixins that add one focused capability (Lesson 36, section 8).

---

## 7. A decision guide

```text
Do I want to reuse some code from class X?
│
├─ Is my new thing really "a kind of X", usable anywhere X is?  ──► inheritance may fit
│
└─ Otherwise (I just need X's behaviour inside)                 ──► composition: hold an X and call it

Do I need to swap the implementation (testing, config, different provider)? ──► composition + injection

Am I about to inherit from list/dict/str to "borrow" methods? ──► stop: composition, or UserDict/UserList
```

---

## ✅ Takeaways

- Inheritance = **is-a**; composition = **has-a**. Prefer composition when you only want to reuse behaviour.
- Subclassing exposes the parent's entire interface and ties you to its implementation.
- Composition gives you a small, deliberate interface and easy swapping.
- Passing collaborators in through `__init__` (dependency injection) makes code testable.
- `__getattr__` enables delegation/proxy wrappers.
- Don't override a few methods of built-in `dict`/`list` and expect the rest to follow: use `UserDict`/`UserList`, or composition.

---

## 🎯 Checkpoint 41

**Q1**

```python
class Stack(list):
    def push(self, x):
        self.append(x)

s = Stack()
s.push(1)
s.insert(0, 99)
print(s)
```

**Q2**

```python
class Stack:
    def __init__(self):
        self._items = []
    def push(self, x):
        self._items.append(x)

s = Stack()
s.push(1)
s.insert(0, 99)
```

**Q3**

```python
class LoggedDict(dict):
    def __setitem__(self, key, value):
        print("set", key)
        super().__setitem__(key, value)

d = LoggedDict()
d["a"] = 1
d.update({"b": 2})
d.setdefault("c", 3)
print(d)
```

**Q4 — explain in words:** Why does `d.update(...)` not print anything in Q3, and what are two fixes?

**Q5 — design:** Your `Agent` class needs to use some model client. Should it inherit from `OpenAIClient`, or receive a client as a parameter? Explain your choice.

**Q6 — classify each as is-a or has-a:** (a) `Manager` / `Employee`; (b) `Library` / `Book`; (c) `Square` / `Shape`; (d) `Order` / `Customer`.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[99, 1]
```

`Stack` inherits `insert`, so it lets you break the "stack" idea.

**Q2**

```text
AttributeError: 'Stack' object has no attribute 'insert'
```

**Q3**

```text
set a
{'a': 1, 'b': 2, 'c': 3}
```

Only the direct assignment printed.

**Q4**

`dict.update` and `dict.setdefault` are implemented in C and don't call your overridden `__setitem__`. Fixes: subclass `collections.UserDict` (pure Python, routes through `__setitem__`), or use composition (hold a dict and expose only the methods you write).

**Q5**

Receive a client as a parameter (composition with dependency injection). An agent *has* a model client; it isn't one. This lets you swap providers, use a fake in tests, and change configuration without touching `Agent`.

**Q6**

(a) is-a (`Manager` is an `Employee`). (b) has-a (a `Library` has `Book`s). (c) is-a (a `Square` is a `Shape`). (d) has-a (an `Order` has a `Customer`).

</details>

---

**Next: properties and descriptors.** The final Phase 2 lesson explains one of Python's most elegant mechanisms, and shows what `property`, methods, `classmethod` and `staticmethod` really are underneath.

---

# Lesson 42 — Properties and Descriptors

This lesson ties up many threads. It explains:

- how to add validation to an attribute **without** changing how callers use it,
- why methods become "bound" (Lesson 31),
- and what `@property`, `@classmethod` and `@staticmethod` actually are.

---

## 1. The problem properties solve

Suppose you start with a simple class:

```python
class Person:
    def __init__(self, age):
        self.age = age


p = Person(30)
p.age = -5                  # nothing stops this
```

You want to reject negative ages. In some languages you'd add `getAge()` / `setAge()` from day one "just in case". Python lets you start simple, then upgrade later **without changing a single caller**, using `@property`.

---

## 2. Getter, setter, deleter

```python
class Person:
    def __init__(self, age):
        self.age = age                  # note: goes through the setter below

    @property
    def age(self):                      # getter
        return self._age

    @age.setter
    def age(self, value):               # setter
        if value < 0:
            raise ValueError("age must be >= 0")
        self._age = value

    @age.deleter
    def age(self):                      # deleter (optional)
        del self._age


p = Person(30)
print(p.age)                # 30    looks like plain attribute access
p.age = 31
print(p.age)                # 31
p.age = -5
# ValueError: age must be >= 0
Person(-1)
# ValueError: age must be >= 0
```

Key points:

- Callers still write `p.age` and `p.age = 31`. No parentheses.
- The actual value is stored in `self._age`. The underscore is a convention meaning "internal".
- `self.age = age` in `__init__` triggers the setter, so validation applies from the very first assignment.

### Read-only properties

Define only the getter:

```python
class Circle:
    def __init__(self, r):
        self.r = r

    @property
    def area(self):
        return 3.14159 * self.r ** 2


c = Circle(2)
print(c.area)               # 12.56636
c.area = 5
# AttributeError: property 'area' of 'Circle' object has no setter
```

(Older Python versions use a shorter message: `can't set attribute`.)

A property that computes a value is also nice because it's always current. Change `c.r` and `c.area` follows automatically.

---

## 3. ⚠️ Infinite recursion

A very common mistake: using the **same name** for storage:

```python
class Bad:
    @property
    def x(self):
        return self.x           # calls the property again, and again…

Bad().x
# RecursionError: maximum recursion depth exceeded
```

`self.x` *is* the property, so it calls itself forever. Store the value under a different name (`self._x`).

The same happens in a setter that does `self.x = value`.

---

## 4. What is a property, really?

```python
print(type(Person.age))          # <class 'property'>
```

`Person.age` is an **object living in the class**. Python's attribute lookup (Lesson 33) has a special step: if the object found in the class defines `__get__`, `__set__` or `__delete__`, Python calls those instead of returning the object directly. Objects like that are called **descriptors**.

> A **descriptor** is an object, stored as a class attribute, that customises what happens when that attribute is read, set or deleted on an instance.

`property` is a built-in descriptor. Once you understand the protocol, you can write your own.

---

## 5. The descriptor protocol

Three methods (implement any subset):

```python
class Descriptor:
    def __get__(self, obj, owner):        # reading:  obj.attr
        ...
    def __set__(self, obj, value):        # writing:  obj.attr = value
        ...
    def __delete__(self, obj):            # deleting: del obj.attr
        ...
```

- `obj` is the instance (or `None` when accessed on the class).
- `owner` is the class.

Two kinds, and the difference matters:

| Kind | Defines | Priority versus the instance's `__dict__` |
|---|---|---|
| **Data descriptor** | `__get__` **and** `__set__` (or `__delete__`) | **Wins**: beats `obj.__dict__` |
| **Non-data descriptor** | only `__get__` | **Loses**: an instance attribute of the same name hides it |

The full lookup order for `obj.name` is therefore:

```text
1. data descriptor found on the class (via its MRO)        → use it
2. obj.__dict__["name"]                                    → use it
3. non-data descriptor, or other plain class attribute      → use it
4. __getattr__ (if defined)                                 → use it
5. AttributeError
```

Prove the priority rule:

```python
class DataDesc:
    def __get__(self, obj, owner):
        return "from descriptor"
    def __set__(self, obj, value):
        pass                                 # ignores writes


class NonData:
    def __get__(self, obj, owner):
        return "from descriptor"


class K:
    a = DataDesc()
    b = NonData()


k = K()
k.__dict__["a"] = "instance a"
k.__dict__["b"] = "instance b"

print(k.a)         # from descriptor     (data descriptor wins)
print(k.b)         # instance b          (instance attribute wins)
```

---

## 6. Methods are descriptors too

Remember, from Lesson 31, that `obj.method()` automatically passes `obj` as `self`? Here is the mechanism: **functions are non-data descriptors.** They have `__get__` but no `__set__`.

```python
class K:
    def m(self):
        return "hello"


k = K()

print(hasattr(K.m, "__get__"))         # True
print(hasattr(K.m, "__set__"))         # False

bound = K.__dict__["m"].__get__(k, K)  # what Python does for k.m
print(bound)                           # <bound method K.m of <__main__.K object at 0x...>>
print(bound())                         # hello
```

So `k.m` runs `K.m.__get__(k, K)`, which returns a **bound method** that remembers `k`. That is the entire "magic" of `self`.

And because functions are *non-data* descriptors, an instance attribute with the same name hides the method:

```python
k.m = lambda: "shadowed"
print(k.m())                  # shadowed
```

All three decorators from Lesson 32 are descriptors:

```python
print(hasattr(property, "__get__"))
print(hasattr(classmethod, "__get__"))
print(hasattr(staticmethod, "__get__"))
# True
# True
# True
```

- A function's `__get__` binds the **instance**.
- `classmethod`'s `__get__` binds the **class**.
- `staticmethod`'s `__get__` binds **nothing**.
- `property`'s `__get__` **calls your getter** (and its `__set__` calls your setter).

This is the unified answer to Lesson 34's question about why the three kinds of method behave differently.

---

## 7. Writing your own descriptor: reusable validation

Imagine validating several attributes the same way. With properties you'd write near-identical code repeatedly. A descriptor writes it once:

```python
class Positive:
    def __set_name__(self, owner, name):
        self.private = "_" + name           # e.g. "_price"

    def __get__(self, obj, owner):
        if obj is None:
            return self                      # accessed on the class itself
        return getattr(obj, self.private)

    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError("must be positive")
        setattr(obj, self.private, value)


class Item:
    price = Positive()
    qty = Positive()

    def __init__(self, price, qty):
        self.price = price
        self.qty = qty


i = Item(10, 2)
print(i.price, i.qty)         # 10 2
i.price = -1
# ValueError: must be positive
print(vars(i))                # {'_price': 10, '_qty': 2}
```

Walk through it:

- `__set_name__(self, owner, name)` is called automatically when the class is created, telling the descriptor which attribute name it was assigned to (`price`, `qty`). We use that to pick a private storage name.
- `__set__` validates, then stores the value **on the instance** under `_price` or `_qty`.
- `__get__` reads it back. When accessed on the class (`Item.price`), `obj` is `None`, and returning the descriptor itself is the convention.

### ⚠️ Where to store the value

A frequent beginner bug is storing the value on the **descriptor itself**:

```python
class Wrong:
    def __get__(self, obj, owner):
        return self.value
    def __set__(self, obj, value):
        self.value = value                  # ❌ shared by every instance


class Item:
    price = Wrong()


a, b = Item(), Item()
a.price = 10
b.price = 20
print(a.price, b.price)       # 20 20
```

There's only one `Wrong()` object (it lives in the class), so every instance shares it. Always store per-instance data on the **instance** (`obj`).

---

## 8. `cached_property`: compute once, then remember

`functools.cached_property` is a **non-data** descriptor. After the first access it stores the result in the instance's `__dict__`. Because that instance entry now exists and a non-data descriptor loses to it (section 5), later reads never reach the descriptor again:

```python
from functools import cached_property


class Report:
    @cached_property
    def data(self):
        print("computing...")
        return [1, 2, 3]


r = Report()
print(r.data)         # computing...   then [1, 2, 3]
print(r.data)         # [1, 2, 3]      no recomputation
print(vars(r))        # {'data': [1, 2, 3]}
```

This is a direct use of the priority rule from section 5. Use it for expensive values that never change. To force recomputation, `del r.data`.

---

## 9. Property or plain attribute?

Use a **plain attribute** by default. Reach for a property when you need:

- validation or normalisation on assignment,
- a computed value that should look like an attribute,
- a read-only value,
- to keep an old attribute name working after you change the internal representation.

Use a **custom descriptor** when the same logic applies to many attributes or many classes.

Properties are not free: they run Python code on every access, and an innocent-looking `obj.x` might be doing something expensive or have side effects. Keep property bodies cheap and predictable.

---

## ✅ Takeaways

- `@property` lets an attribute have getter/setter/deleter logic while callers keep using plain `obj.attr` syntax.
- Store the real value under a different name (`_age`). Using the same name causes infinite recursion.
- A **descriptor** is an object in a class with `__get__` / `__set__` / `__delete__`. `property` is one.
- Data descriptors beat the instance `__dict__`; non-data descriptors lose to it.
- **Functions are non-data descriptors.** That's what turns `obj.method` into a bound method. `classmethod`, `staticmethod` and `property` are descriptors too.
- `__set_name__` lets a descriptor learn its attribute name. Store per-instance data on the instance, not on the descriptor.
- `cached_property` relies on the "instance beats non-data descriptor" rule.

---

## 🎯 Checkpoint 42

**Q1**

```python
class Person:
    def __init__(self, age):
        self.age = age
    @property
    def age(self):
        return self._age
    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("age must be >= 0")
        self._age = value

p = Person(30)
print(p.age, vars(p))
p.age = -1
```

**Q2**

```python
class RO:
    @property
    def x(self):
        return 1

RO().x = 5
```

**Q3**

```python
class Bad:
    @property
    def x(self):
        return self.x

Bad().x
```

**Q4**

```python
class DataDesc:
    def __get__(self, obj, owner): return "desc"
    def __set__(self, obj, value): pass

class NonData:
    def __get__(self, obj, owner): return "desc"

class K:
    a = DataDesc()
    b = NonData()

k = K()
k.__dict__["a"] = "inst"
k.__dict__["b"] = "inst"
print(k.a, k.b)
```

**Q5**

```python
class Wrong:
    def __get__(self, obj, owner): return self.value
    def __set__(self, obj, value): self.value = value

class Item:
    price = Wrong()

a, b = Item(), Item()
a.price = 10
b.price = 20
print(a.price, b.price)
```

**Q6**

```python
from functools import cached_property

class Report:
    @cached_property
    def data(self):
        print("computing...")
        return [1, 2, 3]

r = Report()
r.data
r.data
print(vars(r))
```

**Q7 — explain in words:** How does Python turn `k.m()` into a call that passes `k` as `self`?

**Q8 — explain in words:** Why does `cached_property` stop calling your function after the first access?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
30 {'_age': 30}
ValueError: age must be >= 0
```

**Q2**

```text
AttributeError: property 'x' of 'RO' object has no setter
```

(Older Python versions: `can't set attribute`.)

**Q3**

```text
RecursionError: maximum recursion depth exceeded
```

**Q4**

```text
desc inst
```

The data descriptor beats the instance `__dict__`; the non-data descriptor loses to it.

**Q5**

```text
20 20
```

The value is stored on the single shared descriptor object, not per instance.

**Q6**

```text
computing...
{'data': [1, 2, 3]}
```

"computing..." prints only once, and the result is now stored in the instance's `__dict__`.

**Q7**

Functions are non-data descriptors. Reading `k.m` finds the function in the class and calls its `__get__(k, K)`, which returns a bound method holding `k`. Calling that bound method passes `k` as the first argument, `self`.

**Q8**

After the first call it stores the result in the instance `__dict__` under the same name. `cached_property` is a non-data descriptor, so an instance attribute of that name takes priority, and later lookups find the stored value without invoking the descriptor.

</details>

---

**Next: Phase 2 wrap-up.** One more section: challenges that combine everything, a checklist, and a cheat sheet.

---

# 🏁 Phase 2 Capstone Challenges

These combine ideas from several lessons. Try each one **before** opening the hint. Predict first, then run the code.

### Challenge 1 — Spot the shared state (Lessons 23, 26, 27)

```python
base = {"name": "x", "tags": ["a"]}

copy1 = base.copy()
copy2 = dict(base)
copy3 = {**base}

copy1["tags"].append("b")
copy2["name"] = "y"

print(base)
print(copy3)
```

What prints, and why? Then write one line that creates a fully independent copy.

### Challenge 2 — `is`, `==` and `id` (Lessons 24–25)

```python
a = [1, 2]
b = a
c = [1, 2]
print(a is b, a == c, a is c)
print(id(a) == id(b))
x = float("nan")
print([x] == [x], x == x)
```

Predict every printed value.

### Challenge 3 — Reference counting (Lesson 28)

```python
import sys

class Thing:
    def __del__(self):
        print("freed")

t = Thing()
u = t
print(sys.getrefcount(t))      # does this print 2, 3 or something else?
del t
print("after del t")
del u
print("after del u")
```

Explain each line of output, including why `getrefcount` reports one more than you expect.

### Challenge 4 — Build a `Money` class (Lessons 29–31)

Create `Money(amount, currency)` with:

- a developer-friendly `__repr__` and a friendly `__str__`,
- `+` that works only between the same currency (otherwise return `NotImplemented` or raise a clear error),
- `==` and a matching `__hash__`,
- `<` so a list of `Money` can be sorted.

Show that a set of `Money` objects removes duplicates.

### Challenge 5 — Class vs instance attributes (Lessons 32–34)

Write an `Employee` class with:

- a class attribute `count` that tracks how many employees exist,
- a `classmethod` alternative constructor `from_string("Asha,1000")`,
- a `staticmethod` `is_valid_salary(x)`.

Then make a subclass `Manager` and check that `Manager.from_string("B,2000")` returns a `Manager`, not an `Employee`. Finally, find out what happens to `count` if `__init__` does `self.count += 1` instead of `Employee.count += 1`.

### Challenge 6 — Singleton and its trap (Lesson 35)

Implement a `Settings` singleton using `__new__`. Put a `print("init")` in `__init__` and show that it runs **every time** you call `Settings()`. Fix it so initialisation happens once.

### Challenge 7 — The diamond (Lesson 36)

Build classes `A`, `B(A)`, `C(A)`, `D(B, C)`, each printing its name in `__init__` and calling `super().__init__()`. Predict the printed order before running. Then change `B` to call `A.__init__(self)` directly and explain what changes.

### Challenge 8 — Overriding safely (Lessons 37–38)

Create a base `Notifier` and two subclasses `EmailNotifier`, `SmsNotifier`. Write a function `broadcast(notifiers, message)` that uses polymorphism, with **no** `isinstance` checks. Then add a `SlackNotifier` and confirm `broadcast` needs no change.

### Challenge 9 — Make it abstract (Lessons 39–40)

Turn `Notifier` from Challenge 8 into an ABC with an abstract `send` method. Show the `TypeError` raised for a subclass that forgot `send`. Then make a plain class `PigeonNotifier` (no inheritance) with a `send` method and show `broadcast` still accepts it.

### Challenge 10 — Replace inheritance with composition (Lesson 41)

Rewrite this to use composition so that it exposes only `add` and `total`:

```python
class Cart(list):
    def add(self, price):
        self.append(price)
    def total(self):
        return sum(self)
```

Then add an optional `discount` strategy object passed to `__init__`.

### Challenge 11 — A validated, cached model (Lesson 42)

Build a `Product` with:

- a `price` property rejecting negatives,
- a read-only `price_with_tax` computed property,
- a `cached_property` named `description` that prints "building..." the first time it is read,
- then replace the `price` validation with a reusable descriptor and use it for both `price` and `stock`.

<details>
<summary><b>Show hints and answers</b></summary>

**Challenge 1**

```text
{'name': 'x', 'tags': ['a', 'b']}
{'name': 'x', 'tags': ['a', 'b']}
```

All three are *shallow* copies. Their `"tags"` entry still points to the same list as `base`, so appending through `copy1` changes everything. Changing `copy2["name"]` only rebinds a slot in `copy2`'s own dict. Fully independent copy:

```python
import copy
independent = copy.deepcopy(base)
```

**Challenge 2**

```text
True True False
True
True False
```

Line 1: `a is b` is True (alias), `a == c` is True (same contents), `a is c` is False (two separate lists). Line 2: `id(a) == id(b)` is True. Line 3: lists compare elements with an identity check first, so `[x] == [x]` is `True` (the same `x` object is in both), but `x == x` is `False` because NaN is never equal to anything, itself included.

**Challenge 3**

`getrefcount` prints 3: references from `t`, from `u`, and the temporary one created by passing the object as an argument. `del t` removes one reference but the object survives (still referenced by `u`), so "freed" does **not** print yet; it prints "after del t". After `del u` the count reaches zero, so `freed` prints immediately, then "after del u".

```text
3
after del t
freed
after del u
```

**Challenge 4 (sketch)**

```python
from functools import total_ordering

@total_ordering
class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount!r}, {self.currency!r})"

    def __str__(self):
        return f"{self.amount} {self.currency}"

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if other.currency != self.currency:
            raise ValueError("currency mismatch")
        return Money(self.amount + other.amount, self.currency)

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if other.currency != self.currency:
            raise ValueError("currency mismatch")
        return self.amount < other.amount

    def __hash__(self):
        return hash((self.amount, self.currency))
```

`functools.total_ordering` (a Phase 4 topic) fills in `<=`, `>`, `>=` from `__eq__` and `__lt__`. You can also just write `__lt__` and use `sorted`.

**Challenge 5 (sketch)**

```python
class Employee:
    count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.count += 1

    @classmethod
    def from_string(cls, s):
        name, salary = s.split(",")
        return cls(name, int(salary))

    @staticmethod
    def is_valid_salary(x):
        return x > 0


class Manager(Employee):
    pass


print(type(Manager.from_string("B,2000")).__name__)    # Manager
```

With `self.count += 1`, Python reads `Employee.count`, adds 1, and **assigns the result to the instance**, creating an instance attribute. The class counter never changes.

**Challenge 6 (sketch)**

```python
class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._ready = False
        return cls._instance

    def __init__(self):
        if self._ready:
            return
        print("init")
        self._ready = True
```

**Challenge 7**

Order printed with `super()` everywhere: `A`, `C`, `B`, `D` (innermost first). If only `B` is changed to call `A.__init__(self)` directly, the chain skips `C` entirely: the output becomes `A`, `B`, `D`, and `C` never initialises. (If both `B` and `C` call `A` directly and `D` calls both of them, `A` runs twice instead.) Either way the cooperative chain breaks.

**Challenge 8–9 (sketch)**

```python
from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self, message): ...

class EmailNotifier(Notifier):
    def send(self, message): return f"email: {message}"

class PigeonNotifier:                      # no inheritance
    def send(self, message): return f"pigeon: {message}"

def broadcast(notifiers, message):
    return [n.send(message) for n in notifiers]
```

**Challenge 10 (sketch)**

```python
class Cart:
    def __init__(self, discount=None):
        self._prices = []
        self._discount = discount

    def add(self, price):
        self._prices.append(price)

    def total(self):
        t = sum(self._prices)
        return self._discount(t) if self._discount else t
```

**Challenge 11:** combine the patterns from sections 2, 7 and 8 of Lesson 42.

</details>

---

# ✅ Phase 2 Exit Checklist

Tick each item only when you can **explain it aloud** and **write a small example without looking**.

**Part 1 — References and identity**
- [ ] 23. I can explain that names hold references and objects have identity, type and value; I know what aliasing, rebinding and mutation each do.
- [ ] 24. I know when to use `is` (only `None` and sentinels) and when `==`; I know why NaN breaks equality.
- [ ] 25. I can use `id()` to *investigate*, and I know it must never be a program's logic.
- [ ] 26. I can name which copy methods are shallow and write a safe deep copy; I know the "slot replace vs inner mutate" difference.
- [ ] 27. I can avoid the `[[0]*3]*3` and `dict.fromkeys(keys, [])` traps and safely update nested data.

**Part 2 — Object lifecycle and display**
- [ ] 28. I can explain reference counting, cyclic GC, weak references and why `__del__` is unreliable.
- [ ] 29. I always give my classes a good `__repr__` and know when `__str__` is used.
- [ ] 30. I can map syntax to dunder methods and write `__add__`, `__eq__`+`__hash__`, `__len__`, `__iter__`, `__bool__` and `__call__`.

**Part 3 — Classes**
- [ ] 31. I can write a class from scratch and explain `self`, bound methods and instance `__dict__`.
- [ ] 32. I can write instance, class and static methods and explain how each is called.
- [ ] 33. I can predict reads and writes of class vs instance attributes, including the `+=` trap.
- [ ] 34. I can choose between `@classmethod` and `@staticmethod` and write an alternative constructor.
- [ ] 35. I can explain `__new__` vs `__init__` and implement a safe singleton.

**Part 4 — Inheritance and polymorphism**
- [ ] 36. I can explain the MRO and `super()` ("next in MRO"), and I always call `super().__init__()`.
- [ ] 37. I can override by extending or replacing, and I respect the Liskov principle.
- [ ] 38. I can write code that works over many types without `isinstance` chains.
- [ ] 39. I can explain duck typing, EAFP vs LBYL, and the "string is iterable" trap.
- [ ] 40. I can define an ABC with abstract methods and explain when the error occurs.

**Part 5 — Design and Python's attribute machinery**
- [ ] 41. I can decide between composition and inheritance, and inject dependencies.
- [ ] 42. I can write a property, explain data vs non-data descriptors, and explain how `self` binding works.

**Phase 2 is complete when every box is ticked and Capstone Challenges 1–11 run correctly.**

---

# 📌 Phase 2 Quick Reference

### References and identity

```python
b = a                       # alias: same object
b = a.copy()                # shallow copy (new outer, same inner)
import copy
b = copy.deepcopy(a)        # fully independent

x is None                   # identity: only for None / sentinels
x == y                      # value equality via __eq__
id(x)                       # identity number: for debugging only
```

### Copy cheat sheet

| Goal | Use |
|---|---|
| Copy a flat list/dict | `lst.copy()`, `lst[:]`, `dict(d)`, `{**d}` |
| Copy nested data | `copy.deepcopy(x)` |
| Grid of independent rows | `[[0] * 3 for _ in range(3)]` |
| Dict with fresh lists | `{k: [] for k in keys}` (not `dict.fromkeys`) |

### Special methods

| Syntax | Method |
|---|---|
| `repr(x)`, shell display | `__repr__` |
| `str(x)`, `print(x)` | `__str__` (falls back to `__repr__`) |
| `x + y` / `y + x` | `__add__` / `__radd__` |
| `x == y` | `__eq__` (define `__hash__` too) |
| `x < y` | `__lt__` |
| `len(x)` | `__len__` |
| `x[i]` | `__getitem__` |
| `for a in x` | `__iter__` |
| `bool(x)` | `__bool__`, else `__len__` |
| `x(...)` | `__call__` |
| `with x:` | `__enter__`, `__exit__` |

### Class skeleton

```python
class Thing:
    count = 0                              # class attribute

    def __init__(self, name):              # instance method (initialiser)
        self.name = name                   # instance attribute
        Thing.count += 1

    @classmethod
    def from_str(cls, s):                  # alternative constructor
        return cls(s.strip())

    @staticmethod
    def valid(s):                          # plain function inside the class
        return bool(s)

    @property
    def upper(self):                       # computed attribute
        return self.name.upper()

    def __repr__(self):
        return f"{type(self).__name__}({self.name!r})"
```

### Method kinds

| Kind | First param | Gets | Called as |
|---|---|---|---|
| Instance | `self` | the instance | `obj.m()` |
| Class | `cls` | the class (or subclass) | `Cls.m()` or `obj.m()` |
| Static | none | nothing | `Cls.m()` or `obj.m()` |

### Inheritance

```python
class Child(Parent):
    def __init__(self, a, b):
        super().__init__(a)         # "next in MRO", not "my parent"
        self.b = b

Child.__mro__                       # the lookup order
isinstance(x, Parent)               # honours inheritance
issubclass(Child, Parent)
```

### ABC

```python
from abc import ABC, abstractmethod

class Base(ABC):
    @abstractmethod
    def run(self): ...
```

### Property and descriptor

```python
class P:
    @property
    def x(self): return self._x
    @x.setter
    def x(self, v): self._x = v

class Desc:
    def __set_name__(self, owner, name): ...
    def __get__(self, obj, owner): ...
    def __set__(self, obj, value): ...
```

### Decision rules

| Question | Answer |
|---|---|
| Compare to `None`? | `is None` |
| Compare values? | `==` |
| Need to share code but not "is-a"? | Composition |
| Must force subclasses to implement a method? | ABC + `@abstractmethod` |
| Want attribute syntax with validation? | `@property` |
| Same validation on many attributes? | Descriptor |
| Subclassing `dict`/`list` to intercept writes? | `UserDict` / `UserList`, or composition |
| Method needs the class but not the instance? | `@classmethod` |

### Common mistakes

| Mistake | Fix |
|---|---|
| `[[0]*3]*3` | list comprehension |
| `def f(x, items=[])` | `items=None` then create inside |
| `is` on ints/strings | `==` |
| Forgetting `super().__init__()` | always call it |
| `self.count += 1` for a class counter | `ClassName.count += 1` |
| Property that reads `self.x` | store in `self._x` |
| Calling overridable methods in `__init__` | avoid, or set needed attributes first |
| Using `id()` as a key/logic | use proper keys |

---

# 🌉 Bridge to Phase 3

Phase 2 explained how Python **objects** behave. Phase 3 (Advanced Python) starts with decorators (#43) and then moves to generators, context managers, exceptions, modules and logging.

A few Phase 2 ideas return directly:

- `@property`, `@classmethod` and `@staticmethod` are **decorators** that are also **descriptors** (Lesson 42). Phase 3 teaches you to write your own, building on closures (Lesson 5) and the fact that functions are objects (Lesson 23).
- Generators and `for` loops rely on `__iter__` / `__next__` (Lessons 30 and 39).
- The `with` statement runs on the `__enter__` / `__exit__` dunder methods from Lesson 30; Phase 3 covers context managers properly.
- Exceptions are **classes** in an inheritance hierarchy (Lesson 36), and custom exceptions are just subclasses. You also met `try` / `except` already in the EAFP discussion (Lesson 39).

> **Next:** Lesson 43 — Decorators, once you have ticked every box in the checklist above.

---
*End of Phase 2.*
