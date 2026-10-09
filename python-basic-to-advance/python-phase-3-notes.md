# 🐍 Python Learning Plan — Phase 3: Advanced Python

> Study notes for **Lessons 43 – 64**. Every lesson number matches its topic number in the Master Curriculum Index, so Lesson 43 is index topic #43, Lesson 44 is #44, and so on.
>
> These notes are written to be read slowly. Each lesson builds the idea step by step, shows the code, explains *why* it behaves that way, walks through the edge cases, and ends with a checkpoint so you can test yourself.

---

## 📖 How to Study This File

1. **Read one lesson at a time, in order.** Later lessons lean on earlier ones. Decorators with arguments (Lesson 44) make no sense until plain decorators (Lesson 43) are comfortable.
2. **Predict before you read the answer.** Whenever a lesson says *"Take a moment and predict it"*, stop and actually do it. Being wrong and finding out why is where most of the learning happens.
3. **Run the code yourself.** Save a snippet as `test.py` and run it from CMD:

   ```bat
   python test.py
   ```

   For a one-liner, use double quotes on the outside in CMD:

   ```bat
   python -c "print(sum(x for x in range(5)))"
   ```

4. **Use the checkpoints.** Each lesson ends with questions. Try them first, then open the *Show answers* block.
5. **Tick the exit checklist** at the end of the file once you can explain each item out loud.

> **A note on Python versions.** Every output shown in these notes was produced by running the code on **Python 3.13**. A few things (exact wording of error messages, memory sizes, the output of `sys.getsizeof`) differ slightly between versions and machines. Where that matters, the lesson says so.

> **A note on commands.** Everything you type in a terminal is given as **Windows CMD**. If a command is only for PowerShell, it is labelled **PowerShell** explicitly.

---

## 🧰 What You Need from Earlier Phases

Phase 3 builds directly on a handful of earlier ideas. If any of these feel shaky, glance back before continuing.

| Idea | Where | Why Phase 3 needs it |
|------|-------|----------------------|
| Functions are objects you can pass around and return | Phase 1, Lessons 2–3 | Decorators are functions that take and return functions |
| `*args` and `**kwargs` | Phase 1, Lesson 3 | Every wrapper function uses them |
| Closures (an inner function remembering outer variables) | Phase 1, Lesson 5 | A decorator **is** a closure |
| Iterables, iterators, `StopIteration` | Phase 1, Lesson 7 | Generators are iterators written as functions |
| Generator expressions (first look) | Phase 1, Lessons 6–7 | Lesson 49 completes the picture |
| Dunder methods, especially `__call__` | Phase 2, Lesson 30 | Class-based decorators and context managers |
| Classes, inheritance, MRO | Phase 2, Lessons 31, 36 | Exceptions are classes in a hierarchy |
| Descriptors | Phase 2, Lesson 42 | `@property` is a decorator **and** a descriptor |

---

## 🗺️ Phase 3 Roadmap

```text
Phase 2 (objects, classes, inheritance, descriptors)
        ↓
PART 1 — Wrapping functions                                Lessons 43 – 45
   decorators → decorators with arguments → functools.wraps
        ↓
PART 2 — Producing values lazily                           Lessons 46 – 49
   generators → yield → yield from → generator expressions
        ↓
PART 3 — Managing resources                                Lessons 50 – 52
   context managers → the with statement → __enter__ / __exit__
        ↓
PART 4 — Handling failure                                  Lessons 53 – 58
   exception hierarchy → try/except/else/finally → custom exceptions
   → chaining → raise → assertions
        ↓
PART 5 — Organising and running real projects              Lessons 59 – 64
   modules and packages → imports → __main__ → virtual environments
   → dependency management → logging
        ↓
Phase 4 → Type hints, dataclasses, enums, functools, itertools
```

---

## ✅ Phase 3 Progress Tracker

**Legend:** ✅ Studied · 🟡 In progress · ⬜ Not started

Update the status column as you finish each lesson.

| Lesson | Topic                              | Status | Builds on                                  |
|:------:|------------------------------------|:------:|--------------------------------------------|
| 43     | Decorators                         | ⬜ | Phase 1 Lessons 3, 5                       |
| 44     | Decorators with arguments          | ⬜ | 43                                         |
| 45     | `functools.wraps`                  | ⬜ | 43, 44                                     |
| 46     | Generators                         | 🟡 | Phase 1 Lesson 7 (preview)                 |
| 47     | `yield`                            | ⬜ | 46                                         |
| 48     | `yield from`                       | ⬜ | 47                                         |
| 49     | Generator expressions              | 🟡 | Phase 1 Lessons 6–7, 46                    |
| 50     | Context managers                   | ⬜ | 47 (generators), Phase 2 Lesson 30         |
| 51     | `with`                             | ⬜ | 50                                         |
| 52     | `__enter__` / `__exit__`           | ⬜ | 50, 51, Phase 2 Lessons 30–31              |
| 53     | Exception hierarchy                | ⬜ | Phase 2 Lesson 36 (inheritance)            |
| 54     | `try / except / else / finally`    | ⬜ | 53                                         |
| 55     | Custom exceptions                  | ⬜ | 53, Phase 2 Lessons 36–37                  |
| 56     | Exception chaining                 | ⬜ | 54, 55                                     |
| 57     | `raise`                            | ⬜ | 54, 56                                     |
| 58     | Assertions                         | ⬜ | 57                                         |
| 59     | Modules and packages               | ⬜ | Phase 1 Lesson 4 (scope)                   |
| 60     | Imports and import mechanics       | ⬜ | 59                                         |
| 61     | `__name__ == "__main__"`           | ⬜ | 59, 60                                     |
| 62     | Virtual environments               | ⬜ | 59, 60                                     |
| 63     | Dependency management              | ⬜ | 62                                         |
| 64     | Logging                            | ⬜ | 54, 57, 59                                 |

> Topics 46 and 49 are marked 🟡 because Phase 1 already introduced them briefly (Lessons 6 and 7). Phase 3 finishes the job.

---


# Lesson 43 — Decorators

Here is a situation you will meet again and again. You have a function that works. Now you want to add something *around* it: print a log line before it runs, measure how long it takes, check a permission, retry it if it fails. And you want to do that for **twenty** functions without editing all twenty.

A **decorator** is Python's answer. It takes a function, wraps it with extra behaviour, and gives you back the wrapped version.

This is the lesson Lesson 5 (closures) was preparing you for. If you remember *"an inner function can remember variables from the outer function"*, you already have the hardest part.

---

## 1. First, remember: functions are objects

A function is an object, like a list or a string (Phase 1 and Phase 2). That means you can:

```python
def greet():
    return "hello"

other = greet                 # another name for the same function object
print(other())                # hello

def call_it(f):               # pass a function INTO a function
    return f()

print(call_it(greet))         # hello

def make_greeter():           # return a function FROM a function
    def inner():
        return "hi from inner"
    return inner

g = make_greeter()
print(g())                    # hi from inner
```

Three abilities: **assign** a function to a name, **pass** it as an argument, **return** it from another function. A decorator uses all three at once.

---

## 2. Building a decorator by hand, step by step

We want to print `Before` and `After` around any function call.

**Step 1 — write a function that takes a function and returns a new one.**

```python
def my_decorator(func):

    def wrapper(*args, **kwargs):
        print("Before")
        result = func(*args, **kwargs)     # call the ORIGINAL function
        print("After")
        return result

    return wrapper                         # hand back the wrapper (not a call!)
```

Read it slowly:

- `my_decorator` receives the original function as `func`.
- It defines `wrapper`, which calls `func` between the two prints.
- `wrapper` uses `func` from the enclosing scope. That is the **closure** from Lesson 5.
- `*args, **kwargs` means "accept anything and pass it straight on" (Lesson 3), so the wrapper works with any function signature.
- It **returns** `wrapper` itself, without calling it. No parentheses.

**Step 2 — apply it manually.**

```python
def add(a, b):
    return a + b

add = my_decorator(add)       # rebind the name "add" to the wrapper

print(add(2, 3))
```

Output:

```text
Before
After
5
```

Here is what happened to the name:

```text
BEFORE:   add ───► [original add function]

add = my_decorator(add)

AFTER:    add ───► [wrapper function]
                       │
                       └── remembers (closure) ──► [original add function]
```

The name `add` now points at the wrapper. The original function is still alive, kept inside the wrapper's closure.

**Step 3 — use the `@` shortcut.**

```python
@my_decorator
def add(a, b):
    return a + b
```

This is **exactly** the same as:

```python
def add(a, b):
    return a + b

add = my_decorator(add)
```

`@my_decorator` is nothing more than a tidy way to write that second line. There is no extra magic.

---

## 3. When does the decorator run?

A very common point of confusion. The decorator function runs **once, at the moment the `def` statement is executed**, not when you call the decorated function.

```python
def shout(func):
    print("decorating", func.__name__)
    return func

@shout
def hello():
    pass

print("defined")
```

Output:

```text
decorating hello
defined
```

`decorating hello` printed before any call to `hello()`. The decorator's own body runs at definition time. Only the *wrapper's* body runs at call time.

```text
Definition time (once)       →  my_decorator(func) runs, builds wrapper
Call time (every call)       →  wrapper(*args, **kwargs) runs
```

This matters. If your decorator does something heavy outside the wrapper (such as opening a connection), it happens on import, not on use.

---

## 4. Decorators must return the result

A very common bug: forgetting that the wrapper replaces the original, so it must hand back whatever the original returned.

```python
def bad(func):
    def wrapper(*args, **kwargs):
        func(*args, **kwargs)        # ❌ result thrown away
    return wrapper

@bad
def five():
    return 5

print(five())            # None
```

The fix is `return func(*args, **kwargs)`. (Our first version stored it in `result` and returned that, which is the same thing and lets you do work in between.)

An even sneakier mistake is forgetting to return the wrapper:

```python
def bad2(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    # ❌ forgot: return wrapper

@bad2
def six():
    return 6

six()
# TypeError: 'NoneType' object is not callable
```

Because `bad2` returned `None`, the name `six` was rebound to `None`. Calling `None()` fails. When you see `'NoneType' object is not callable` right after adding a decorator, check that the decorator returns something.

---

## 5. Real examples

### Timing a function

```python
import time

def timed(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timed
def slow():
    time.sleep(0.1)

slow()
```

```text
slow took 0.1013s
```

(Your timing will differ slightly.)

### Logging calls

```python
def log(func):
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__} with {args} {kwargs}")
        return func(*args, **kwargs)
    return wrapper

@log
def multiply(a, b):
    return a * b

multiply(3, b=4)
# calling multiply with (3,) {'b': 4}
```

### A registry (the decorator that returns the *same* function)

A decorator does not have to wrap. It can just *record* the function and give it straight back:

```python
REGISTRY = {}

def register(func):
    REGISTRY[func.__name__] = func
    return func                        # unchanged

@register
def a1():
    return "a1"

@register
def b1():
    return "b1"

print(list(REGISTRY))           # ['a1', 'b1']
print(REGISTRY["a1"]())         # a1
```

This "decorator registers things in a dictionary" pattern is everywhere: web frameworks register URL routes this way, and agent frameworks register tools this way. When you later write `@tool` above a function so an agent can call it, this is the mechanism underneath.

---

## 6. Stacking decorators

You can apply several decorators to one function:

```python
def bold(func):
    print("bold applied")
    def wrapper(*args, **kwargs):
        print("<b>")
        result = func(*args, **kwargs)
        print("</b>")
        return result
    return wrapper

def italic(func):
    print("italic applied")
    def wrapper(*args, **kwargs):
        print("<i>")
        result = func(*args, **kwargs)
        print("</i>")
        return result
    return wrapper

@bold
@italic
def text():
    print("text")

text()
```

Output:

```text
italic applied
bold applied
<b>
<i>
text
</i>
</b>
```

Two different orders are at work, and mixing them up is the classic confusion:

```text
@bold
@italic
def text(): ...

is the same as:   text = bold(italic(text))
```

- **Applying** happens **bottom to top**: `italic` wraps the function first, then `bold` wraps the result. That is why `italic applied` printed first.
- **Running** happens **top to bottom**: the outermost wrapper (`bold`) runs first, and it eventually calls the one inside it.

```text
call text()
  └─ bold's wrapper     prints <b>
       └─ italic's wrapper   prints <i>
            └─ original text()   prints "text"
       ┌── prints </i>
  ┌── prints </b>
```

Think of wrapping a gift: the box you wrap *first* is the innermost one, but when the recipient opens it, they meet the outermost wrapping first.

---

## 7. Decorators keeping state

Because a wrapper is an ordinary function (an object), you can attach attributes to it:

```python
def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

@count_calls
def hi():
    pass

hi(); hi(); hi()
print(hi.calls)        # 3
```

`hi` is now the wrapper, so `hi.calls` is the wrapper's attribute. Alternatively, a closure variable with `nonlocal` (Lesson 5) works too. Both approaches keep the state in one place per decorated function.

---

## 8. Decorating methods

A wrapper with `*args, **kwargs` works on methods without any change, because `self` just travels through as the first positional argument:

```python
def log(func):
    def wrapper(*args, **kwargs):
        print("calling", func.__name__, args[1:], kwargs)
        return func(*args, **kwargs)
    return wrapper

class Account:
    def __init__(self):
        self.balance = 0

    @log
    def deposit(self, amount):
        self.balance += amount
        return self.balance

acct = Account()
print(acct.deposit(5))
```

```text
calling deposit (5,) {}
5
```

(`args[1:]` skips `self`.)

This works because the wrapper is a plain function, and plain functions become bound methods when fetched from an instance (descriptors, Phase 2 Lesson 42). A wrapper written like `def wrapper(*args, **kwargs)` receives `self` as `args[0]` automatically.

---

## 9. Class-based decorators

Any **callable** can be a decorator. A class with `__call__` (Lesson 30) is callable, so this works:

```python
class CountCalls:
    def __init__(self, func):
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.func(*args, **kwargs)

@CountCalls
def square(x):
    return x * x

square(2)
square(3)
print(square.calls)       # 2
```

Here `square` becomes a `CountCalls` **object**. Calling it runs `__call__`, and state lives in ordinary attributes, which many people find easier to read than closures.

### ⚠️ The catch: class-based decorators on methods

```python
class M:
    @CountCalls
    def m(self):
        return 1

M().m()
# TypeError: M.m() missing 1 required positional argument: 'self'
```

Why? A plain function is a descriptor and turns into a bound method when you access it through an instance. A `CountCalls` object isn't a function and has no `__get__`, so `M().m` returns the `CountCalls` object unchanged, with no `self` bound. So `self` never reaches the original method.

Fixing it means making the class a descriptor too (add a `__get__` method), which is more work. For decorators that may be applied to methods, a plain function wrapper is the simpler choice.

---

## 10. A decorator is "just" a callable that takes a callable

The general shape:

```text
decorator:   takes  ONE callable  ───►  returns  a replacement (usually a callable)
```

| Decorator style                | Good for                                          |
|--------------------------------|---------------------------------------------------|
| Function returning a wrapper   | Most cases; works on functions and methods        |
| Function returning the original| Registering things                                |
| Class with `__call__`          | Stateful decorators on plain functions            |

You have already used built-in decorators in Phase 2: `@property`, `@classmethod`, `@staticmethod`. They follow the same rule. `@staticmethod` is `method = staticmethod(method)`.

---

## 11. One problem we have ignored

Look at the very first example again:

```python
@my_decorator
def add(a, b):
    return a + b

print(add.__name__)         # wrapper   ← not "add"!
print(add)
# <function my_decorator.<locals>.wrapper at 0x...>
```

The decorated function has *lost its identity*. Its name, docstring and signature are all those of `wrapper`. That is a real nuisance for debugging, documentation, and tools that inspect functions. Lesson 45 fixes it with one line. First, though, we need to learn how to give a decorator its own settings.

---

## ✅ Takeaways

- A decorator is a function (or any callable) that takes a function and returns a replacement.
- `@deco` above `def f` is exactly `f = deco(f)`.
- The decorator body runs **once at definition time**; the wrapper body runs **at every call**.
- A wrapper should accept `*args, **kwargs` and **return** the original's result.
- Stacked decorators are **applied** bottom-to-top and **run** top-to-bottom.
- The decorator can also just register the function and return it unchanged.
- Closures (Lesson 5) are what let the wrapper remember `func`.
- Function-based wrappers work on methods; class-based decorators need extra work on methods.
- Decorated functions lose their name and docstring unless you fix it (Lesson 45).

---

## 🎯 Checkpoint 43

**Q1**

```python
def deco(func):
    def wrapper(*args, **kwargs):
        print("A")
        result = func(*args, **kwargs)
        print("B")
        return result
    return wrapper

@deco
def f():
    print("inside")
    return 10

x = f()
print(x)
```

**Q2**

```python
def shout(func):
    print("decorating", func.__name__)
    return func

@shout
def hello():
    print("hi")

print("defined")
hello()
```

**Q3**

```python
def first(func):
    print("first applied")
    def wrapper():
        print("first runs")
        func()
    return wrapper

def second(func):
    print("second applied")
    def wrapper():
        print("second runs")
        func()
    return wrapper

@first
@second
def go():
    print("go")

go()
```

**Q4**

```python
def broken(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

@broken
def six():
    return 6

six()
```

**Q5**

```python
def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

@count_calls
def hi():
    pass

hi()
hi()
print(hi.calls)
```

**Q6 — explain in words:** What does `@my_decorator` above `def add` do in terms of ordinary assignment?

**Q7 — explain in words:** Why does the decorator itself run when the file is imported, not when the function is called?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
A
inside
B
10
```

**Q2**

```text
decorating hello
defined
hi
```

The decorator ran at definition time, before `"defined"` printed.

**Q3**

```text
second applied
first applied
first runs
second runs
go
```

`second` wraps `go` first (bottom up); then `first` wraps that. At call time, `first`'s wrapper (the outermost) runs first.

**Q4**

```text
TypeError: 'NoneType' object is not callable
```

`broken` forgot `return wrapper`, so `six` was rebound to `None`.

**Q5**

```text
2
```

**Q6**

It is exactly `add = my_decorator(add)`, run right after the function is defined. The name `add` now points at whatever `my_decorator` returned.

**Q7**

`@deco` is just `f = deco(f)`, and that line executes when Python runs the `def` statement (at import time for a module). The *wrapper* inside is only run when somebody calls the decorated function.

</details>

---

**Next: decorators with arguments.** What if you want `@repeat(3)` or `@retry(attempts=5)` where the decorator takes its own settings? That requires one more level of nesting.

---

# Lesson 44 — Decorators with Arguments

In Lesson 43 the decorator took one thing: the function. But very often you want to *configure* the decorator:

```python
@repeat(3)                 # run it 3 times
def greet(): ...

@retry(attempts=5)         # retry up to 5 times
def call_api(): ...
```

At first glance this seems to break the rules. `@something` expects `something` to take a function, but here we wrote `@repeat(3)` with a number inside. How can that work?

The answer is to see exactly what the `@` line means.

---

## 1. Reading `@repeat(3)` correctly

The `@` is followed by an **expression**. Python first evaluates that expression, and *whatever it returns* is used as the decorator.

```python
@repeat(3)
def greet(): ...
```

is the same as:

```python
decorator = repeat(3)       # step 1: call repeat with 3 → returns a decorator
greet = decorator(greet)    # step 2: apply that decorator to the function
```

So `repeat(3)` must **return a decorator**, which in turn takes a function and returns a wrapper. That is three layers:

```text
repeat(times)           ← outer: receives the SETTINGS, returns a decorator
   └─ decorator(func)       ← middle: receives the FUNCTION, returns a wrapper
        └─ wrapper(*a,**k)      ← inner: runs on EVERY CALL
```

---

## 2. Building it

```python
def repeat(times):                         # layer 1: settings

    def decorator(func):                   # layer 2: the real decorator

        def wrapper(*args, **kwargs):      # layer 3: runs at call time
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator


@repeat(3)
def greet():
    print("hi")


greet()
```

```text
hi
hi
hi
```

Trace what Python did:

```text
1. repeat(3)         →  returns `decorator`   (it remembers times=3 via closure)
2. decorator(greet)  →  returns `wrapper`     (it remembers func=greet via closure)
3. greet = wrapper
4. greet()           →  wrapper() loops 3 times
```

The wrapper remembers **two** things from enclosing scopes: `times` (from layer 1) and `func` (from layer 2). Both are closure variables (Lesson 5).

A handy memory aid:

```text
@deco         →  deco is already the decorator            (2 layers)
@deco(args)   →  deco(args) must RETURN the decorator     (3 layers)
```

---

## 3. A version that returns every result

Here a small improvement. Instead of throwing earlier results away, return all of them:

```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator


@repeat(2)
def g():
    return 1


print(g())          # [1, 1]
```

---

## 4. ⚠️ The most common mistake: forgetting the parentheses

```python
@repeat           # ❌ forgot (3)
def g():
    print("x")

g()
# TypeError: repeat.<locals>.decorator() missing 1 required positional argument: 'func'
```

What happened: `@repeat` means `g = repeat(g)`. So `repeat` received the *function* as `times`, and returned `decorator`. Now `g` is `decorator`, and calling `g()` calls `decorator()` with no function, hence the error.

The reverse mistake is just as common. If your decorator takes no settings but you write `@deco()`:

```python
def deco(func):
    ...

@deco()          # ❌ calls deco with no arguments
def f(): ...
# TypeError: deco() missing 1 required positional argument: 'func'
```

The rule: **if the decorator is defined with settings (3 layers), you must always call it with parentheses, even for all-defaults: `@retry()`.**

---

## 5. Making the parentheses optional

It is friendlier if both `@retry` and `@retry(attempts=5)` work. The trick: let the outer function accept the function *or* settings, and use a keyword-only setting.

```python
import functools

def retry(func=None, *, attempts=3):

    def decorator(f):
        @functools.wraps(f)
        def wrapper(*args, **kwargs):
            for i in range(1, attempts + 1):
                try:
                    return f(*args, **kwargs)
                except Exception as e:
                    print(f"attempt {i} failed: {e}")
                    if i == attempts:
                        raise
        return wrapper

    if func is not None:          # used as @retry  (no parentheses)
        return decorator(func)
    return decorator              # used as @retry(...)
```

How it decides:

| Written as            | Python does                    | `func`   | Result                          |
|-----------------------|--------------------------------|----------|---------------------------------|
| `@retry`              | `retry(the_function)`          | the function | `decorator(func)` returned directly |
| `@retry()`            | `retry()`                      | `None`   | returns `decorator`, applied next |
| `@retry(attempts=5)`  | `retry(attempts=5)`            | `None`   | same as above                   |

Test it:

```python
calls = {"n": 0}

@retry
def flaky():
    calls["n"] += 1
    if calls["n"] < 3:
        raise ValueError("boom")
    return "ok"

print(flaky())
```

```text
attempt 1 failed: boom
attempt 2 failed: boom
ok
```

And with settings, where all attempts fail:

```python
@retry(attempts=2)
def always():
    raise RuntimeError("nope")

always()
```

```text
attempt 1 failed: nope
attempt 2 failed: nope
RuntimeError: nope
```

(`try / except` and bare `raise` are covered fully in Lessons 54 and 57. For now: *try this; if it fails, run the except block; `raise` alone re-raises the error.*)

The `attempts` argument is marked keyword-only (the `*`) so nobody can accidentally write `@retry(5)` and have `5` mistaken for the function.

Note also `@functools.wraps(f)`: that is Lesson 45, and you can see it is itself a **decorator with an argument**, exactly what this lesson taught.

---

## 6. Another example: restricting who may call something

```python
def require_role(role):
    def decorator(func):
        def wrapper(user, *args, **kwargs):
            if role not in user["roles"]:
                raise PermissionError(f"{user['name']} needs role {role!r}")
            return func(user, *args, **kwargs)
        return wrapper
    return decorator


@require_role("admin")
def delete_user(user, target):
    return f"{user['name']} deleted {target}"


alice = {"name": "Alice", "roles": ["admin"]}
bob = {"name": "Bob", "roles": ["viewer"]}

print(delete_user(alice, "carol"))      # Alice deleted carol
delete_user(bob, "carol")
# PermissionError: Bob needs role 'admin'
```

The role `"admin"` lives in the closure of `wrapper`. Another function could be protected with `@require_role("viewer")` and get its own independent closure.

---

## 7. Parameterised decorators using a class

A class can do the same job, with settings in `__init__` and the function-taking step in `__call__`:

```python
class Repeat:
    def __init__(self, times):             # receives the settings
        self.times = times

    def __call__(self, func):              # receives the function
        def wrapper(*args, **kwargs):
            for _ in range(self.times):
                result = func(*args, **kwargs)
            return result
        return wrapper


@Repeat(2)
def hi():
    print("hi")

hi()          # hi, hi
```

`Repeat(2)` builds an object. `@` then calls that object with the function. Same three-step idea, with the layers expressed as `__init__` and `__call__`. Because the final wrapper is still a plain function, this version also works on methods.

---

## 8. Several decorated settings and stacking

Decorators with arguments stack just like ordinary ones:

```python
@require_role("admin")
@repeat(2)
def task(user):
    print("running")
```

Each `@` line is evaluated top-down to get a decorator (`require_role("admin")`, then `repeat(2)`), then applied bottom-up (`repeat` first). The same rule from Lesson 43.

---

## 9. When to reach for which style

| Need                                         | Choose                                 |
|----------------------------------------------|----------------------------------------|
| No settings                                  | Plain two-layer decorator              |
| Settings, always called with `()`            | Three-layer factory                    |
| Want both `@retry` and `@retry(attempts=5)`  | `func=None, *` pattern (section 5)     |
| Lots of state or settings                    | Class with `__init__` + `__call__`     |

---

## ✅ Takeaways

- `@repeat(3)` means: call `repeat(3)` first, and use **its return value** as the decorator.
- So a decorator with arguments has three layers: settings → function → wrapper.
- The wrapper remembers both the settings and the function through closures.
- Forgetting the parentheses (`@repeat`) or adding unneeded ones (`@deco()`) both give confusing `TypeError`s.
- Use `func=None, *, option=...` to support both `@d` and `@d(...)`.
- `functools.wraps(f)` is itself a decorator that takes an argument.

---

## 🎯 Checkpoint 44

**Q1**

```python
def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(2)
def hello(name):
    print("hello", name)

hello("Asha")
```

**Q2 — rewrite:** Write `@repeat(2)` above `hello` as two ordinary statements without using `@`.

**Q3**

```python
@repeat
def g():
    print("x")

g()
```

**Q4**

```python
def deco(func):
    def wrapper(*a, **k):
        return func(*a, **k)
    return wrapper

@deco()
def f():
    pass
```

**Q5 — count the layers**

```python
def require_role(role):
    def decorator(func):
        def wrapper(user, *args, **kwargs):
            ...
        return wrapper
    return decorator
```

Which layer runs at definition time? Which at every call? Which receives `role`?

**Q6 — explain in words:** Why is `retry`'s `attempts` marked keyword-only (after a `*`) in section 5?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
hello Asha
hello Asha
```

**Q2**

```python
decorator = repeat(2)
hello = decorator(hello)
```

(or in one line, `hello = repeat(2)(hello)`).

**Q3**

```text
TypeError: repeat.<locals>.decorator() missing 1 required positional argument: 'func'
```

`@repeat` rebinds `g` to `repeat(g)`, which is the inner `decorator`; calling it with no arguments fails.

**Q4**

```text
TypeError: deco() missing 1 required positional argument: 'func'
```

**Q5**

`require_role(role)` and `decorator(func)` both run at definition time (the first when Python evaluates the `@require_role("admin")` line, the second when applying it to the function). Only `wrapper` runs on every call. `role` is received by the outermost layer, `require_role`.

**Q6**

So that `@retry(5)` is not allowed: a bare positional argument would be received as `func` (the function parameter) and be mistaken for the decorated function. Keyword-only forces callers to write `attempts=5`.

</details>

---

**Next: `functools.wraps`.** Our decorators all have one flaw, the lost name and docstring. One line fixes it.

---

# Lesson 45 — `functools.wraps`

At the end of Lesson 43 we noticed a problem and promised a fix. Time to look at it properly.

---

## 1. The problem: the wrapper hides the original

```python
def plain(func):
    def wrapper(*args, **kwargs):
        """wrapper doc"""
        return func(*args, **kwargs)
    return wrapper


@plain
def add(a, b):
    """Add two numbers."""
    return a + b


print(add.__name__)         # wrapper
print(add.__doc__)          # wrapper doc
print(add.__qualname__)     # plain.<locals>.wrapper
```

After decoration, the name `add` points at `wrapper`. So every piece of metadata comes from `wrapper`, not from your function.

It gets worse with introspection:

```python
import inspect
print(inspect.signature(add))        # (*args, **kwargs)
```

The real signature `(a, b)` is gone. Why does this matter?

- **Debugging.** Tracebacks and logs name `wrapper` instead of your function.
- **Documentation.** `help(add)` shows the wrapper's doc.
- **Tools and frameworks.** Anything that inspects a function (documentation generators, web frameworks reading parameter names, agent frameworks building a tool schema from a function's name, docstring and signature) sees the wrong thing.
- **Name clashes.** Registries keyed by `__name__` would see every decorated function as `wrapper`.

---

## 2. The fix: `@functools.wraps(func)`

```python
import functools

def wrapped(func):
    @functools.wraps(func)                 # ← the one-line fix
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@wrapped
def add(a: int, b: int = 2) -> int:
    """Add two numbers."""
    return a + b


print(add.__name__)              # add
print(add.__doc__)               # Add two numbers.
print(inspect.signature(add))    # (a: int, b: int = 2) -> int
```

`functools.wraps(func)` copies the identifying information from `func` onto `wrapper`. This is exactly the "decorator with arguments" pattern from Lesson 44: `wraps(func)` is called first and *returns* a decorator that is applied to `wrapper`.

```python
@functools.wraps(func)
def wrapper(...): ...

# is the same as
wrapper = functools.wraps(func)(wrapper)
```

---

## 3. What exactly does `wraps` copy?

```python
print(functools.WRAPPER_ASSIGNMENTS)
# ('__module__', '__name__', '__qualname__', '__doc__', '__annotations__', '__type_params__')

print(functools.WRAPPER_UPDATES)
# ('__dict__',)
```

Two groups:

| Group | What happens |
|-------|--------------|
| **Assigned** (`WRAPPER_ASSIGNMENTS`) | `__module__`, `__name__`, `__qualname__`, `__doc__`, `__annotations__`, `__type_params__` are copied from the original to the wrapper. |
| **Updated** (`WRAPPER_UPDATES`) | The wrapper's `__dict__` is *updated* with the original's `__dict__` (so any attributes you attached to the original come along). |

And one more important thing, which isn't in either list: `wraps` sets **`__wrapped__`** on the wrapper, pointing back at the original function.

```python
print(add.__wrapped__)
# <function add at 0x...>

print(add.__wrapped__(1, 1))     # 2   call the ORIGINAL, bypassing the wrapper
```

(The exact number after `at` will differ on your machine.)

---

## 4. `__wrapped__` and the signature

`inspect.signature` follows the `__wrapped__` chain. That is why the signature came out as `(a: int, b: int = 2) -> int` even though the wrapper itself is `(*args, **kwargs)`.

`__wrapped__` is also genuinely useful:

- **Testing:** call the original function without the decorator's behaviour (for example, without retry or caching).
- **Unwrapping stacks:** `inspect.unwrap(f)` follows the chain all the way to the innermost function.

---

## 5. Always use `wraps`. A good decorator template

Make this your default skeleton:

```python
import functools

def my_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # ... before ...
        result = func(*args, **kwargs)
        # ... after ...
        return result
    return wrapper
```

And for a decorator with arguments:

```python
def my_decorator(setting):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # ... uses setting and func ...
            return func(*args, **kwargs)
        return wrapper
    return decorator
```

Put `@functools.wraps(func)` directly above the **innermost** `def wrapper`.

---

## 6. Class-based decorators: `update_wrapper`

`@wraps` is just a convenient form of `functools.update_wrapper(wrapper, wrapped)`. A class-based decorator has no inner function to put `@wraps` on, so call `update_wrapper` on `self`:

```python
class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)     # copy name, doc, etc. onto the instance
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.func(*args, **kwargs)


@CountCalls
def square(x):
    """square"""
    return x * x

print(square.__name__)       # square
print(square.__doc__)        # square
print(square(3))             # 9
print(square.calls)          # 1
```

Without that line, `square.__name__` would raise `AttributeError` (instances of the class don't have a `__name__`).

---

## 7. Decorators you already use that rely on this

`functools.lru_cache` memoises a function's results (it remembers answers for given arguments). It uses the same machinery, so the cached function still looks like the original:

```python
@functools.lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(30))               # 832040
print(fib.cache_info())      # CacheInfo(hits=28, misses=31, maxsize=None, currsize=31)
print(fib.__name__)          # fib
print(hasattr(fib, "__wrapped__"))     # True
```

Without caching, `fib(30)` would make well over a million recursive calls. With it, 31. (`functools` is revisited in Phase 4, Lesson 77.)

---

## 8. Putting extra attributes on a wrapper

You can still attach your own attributes after `wraps`:

```python
def deco(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    wrapper.extra = 1
    return wrapper

@deco
def zz(): ...

print(zz.extra)        # 1
```

---

## 9. What `wraps` does *not* do

`wraps` fixes metadata, not behaviour:

- It doesn't make the wrapper's real parameters visible to the interpreter. Calling `add("x")` still goes through `(*args, **kwargs)`; errors about wrong arguments come from the original function when the wrapper calls it.
- It doesn't change the return type. A decorator that returns a list instead of the original type should be documented as such.
- It doesn't help if your wrapper changes the arguments it expects (such as `require_role`, whose wrapper expects a `user` first). Document that in the wrapper's docstring.

---

## ✅ Takeaways

- Without `wraps`, a decorated function reports the wrapper's `__name__`, `__doc__` and signature.
- `@functools.wraps(func)` above `def wrapper` copies `__name__`, `__doc__`, `__module__`, `__qualname__`, `__annotations__` and updates `__dict__`.
- It also sets `__wrapped__`, which lets `inspect.signature` and `inspect.unwrap` find the original.
- `wraps` is itself a decorator with an argument (Lesson 44).
- For class-based decorators use `functools.update_wrapper(self, func)`.
- Make `@functools.wraps` part of every decorator you write.

---

## 🎯 Checkpoint 45

**Q1**

```python
def plain(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@plain
def add(a, b):
    """Add numbers."""
    return a + b

print(add.__name__)
print(add.__doc__)
```

**Q2**

```python
import functools

def good(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@good
def add(a, b):
    """Add numbers."""
    return a + b

print(add.__name__)
print(add.__doc__)
print(add.__wrapped__(2, 3))
```

**Q3**

```python
import inspect
print(inspect.signature(add))        # for the "plain" version, then the "good" version
```

**Q4 — explain in words:** Why does `@functools.wraps(func)` have parentheses with an argument? What does that tell you about how it is built?

**Q5 — explain in words:** Name two practical problems caused by a decorator that doesn't use `wraps`.

**Q6 — fix it:** The decorator below loses the function's name. Add the one line that fixes it.

```python
def timed(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper
```

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
wrapper
None
```

The wrapper has no docstring, and `__name__` is `wrapper`.

**Q2**

```text
add
Add numbers.
5
```

**Q3**

For the `plain` version: `(*args, **kwargs)`. For the `good` version: `(a, b)`.

**Q4**

`wraps(func)` is a decorator *factory* (Lesson 44): the call `wraps(func)` runs first, remembers `func` in a closure, and returns the real decorator, which is then applied to `wrapper`. It is exactly the three-layer pattern.

**Q5**

Any two of: tracebacks/logs show `wrapper` instead of the real name; `help()` and documentation show the wrong docstring; tools that read the function's signature or name (frameworks, registries, agent tool schemas) get the wrong information; registries keyed by `__name__` collide because everything is called `wrapper`.

**Q6**

```python
import functools

def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper
```

</details>

---

**Next: generators.** Decorators wrap *functions*. Our next big topic changes how functions *return* values: instead of returning once and finishing, a function can pause and hand values out one at a time.

---

# Lesson 46 — Generators

In Lesson 7 you got a preview: a function that uses `yield` instead of `return` behaves in a surprising way. This lesson explains that surprise from the ground up.

Start with a question. Suppose you need the numbers 1 to 10,000,000, one at a time, to process them. Two ways to do it:

```python
numbers = list(range(1, 10_000_001))      # builds ALL ten million numbers in memory first
```

or *produce each number only when it is asked for*, and forget it afterwards. The second way needs almost no memory. A **generator** is how you write the second way.

---

## 1. A normal function versus a generator function

A normal function runs from top to bottom, returns **once**, and is finished:

```python
def get_numbers():
    return [1, 2, 3]
```

A generator function contains the keyword `yield`:

```python
def get_numbers():
    yield 1
    yield 2
    yield 3
```

`yield` means: *"hand this value to whoever asked, then **pause right here**. Remember exactly where I was, and resume from this spot next time."*

That one keyword changes what the function *is*.

---

## 2. Calling a generator function does NOT run it

Take a moment and predict what this prints:

```python
def count_up(n):
    print("start")
    i = 1
    while i <= n:
        yield i
        print("resumed after", i)
        i += 1
    print("end")


g = count_up(2)
print(g)
print("created, nothing printed yet")
```

Output:

```text
<generator object count_up at 0x...>
created, nothing printed yet
```

Notice what is missing: the word `start` was **not printed**. Calling `count_up(2)` ran none of the function body. It only built a **generator object** and handed it back.

```text
normal function call:       run the body immediately, return the result
generator function call:    create a paused generator object, run NOTHING yet
```

The body only runs when you ask for a value. The way to ask is `next()`.

---

## 3. Driving a generator with `next()`

```python
print(next(g))
```

```text
start
1
```

Python ran the body from the top: printed `start`, set `i = 1`, reached `yield i`, **handed out 1 and paused**.

```python
print(next(g))
```

```text
resumed after 1
2
```

It resumed *just after* the `yield`, printed `resumed after 1`, looped, hit `yield i` with `i = 2`, handed out 2, paused again.

```python
next(g)
```

```text
resumed after 2
end
StopIteration
```

Resumed, printed `resumed after 2`, the loop condition failed, the body finished (printing `end`), and since there's nothing left to give, Python raised **`StopIteration`**. This is exactly the signal from Lesson 7 that tells a `for` loop "the iterator is exhausted".

A picture of the whole life:

```text
g = count_up(2)      created, paused at the very start (nothing has run)
next(g)              run ──► yield 1 ──► PAUSED  (value 1 handed out)
next(g)              resume ──► yield 2 ──► PAUSED (value 2 handed out)
next(g)              resume ──► function ends ──► StopIteration
next(g)              StopIteration again (it stays finished)
```

---

## 4. A `for` loop does all that for you

You rarely call `next()` by hand. A `for` loop calls it repeatedly and quietly handles `StopIteration`:

```python
for x in count_up(2):
    print("got", x)
```

```text
start
got 1
resumed after 1
got 2
resumed after 2
end
```

Study the interleaving. The generator and the loop body **take turns**: the generator runs until a `yield`, the loop body runs with that value, then the generator resumes. Neither runs "all at once".

---

## 5. A generator is an iterator

From Lesson 7: an iterator has `__iter__` and `__next__`, and `iter(it)` returns itself. Generators have both automatically:

```python
g = count_up(2)
print(hasattr(g, "__iter__"))       # True
print(hasattr(g, "__next__"))       # True
print(iter(g) is g)                 # True
```

So a generator is simply an **iterator you didn't have to write a class for**. Compare with the class version you would otherwise need:

```python
class CountUp:
    def __init__(self, n):
        self.n = n
        self.i = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        self.i += 1
        return self.i
```

The generator version is four lines shorter, and all the "where was I?" bookkeeping (`self.i`) is handled for you by Python simply remembering where the function paused, including all local variables.

---

## 6. What does "paused" really mean? Generator states

A generator object remembers its local variables and its position. You can even ask which state it is in:

```python
import inspect

g = count_up(2)
print(inspect.getgeneratorstate(g))     # GEN_CREATED

next(g)
print(inspect.getgeneratorstate(g))     # GEN_SUSPENDED

list(g)
print(inspect.getgeneratorstate(g))     # GEN_CLOSED
```

| State           | Meaning                                       |
|-----------------|-----------------------------------------------|
| `GEN_CREATED`   | Made, but not started                         |
| `GEN_RUNNING`   | Currently executing                           |
| `GEN_SUSPENDED` | Paused at a `yield`                           |
| `GEN_CLOSED`    | Finished (or closed)                          |

Two inspection helpers:

```python
print(inspect.isgeneratorfunction(count_up))    # True   the function
print(inspect.isgenerator(g))                   # True   the object it returned
```

---

## 7. The big benefit: memory

Compare a list and a generator holding the same million numbers:

```python
import sys

lst = [i for i in range(1_000_000)]
gen = (i for i in range(1_000_000))

print(sys.getsizeof(lst))     # several megabytes (varies)
print(sys.getsizeof(gen))     # a couple of hundred bytes, e.g. 192
```

(The exact numbers vary by Python version and machine; the *difference* is the lesson.)

The list stores a million items. The generator stores only the recipe and its current position, so its size is tiny and **doesn't grow** with the number of items.

```text
List:        calculate everything → store everything → use
Generator:   calculate one → use it → forget it → calculate the next
```

This matters when:

- the data is **huge** (a multi-gigabyte log file),
- the data is **endless** (a sensor feed, a live stream of tokens from a model),
- you may **stop early** (find the first match; why compute the rest?).

---

## 8. Generators can be infinite

A list can't be infinite. A generator happily can, because it only ever computes the next value on demand:

```python
def naturals():
    n = 0
    while True:                  # never ends on its own
        yield n
        n += 1
```

To take a few values safely, use `itertools.islice`:

```python
import itertools

print(list(itertools.islice(naturals(), 5)))     # [0, 1, 2, 3, 4]
```

A Fibonacci generator:

```python
def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

print(list(itertools.islice(fib(), 10)))
# [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

⚠️ Do not write `list(naturals())`. It would try to collect an endless sequence and run until your memory runs out.

---

## 9. Generator pipelines

Because each generator is lazy, you can chain them. Data flows through one item at a time, never as a whole:

```python
def read(lines):
    for line in lines:
        yield line.strip()

def nonblank(items):
    for item in items:
        if item:
            yield item

def upper(items):
    for item in items:
        yield item.upper()


raw = ["a ", " ", "b\n"]
print(list(upper(nonblank(read(raw)))))      # ['A', 'B']
```

```text
raw ──► read ──► nonblank ──► upper ──► consumer
        (one item at a time flows through every stage)
```

This is precisely how you would process a huge file line by line: `open()` already gives you a lazy iterator of lines, so a pipeline of generators over it uses almost no memory no matter how big the file is.

---

## 10. Edge cases and traps

### 10.1 A generator is single-use

```python
g = (x for x in range(3))
print(list(g))        # [0, 1, 2]
print(list(g))        # []     already exhausted
```

Once finished it stays finished (that is what `GEN_CLOSED` means). To go again, call the generator *function* again to get a fresh one.

### 10.2 A fresh call gives a fresh generator

```python
def gen3():
    yield 1
    yield 2

print(next(gen3()), next(gen3()))      # 1 1
```

Each `gen3()` creates a brand-new generator starting from the top, so both calls give `1`. If you meant to continue, you must store the generator in a variable first.

### 10.3 A `for` loop partly consumes it

```python
g = gen3()
for x in g:
    print(x)          # 1, 2
print(list(g))        # []
```

### 10.4 `return` in a generator

`return` ends the generator. A returned value rides inside the `StopIteration` exception:

```python
def f():
    yield 1
    return "done"

g = f()
print(next(g))                 # 1
try:
    next(g)
except StopIteration as e:
    print("value:", e.value)   # value: done

print(list(f()))               # [1]    list() ignores the return value
```

A `for` loop and `list()` throw that value away. It matters in the `yield from` mechanism (Lesson 48).

### 10.5 A generator that is "already running"

A generator can't call itself with `next()` while it is executing:

```python
def selfref():
    yield next(me)

me = selfref()
next(me)
# ValueError: generator already executing
```

### 10.6 Generators and reusable iterables

If you want an object that can be looped over many times, put the generator inside `__iter__`. Each loop starts a fresh generator:

```python
class Count:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        i = 1
        while i <= self.n:
            yield i
            i += 1


c = Count(3)
print(list(c), list(c))        # [1, 2, 3] [1, 2, 3]
```

This is the idiomatic way to write the `__iter__` for your own collection classes (Phase 2, Lessons 30 and 39). It makes `Count` an **iterable** (can be looped repeatedly), while each individual generator it hands out is an **iterator** (single-use). The three terms from Lesson 7 in one example.

---

## 11. Practical patterns

### Process data in chunks

```python
def chunks(seq, n):
    for i in range(0, len(seq), n):
        yield seq[i:i + n]

print(list(chunks([1, 2, 3, 4, 5], 2)))
# [[1, 2], [3, 4], [5]]
```

Handy for batching rows to a database, or splitting a long list of documents to send to a model in batches.

### Stop early without wasted work

```python
def first_match(items, pred):
    for item in items:
        if pred(item):
            return item           # the rest of items is never touched
    return None
```

When `items` is a generator, the unused remainder is never even computed.

---

## ✅ Takeaways

- A function containing `yield` is a **generator function**. Calling it returns a **generator object** and runs **nothing**.
- `next()` runs the body until the next `yield`, hands out the value, and **pauses**, remembering all local state.
- When the body ends, `StopIteration` is raised. A `for` loop handles that for you.
- A generator is an **iterator** written as a function: lazy, stateful, single-use.
- Generators use almost no memory, can be infinite, and let pipelines process data one item at a time.
- To restart you need a new generator (call the function again). To make a *reusable iterable*, write `__iter__` as a generator.
- `return value` inside a generator ends it, with the value carried in `StopIteration`.

---

## 🎯 Checkpoint 46

**Q1**

```python
def gen():
    print("A")
    yield 1
    print("B")
    yield 2
    print("C")

g = gen()
print("created")
print(next(g))
print(next(g))
```

**Q2**

```python
def gen():
    yield 1
    yield 2

print(next(gen()))
print(next(gen()))
```

**Q3**

```python
def gen():
    yield 1
    yield 2

g = gen()
for x in g:
    print(x)
print(list(g))
```

**Q4**

```python
def f():
    yield 1
    return "done"

print(list(f()))
```

**Q5**

```python
import itertools

def naturals():
    n = 0
    while True:
        yield n
        n += 1

print(list(itertools.islice(naturals(), 3)))
```

**Q6 — explain in words:** What does calling a generator function actually do? When does its body start running?

**Q7 — explain in words:** Why does a generator use almost no memory compared with a list of the same values?

**Q8 — design:** You must read a 20 GB log file and count lines containing `ERROR`. Sketch why a generator-based approach works, and what would go wrong if you used `file.readlines()`.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
created
A
1
B
2
```

Nothing from the body ran until the first `next`.

**Q2**

```text
1
1
```

Each `gen()` call creates a new generator that starts from the beginning.

**Q3**

```text
1
2
[]
```

**Q4**

```text
[1]
```

`list()` ignores the value carried by `StopIteration`.

**Q5**

```text
[0, 1, 2]
```

**Q6**

It creates a generator object (paused at the very start) and returns it. Nothing from the body runs until you call `next()` on it, directly or through a `for` loop or `list()`.

**Q7**

It does not store the values. It stores only its code position and local variables, and computes each value when asked, then forgets it. A list stores every element at once.

**Q8**

A file object iterates lazily one line at a time, so `sum(1 for line in f if "ERROR" in line)` only ever holds one line in memory. `readlines()` would load all 20 GB into a list at once and likely exhaust memory.

</details>

---

**Next: `yield`.** We've used `yield` as a one-way street, giving values out. It can also take values *in*, which turns a generator into a two-way channel.

---

# Lesson 47 — `yield`

In Lesson 46 `yield` only handed values **out**. But `yield` is really an **expression**, and an expression can have a value. That gives generators three more abilities:

- receive values (`send`),
- receive errors (`throw`),
- be shut down cleanly (`close`).

This lesson also covers the details that surprise people: the timing of `yield`, cleanup with `finally`, and the dangerous edge cases.

---

## 1. `yield` is an expression

You can write:

```python
x = yield 1
```

Read it right to left: first `yield 1` hands `1` out and pauses. Later, when the generator resumes, **the `yield` expression itself evaluates to whatever was sent in**, and that value is stored in `x`.

By default (resumed with `next()`), the value sent in is `None`.

---

## 2. `send()`: a two-way conversation

```python
def g1():
    x = yield 1
    print("got", x)
    y = yield 2
    print("got", y)

g = g1()
print(next(g))          # runs to the first yield
print(g.send("A"))
```

Output:

```text
1
got A
2
```

Walk through it very carefully:

| Step | Call | What happens |
|------|------|---------------|
| 1 | `next(g)` | Runs to `yield 1`. Hands out `1`. Paused. |
| 2 | `g.send("A")` | Resumes: the paused `yield 1` **becomes** `"A"`, so `x = "A"`. Prints `got A`. Runs on to `yield 2`, hands out `2` as the result of `send`. |

So `send(value)` does two jobs in one call: it **delivers** `value` into the paused `yield`, and it **returns** the next yielded value.

Ending the conversation:

```python
g.send("B")
```

```text
got B
StopIteration
```

---

## 3. ⚠️ The first call must be `next()` (priming)

A brand-new generator has not reached any `yield` yet, so there's no paused `yield` to receive a value:

```python
g = g1()
g.send("x")
# TypeError: can't send non-None value to a just-started generator
```

You must first advance it to the first `yield`, with `next(g)` (or `g.send(None)`). That step is called **priming**.

---

## 4. A real use: a running average

```python
def averager():
    total = 0
    n = 0
    avg = None
    while True:
        value = yield avg          # hand out the current average, receive a new value
        total += value
        n += 1
        avg = total / n


a = averager()
next(a)                     # prime
print(a.send(10))           # 10.0
print(a.send(20))           # 15.0
print(a.send(30))           # 20.0
```

The generator keeps `total` and `n` as its private state between calls. No class, no global variables. Generators used this way (as consumers of pushed-in values) are called **coroutines**. Python's `async` / `await` machinery for concurrency grew out of this idea, though it is a separate topic for later.

---

## 5. `close()`: shutting a generator down

`close()` stops a generator early. It does this by raising a special exception, **`GeneratorExit`**, *at the paused `yield`*:

```python
def resource():
    print("open")
    try:
        while True:
            yield 1
    finally:
        print("cleanup")

g = resource()
next(g)                       # prints: open
g.close()                     # prints: cleanup
print(inspect.getgeneratorstate(g))      # GEN_CLOSED
```

Because the exception is raised at the `yield`, the `finally` block runs. That's how a generator can release a file or connection when you stop early.

```python
next(g)
# StopIteration         (it's closed for good)
```

You can catch `GeneratorExit` yourself, but you must re-raise it (or just return):

```python
def res2():
    try:
        yield 1
    except GeneratorExit:
        print("got GeneratorExit")
        raise

g = res2()
next(g)
g.close()        # prints: got GeneratorExit
```

### ⚠️ Never `yield` again after `GeneratorExit`

```python
def bad_close():
    try:
        yield 1
    except GeneratorExit:
        yield 2           # ❌ trying to keep going

g = bad_close()
next(g)
g.close()
# RuntimeError: generator ignored GeneratorExit
```

A generator that is being closed must stop. Yielding more is an error.

### Automatic closing

If a generator is garbage collected while paused (Phase 2, Lesson 28), Python calls `close()` for you, so the `finally` block still runs:

```python
def fin():
    try:
        yield 1
    finally:
        print("fin cleanup")

g = fin()
next(g)
del g                 # last reference gone → closed → cleanup runs
print("after del")
```

```text
fin cleanup
after del
```

Relying on that for important cleanup is fragile. If it matters, close explicitly, or use a context manager (Lessons 50–52).

---

## 6. `throw()`: injecting an error

`throw()` raises an exception **inside the generator, at the paused `yield`**. The generator can catch it and carry on:

```python
def th():
    try:
        yield 1
    except ValueError as e:
        print("caught", e)
        yield "recovered"

g = th()
next(g)
print(g.throw(ValueError("oops")))
```

```text
caught oops
recovered
```

If the generator does not catch it, it propagates out of the `throw` call and the generator ends:

```python
g = th()
next(g)
g.throw(KeyError("k"))
# KeyError: 'k'
```

`throw` is rarely used directly, but it's what powers the machinery behind context managers written with generators (Lesson 50).

---

## 7. The timing of `yield` and `finally`

The control flow around `yield` is easy to get wrong, so here is the rule:

> Code **before** a `yield` runs when the generator is asked for that value.
> Code **after** a `yield` runs when the generator is asked for the **next** value (or closed).

Look back at Lesson 46's `count_up`. `"resumed after 1"` printed only when the *second* `next()` happened.

This means cleanup written after the last `yield` may **never run** if the consumer stops early. That is why important cleanup belongs in a `finally` block: `close()` and garbage collection will run it.

---

## 8. `yield` inside other constructs

`yield` works anywhere in the function body: inside loops, inside `if`, inside `try`:

```python
def evens(limit):
    for n in range(limit):
        if n % 2 == 0:
            yield n

print(list(evens(7)))           # [0, 2, 4, 6]
```

But it **isn't allowed** inside a comprehension, a lambda, or at module top level. And a function that contains `yield` anywhere is a generator function. Even if the `yield` can never be reached:

```python
def weird():
    return 5
    yield              # never reached, but it still makes this a generator function

print(list(weird()))   # []   (the value 5 is hidden in StopIteration, ignored by list)
```

---

## 9. `yield` versus `return`: a summary

| | `return` | `yield` |
|---|---|---|
| How many times? | Once, then the function is finished | Many times |
| After it | Locals are discarded | Locals are **kept**; function **paused** |
| Function type | Normal function | Makes it a **generator function** |
| Value to caller | The returned object | Each yielded object (one per `next`) |
| `return value` in a generator | Ends it; value is in `StopIteration.value` | n/a |

---

## ✅ Takeaways

- `yield` is an **expression**: `x = yield value` hands `value` out and later receives a sent-in value.
- `send(v)` delivers `v` into the paused `yield` and returns the next yielded value.
- A fresh generator must be **primed** with `next()` before it can receive a value.
- `close()` raises `GeneratorExit` at the `yield`; `finally` blocks run; you may not yield again.
- `throw(exc)` raises `exc` inside the generator at the paused `yield`.
- Code after a `yield` only runs when the generator is resumed. Put essential cleanup in `finally`.
- Any function containing `yield` is a generator function, even if the `yield` is unreachable.

---

## 🎯 Checkpoint 47

**Q1**

```python
def g1():
    x = yield 1
    print("got", x)
    y = yield 2
    print("got", y)

g = g1()
print(next(g))
print(g.send("A"))
```

**Q2**

```python
g = g1()
g.send("x")
```

**Q3**

```python
def averager():
    total = 0
    n = 0
    avg = None
    while True:
        value = yield avg
        total += value
        n += 1
        avg = total / n

a = averager()
next(a)
print(a.send(10), a.send(20), a.send(30))
```

**Q4**

```python
def resource():
    print("open")
    try:
        while True:
            yield 1
    finally:
        print("cleanup")

g = resource()
next(g)
g.close()
next(g)
```

**Q5**

```python
def weird():
    return 5
    yield

print(type(weird()))
print(list(weird()))
```

**Q6 — explain in words:** What does `send("A")` do to the paused `yield`, and what does the call return?

**Q7 — explain in words:** Why is it not enough to put cleanup code after the last `yield`, and what should you use instead?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
1
got A
2
```

**Q2**

```text
TypeError: can't send non-None value to a just-started generator
```

**Q3**

```text
10.0 15.0 20.0
```

**Q4**

```text
open
cleanup
StopIteration
```

`close()` raised `GeneratorExit` at the `yield`, the `finally` printed `cleanup`, and the generator is closed, so the last `next` raises `StopIteration`.

**Q5**

```text
<class 'generator'>
[]
```

The `yield` makes it a generator function even though it's unreachable.

**Q6**

The paused `yield` expression becomes `"A"` (so in `x = yield 1`, `x` is `"A"`), the generator runs on to its next `yield`, and `send` returns the value yielded there.

**Q7**

Code after the last `yield` only runs if the consumer keeps asking for values until the end. If the consumer stops early, it never runs. A `finally` block runs on `close()` (and on garbage collection) as well, so it is the reliable place for cleanup.

</details>

---

**Next: `yield from`.** What if a generator wants to hand over to *another* generator and pass everything through, including `send`, `throw` and the return value? There's a dedicated tool.

---

# Lesson 48 — `yield from`

Imagine one generator wants to produce all the values of another generator (or any iterable) and then carry on with its own. The obvious way:

```python
def outer():
    for item in sub():
        yield item
    yield 3
```

works fine. `yield from` is a built-in way to write this, and it does a little more.

---

## 1. The basic form

```python
def sub():
    yield 1
    yield 2

def outer():
    yield from sub()
    yield 3

print(list(outer()))        # [1, 2, 3]
```

`yield from X` means: *"produce every value that X produces, one by one, then continue."*

`X` can be any iterable, not only a generator:

```python
def chain(*iterables):
    for it in iterables:
        yield from it

print(list(chain([1, 2], "ab", range(2))))
# [1, 2, 'a', 'b', 0, 1]
```

It must be iterable, otherwise you get an error when it runs:

```python
def bad():
    yield from 5

list(bad())
# TypeError: 'int' object is not iterable
```

---

## 2. The classic use: recursion over nested data

Flatten arbitrarily nested lists:

```python
def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)       # hand over to the recursive call
        else:
            yield item

print(list(flatten([1, [2, [3, 4]], 5])))
# [1, 2, 3, 4, 5]
```

Walk a tree in sorted order (an *in-order traversal*):

```python
class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def inorder(node):
    if node:
        yield from inorder(node.left)
        yield node.value
        yield from inorder(node.right)

tree = Node(2, Node(1), Node(3))
print(list(inorder(tree)))          # [1, 2, 3]
```

Without `yield from`, you'd need a `for ... yield` loop for each recursive call. Same behaviour, much less noise.

---

## 3. What `yield from` does that a plain loop does not

A `for` loop re-yielding values only passes values **out**. `yield from` creates a **transparent two-way channel** between the caller and the inner generator. Specifically it also forwards:

1. `send()` values into the inner generator,
2. `throw()` exceptions into the inner generator,
3. `close()` to the inner generator,

and it **captures the inner generator's return value**.

### 3.1 Capturing the return value

```python
def sub():
    yield 1
    yield 2
    return "sub-result"

def outer():
    result = yield from sub()          # the expression's value is sub's return value
    print("got", result)
    yield 3

print(list(outer()))
```

```text
got sub-result
[1, 2, 3]
```

Remember from Lesson 46: a generator's `return value` travels inside `StopIteration`. `yield from` catches that for you and makes it the value of the whole `yield from` expression. The plain `for` loop version can't do this.

### 3.2 Forwarding `send`

```python
def inner():
    x = yield 1
    print("inner got", x)
    return "r"

def outer2():
    result = yield from inner()
    print("outer result", result)

o = outer2()
next(o)
try:
    o.send("hello")
except StopIteration as e:
    print("stop", e.value)
```

```text
inner got hello
outer result r
stop None
```

The value sent to `outer2` was delivered straight into `inner`. Compare with the manual loop:

```python
def outer3():
    for v in inner():
        yield v

o = outer3()
next(o)
try:
    o.send("hello")
except StopIteration as e:
    print("stop3", e.value)
```

```text
inner got None
stop3 None
```

With the plain loop, `inner` got `None`. The sent value was swallowed by `outer3` and never forwarded. This is the main reason `yield from` exists. For simple one-way iteration the two forms behave the same, but with `send`/`throw`/return values they don't.

---

## 4. `yield from` an iterable vs `yield` the iterable

An easy slip:

```python
def a():
    yield [1, 2, 3]            # one value: the whole list

def b():
    yield from [1, 2, 3]       # three values: 1, 2, 3

print(list(a()))               # [[1, 2, 3]]
print(list(b()))               # [1, 2, 3]
```

---

## 5. Delegating to several generators

```python
def header():
    yield "== header =="

def body():
    yield "line 1"
    yield "line 2"

def footer():
    yield "== footer =="

def document():
    yield from header()
    yield from body()
    yield from footer()

for line in document():
    print(line)
```

```text
== header ==
line 1
line 2
== footer ==
```

Splitting a long generator into small named ones and joining them with `yield from` keeps each piece readable and reusable.

---

## ✅ Takeaways

- `yield from iterable` yields each item of the iterable, then continues.
- It accepts any iterable (list, string, range, generator).
- Perfect for recursion over nested structures and for composing generators.
- Unlike `for x in sub: yield x`, it also forwards `send`, `throw` and `close`, and its value is the inner generator's `return` value.
- `yield [1, 2]` yields a list as one item; `yield from [1, 2]` yields two items.

---

## 🎯 Checkpoint 48

**Q1**

```python
def sub():
    yield 1
    yield 2

def outer():
    yield from sub()
    yield 3

print(list(outer()))
```

**Q2**

```python
def a():
    yield [1, 2, 3]

def b():
    yield from [1, 2, 3]

print(list(a()), list(b()))
```

**Q3**

```python
def sub():
    yield 1
    return "R"

def outer():
    r = yield from sub()
    print("r =", r)
    yield 2

print(list(outer()))
```

**Q4**

```python
def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

print(list(flatten([1, [2, [3]], 4])))
```

**Q5**

```python
def chain(*its):
    for it in its:
        yield from it

print(list(chain("ab", range(2))))
```

**Q6 — explain in words:** Give one thing `yield from` does that `for x in sub(): yield x` does not.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[1, 2, 3]
```

**Q2**

```text
[[1, 2, 3]] [1, 2, 3]
```

**Q3**

```text
r = R
[1, 2]
```

**Q4**

```text
[1, 2, 3, 4]
```

**Q5**

```text
['a', 'b', 0, 1]
```

**Q6**

Any of: it forwards `send()` into the inner generator; it forwards `throw()`/`close()`; or it captures the inner generator's `return` value as the value of the `yield from` expression.

</details>

---

**Next: generator expressions.** The compact, one-line cousin of a generator function, and the one you use most often in everyday code.

---

# Lesson 49 — Generator Expressions

You met these in Lessons 6 and 7. Here is the complete picture, including the subtle behaviours that are rarely taught but regularly cause bugs.

---

## 1. Syntax and what it is

A generator expression looks like a list comprehension with round brackets:

```python
nums = [1, 2, 3]

squares_list = [n * n for n in nums]      # list comprehension: builds a list NOW
squares_gen  = (n * n for n in nums)      # generator expression: builds a generator

print(squares_list)      # [1, 4, 9]
print(squares_gen)       # <generator object <genexpr> at 0x...>
print(next(squares_gen)) # 1
```

It's equivalent to a tiny generator function:

```python
def squares_gen(nums):
    for n in nums:
        yield n * n
```

Everything from Lesson 46 applies: lazy, one value at a time, single-use, tiny memory.

| Brackets | You get |
|----------|---------|
| `[ ... ]` | a **list** (everything computed immediately) |
| `( ... )` | a **generator** (computed on demand) |
| `{ ... }` | a set or dict comprehension (computed immediately) |

There is no "tuple comprehension". `(x for x in ...)` is a generator, not a tuple. To get a tuple, write `tuple(x for x in ...)`.

---

## 2. Dropping the extra parentheses in a function call

When a generator expression is the **only** argument to a function, the call's own parentheses are enough:

```python
total = sum(n * n for n in nums)           # same as sum((n * n for n in nums))
biggest = max((n for n in nums), default=0)
text = "".join(str(i) for i in range(5))   # 01234
print(sorted(x for x in [3, 1, 2]))        # [1, 2, 3]
```

But if there is a second argument, the generator expression must have its own parentheses:

```python
sum(x for x in range(3), 10)
# SyntaxError: Generator expression must be parenthesized

print(sum((x for x in range(3)), 10))      # 13   ✓
```

---

## 3. Great partners: `sum`, `any`, `all`, `max`, `min`, `next`

Because those functions consume values one at a time, they don't need the whole list:

```python
print(sum(1 for _ in range(10)))                         # 10   counting
print(max(["a", "bbb", "cc"], key=len))                  # bbb
print(next((x for x in [1, 2, 3] if x > 1), None))       # 2    first match
print(next((x for x in [1] if x > 5), None))             # None no match → default
```

`next(generator_expression, default)` is the neat idiom for "find the first item that matches, or a default".

### `any` and `all` stop early (short-circuit)

```python
def noisy(x):
    print("check", x)
    return x > 1

print(any(noisy(x) for x in [1, 2, 3]))
```

```text
check 1
check 2
True
```

It stopped after finding the first match, so `3` was never checked. With a **list** comprehension, everything runs first:

```python
print(any([noisy(x) for x in [1, 2, 3]]))
```

```text
check 1
check 2
check 3
True
```

This is the strongest practical reason to prefer a generator expression for `any`/`all`: it avoids both the memory and the wasted work.

---

## 4. A generator expression can only be used once

```python
g = (x for x in range(3))
print(list(g))        # [0, 1, 2]
print(list(g))        # []
print(sum(g))         # 0
```

Don't store one and expect to loop twice. If you need to reuse the data, use a list (or recreate the generator).

---

## 5. What you cannot do with one

It has no length, no indexing, no slicing:

```python
g = (x for x in range(3))

len(g)
# TypeError: object of type 'generator' has no len()

g[0]
# TypeError: 'generator' object is not subscriptable
```

If you need those, build a list. If you need a slice, use `itertools.islice`.

---

## 6. ⚠️ Subtle: which parts are evaluated immediately

This is the edge case that surprises experienced developers.

> In a generator expression, the **outermost iterable is evaluated immediately**, at creation. **Everything else** (the expression and any `if` conditions or inner loops) is evaluated **lazily**, when values are requested.

Evidence 1. The outermost iterable (`undefined_name`) is looked up right away:

```python
def f():
    return (y for y in undefined_name)

f()
# NameError: name 'undefined_name' is not defined      ← raised at creation
```

Evidence 2. A name used only in the expression part is looked up lazily:

```python
def f3():
    return (undefined_name3 for y in [1])

g3 = f3()
print("created ok")              # works; nothing evaluated yet
next(g3)
# NameError: name 'undefined_name3' is not defined     ← raised on first use
```

Why design it this way? So that an error in the thing you're looping over shows up where you create the generator, not later in some far-away consumer.

### The consequences for changing variables

**Rebinding the outer iterable's name afterwards has no effect** (the iterable object was captured at creation):

```python
data = [1, 2, 3]
g = (x for x in data)
data = [10, 20]               # rebinds the name; g holds the OLD list
print(list(g))                # [1, 2, 3]
```

**Mutating the same list afterwards does show up** (it's the same object, and iteration happens later):

```python
xs = [1, 2, 3]
g = (x for x in xs)
xs.append(4)
print(list(g))                # [1, 2, 3, 4]
```

**A variable used in the expression part is read lazily, at the time each value is produced:**

```python
n = 2
g = (x * n for x in range(3))
n = 10                        # changed before the generator ran
print(list(g))                # [0, 10, 20]   ← uses n = 10, not 2
```

This is the same "closures capture variables, not snapshots" behaviour from Lesson 5. If you need the value frozen, pass it in or compute eagerly.

---

## 7. Generator expression, list comprehension, or generator function?

| Situation | Best choice |
|-----------|-------------|
| Result is consumed once, by `sum`/`any`/`max`/`join`/a `for` loop | Generator expression |
| You need the whole list (length, indexing, reuse, sorting in place) | List comprehension |
| Logic is multi-step, needs state, `try`, or several `yield`s | Generator function |
| You need a set or dict | Set/dict comprehension |

A note on `"".join(...)`: `str.join` needs to know all items before it can allocate the result, so it internally turns your iterable into a list first. Using a generator expression there doesn't save memory, though it is still fine and common style.

And a readability rule that never changes: if a generator expression needs a long line, nested loops and several conditions, write a named generator function instead.

---

## 8. Nesting and conditions

```python
pairs = ((x, y) for x in range(2) for y in "ab")
print(list(pairs))
# [(0, 'a'), (0, 'b'), (1, 'a'), (1, 'b')]

evens = (n for n in range(10) if n % 2 == 0)
print(list(evens))
# [0, 2, 4, 6, 8]
```

The order of the `for` clauses reads like nested loops written top to bottom.

---

## ✅ Takeaways

- `(expr for x in iterable)` is a lazy, single-use generator; `[ ... ]` builds a list immediately.
- There is no tuple comprehension.
- As the sole argument to a call, the extra parentheses can be dropped. With other arguments, keep them.
- Combine with `sum`, `max`, `any`, `all`, `next(..., default)` for tidy, efficient code. `any`/`all` short-circuit.
- It has no `len`, no indexing, and it can be consumed only once.
- The outermost iterable is evaluated **immediately**; the rest is evaluated **lazily**, so later changes to variables in the expression part do show up.
- If it gets complicated, use a named generator function.

---

## 🎯 Checkpoint 49

**Q1**

```python
g = (x * x for x in range(3))
print(list(g))
print(list(g))
```

**Q2**

```python
def noisy(x):
    print("check", x)
    return x > 1

print(any(noisy(x) for x in [1, 2, 3]))
```

**Q3**

```python
n = 2
g = (x * n for x in range(3))
n = 10
print(list(g))
```

**Q4**

```python
data = [1, 2, 3]
g = (x for x in data)
data = [10, 20]
print(list(g))
```

**Q5**

```python
xs = [1, 2, 3]
g = (x for x in xs)
xs.append(4)
print(list(g))
```

**Q6**

```python
print(next((x for x in [1, 2, 3] if x > 1), None))
print(next((x for x in [1] if x > 5), None))
```

**Q7**

```python
g = (x for x in range(3))
len(g)
```

**Q8 — explain in words:** Why is `any(noisy(x) for x in items)` better than `any([noisy(x) for x in items])` when `noisy` is slow?

**Q9 — explain in words:** What is "the outermost iterable is evaluated immediately" and why does it matter?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[0, 1, 4]
[]
```

**Q2**

```text
check 1
check 2
True
```

**Q3**

```text
[0, 10, 20]
```

The `n` in the expression part is looked up lazily, when each value is produced.

**Q4**

```text
[1, 2, 3]
```

The original list object was captured at creation; rebinding the name `data` later doesn't affect it.

**Q5**

```text
[1, 2, 3, 4]
```

**Q6**

```text
2
None
```

**Q7**

```text
TypeError: object of type 'generator' has no len()
```

**Q8**

The generator expression lets `any` stop at the first true result, so `noisy` isn't called for the remaining items. The list comprehension runs `noisy` on every item first and only then hands the list to `any`.

**Q9**

At the moment the generator expression is created, the iterable in the first `for` clause is evaluated once (so a bad name there fails immediately, and rebinding the name afterwards has no effect). The rest of the expression is only evaluated as values are requested. It matters because bugs and changes can appear at different times than you expect.

</details>

---

**Next: context managers.** Generators gave us "pause and resume". Context managers use a related idea: *do something, run your code, then always clean up*.

---

# Lesson 50 — Context Managers

Think about opening a file. You must close it afterwards. Same with a database connection, a network socket, a lock, a temporary folder: you **acquire** something, **use** it, and **must release** it, even if the code in the middle crashes.

Forgetting to release causes real damage: files stay locked, connections leak until a server runs out of them, locks are never freed and the program hangs.

A **context manager** is Python's tool for guaranteeing "set up, use, clean up", with the clean-up written once and the guarantee enforced by the language.

---

## 1. The problem, in code

The naive way:

```python
f = open("data.txt", "w")
f.write("hello")
f.close()
```

Looks fine, but what if something fails between `open` and `close`?

```python
f = open("data.txt", "w")
f.write(compute_something())      # raises an exception here
f.close()                         # never runs: the file stays open
```

The classic fix is `try / finally` (Lesson 54 covers it fully; for now, `finally` means *"run this no matter what"*):

```python
f = open("data.txt", "w")
try:
    f.write(compute_something())
finally:
    f.close()                     # always runs, error or not
```

Correct, but tedious. You must remember to write this every single time, and the setup and clean-up are separated by the whole body.

---

## 2. The solution: the `with` statement

```python
with open("data.txt", "w") as f:
    f.write("hello")
```

When the indented block finishes, **by any route** (normal end, exception, `return`, `break`), the file is closed.

Verify:

```python
with open("tmp_demo.txt", "w") as f:
    f.write("hello\n")

print(f.closed)           # True   closed automatically

with open("tmp_demo.txt") as f:
    data = f.read()
print(repr(data), f.closed)    # 'hello\n' True

f.read()
# ValueError: I/O operation on closed file.
```

Notice the variable `f` still exists after the block, but the file it refers to is closed.

An object that works with `with` is called a **context manager**. The object `open(...)` returns is one.

---

## 3. Context managers you already meet in the standard library

| Context manager | What it guarantees |
|-----------------|--------------------|
| `open(path)` | The file is closed |
| `threading.Lock()` | The lock is released |
| `tempfile.TemporaryDirectory()` | The folder is deleted |
| `decimal.localcontext()` | Decimal precision settings are restored |
| `contextlib.suppress(Err)` | A given exception is silently ignored |
| `contextlib.redirect_stdout(f)` | `print` output goes to `f`, then is restored |
| `sqlite3` connections, `zipfile.ZipFile`, `subprocess.Popen`, network sessions | Commit/rollback, close, wait, disconnect |

A few of these in action:

```python
import threading, decimal, tempfile, os

lock = threading.Lock()
with lock:
    print(lock.locked())       # True   inside
print(lock.locked())           # False  released

with decimal.localcontext() as ctx:
    ctx.prec = 3
    print(decimal.Decimal(1) / decimal.Decimal(3))      # 0.333
print(decimal.Decimal(1) / decimal.Decimal(3))          # 0.3333333333333333333333333333

with tempfile.TemporaryDirectory() as d:
    print(os.path.isdir(d))    # True
print(os.path.isdir(d))        # False
```

The pattern is always the same: **change something temporarily, and have it undone automatically**.

---

## 4. Writing your own the easy way: `@contextmanager`

You will learn the class-based way in Lesson 52. The easiest way to create one is a **generator function** (Lessons 46–47) plus a decorator (Lesson 43). It beautifully ties together three earlier topics.

```python
import contextlib

@contextlib.contextmanager
def managed():
    print("setup")
    try:
        yield "resource"          # the block runs HERE
    finally:
        print("teardown")


with managed() as r:
    print("using", r)
```

Output:

```text
setup
using resource
teardown
```

The recipe:

1. Write a generator function with **exactly one `yield`**.
2. Everything **before** the `yield` is the setup.
3. The value yielded is what goes after `as`.
4. The body of the `with` block runs **while the generator is paused** at the `yield`.
5. Everything **after** the `yield` is the clean-up.

```text
with managed() as r:   ─►  run setup code, reach yield "resource"   (generator paused)
    ...body...         ─►  body runs now, r == "resource"
(end of block)         ─►  generator resumed, teardown code runs
```

### ⚠️ Always wrap the `yield` in `try / finally`

If the body raises an exception, `contextmanager` throws it into the generator *at the `yield`* (this is `throw()` from Lesson 47). Without `finally`, the clean-up code is skipped:

```python
@contextlib.contextmanager
def no_finally():
    print("setup")
    yield
    print("teardown")           # skipped if the body raised!

with no_finally():
    raise ValueError("x")
```

```text
setup
ValueError: x
```

The teardown never printed. With the `try / finally` version, the same error prints `setup`, `teardown`, and then the error.

### Swallowing an error on purpose

If the generator catches the exception and does not re-raise it, the `with` block ends quietly:

```python
@contextlib.contextmanager
def swallow():
    try:
        yield
    except ValueError as e:
        print("swallowed", e)

with swallow():
    raise ValueError("v")

print("after swallow")
```

```text
swallowed v
after swallow
```

### The one-yield rule

```python
@contextlib.contextmanager
def two_yields():
    yield 1
    yield 2

with two_yields():
    pass
# RuntimeError: generator didn't stop
```

and the opposite mistake, a generator that never reaches a `yield`:

```python
@contextlib.contextmanager
def no_yield():
    print("hi")
    if False:
        yield

with no_yield():
    pass
# RuntimeError: generator didn't yield
```

---

## 5. Useful tools from `contextlib`

### `suppress`: ignore a specific error

```python
import contextlib, os

with contextlib.suppress(FileNotFoundError):
    os.remove("does_not_exist.txt")

print("ok")           # no error, no try/except needed
```

Use it only when ignoring that error is genuinely correct.

### `redirect_stdout`: capture printed output

```python
import io

buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    print("captured")

print(repr(buf.getvalue()))        # 'captured\n'
```

### `closing`: for objects with `.close()` but no `with` support

```python
class Res:
    def close(self):
        print("closed")

with contextlib.closing(Res()) as r:
    print("using")
# using
# closed
```

### `nullcontext`: a do-nothing placeholder

Handy when a `with` is sometimes needed and sometimes not:

```python
with contextlib.nullcontext("x") as v:
    print(v)             # x
```

### `ExitStack`: a dynamic number of context managers

If you do not know in advance how many things to open, `ExitStack` collects them and closes all of them in reverse order:

```python
with contextlib.ExitStack() as stack:
    files = [stack.enter_context(open("tmp_demo.txt")) for _ in range(2)]
    print([f.closed for f in files])       # [False, False]

print([f.closed for f in files])           # [True, True]
```

It can also register plain clean-up functions with `callback`, which run last-in first-out:

```python
with contextlib.ExitStack() as st:
    st.callback(print, "callback 1")
    st.callback(print, "callback 2")
    print("body")
```

```text
body
callback 2
callback 1
```

---

## 6. A context manager object can also be used as a decorator

A manager built with `@contextmanager` can wrap a whole function:

```python
@contextlib.contextmanager
def tag(name):
    print(f"<{name}>")
    yield
    print(f"</{name}>")


@tag("p")
def speak():
    print("text")

speak()
speak()
```

```text
<p>
text
</p>
<p>
text
</p>
```

Each call of `speak` re-runs the setup and teardown.

---

## 7. Single-use: don't reuse a generator-based manager

The object that `managed()` returns is built on a generator (Lesson 46), and generators are single-use. Entering the same object a second time fails:

```python
cm = managed()
with cm:
    pass
with cm:          # ❌ fails — the generator is already used up
    pass
```

Always create a fresh one (`with managed():`) each time. (The exact error message depends on the Python version; the rule doesn't.)

---

## 8. Where you'll use them in real work

| Domain | Typical use |
|--------|-------------|
| Files & IO | `open`, temporary files and folders |
| Databases | Transactions: commit on success, rollback on error |
| Concurrency | Locks, semaphores |
| Timing & tracing | A `with timer():` that logs how long the block took |
| Testing | Temporarily patch a setting or environment variable and restore it |
| Network / SAP | Open an RFC connection, call functions, always close it |
| Agents | Start a tool session or sandbox, always tear it down |

An SAP-flavoured example, using the generator form:

```python
@contextlib.contextmanager
def sap_connection(params):
    conn = connect(**params)           # hypothetical: open the RFC connection
    try:
        yield conn
    finally:
        conn.close()                   # always released, even if a call fails


with sap_connection(params) as conn:
    result = conn.call("STFC_CONNECTION", REQUTEXT="hello")
```

---

## ✅ Takeaways

- A context manager guarantees **setup → use → clean-up**, with the clean-up running no matter how the block ends.
- Use `with` for anything you must release: files, locks, connections, temporary state.
- The easiest way to write one is `@contextlib.contextmanager` on a generator with **one `yield`**: code before = setup, yielded value = `as` target, code after = clean-up.
- Wrap the `yield` in `try / finally` so clean-up runs even when the body raises.
- `contextlib` offers `suppress`, `redirect_stdout`, `closing`, `nullcontext` and `ExitStack`.
- A manager made from a generator is single-use. Create a new one each time.

---

## 🎯 Checkpoint 50

**Q1**

```python
import contextlib

@contextlib.contextmanager
def managed():
    print("setup")
    try:
        yield "resource"
    finally:
        print("teardown")

with managed() as r:
    print("using", r)
print("done")
```

**Q2**

```python
with managed() as r:
    raise KeyError("k")
```

**Q3**

```python
@contextlib.contextmanager
def no_finally():
    print("setup")
    yield
    print("teardown")

with no_finally():
    raise ValueError("x")
```

**Q4**

```python
import contextlib, os

with contextlib.suppress(FileNotFoundError):
    os.remove("does_not_exist.txt")
print("continued")
```

**Q5**

```python
with open("tmp_demo.txt", "w") as f:
    f.write("hi")

print(f.closed)
```

**Q6 — explain in words:** In a `@contextmanager` generator, where does the body of the `with` block run, relative to the `yield`?

**Q7 — explain in words:** Why does the `try / finally` around the `yield` matter?

**Q8 — design:** You need to temporarily change the current working directory, run some code, and then restore it. Sketch it as a `@contextmanager` function.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
setup
using resource
teardown
done
```

**Q2**

```text
setup
teardown
KeyError: 'k'
```

The `finally` clean-up ran, then the exception continued out.

**Q3**

```text
setup
ValueError: x
```

The `teardown` line is skipped because there's no `finally`.

**Q4**

```text
continued
```

**Q5**

```text
True
```

**Q6**

While the generator is paused at the `yield`. Code before the `yield` has already run (setup), and code after it runs when the block ends (clean-up).

**Q7**

If the body raises, the exception is thrown into the generator at the `yield`. Without `finally`, the clean-up lines after the `yield` are skipped. `finally` makes clean-up unconditional.

**Q8**

```python
import contextlib, os

@contextlib.contextmanager
def working_dir(path):
    old = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)
```

</details>

---

**Next: the `with` statement itself.** We've been using `with` without looking closely. Let's see exactly what Python does with it.

---

# Lesson 51 — `with`

In Lesson 50 we focused on *why* context managers exist. Now the **statement**: its syntax, exactly what it does step by step, and the less obvious behaviours.

---

## 1. The shape of a `with` statement

```python
with EXPRESSION as NAME:
    BLOCK
```

- `EXPRESSION` must produce a context manager.
- `as NAME` is optional. It binds a name to a value that the manager hands out.
- `BLOCK` is the code that runs "inside" the context.

---

## 2. What Python really does

This is the part worth understanding precisely. Here is a simplified but faithful translation of a `with` statement:

```python
manager = EXPRESSION                       # 1. evaluate the expression
value = type(manager).__enter__(manager)   # 2. call __enter__
try:
    NAME = value                           # 3. bind "as" name (if any)
    BLOCK                                  # 4. run the body
except BaseException:                      # 5. body raised an error?
    if not type(manager).__exit__(manager, *error_info):
        raise                              #    __exit__ didn't swallow it: re-raise
else:
    type(manager).__exit__(manager, None, None, None)   # 6. normal finish
```

(The real mechanism is slightly more refined, but this captures it.)

Read the order:

```text
1. Evaluate the expression  → get the manager object
2. Call manager.__enter__() → setup happens here
3. Bind its return value to the "as" name
4. Run the block
5. Call manager.__exit__(...) → clean-up happens here, ALWAYS
```

Which methods exist: `__enter__` and `__exit__` (Lesson 52 writes them). Python looks them up **on the type**, not the instance (the same rule as all dunder methods, Phase 2 Lesson 30).

---

## 3. ⚠️ `as` binds what `__enter__` **returns**, not the manager

This surprises people:

```python
class A:
    def __enter__(self):
        return "something else"
    def __exit__(self, *args):
        pass

with A() as x:
    print(x)          # something else
```

`x` is not the `A()` object. It is whatever `__enter__` returned. For files, `__enter__` returns the file itself (`self`), which is why `with open(...) as f` gives you the file. For other managers it may return a different object: a connection, a cursor, a path, or nothing at all (`None`).

If you don't need the value, leave off `as`:

```python
with lock:
    ...
```

---

## 4. The name stays alive after the block

`with` does **not** create a new scope (Phase 1, Lesson 4: only functions, classes and modules do).

```python
with A() as x:
    pass

print(x)              # something else    still there
```

That is why `f` still existed after the `with open(...)` block in Lesson 50. What was cleaned up is the *resource*, not the *name*.

---

## 5. Multiple managers in one statement

Separate them with commas:

```python
class Noisy:
    def __init__(self, n):
        self.n = n
        print("create", n)
    def __enter__(self):
        print("enter", self.n)
        return self
    def __exit__(self, *args):
        print("exit", self.n)
        return False


with Noisy(1) as a, Noisy(2) as b:
    print("body")
```

```text
create 1
enter 1
create 2
enter 2
body
exit 2
exit 1
```

Study the order. Entering goes left to right; exiting goes **in reverse** (last in, first out). That is exactly like two nested `with` statements:

```python
with Noisy(1) as a:
    with Noisy(2) as b:
        print("body")
```

Reverse-order exit is deliberate: the second item may depend on the first, so it must be released first.

### Parenthesised form (Python 3.10+)

For long lines, wrap the items in parentheses:

```python
with (
    Noisy(3) as a,
    Noisy(4) as b,
):
    print("body2")
```

Same behaviour; much more readable than a backslash continuation.

---

## 6. How the block can end, and `__exit__` still runs

| How the block ends | Is `__exit__` called? |
|--------------------|-----------------------|
| Runs to the end normally | Yes (with `None, None, None`) |
| An exception is raised | Yes (with the exception details) |
| `return` inside the block | Yes |
| `break` / `continue` inside the block | Yes |

```python
def ret():
    with Noisy(5):
        return "r"

print(ret())
```

```text
create 5
enter 5
exit 5
r
```

`exit 5` printed **before** the function returned its value. And:

```python
for i in range(2):
    with Noisy(6):
        break
# create 6
# enter 6
# exit 6
```

---

## 7. Exceptions inside the block

```python
class Timer:
    def __enter__(self):
        print("enter")
        return self
    def __exit__(self, exc_type, exc, tb):
        print("exit", exc_type)
        return False

with Timer():
    raise ValueError("bad")
```

```text
enter
exit <class 'ValueError'>
ValueError: bad
```

`__exit__` was told about the error (`exc_type` is `ValueError`). Because it returned `False`, the exception **continued** after the clean-up. If `__exit__` returns a true value, the exception is **swallowed** and the program carries on after the `with` block (Lesson 52, section 3):

```python
class Suppress:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc, tb):
        print("suppressing", exc_type.__name__ if exc_type else None, exc)
        return True

with Suppress():
    1 / 0

print("continued")
```

```text
suppressing ZeroDivisionError division by zero
continued
```

---

## 8. What if `__exit__` itself fails?

```python
class BadExit:
    def __enter__(self):
        return self
    def __exit__(self, *args):
        raise RuntimeError("exit failed")

try:
    with BadExit():
        raise ValueError("original")
except Exception as e:
    print(type(e).__name__, e)
    print("context:", repr(e.__context__))
```

```text
RuntimeError exit failed
context: ValueError('original')
```

The new error replaces the original, but Python links them: the original is available as `__context__` (chaining, Lesson 56). The lesson: keep `__exit__` simple and robust, because errors in clean-up can mask the real problem.

---

## 9. Errors when something isn't a context manager

```python
with 5:
    pass
# TypeError: 'int' object does not support the context manager protocol
```

```python
class OnlyEnter:
    def __enter__(self):
        return self

with OnlyEnter():
    pass
# TypeError: 'OnlyEnter' object does not support the context manager protocol (missed __exit__ method)
```

An object needs **both** methods.

---

## 10. One `with` per resource, kept as short as possible

A good habit: keep the `with` block as small as the resource's useful life.

```python
# ✅ the file is open only while reading
with open("data.txt") as f:
    text = f.read()
process(text)          # works on a string; file already closed
```

Long-running work inside a `with` keeps the resource (a file, a lock!) held for longer than necessary.

---

## 11. `async with` (a preview)

There is an asynchronous version, `async with`, with `__aenter__` and `__aexit__`, used in asynchronous programs. The structure is identical; we meet it when we study asynchronous Python.

---

## ✅ Takeaways

- `with EXPR as NAME:` evaluates `EXPR`, calls `__enter__`, binds the **return value of `__enter__`** to `NAME`, runs the block, then always calls `__exit__`.
- `as NAME` is optional, and `NAME` may not be the manager itself.
- `with` does not create a scope: the name lives on after the block.
- Multiple managers enter left-to-right and exit in reverse. The parenthesised form (3.10+) keeps them tidy.
- `__exit__` runs after normal completion, after an exception, and after `return`, `break` and `continue`.
- If `__exit__` returns a true value, the exception is suppressed; otherwise it continues.
- An error inside `__exit__` replaces the original but keeps it as `__context__`.
- Both `__enter__` and `__exit__` must exist.

---

## 🎯 Checkpoint 51

**Q1**

```python
class Noisy:
    def __init__(self, n):
        self.n = n
    def __enter__(self):
        print("enter", self.n)
        return self
    def __exit__(self, *args):
        print("exit", self.n)
        return False

with Noisy(1), Noisy(2):
    print("body")
```

**Q2**

```python
class A:
    def __enter__(self):
        return "value"
    def __exit__(self, *args):
        pass

with A() as x:
    pass
print(x)
```

**Q3**

```python
def f():
    with Noisy(5):
        return "result"

print(f())
```

**Q4**

```python
class Suppress:
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return True

with Suppress():
    1 / 0
print("after")
```

**Q5**

```python
with 5:
    pass
```

**Q6 — explain in words:** In `with open("a.txt") as f:`, what is `f`: the return value of `open`, or of `__enter__`? Why does it not matter for files?

**Q7 — explain in words:** Why do multiple managers exit in reverse order?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
enter 1
enter 2
body
exit 2
exit 1
```

**Q2**

```text
value
```

**Q3**

```text
enter 5
exit 5
result
```

**Q4**

```text
after
```

The `ZeroDivisionError` was suppressed because `__exit__` returned `True`.

**Q5**

```text
TypeError: 'int' object does not support the context manager protocol
```

**Q6**

`f` is whatever `__enter__` returned. For files, `__enter__` returns the file object itself, so it happens to be the same object `open` returned, which is why it doesn't matter.

**Q7**

Later managers may depend on earlier ones (a cursor depends on its connection), so they must be released first. Reverse order is the same as nested `with` statements unwinding.

</details>

---

**Next: `__enter__` and `__exit__`.** Time to write the protocol ourselves.

---

# Lesson 52 — `__enter__` and `__exit__`

In Lesson 50 we wrote context managers using a generator. Here we write them as classes, by implementing the two dunder methods (Phase 2, Lesson 30). This gives you full control, and shows what `@contextmanager` was doing for us.

---

## 1. The protocol

```python
class MyManager:
    def __enter__(self):
        # setup
        return something            # what "as NAME" receives

    def __exit__(self, exc_type, exc_value, traceback):
        # clean-up
        return False                # or True to suppress an exception
```

### What `__enter__` does

- Runs the setup.
- Its **return value** is what `as` receives. Return `self` if the object itself is the useful thing. Return something else (like a connection) if that's what the block needs.

### What `__exit__` receives

Three arguments describing the exception that ended the block (all `None` if there wasn't one):

| Parameter | Meaning | When no error |
|-----------|---------|---------------|
| `exc_type` | The exception **class** | `None` |
| `exc_value` | The exception **instance** | `None` |
| `traceback` | The traceback object | `None` |

Seeing it:

```python
class Show:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_value, tb):
        print(exc_type, repr(exc_value), type(tb).__name__)
        return False


with Show():
    pass
# None None NoneType

try:
    with Show():
        raise ValueError("boom")
except ValueError:
    pass
# <class 'ValueError'> ValueError('boom') traceback
```

---

## 2. A first useful example: a timer

```python
import time

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, tb):
        self.elapsed = time.perf_counter() - self.start
        print(f"took {self.elapsed:.3f}s")
        return False


with Timer() as t:
    time.sleep(0.1)

print(t.elapsed > 0.09)       # True
```

`__enter__` returns `self`, so after `with ... as t`, you can read `t.elapsed`. It's measured and printed even if the block crashed.

---

## 3. The return value of `__exit__`: suppress or propagate

This is the single most important design decision in `__exit__`:

| `__exit__` returns | Effect |
|--------------------|--------|
| `False`, `None` (nothing) | If there was an exception it **propagates** after clean-up. *This is the normal case.* |
| `True` (any truthy value) | If there was an exception it is **swallowed**; execution continues after the `with`. |

Even `1` counts as true, so any truthy value suppresses.

```python
class Trut:
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return 1

with Trut():
    raise ValueError

print("1 suppresses too")
```

### ⚠️ The accidental-suppression bug

```python
class Oops:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc, tb):
        self.cleanup()
        return self.cleanup_ok()     # ❌ returns True by accident → hides every error
```

Be careful what `__exit__` returns. Silently hiding errors is one of the nastiest bugs to track down. Default to returning nothing (`None`), and suppress only deliberately, and only for the specific exception types you mean:

```python
class IgnoreMissing:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc, tb):
        return exc_type is not None and issubclass(exc_type, FileNotFoundError)
```

This suppresses `FileNotFoundError` (and its subclasses) and nothing else. (This is essentially `contextlib.suppress`.)

Notice the `exc_type is not None and` guard: when there's no error, `exc_type` is `None`, and `issubclass(None, ...)` would raise.

---

## 4. Never re-raise the exception you were given

If you want the exception to continue, just return a false value. Do **not** write `raise exc_value`. Python re-raises it for you, and re-raising manually would muddle the traceback. Raise only a *different* exception when you want to replace it (and consider chaining, Lesson 56).

---

## 5. Example: a transaction

Commit on success, roll back on failure. The `exc_type` argument lets the manager decide:

```python
class Transaction:
    def __init__(self, db):
        self.db = db

    def __enter__(self):
        self.db.append("BEGIN")
        return self

    def __exit__(self, exc_type, exc_value, tb):
        if exc_type is None:
            self.db.append("COMMIT")
        else:
            self.db.append("ROLLBACK")
        return False                   # let the error continue


db = []

with Transaction(db):
    db.append("INSERT")

try:
    with Transaction(db):
        raise RuntimeError
except RuntimeError:
    pass

print(db)
# ['BEGIN', 'INSERT', 'COMMIT', 'BEGIN', 'ROLLBACK']
```

This is how database libraries make `with connection:` commit or roll back automatically.

---

## 6. Example: a managed file with extra behaviour

```python
class ManagedFile:
    def __init__(self, path, mode="r"):
        self.path = path
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.path, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_value, tb):
        if self.file:
            self.file.close()
        return False
```

Use it like `with ManagedFile("a.txt", "w") as f:`. The pattern (open in `__enter__`, close in `__exit__`) is the template for everything: connections, sessions, sockets.

Where should the resource be created, `__init__` or `__enter__`? Prefer `__enter__` for anything that must be released: it makes sure that acquiring and releasing are paired. If you open it in `__init__`, a manager that is created but never entered would leak.

---

## 7. Reusable and re-entrant managers

Can the same manager object be used in more than one `with`?

- **Reusable** (can be entered again after it exits): fine if `__enter__` fully sets state up each time.
- **Re-entrant** (can be entered again while already inside): needs care, because nested uses share state.

```python
class Once:
    def __init__(self):
        self.depth = 0
    def __enter__(self):
        self.depth += 1
        print("depth", self.depth)
        return self
    def __exit__(self, *args):
        self.depth -= 1


o = Once()
with o:
    with o:
        pass
# depth 1
# depth 2
```

A counter like `depth` lets one object be safely nested. Many standard-library managers (such as `threading.RLock`) document whether they allow this. Generator-based managers (Lesson 50) are single-use.

---

## 8. Class form versus generator form

The same Transaction logic, as a generator-based manager:

```python
import contextlib

@contextlib.contextmanager
def transaction(db):
    db.append("BEGIN")
    try:
        yield
    except BaseException:
        db.append("ROLLBACK")
        raise
    else:
        db.append("COMMIT")
```

| | Class (`__enter__`/`__exit__`) | `@contextmanager` generator |
|---|---|---|
| Code size | Longer | Shorter |
| State | Attributes on `self` | Local variables |
| Reusable / re-entrant | Can be designed to be | Single-use |
| Suppress an error | Return `True` | Catch it and don't re-raise |
| Best for | Objects with other methods and state, libraries | Quick, simple set-up/tear-down |

Choose the generator form for small jobs, and the class form when the manager is also a real object with other methods.

---

## 9. `AbstractContextManager`

`contextlib.AbstractContextManager` is a ready-made base class. It supplies `__enter__` (returning `self`) and asks you to write `__exit__`:

```python
import contextlib

class CM(contextlib.AbstractContextManager):
    def __exit__(self, *args):
        print("bye")


with CM() as c:
    print(type(c).__name__)
# CM
# bye
```

It's also an ABC (Phase 2, Lesson 40) that recognises any class with both methods as a context manager (structural check).

---

## 10. Checklist for writing a good `__exit__`

1. Does it clean up **whether or not** there was an error?
2. Does it return `None`/`False` unless suppressing is intended?
3. If suppressing, does it check `exc_type` precisely (and not `None`)?
4. Is it robust? An exception inside `__exit__` hides the original problem.
5. Does it avoid doing long-running work?

---

## ✅ Takeaways

- A context manager is any object with `__enter__` and `__exit__`.
- `__enter__` does setup and returns what `as` should receive (often `self`).
- `__exit__(exc_type, exc_value, traceback)` receives the error details, or three `None`s if there was none.
- Return a **truthy** value from `__exit__` to suppress the exception; otherwise it propagates. Default to returning nothing.
- Don't raise the given exception yourself. Just return false and let Python continue it.
- Acquire resources in `__enter__`, not `__init__`.
- Use the class form for richer objects and the generator form for quick helpers.

---

## 🎯 Checkpoint 52

**Q1**

```python
class Show:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_value, tb):
        print(exc_type, repr(exc_value))
        return False

with Show():
    print("no error")
```

**Q2**

```python
try:
    with Show():
        raise ValueError("boom")
except ValueError:
    print("caught outside")
```

**Q3**

```python
class Transaction:
    def __init__(self, db):
        self.db = db
    def __enter__(self):
        self.db.append("BEGIN")
        return self
    def __exit__(self, exc_type, exc_value, tb):
        self.db.append("COMMIT" if exc_type is None else "ROLLBACK")
        return False

db = []
with Transaction(db):
    db.append("INSERT")
try:
    with Transaction(db):
        raise RuntimeError
except RuntimeError:
    pass
print(db)
```

**Q4**

```python
class Trut:
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return 1

with Trut():
    raise ValueError
print("continued")
```

**Q5 — write it:** Write a context manager class `Indent` that, on entering, prints `"{"` and on leaving prints `"}"`, even when the block raises an error, without hiding the error.

**Q6 — explain in words:** Why is it dangerous for `__exit__` to return a truthy value by accident?

**Q7 — explain in words:** Why should a resource be acquired in `__enter__` rather than `__init__`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
no error
None None
```

The block prints first; then `__exit__` runs with all-`None` arguments.

**Q2**

```text
<class 'ValueError'> ValueError('boom')
caught outside
```

**Q3**

```text
['BEGIN', 'INSERT', 'COMMIT', 'BEGIN', 'ROLLBACK']
```

**Q4**

```text
continued
```

**Q5**

```python
class Indent:
    def __enter__(self):
        print("{")
        return self
    def __exit__(self, exc_type, exc_value, tb):
        print("}")
        return False
```

**Q6**

A truthy return value suppresses any exception from the block, so real errors vanish silently and the program carries on in a bad state, which is very hard to debug.

**Q7**

`__init__` runs whenever the object is created, even if it is never used in a `with`, so the resource could be acquired and never released. `__enter__` runs only when the `with` begins, and the matching `__exit__` is guaranteed to follow.

</details>

---

**Next: the exception hierarchy.** We've mentioned exceptions throughout. Now we study them properly, starting with how they are organised.

---

# Lesson 53 — The Exception Hierarchy

When something goes wrong, Python doesn't return an error code. It raises an **exception**, an object that interrupts normal flow and travels up the call stack until somebody handles it, or the program stops with a traceback.

Phase 2 taught you classes and inheritance. That is exactly what you need here, because **exceptions are classes, arranged in an inheritance tree**. Understanding that tree tells you what `except` will and won't catch.

---

## 1. Reading a traceback

```python
def divide(a, b):
    return a / b

def calculate():
    return divide(10, 0)

calculate()
```

Python prints:

```text
Traceback (most recent call last):
  File "demo.py", line 7, in <module>
    calculate()
  File "demo.py", line 5, in calculate
    return divide(10, 0)
  File "demo.py", line 2, in divide
    return a / b
ZeroDivisionError: division by zero
```

How to read it:

1. Read from the **bottom up**. The last line is the exception type and message: `ZeroDivisionError: division by zero`.
2. The lines above are the **call stack**, oldest at the top, the point of failure at the bottom.
3. Each pair shows the file, line number, function name, and the line of code.

The error happened in `divide`, which was called by `calculate`, which was called from the top level.

---

## 2. The family tree

Every exception inherits from `BaseException`. Almost everything you will ever catch inherits from its child `Exception`. A simplified map of the parts you will meet most:

```text
BaseException
 ├── SystemExit                 raised by sys.exit()
 ├── KeyboardInterrupt          user pressed Ctrl+C
 ├── GeneratorExit              a generator is being closed
 └── Exception                  ◄── "ordinary" errors: catch THIS family
      ├── ArithmeticError
      │    ├── ZeroDivisionError
      │    ├── OverflowError
      │    └── FloatingPointError
      ├── AssertionError
      ├── AttributeError
      ├── EOFError
      ├── ImportError
      │    └── ModuleNotFoundError
      ├── LookupError
      │    ├── IndexError
      │    └── KeyError
      ├── NameError
      │    └── UnboundLocalError
      ├── OSError                  (aliases: IOError, EnvironmentError)
      │    ├── FileNotFoundError
      │    ├── FileExistsError
      │    ├── PermissionError
      │    ├── IsADirectoryError
      │    ├── TimeoutError
      │    └── ConnectionError (BrokenPipeError, ConnectionResetError, ...)
      ├── RuntimeError
      │    ├── NotImplementedError
      │    └── RecursionError
      ├── StopIteration
      ├── SyntaxError
      ├── TypeError
      └── ValueError
           └── UnicodeError
                └── UnicodeDecodeError / UnicodeEncodeError
```

You can verify any branch yourself, since each class records its ancestors:

```python
print(KeyError.__mro__)
# (<class 'KeyError'>, <class 'LookupError'>, <class 'Exception'>, <class 'BaseException'>, <class 'object'>)

print(issubclass(FileNotFoundError, OSError))       # True
print(issubclass(UnicodeDecodeError, ValueError))   # True
print(IOError is OSError)                            # True   an alias
```

(Your Python may list a few extra built-in classes. The structure above is stable.)

### The three most important facts about the tree

1. **`except Parent` also catches every child.** `except LookupError` catches `KeyError` and `IndexError`; `except OSError` catches `FileNotFoundError`, `PermissionError`, and so on.
2. **`KeyboardInterrupt` and `SystemExit` are NOT under `Exception`.** A plain `except Exception:` lets Ctrl+C and `sys.exit()` pass. That is on purpose.
3. **`Exception` is the base for your own errors** (Lesson 55). Never subclass `BaseException` directly for that.

```python
print(issubclass(KeyboardInterrupt, Exception))      # False
print(issubclass(SystemExit, Exception))             # False
print(issubclass(KeyboardInterrupt, BaseException))  # True
```

---

## 3. The common ones: what causes them

Here are the exact messages Python produces for everyday mistakes:

| Code | Exception | Message |
|------|-----------|---------|
| `int("abc")` | `ValueError` | `invalid literal for int() with base 10: 'abc'` |
| `int(None)` | `TypeError` | `int() argument must be a string, a bytes-like object or a real number, not 'NoneType'` |
| `[1][5]` | `IndexError` | `list index out of range` |
| `{}["k"]` | `KeyError` | `'k'` |
| `None.x` | `AttributeError` | `'NoneType' object has no attribute 'x'` |
| using an undefined name | `NameError` | `name 'undefined' is not defined` |
| `1 / 0` | `ZeroDivisionError` | `division by zero` |
| `"a" + 1` | `TypeError` | `can only concatenate str (not "int") to str` |
| `open("nope.txt")` | `FileNotFoundError` | `[Errno 2] No such file or directory: 'nope.txt'` |
| `import nopemodule` | `ModuleNotFoundError` | `No module named 'nopemodule'` |
| `from math import nope` | `ImportError` | `cannot import name 'nope' from 'math' (unknown location)` |
| `len(5)` | `TypeError` | `object of type 'int' has no len()` |
| `b"\xff".decode()` | `UnicodeDecodeError` | `'utf-8' codec can't decode byte 0xff in position 0: invalid start byte` |
| `2.0 ** 10000` | `OverflowError` | `(34, 'Numerical result out of range')` |
| `math.sqrt(-1)` | `ValueError` | `math domain error` |
| `[1].remove(2)` | `ValueError` | `list.remove(x): x not in list` |
| `next(iter([]))` | `StopIteration` | *(empty)* |
| `t = (1,); t[0] = 2` | `TypeError` | `'tuple' object does not support item assignment` |
| `a, b = [1]` | `ValueError` | `not enough values to unpack (expected 2, got 1)` |
| `a, b = [1, 2, 3]` | `ValueError` | `too many values to unpack (expected 2)` |

(Exact wording can differ a little between Python versions.)

### The distinction beginners confuse: `ValueError` vs `TypeError`

```text
TypeError    →  the argument is the WRONG KIND of thing     int(None), "a" + 1
ValueError   →  the kind is right, but the VALUE is unsuitable    int("abc"), sqrt(-1)
```

### `KeyError` vs `IndexError`

Both are "lookups that failed" (hence their common parent `LookupError`): `KeyError` for mappings, `IndexError` for sequences.

### `AttributeError` on `None`

`'NoneType' object has no attribute 'x'` is probably the most common error in real programs. It nearly always means *a function returned `None` when you expected an object*. For example, a `list.sort()` result (which returns `None`) or a failed search.

### `UnboundLocalError`

A subtype of `NameError`:

```python
def unb():
    print(x)
    x = 1

unb()
# UnboundLocalError: cannot access local variable 'x' where it is not associated with a value
```

Because `x` is assigned somewhere in the function, Python treats it as local throughout, so reading it before the assignment fails (Phase 1, Lesson 4).

### `RecursionError`

```python
def rec():
    rec()

rec()
# RecursionError: maximum recursion depth exceeded
```

Python caps the call depth (about 1000 by default) to protect itself from crashing.

---

## 4. Exception objects carry data

An exception is an ordinary object with attributes:

```python
try:
    open("nope.txt")
except OSError as e:
    print(e.errno)         # 2
    print(e.strerror)      # No such file or directory
    print(e.filename)      # nope.txt
    print(e.args)          # (2, 'No such file or directory')
    print(type(e).__name__)   # FileNotFoundError
```

Every exception has `.args`, a tuple of whatever was passed to it. `str(e)` is derived from that.

### The `KeyError` quirk

```python
try:
    {}["k"]
except KeyError as e:
    print(str(e))     # 'k'      ← quotes included
    print(repr(e))    # KeyError('k')
    print(e.args)     # ('k',)
```

`str()` of a `KeyError` shows the key with quotes (using `repr`), unlike most exceptions. That's why the message is `'k'`, not `k`.

---

## 5. `Exception` vs `BaseException` in practice

```python
# Catches almost everything that is an ordinary error:
try:
    risky()
except Exception:
    ...

# Catches EVERYTHING, including Ctrl+C and sys.exit() — almost never what you want:
try:
    risky()
except BaseException:
    ...

# A bare except is equivalent to except BaseException:
try:
    risky()
except:                # ❌ avoid
    ...
```

Why avoid catching `BaseException`? If a user presses Ctrl+C to stop a long task and your `except:` swallows it, the program refuses to stop. The same happens with `sys.exit()`.

---

## 6. Choose the narrowest exception that fits

The tree is useful for **precision**. Compare:

```python
# too broad: also hides typos and genuine bugs
try:
    value = int(text)
except Exception:
    value = 0

# precise
try:
    value = int(text)
except ValueError:
    value = 0
```

The broad version would also swallow, say, a `NameError` caused by a typo in `text`'s name, and you would never learn about it.

---

## 7. Exception groups (a short preview)

Since Python 3.11 there is `ExceptionGroup`, which bundles several unrelated errors, and the `except*` clause to handle them by type. This appears mostly in concurrent (async) code:

```python
try:
    raise ExceptionGroup("multi", [ValueError("a"), TypeError("b")])
except* ValueError as eg:
    print("V", eg.exceptions)       # V (ValueError('a'),)
except* TypeError as eg:
    print("T", eg.exceptions)       # T (TypeError('b'),)
```

You do not need it yet. Just recognise it when you see it.

---

## ✅ Takeaways

- Exceptions are **classes in a tree**; `BaseException` is the root and `Exception` is the parent of ordinary errors.
- `except Parent` catches all of its children (`LookupError` → `KeyError`/`IndexError`; `OSError` → `FileNotFoundError`, …).
- `KeyboardInterrupt`, `SystemExit` and `GeneratorExit` are `BaseException` only, deliberately outside `Exception`.
- Read a traceback from the **bottom up**.
- `TypeError` = wrong kind of object; `ValueError` = right kind, bad value.
- Exceptions carry data (`.args`, and attributes like `.errno` and `.filename` for `OSError`).
- Catch the narrowest exception that fits. Avoid bare `except:` and `except BaseException`.

---

## 🎯 Checkpoint 53

**Q1**

```python
print(issubclass(KeyError, LookupError))
print(issubclass(KeyError, IndexError))
print(issubclass(FileNotFoundError, OSError))
print(issubclass(KeyboardInterrupt, Exception))
```

**Q2 — which exception is raised?**

```python
a) int("12.5")
b) int(None)
c) [1, 2, 3][10]
d) {"a": 1}["b"]
e) "abc".upper().foo
f) 10 % 0
g) open("missing.txt")
```

**Q3**

```python
try:
    {}["k"]
except LookupError:
    print("caught as LookupError")
```

**Q4**

```python
try:
    {}["k"]
except KeyError as e:
    print(str(e), repr(e), e.args)
```

**Q5**

```python
def unb():
    print(x)
    x = 1

unb()
```

**Q6 — explain in words:** Why is `KeyboardInterrupt` not a subclass of `Exception`?

**Q7 — explain in words:** What is wrong with `except Exception: value = 0` around `int(text)`? What would you write instead?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
True
False
True
False
```

**Q2**

a) `ValueError` (the string isn't a valid integer literal). b) `TypeError`. c) `IndexError`. d) `KeyError`. e) `AttributeError` (a `str` has no attribute `foo`). f) `ZeroDivisionError` (message: `integer modulo by zero` in newer versions). g) `FileNotFoundError`.

**Q3**

```text
caught as LookupError
```

**Q4**

```text
'k' KeyError('k') ('k',)
```

**Q5**

```text
UnboundLocalError: cannot access local variable 'x' where it is not associated with a value
```

**Q6**

So that a general `except Exception:` handler does not accidentally swallow Ctrl+C (or `sys.exit()`), which would stop the user from interrupting the program.

**Q7**

It catches every kind of ordinary error, including genuine bugs such as a mistyped name, and hides them. Catch only what you expect: `except ValueError:`.

</details>

---

**Next: `try / except / else / finally`.** Now that we know what exceptions are, let's handle them.

---

# Lesson 54 — `try / except / else / finally`

You've seen `try` and `except` in earlier lessons as "attempt this; if it fails, do that". This lesson covers all four clauses, how they interact, and the subtle behaviours, especially around `return`.

---

## 1. The four clauses

```python
try:
    # code that might fail
    ...
except SomeError:
    # runs ONLY if SomeError was raised in the try block
    ...
else:
    # runs ONLY if the try block finished with NO exception
    ...
finally:
    # runs ALWAYS, no matter what
    ...
```

| Clause | Runs when | Typical purpose |
|--------|-----------|-----------------|
| `try` | always starts here | the risky operation |
| `except` | an exception of a matching type occurred | recover or report |
| `else` | no exception occurred | code that depends on the `try` succeeding |
| `finally` | always, last | clean-up |

You need at least one `except` or a `finally` after a `try`.

---

## 2. The basic form

```python
def f(x):
    try:
        return 10 / x
    except ZeroDivisionError:
        return "div0"
    except TypeError:
        return "type"

print(f(2))         # 5.0
print(f(0))         # div0
print(f("a"))       # type
```

Python checks the `except` clauses **in order, top to bottom**, and runs the **first one that matches**. Then it skips the rest.

---

## 3. The order of `except` clauses matters

Because a parent class catches its children (Lesson 53), put specific exceptions **before** general ones:

```python
try:
    {}["a"]
except LookupError:
    print("lookup caught KeyError")
except KeyError:
    print("never")                    # unreachable
```

```text
lookup caught KeyError
```

`KeyError` is a child of `LookupError`, so the first clause always catches it. The second is dead code. Python does not warn you.

✅ Correct order:

```python
try:
    ...
except KeyError:
    ...          # specific first
except LookupError:
    ...          # then the more general
```

### Handling several types the same way

Use a tuple:

```python
for v in ["x", None]:
    try:
        int(v)
    except (ValueError, TypeError) as e:
        print(type(e).__name__)
# ValueError
# TypeError
```

---

## 4. `as e`: and the variable that disappears

```python
try:
    1 / 0
except ZeroDivisionError as e:
    print("caught:", e)       # caught: division by zero

print(e)
# NameError: name 'e' is not defined
```

After the `except` block, Python **deletes `e`**. This is deliberate. An exception holds a reference to its traceback, which holds references to every frame's variables, and that could create reference cycles and keep objects alive (Phase 2, Lesson 28). The consequence:

```python
def deleted():
    try:
        1 / 0
    except ZeroDivisionError as err:
        pass
    print(err)

deleted()
# UnboundLocalError: cannot access local variable 'err' where it is not associated with a value
```

If you need the exception later, copy it to another name inside the block:

```python
saved = None
try:
    1 / 0
except ZeroDivisionError as e:
    saved = e          # a different name keeps it alive

print(repr(saved))     # ZeroDivisionError('division by zero')
```

---

## 5. `else`: the clause people forget

`else` runs only if the `try` block completed without raising:

```python
def flow(x):
    try:
        print("try")
        r = 10 / x
    except ZeroDivisionError:
        print("except")
        return "E"
    else:
        print("else")
        return r
    finally:
        print("finally")

print(flow(2))
print(flow(0))
```

```text
try
else
finally
5.0
try
except
finally
E
```

Trace `flow(2)`: try ran fine → `else` ran → `finally` ran → the value `5.0` was returned.
Trace `flow(0)`: the try raised → `except` ran → `finally` ran → `"E"` was returned.

### Why not just put that code at the end of the `try`?

Because of precision. Anything in `try` has its exceptions caught by your `except`. If the "success" code can itself raise the same type of error, you'd catch the wrong thing:

```python
# ❌ the except also catches errors from process(), not just from the file open
try:
    f = open("data.txt")
    process(f)          # a ValueError in here would be caught by the clause below
except FileNotFoundError:
    ...

# ✅ only the risky operation is protected
try:
    f = open("data.txt")
except FileNotFoundError:
    ...
else:
    process(f)          # errors here are NOT caught by the except above
```

And note: an exception raised **inside `else`** is *not* handled by that try's `except` clauses:

```python
try:
    pass
except ValueError:
    print("caught?")
else:
    raise ValueError("from else")
# ValueError: from else      ← not caught by the except above
```

**Rule of thumb:** keep the `try` block as small as possible: only the lines you expect to raise. Put the "it worked, now continue" code in `else`.

---

## 6. `finally`: always runs

```python
def fr3():
    for i in range(3):
        try:
            continue
        finally:
            print("fin", i)

fr3()
# fin 0
# fin 1
# fin 2
```

`finally` runs on a normal finish, after an exception, and even on `return`, `break` and `continue`.

### `finally` and `return` interplay

The return **value** is computed first; then `finally` runs; then the function returns:

```python
def fr4():
    try:
        return print("evaluating return value") or "val"
    finally:
        print("finally after value computed")

print(fr4())
```

```text
evaluating return value
finally after value computed
val
```

### ⚠️ `return` in `finally` overrides everything

```python
def fr():
    try:
        return "try"
    finally:
        return "finally"

print(fr())          # finally
```

Worse, it **swallows exceptions**:

```python
def fr2():
    try:
        raise ValueError("lost")
    finally:
        return "finally wins"

print(fr2())         # finally wins     ← the ValueError vanished
```

Never `return`, `break` or `continue` inside a `finally` (newer Python versions are moving to warn about this). Use `finally` only for clean-up.

---

## 7. An exception inside `except` or `finally`

If handling an error raises another error, the new one replaces the old (but the old is attached, see Lesson 56). And `finally` still runs:

```python
def ee():
    try:
        1 / 0
    except ZeroDivisionError:
        print("handling")
        int("x")
    finally:
        print("finally runs")

ee()
```

```text
handling
finally runs
ValueError: invalid literal for int() with base 10: 'x'
```

---

## 8. Catching too much: the bare `except`

```python
try:
    work()
except:             # ❌ catches EVERYTHING, even Ctrl+C
    pass
```

The dangers:

1. It swallows `KeyboardInterrupt` and `SystemExit`.
2. It hides bugs (typos, `NameError`s).
3. `pass` in the handler means failure leaves no trace at all.

At minimum use `except Exception:`, and when you catch broadly, **log** the problem (Lesson 64) or re-raise (Lesson 57):

```python
try:
    work()
except Exception:
    logger.exception("work failed")
    raise
```

---

## 9. Common patterns

### Retry loop

```python
attempts = 0
while True:
    try:
        attempts += 1
        if attempts < 3:
            raise ConnectionError("down")
        print("connected after", attempts)
        break
    except ConnectionError as e:
        print("retry", e)
```

```text
retry down
retry down
connected after 3
```

### EAFP lookup (Phase 2, Lesson 39)

```python
try:
    value = config["timeout"]
except KeyError:
    value = 30
```

(For a simple default, `config.get("timeout", 30)` is shorter. The `try` form shines when the fallback is more than a default value.)

### Clean-up without `with`

```python
f = open("data.txt")
try:
    data = f.read()
finally:
    f.close()
```

(`with` — Lessons 50–52 — is the nicer way to say this.)

---

## 10. What belongs in `try`?

```text
Keep try SMALL         one risky operation
Catch NARROW           the specific exception(s) you can handle
Handle meaningfully    recover, translate, log — don't just pass
Put the rest in else   code that should only run on success
Put clean-up in finally
```

---

## ✅ Takeaways

- `try` runs; `except` handles a matching error; `else` runs only if there was **no** error; `finally` runs **always**.
- `except` clauses are checked top-to-bottom. Put specific exceptions before general ones.
- Use a tuple to handle several types the same way.
- The name in `except ... as e` is deleted at the end of the block. Copy it if you need it later.
- Errors raised in `else` are not handled by the same `try`'s `except` clauses.
- `finally` runs even on `return`, `break`, `continue`. A `return` inside `finally` overrides the result and swallows exceptions. Don't do it.
- Keep `try` blocks small, catch narrowly, never use bare `except:`.

---

## 🎯 Checkpoint 54

**Q1**

```python
def flow(x):
    try:
        print("try")
        r = 10 / x
    except ZeroDivisionError:
        print("except")
        return "E"
    else:
        print("else")
        return r
    finally:
        print("finally")

print(flow(5))
print(flow(0))
```

**Q2**

```python
def f():
    try:
        return "try"
    finally:
        return "finally"

print(f())
```

**Q3**

```python
try:
    {}["a"]
except LookupError:
    print("A")
except KeyError:
    print("B")
```

**Q4**

```python
try:
    1 / 0
except ZeroDivisionError as e:
    pass
print(e)
```

**Q5**

```python
def g():
    for i in range(2):
        try:
            continue
        finally:
            print("fin", i)
g()
```

**Q6**

```python
try:
    pass
except ValueError:
    print("caught")
else:
    raise ValueError("from else")
```

**Q7 — explain in words:** Why does Python delete `e` at the end of an `except ... as e:` block?

**Q8 — fix it:** What is wrong with this, and how would you improve it?

```python
try:
    data = json.loads(text)
    result = process(data)
    save(result)
except Exception:
    pass
```

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
try
else
finally
2.0
try
except
finally
E
```

**Q2**

```text
finally
```

**Q3**

```text
A
```

`KeyError` is a `LookupError`, and the first matching clause wins.

**Q4**

```text
NameError: name 'e' is not defined
```

**Q5**

```text
fin 0
fin 1
```

**Q6**

```text
ValueError: from else
```

The `else` block's exception is not handled by this try's `except`.

**Q7**

An exception holds a reference to its traceback, which references the stack frames and their variables. If `e` stayed alive, it could create reference cycles and keep large objects in memory longer than intended.

**Q8**

Problems: the `try` covers too much, the broad `except Exception` hides every kind of failure (including bugs), and `pass` leaves no trace. Improve it:

```python
try:
    data = json.loads(text)
except json.JSONDecodeError as e:
    logger.error("bad JSON: %s", e)
    raise
else:
    result = process(data)
    save(result)
```

Protect only the parse, catch the specific error, log it, and let the rest run only on success.

</details>

---

**Next: custom exceptions.** The built-in exceptions describe generic problems. Your application has its own kinds of failure, and deserves its own names for them.

---

# Lesson 55 — Custom Exceptions

Built-in exceptions say *what kind of Python-level problem* happened. They can't say "the SAP system rejected the login" or "this order is already shipped". For that you define your own exceptions.

Custom exceptions are just **classes that inherit from `Exception`** (Phase 2, Lesson 36). Because the exception hierarchy is an inheritance tree, you design your own mini-tree for your application.

---

## 1. The simplest custom exception

```python
class ValidationError(Exception):
    pass


raise ValidationError("name is required")
```

```text
ValidationError: name is required
```

That's all it takes: a class with a name and a parent. The docstring or a `pass` is the whole body.

```python
try:
    raise ValidationError("name is required")
except ValidationError as e:
    print(type(e).__name__, e)        # ValidationError name is required
    print(e.args)                     # ('name is required',)
    print(repr(e))                    # ValidationError('name is required')
```

---

## 2. Why bother?

1. **Callers can catch precisely.** `except ValidationError` handles only that case; anything else passes through.
2. **Names document intent.** `InsufficientFundsError` says more than `ValueError`.
3. **You can group them.** A shared base class lets callers catch "anything from my library" in one clause.
4. **You can attach data** (error codes, the offending value) in attributes.

---

## 3. Design a small hierarchy with a base class

The standard practice: make one base exception for your package, and derive everything else from it.

```python
class AppError(Exception):
    """Base class for all errors raised by this application."""

class ValidationError(AppError):
    pass

class NotFoundError(AppError):
    pass
```

```text
Exception
 └── AppError
      ├── ValidationError
      └── NotFoundError
```

Now callers have a choice:

```python
try:
    handle_request()
except NotFoundError:
    ...                      # specific
except AppError:
    ...                      # anything else from our app
```

```python
print(ValidationError.__mro__)
# (<class 'ValidationError'>, <class 'AppError'>, <class 'Exception'>, <class 'BaseException'>, <class 'object'>)
```

Since Lesson 53, you know this means `except AppError` catches both children. Libraries do the same: `requests.exceptions.RequestException` is the umbrella for everything `requests` can raise.

---

## 4. Message and `args`

Exceptions store whatever you pass in `.args`, and `str(e)` is built from it:

```python
e = AppError()
print(repr(str(e)), e.args)        # '' ()

e = AppError("a", 2)
print(str(e), e.args)              # ('a', 2) ('a', 2)
```

- No arguments → empty string.
- One argument → `str(e)` is that argument as text.
- Several arguments → `str(e)` shows the **tuple**.

Prefer to pass **one clear message string**, and put extra data in attributes.

---

## 5. Carrying extra data

Real errors often need more than text. Add attributes by writing `__init__`, and **call `super().__init__(message)`** so the standard behaviour (message, `args`, `str`) keeps working (Phase 2, Lesson 36).

```python
class RfcCallError(AppError):
    def __init__(self, function, code, message):
        super().__init__(f"{function} failed ({code}): {message}")
        self.function = function
        self.code = code
        self.message = message


try:
    raise RfcCallError("BAPI_USER_GET_DETAIL", "E101", "user not found")
except RfcCallError as e:
    print(e)                # BAPI_USER_GET_DETAIL failed (E101): user not found
    print(e.function)       # BAPI_USER_GET_DETAIL
    print(e.code)           # E101
```

The caller gets both a readable message and structured fields it can act on (retry on one code, show a friendly message for another).

### What if you forget `super().__init__`?

```python
class Sloppy(Exception):
    def __init__(self, code, msg):
        self.code = code
        self.msg = msg              # no super().__init__ call


s = Sloppy(5, "hi")
print(str(s), s.args)          # (5, 'hi') (5, 'hi')
```

It still "works" (Python stores the constructor arguments in `args` for you), but `str(e)` is a clumsy tuple rather than a message. Calling `super().__init__(...)` with a proper message gives you a clean `str(e)`.

### Or customise `__str__` instead

```python
class WithStr(Exception):
    def __init__(self, code):
        self.code = code

    def __str__(self):
        return f"code {self.code}"


print(WithStr(4))             # code 4
print(repr(WithStr(4)))       # WithStr(4)
```

---

## 6. Raising and catching

You can raise either the class or an instance:

```python
raise ValidationError              # Python creates ValidationError() for you
raise ValidationError("message")   # explicit instance with a message
```

```python
try:
    raise ValidationError
except AppError as e:
    print(repr(e), str(e) == "")     # ValidationError() True
```

Giving a message is almost always better.

---

## 7. Naming conventions

- End the name with **`Error`** for errors: `ValidationError`, `ConfigError`.
- Use `Exception` or `Warning` suffixes only when it truly fits the standard library's usage.
- Name for the **problem**, not the location: `InsufficientFundsError`, not `AccountError`.
- Put them together in one module (`errors.py` or `exceptions.py`) so they can be imported easily:

```python
from myapp.errors import NotFoundError
```

---

## 8. Translating low-level errors into domain errors

Your code often sits on top of a lower-level library. Catch the low-level error and raise your own, so callers don't need to know the details. Use `from e` to keep the original (Lesson 56):

```python
class ConfigError(AppError):
    pass

def load_port(config):
    try:
        return int(config["port"])
    except KeyError as e:
        raise ConfigError("missing 'port' in config") from e
    except ValueError as e:
        raise ConfigError(f"'port' must be an integer, got {config['port']!r}") from e
```

The caller deals with one exception type (`ConfigError`) and a message that explains the real problem.

---

## 9. How many custom exceptions?

Resist creating one for every situation. A rule of thumb:

> Create a separate exception type only when a caller might want to **handle it differently** from others.

If all callers will just log it and stop, a message string on an existing type is enough.

---

## 10. Things to avoid

| Don't | Why |
|-------|-----|
| Inherit from `BaseException` | Escapes ordinary `except Exception` handlers; reserved for system-level events |
| Use exceptions for ordinary control flow in hot paths | Slower and harder to follow (though `StopIteration` and `KeyError` patterns are normal Python) |
| Swallow the cause when re-raising | Use `raise ... from e` |
| Put secrets (passwords, tokens) in the message | Messages end up in logs and tracebacks |
| Make the constructor require arguments that `pickle`/multiprocessing can't rebuild | Exceptions crossing process boundaries must be reconstructible; keep `args` consistent with the constructor |

The last one in detail. Python rebuilds an exception (for example when it is sent between processes, or copied with `pickle`) by calling the class with the values stored in `.args`. In our `RfcCallError`, `.args` holds only the single message string, but the constructor needs three arguments:

```python
import pickle
pickle.loads(pickle.dumps(RfcCallError("F", "E1", "m")))
# TypeError: RfcCallError.__init__() missing 2 required positional arguments: 'code' and 'message'
```

This only matters if your exceptions cross process boundaries (multiprocessing, task queues). The safe pattern is to pass **all** constructor values to `super().__init__` and build the readable message in `__str__`:

```python
class RfcCallError(AppError):
    def __init__(self, function, code, message):
        super().__init__(function, code, message)     # args == all three values
        self.function = function
        self.code = code
        self.message = message

    def __str__(self):
        return f"{self.function} failed ({self.code}): {self.message}"
```

Now `pickle` round-trips it correctly, and `str(e)` is still the friendly message.

---

## ✅ Takeaways

- A custom exception is a class inheriting from `Exception` (not `BaseException`).
- Create a **base exception** per application or library, and derive specific ones from it, so callers can catch narrowly or broadly.
- Pass one clear message to `super().__init__`, and add attributes for structured data.
- Name them for the problem, ending in `Error`.
- Use custom exceptions to translate low-level failures into domain failures, chaining with `from`.
- Add a new exception type only when callers would handle it differently.

---

## 🎯 Checkpoint 55

**Q1**

```python
class AppError(Exception):
    pass

class ValidationError(AppError):
    pass

try:
    raise ValidationError("name is required")
except AppError as e:
    print(type(e).__name__, e)
```

**Q2**

```python
e = AppError("a", 2)
print(str(e))
print(e.args)
print(repr(str(AppError())))
```

**Q3**

```python
class RfcCallError(AppError):
    def __init__(self, function, code, message):
        super().__init__(f"{function} failed ({code}): {message}")
        self.code = code

try:
    raise RfcCallError("BAPI_X", "E7", "locked")
except RfcCallError as e:
    print(e)
    print(e.code)
```

**Q4**

```python
class NotFoundError(AppError):
    pass

try:
    raise NotFoundError("user 7")
except ValidationError:
    print("validation")
except NotFoundError:
    print("not found")
```

**Q5 — write it:** Define `InsufficientFundsError(AppError)` that stores `balance` and `needed`, with a message `"balance 50 is less than needed 80"`.

**Q6 — explain in words:** Why give an application its own base exception class?

**Q7 — explain in words:** Why shouldn't you inherit from `BaseException` for your own errors?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
ValidationError name is required
```

**Q2**

```text
('a', 2)
('a', 2)
''
```

**Q3**

```text
BAPI_X failed (E7): locked
E7
```

**Q4**

```text
not found
```

**Q5**

```python
class InsufficientFundsError(AppError):
    def __init__(self, balance, needed):
        super().__init__(f"balance {balance} is less than needed {needed}")
        self.balance = balance
        self.needed = needed
```

**Q6**

So callers can catch everything your code raises with one `except AppError`, or catch specific subclasses when they want to handle cases differently. It also separates your errors from Python's built-in ones.

**Q7**

`BaseException` subclasses bypass `except Exception:` handlers, because that branch is meant for system-level events like `KeyboardInterrupt` and `SystemExit`. Your errors would escape normal error handling and could prevent a clean shutdown.

</details>

---

**Next: exception chaining.** When one error causes another, Python records the link. Understanding it makes tracebacks far easier to read.

---

# Lesson 56 — Exception Chaining

Sometimes a failure *causes* another failure. A missing dictionary key makes your config loader fail; a network error makes your API client fail. If the second error replaces the first and the first disappears, debugging becomes guesswork.

Python keeps the link. This lesson explains how, and when to control it.

---

## 1. Implicit chaining: errors raised while handling errors

If you raise a new exception **inside an `except` block**, Python automatically attaches the one being handled:

```python
def inner():
    try:
        {}["k"]
    except KeyError:
        raise ValueError("bad config")

inner()
```

Python prints both:

```text
KeyError: 'k'

During handling of the above exception, another exception occurred:

ValueError: bad config
```

(Each part is preceded by its own traceback lines in real output; we show only the final lines of each here.)

The phrase **"During handling of the above exception, another exception occurred"** is the signature of *implicit* chaining. The first error is saved in the new one's `__context__`:

```python
try:
    inner()
except ValueError as e:
    print(repr(e.__context__))        # KeyError('k')
    print(e.__cause__)                # None
    print(e.__suppress_context__)     # False
```

This often indicates a **bug in your error handling**: you were handling one problem and tripped over another. The message is Python saying *"look, there were two failures here"*.

---

## 2. Explicit chaining: `raise ... from ...`

When the new exception is a deliberate **translation** of the old one, say so with `from`:

```python
def inner2():
    try:
        {}["k"]
    except KeyError as e:
        raise ValueError("bad config") from e
```

Now Python prints:

```text
KeyError: 'k'

The above exception was the direct cause of the following exception:

ValueError: bad config
```

"**was the direct cause of**" signals deliberate chaining. The first exception is stored in `__cause__`:

```python
try:
    inner2()
except ValueError as e:
    print(repr(e.__context__))        # KeyError('k')
    print(repr(e.__cause__))          # KeyError('k')
    print(e.__suppress_context__)     # True
```

| Attribute | Meaning |
|-----------|---------|
| `__context__` | The exception being handled when this one was raised (set automatically) |
| `__cause__` | The exception named by `raise ... from X` (set explicitly) |
| `__suppress_context__` | `True` when `from` was used; tells Python to show the "direct cause" message instead of the "during handling" one |

Use `from e` whenever you convert a low-level error into a higher-level one on purpose (Lesson 55, section 8). It tells the reader: *this was not a mistake in my handler; it is a translation.*

You can even chain from a different exception object:

```python
raise ValueError("bad") from ValueError("custom cause")
```

---

## 3. Hiding the chain: `raise ... from None`

Sometimes the original error is an implementation detail that would only confuse the reader:

```python
def inner3():
    try:
        {}["k"]
    except KeyError:
        raise ValueError("bad config") from None
```

Output shows only:

```text
ValueError: bad config
```

```python
try:
    inner3()
except ValueError as e:
    print(repr(e.__context__))        # KeyError('k')   still recorded
    print(e.__cause__)                # None
    print(e.__suppress_context__)     # True            display suppressed
```

`from None` hides the earlier exception from the printed traceback while still recording it in `__context__`. Use it sparingly. Hiding information makes debugging harder, so reserve it for cases where the original error truly adds only noise (for example, converting an internal lookup failure into a clean user-facing message).

### Summary of the three forms

| Code | Traceback says | `__cause__` |
|------|----------------|-------------|
| `raise New` inside `except` | "During handling of the above exception, another exception occurred" | `None` |
| `raise New from e` | "The above exception was the direct cause of the following exception" | `e` |
| `raise New from None` | (only the new exception) | `None` |

---

## 4. No handler, no chain

Raising outside any `except` block records no context:

```python
try:
    raise ValueError("a")
except ValueError:
    pass

try:
    raise TypeError("b")
except TypeError as e:
    print(e.__context__)         # None
```

The first exception was fully handled and finished before the second began, so they aren't related.

---

## 5. Errors in `finally` and in `__exit__`

The same mechanism links an error raised inside a `finally` block to the one that was in flight:

```python
def rf():
    try:
        raise ValueError("first")
    finally:
        raise TypeError("second")

try:
    rf()
except TypeError as e:
    print(repr(e.__context__))       # ValueError('first')
```

And an exception raised inside `__exit__` keeps the body's exception as its `__context__` (Lesson 51, section 8).

---

## 6. Adding notes to an exception: `add_note`

Python 3.11 added `add_note`, for attaching extra detail **without** creating a new exception:

```python
try:
    try:
        int("x")
    except ValueError as e:
        e.add_note("while parsing field 'age'")
        raise
except ValueError as e:
    print(e.__notes__)           # ["while parsing field 'age'"]
```

The note shows up in the printed traceback under the original message:

```text
ValueError: invalid literal for int() with base 10: 'x'
while parsing field 'age'
```

Useful when a low-level function raises and a higher level knows the context (which row, which field, which file).

---

## 7. Reading chained tracebacks

When you see a long traceback with two sections:

1. Look at the **last** exception first: it's the one that actually escaped.
2. Then look at the message between the blocks:
   - "During handling…" → possibly an accident in an error handler.
   - "direct cause…" → a deliberate translation.
3. The **first** (top) exception is usually the root cause. Fix that, and the chain vanishes.

The traceback object of any caught exception is available as `e.__traceback__`, and the `traceback` module can format it:

```python
import traceback

try:
    1 / 0
except ZeroDivisionError as e:
    traceback.print_exception(e)
```

---

## ✅ Takeaways

- A new exception raised **while handling** another is automatically linked via `__context__`; the traceback says *"During handling of the above exception, another exception occurred"*.
- `raise New from old` records `__cause__` and prints *"was the direct cause of"*. Use it when translating errors on purpose.
- `raise New from None` hides the earlier exception from the display (it is still in `__context__`). Use sparingly.
- `e.add_note("…")` (3.11+) attaches extra context without a new exception.
- In a long chain, the **topmost** exception is generally the root cause.

---

## 🎯 Checkpoint 56

**Q1**

```python
def inner():
    try:
        {}["k"]
    except KeyError:
        raise ValueError("bad")

try:
    inner()
except ValueError as e:
    print(repr(e.__context__))
    print(e.__cause__)
    print(e.__suppress_context__)
```

**Q2**

```python
def inner2():
    try:
        {}["k"]
    except KeyError as e:
        raise ValueError("bad") from e

try:
    inner2()
except ValueError as e:
    print(repr(e.__cause__))
    print(e.__suppress_context__)
```

**Q3**

```python
def inner3():
    try:
        {}["k"]
    except KeyError:
        raise ValueError("bad") from None

try:
    inner3()
except ValueError as e:
    print(repr(e.__context__))
    print(e.__cause__)
    print(e.__suppress_context__)
```

**Q4 — which message does the traceback print between the two exceptions?** For `inner` and for `inner2`.

**Q5 — explain in words:** When should you use `raise ... from e`, and when `from None`?

**Q6 — write it:** A function `read_age(d)` should convert a missing `"age"` key (a `KeyError`) into a `ValueError("age is missing")`, keeping the original as the cause.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
KeyError('k')
None
False
```

**Q2**

```text
KeyError('k')
True
```

**Q3**

```text
KeyError('k')
None
True
```

**Q4**

`inner`: *"During handling of the above exception, another exception occurred"*. `inner2`: *"The above exception was the direct cause of the following exception"*.

**Q5**

Use `from e` when deliberately translating a low-level error into a higher-level one and you want the original preserved as the cause. Use `from None` only when the original is irrelevant noise to the reader; it hides information, so it should be rare.

**Q6**

```python
def read_age(d):
    try:
        return d["age"]
    except KeyError as e:
        raise ValueError("age is missing") from e
```

</details>

---

**Next: `raise`.** We've used it in every lesson. Let's study it as a statement of its own.

---

# Lesson 57 — `raise`

`raise` is how *you* signal a problem. This lesson collects everything about it: what you may raise, re-raising, raising in the right place, and the traps.

---

## 1. Raising an exception

```python
raise ValueError("age must be positive")
```

The forms:

| Form | Meaning |
|------|---------|
| `raise ValueError("msg")` | Raise a new instance |
| `raise ValueError` | Python creates `ValueError()` with no arguments |
| `raise` (bare) | Re-raise the exception currently being handled |
| `raise New from old` | Raise with an explicit cause (Lesson 56) |
| `raise New from None` | Raise and suppress the chain (Lesson 56) |

What happens when `raise` executes: the current function stops immediately, the exception travels up the call stack (running any `finally` blocks and exiting `with` blocks on the way) until a matching `except` is found. If there is none, the program ends with a traceback.

---

## 2. What can be raised?

Only exceptions: instances or classes derived from `BaseException`.

```python
raise "oops"
# TypeError: exceptions must derive from BaseException

raise 5
# TypeError: exceptions must derive from BaseException
```

### ⚠️ `NotImplemented` is not `NotImplementedError`

A famous slip from Phase 2 (Lessons 30 and 37):

```python
raise NotImplemented
# TypeError: exceptions must derive from BaseException
```

`NotImplemented` is a special value returned by operator methods like `__add__`. The exception to **raise** is `NotImplementedError`:

```python
def process(self):
    raise NotImplementedError("subclasses must implement process()")
```

---

## 3. Bare `raise`: re-raising

Inside an `except` block, a bare `raise` re-raises the exception being handled, with the **original traceback intact**:

```python
def reraise():
    try:
        1 / 0
    except ZeroDivisionError:
        print("logging it")
        raise

reraise()
```

```text
logging it
ZeroDivisionError: division by zero
```

This is the standard "do something, then let it continue" pattern: log, clean up, count, notify, then propagate.

```python
try:
    run_job()
except Exception:
    logger.exception("job failed")      # record it (Lesson 64)
    raise                               # let the caller decide what to do
```

### Outside an `except` block, a bare `raise` has nothing to re-raise

```python
def bare():
    raise

bare()
# RuntimeError: No active exception to reraise
```

### `raise` vs `raise e`

```python
except ZeroDivisionError as e:
    raise e         # works, but adds the current line to the traceback
```

Both keep the original failure information, but a bare `raise` is cleaner: no extra traceback entry, and nothing to get wrong. Use bare `raise` when re-raising what you caught.

---

## 4. Raise early: guard clauses

Check the bad cases first and raise immediately. The normal path stays un-indented and easy to read:

```python
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise ValueError("insufficient funds")
    return balance - amount
```

Compare with deeply nested `if / else` chains. Guard clauses are simpler.

### Choose the right exception type

| Situation | Raise |
|-----------|-------|
| Argument has the wrong **type** | `TypeError` |
| Argument has the right type but an invalid **value** | `ValueError` |
| Key or index not found | `KeyError` / `IndexError` |
| Feature intentionally not implemented here | `NotImplementedError` |
| Operation invalid for the object's current state | `RuntimeError` (or a custom error) |
| Something specific to your application | Your own exception (Lesson 55) |

---

## 5. Exceptions are objects, and can be raised from anywhere

An exception can be created in one place and raised in another:

```python
error = ValueError("saved for later")
...
raise error
```

and a function can return an exception object for the caller to raise. That's unusual, but legal. More commonly you store exceptions to report later (such as collecting all validation problems, then raising one error that lists them).

---

## 6. Exceptions travel through function calls

```python
def level3():
    raise ValueError("deep")

def level2():
    level3()                # no try here, so it just passes through

def level1():
    try:
        level2()
    except ValueError as e:
        print("caught at level1:", e)

level1()                   # caught at level1: deep
```

Where to handle an error? **At the level that knows how to deal with it.** A low-level function usually can't decide what to do about a failed network call; the layer above (which knows whether to retry, ask the user, or give up) can. So low-level code raises, and higher-level code catches.

---

## 7. `raise` in a `finally` replaces the current error

As seen in Lesson 56:

```python
def rf():
    try:
        raise ValueError("first")
    finally:
        raise TypeError("second")
```

Raising from `finally` hides the first error as the primary one (it's kept as `__context__`). Avoid it.

---

## 8. `StopIteration` inside a generator

Special rule (PEP 479). If a `StopIteration` escapes from inside a generator, Python converts it into a `RuntimeError`, so a stray one can't silently end a generator early:

```python
def g():
    yield 1
    raise StopIteration

list(g())
# RuntimeError: generator raised StopIteration
```

To end a generator, use `return`, not `raise StopIteration` (Lesson 46).

---

## 9. Exceptions as part of normal control flow

Python code uses exceptions as ordinary signals more freely than some languages do:

- `StopIteration` ends every `for` loop.
- `KeyError` / `AttributeError` are used in EAFP code (Phase 2, Lesson 39).
- `int("x")` raising `ValueError` is the normal way to validate.

But don't overdo it. In a hot loop where the failure is the *common* case (rather than the exception), an `if` check is faster and clearer than relying on a `try` that frequently triggers.

---

## 10. Messages that help

A good exception message answers: **what happened, to which value, and what was expected.**

```python
# weak
raise ValueError("invalid")

# strong
raise ValueError(f"port must be between 1 and 65535, got {port!r}")
```

Using `!r` (Phase 2, Lesson 29) shows quotes for strings, which makes things like `'8080 '` (with a trailing space) visible. Don't include secrets in messages; they end up in logs.

---

## 11. Inspecting where an exception came from

The caught exception carries its traceback:

```python
try:
    1 / 0
except ZeroDivisionError as e:
    tb = e.__traceback__
    print(type(tb).__name__)       # traceback
```

To print or capture the full traceback text, use the `traceback` module:

```python
import traceback

try:
    1 / 0
except ZeroDivisionError:
    text = traceback.format_exc()      # the whole traceback as a string
```

---

## ✅ Takeaways

- `raise Instance`, `raise Class`, bare `raise`, `raise ... from e`, `raise ... from None`.
- Only `BaseException` subclasses can be raised. `raise NotImplemented` is a bug; use `NotImplementedError`.
- Bare `raise` inside `except` re-raises with the original traceback. Outside an `except` it fails with `RuntimeError: No active exception to reraise`.
- Raise early with guard clauses; pick the exception type that matches the problem.
- Raise at the low level, handle at the level that knows what to do.
- Don't raise from `finally`. Don't raise `StopIteration` in a generator.
- Write messages that say what, which value, and what was expected.

---

## 🎯 Checkpoint 57

**Q1**

```python
def bare():
    raise

bare()
```

**Q2**

```python
raise "oops"
```

**Q3**

```python
raise NotImplemented
```

**Q4**

```python
def reraise():
    try:
        1 / 0
    except ZeroDivisionError:
        print("logging it")
        raise

try:
    reraise()
except ZeroDivisionError:
    print("caught outside")
```

**Q5**

```python
def g():
    yield 1
    raise StopIteration

list(g())
```

**Q6 — write it:** Write `set_port(port)` that raises `TypeError` if `port` is not an `int`, and `ValueError` (with a helpful message including the value) if it is outside 1–65535.

**Q7 — explain in words:** Why is it usually better for low-level functions to raise and for higher-level code to catch?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
RuntimeError: No active exception to reraise
```

**Q2**

```text
TypeError: exceptions must derive from BaseException
```

**Q3**

```text
TypeError: exceptions must derive from BaseException
```

**Q4**

```text
logging it
caught outside
```

**Q5**

```text
RuntimeError: generator raised StopIteration
```

**Q6**

```python
def set_port(port):
    if not isinstance(port, int):
        raise TypeError(f"port must be an int, got {type(port).__name__}")
    if not 1 <= port <= 65535:
        raise ValueError(f"port must be between 1 and 65535, got {port!r}")
    return port
```

**Q7**

A low-level function doesn't know the larger context (retry? ask the user? give up?). Higher-level code does, so it is the right place to decide. Raising keeps the low-level code simple and reusable.

</details>

---

**Next: assertions.** A close cousin of `raise`, meant for a very different purpose: catching *your own* mistakes while developing.

---

# Lesson 58 — Assertions

An **assertion** is a statement that says *"this must be true here. If it isn't, there is a bug in my program."* If the condition is false, Python raises `AssertionError`.

It looks similar to `raise`, but the purpose is entirely different, and mixing them up is a classic mistake.

---

## 1. Syntax

```python
assert condition
assert condition, "message"
```

```python
assert 1 == 2
# AssertionError

x = 5
assert x < 3, f"x too big: {x}"
# AssertionError: x too big: 5
```

Conceptually it is the same as:

```python
if __debug__:
    if not condition:
        raise AssertionError("message")
```

That `if __debug__:` is important. See the next section.

---

## 2. ⚠️ Assertions can be switched off

When Python is started with the `-O` (optimise) flag, **every `assert` statement is removed**:

Save this as `dbg.py`:

```python
print(__debug__)
assert False, "x"
print("assert skipped")
```

Run it normally and with `-O` in CMD:

```bat
python dbg.py
python -O dbg.py
```

Normal run:

```text
True
Traceback (most recent call last):
  ...
AssertionError: x
```

With `-O`:

```text
False
assert skipped
```

Under `-O`, `__debug__` is `False`, and the assertion simply never ran.

This single fact drives the main rule of this lesson:

> **Never use `assert` for checks that must always happen** (validating user input, checking permissions, validating data from files or networks). They can silently disappear.

---

## 3. `assert` vs `raise`: when to use which

| | `assert` | `raise` |
|---|---------|---------|
| Purpose | Catch **programmer errors**, impossible states, broken assumptions | Report **expected, possible problems** in input or environment |
| Audience | The developer | The caller / user |
| Can be disabled? | Yes (`python -O`) | No |
| Exception | `AssertionError` | Whatever fits (`ValueError`, custom, …) |

Examples:

```python
# ✅ raise: bad input is a realistic possibility
def set_age(age):
    if age < 0:
        raise ValueError("age must be >= 0")

# ✅ assert: documenting an internal assumption that "can't" be false
def average(values):
    total = sum(values)
    count = len(values)
    assert count > 0, "caller must pass at least one value"
    return total / count
```

A useful test: *"If this condition fails, is it the fault of the caller's data (use `raise`), or of my own logic (use `assert`)?"*

---

## 4. Good uses of `assert`

1. **Internal invariants**: facts that must hold at a particular point.

   ```python
   def transfer(src, dst, amount):
       before = src.balance + dst.balance
       ...  # do the transfer
       assert src.balance + dst.balance == before, "money was created or destroyed"
   ```

2. **Checking assumptions that clarify the code** (works as live documentation).
3. **Tests** (the `pytest` testing tool rewrites `assert` to show helpful detail, and it is the normal way to write tests).
4. **Narrowing during debugging**, or to help type checkers know that a value isn't `None`:

   ```python
   value = cache.get(key)
   assert value is not None
   return value.strip()
   ```

---

## 5. ⚠️ The always-true assertion trap

```python
assert (x == 1, "x should be 1")
```

This looks reasonable, but it asserts a **non-empty tuple**, which is always true. Python warns you:

```text
SyntaxWarning: assertion is always true, perhaps remove parentheses?
```

and the assertion never fires. Write it without wrapping parentheses:

```python
assert x == 1, "x should be 1"
```

---

## 6. ⚠️ Never put side effects inside an assertion

```python
assert items.pop() == "done"       # ❌ pop() is removed along with the assert under -O
```

When assertions are disabled, `items.pop()` doesn't run either, so the program behaves differently in "optimised" mode. Do the work first, then assert on the result:

```python
last = items.pop()
assert last == "done"
```

---

## 7. Messages

The message after the comma is only evaluated if the assertion **fails**, so it can be informative without costing anything normally:

```python
assert len(rows) == expected, f"expected {expected} rows, got {len(rows)}"
```

---

## 8. Assertions and tests

In a test, a failing `assert` is exactly what you want: the test fails and shows you the values.

```python
def test_add():
    assert add(2, 3) == 5
```

Test tools run with assertions enabled. If you ever run test code under `python -O`, the tests would pass vacuously. Another reason never to run tests with `-O`.

---

## ✅ Takeaways

- `assert condition, message` raises `AssertionError` when the condition is false.
- Use it for **internal assumptions and invariants** (bugs in your own logic), not for validating input.
- `python -O` removes all assertions, so they must never be the only guard for something that must always be checked.
- Use `raise` (with `ValueError`, `TypeError`, or a custom error) for expected failure of input or environment.
- Don't wrap `assert condition, message` in parentheses. It makes an always-true tuple.
- No side effects inside an `assert`.

---

## 🎯 Checkpoint 58

**Q1**

```python
x = 5
assert x < 3, f"x too big: {x}"
```

**Q2**

Assume this file is run with `python -O file.py`. What prints?

```python
print(__debug__)
assert False, "x"
print("assert skipped")
```

**Q3**

```python
x = 0
assert (x == 1, "x should be 1")
print("passed")
```

**Q4 — which should you use, `assert` or `raise`?**

a) A web endpoint receives `age = -3` from a user.
b) Inside your own function, after a sorting step, you believe the list is sorted.
c) A config file is missing a required key.
d) A function that must never be called with an empty list, but only your own code calls it.

**Q5 — explain in words:** Why is `assert items.pop() == "done"` a bad idea?

**Q6 — explain in words:** What does the `-O` flag do, and why does it matter for assertions?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
AssertionError: x too big: 5
```

**Q2**

```text
False
assert skipped
```

**Q3**

```text
passed
```

`(x == 1, "...")` is a non-empty tuple, which is always true. Python also emits a `SyntaxWarning`.

**Q4**

a) `raise` (`ValueError`): bad user input is expected. b) `assert` (internal assumption). c) `raise` (a config or custom error): the environment/data may legitimately be wrong. d) `assert` is acceptable since only your own code calls it, though a `raise` is safer if it might ever be called from outside.

**Q5**

`pop()` has a side effect (it removes an element). Under `python -O` the whole assertion is removed, so `pop()` never runs and the program behaves differently. Do the `pop()` first, then assert on the result.

**Q6**

`-O` starts Python in optimised mode: `__debug__` becomes `False` and all `assert` statements are stripped out. So an assertion can never be the only protection for a check that must always run.

</details>

---

**Next: modules and packages.** Exceptions complete the "handling failure" part. Now we turn to *organising* programs across many files.

---

# Lesson 59 — Modules and Packages

So far every program has lived in a single file. That works for learning, but real programs have dozens or hundreds of files. Python's answer is simple:

> A **module** is one Python file.
> A **package** is a folder of modules.

This lesson shows how to split code across files, and how to import it back together.

---

## 1. A module is just a `.py` file

Create a file called `greet.py`:

```python
# greet.py
print("greet module is running, __name__ =", __name__)

message = "hello"

def hi(name):
    return f"{message}, {name}"
```

Now, in a second file in the **same folder**, `main1.py`:

```python
# main1.py
import greet

print(greet.hi("John"))
```

Run it from CMD in that folder:

```bat
python main1.py
```

Output:

```text
greet module is running, __name__ = greet
hello, John
```

Notice three things:

1. `import greet` ran the whole file `greet.py` (that is why the `print` line appeared).
2. Inside it, `__name__` was `"greet"`, the module's own name (more in Lesson 61).
3. Afterwards, the names defined in `greet.py` (`message`, `hi`) are available as **attributes of the module object**: `greet.hi`, `greet.message`.

`greet` is itself a **name bound to a module object** (just like Phase 2 Lesson 23: `import` is one of the ways a name gets bound).

```python
import greet
print(type(greet))                 # <class 'module'>
print(greet.__name__)              # greet
print(greet.__file__)              # the full path to greet.py
print([n for n in dir(greet) if not n.startswith("__")])
# ['hi', 'message']
```

A module is an object whose attributes are the names defined at the top level of its file. Its namespace is a dictionary, exactly the `globals()` idea from Phase 2, Lesson 23.

---

## 2. Ways to import

```python
import greet                  # bind the module:         greet.hi("A")
import greet as g             # bind it under another name: g.hi("A")
from greet import hi          # bind ONE name from it:    hi("A")
from greet import hi, message # several names
from greet import hi as say   # one name, renamed
from greet import *           # every public name (avoid; see section 5)
```

```python
from greet import hi, message
print(hi("A"), message)       # hello, A hello

import greet as g
import greet
print(g is greet)             # True    the SAME module object
```

| Style | When to use |
|-------|-------------|
| `import module` | Default. The origin stays visible: `math.sqrt(4)` |
| `import module as short` | Conventional abbreviations: `import numpy as np` |
| `from module import name` | A few names used a lot; keeps lines short |
| `from module import *` | Almost never (interactive experiments only) |

### Does `import` copy the code each time?

No. The module is **run once**, then cached. Importing it again just returns the already-loaded module (Lesson 60 explains the cache):

```python
import greet
import greet          # no second "greet module is running" line
```

---

## 3. What counts as a module name

The module name is the filename without `.py`, and it must be a valid identifier to be importable with `import`:

```text
greet.py       →  import greet          ✅
my-tool.py     →  can't be imported normally (hyphen)       ❌
2fast.py       →  can't start with a digit                  ❌
```

Use lowercase letters, digits and underscores: `report_builder.py`.

---

## 4. Packages: folders of modules

When you have many modules, group them in a folder. A folder that Python treats as importable is a **package**.

Here is a small project layout we will use through the next lessons:

```text
project/
├── main2.py
└── shop/
    ├── __init__.py
    ├── cart.py
    ├── report.py
    └── utils/
        ├── __init__.py
        └── money.py
```

Create the folders and empty files from CMD:

```bat
mkdir shop\utils
type nul > shop\__init__.py
type nul > shop\utils\__init__.py
```

(`type nul > file` creates an empty file in CMD. Then create `cart.py`, `report.py` and `money.py` in your editor.)

The contents:

```python
# shop/utils/money.py
def fmt(x):
    return f"${x:.2f}"
```

```python
# shop/cart.py
print("shop.cart running")
from .utils.money import fmt

class Cart:
    def __init__(self):
        self.items = []

    def total_text(self):
        return fmt(sum(self.items))
```

```python
# shop/__init__.py
print("shop/__init__ running")
from .cart import Cart

__all__ = ["Cart"]
```

```python
# main2.py
import shop
print("imported shop")

c = shop.Cart()
c.items += [1.5, 2]
print(c.total_text())

import shop.utils.money
print(shop.utils.money.fmt(3))

from shop.utils import money
print(money.__name__, money.__package__)
```

Running `python main2.py` prints:

```text
shop/__init__ running
shop.cart running
imported shop
$3.50
$3.00
shop.utils.money shop.utils
```

Read the order: importing `shop` ran `shop/__init__.py` first, which imported `shop.cart`, which in turn imported `shop.utils.money`. The `imported shop` line only came after all of that.

### What `__init__.py` does

- Its presence marks the folder as a (regular) package.
- Its code **runs when the package is first imported**.
- Whatever names it defines become attributes of the package: because `__init__.py` did `from .cart import Cart`, you can write `shop.Cart` instead of `shop.cart.Cart`.
- It is the right place to expose the package's public interface. Keep it light (heavy work here slows every import).

```python
import shop
print(shop.__name__)                      # shop
print(shop.__package__)                   # shop
print(shop.__file__)                      # ...\shop\__init__.py
print(shop.__path__)                      # where its submodules are searched
```

### Dotted names mirror folders

```text
shop                   →  shop/__init__.py
shop.cart              →  shop/cart.py
shop.utils             →  shop/utils/__init__.py
shop.utils.money       →  shop/utils/money.py
```

### Namespace packages (a folder without `__init__.py`)

Since Python 3.3 a folder without `__init__.py` can still be imported:

```python
import nspkg, nspkg.mod
print(nspkg.__file__)       # None
```

This is called a *namespace package*. It has no `__file__` and no initialisation code. It exists mostly for splitting one package across several locations. **For your own projects, always add `__init__.py`**. It is clearer and avoids surprises (tools and test runners behave better).

---

## 5. Controlling what `from package import *` exports

`__all__` is a list of names that `import *` should bring in:

```python
# star.py
__all__ = ["a"]
a = 1
b = 2
_c = 3
```

```python
from star import *
print("a" in dir(), "b" in dir())      # True False
```

Without `__all__`, `import *` brings in every name **not starting with an underscore**:

```python
# star2.py
a = 1
_c = 3
b = 2
```

```python
from star2 import *
print("a" in dir(), "b" in dir(), "_c" in dir())    # True True False
```

`__all__` also documents your public interface for readers and tools. But `import *` itself is discouraged: you can't tell where a name came from, and it can silently overwrite names you already have.

---

## 6. Absolute and relative imports

Inside a package there are two ways to refer to a sibling module.

**Absolute import:** the full dotted path from the top of the project:

```python
# inside shop/cart.py
from shop.utils.money import fmt
```

**Relative import:** relative to the current module's position, using dots:

```python
# inside shop/cart.py
from .utils.money import fmt       # "." = the package this file lives in (shop)
from . import report               # a sibling module
from .. import something           # ".." = the parent package
```

| Dots | Meaning |
|------|---------|
| `.` | the current package |
| `..` | the parent package |
| `...` | the grandparent package |

Absolute imports are clearer and are the style most guides recommend. Relative imports keep working if you rename the top-level package. Pick one style and be consistent.

### ⚠️ A relative import only works inside a package

Run the file directly as a script and the relative import fails:

```bat
python shop\report.py
```

```text
ImportError: attempted relative import with no known parent package
```

Why? When you run a file as a script, Python gives it the name `__main__` and no package. A relative import needs to know which package it belongs to. The fix is to run it **as part of the package**, from the project's root folder, using `-m` (module):

```bat
python -m shop.report
```

Here is `shop/report.py` for that:

```python
# shop/report.py
from .utils.money import fmt

def show():
    return fmt(10)

if __name__ == "__main__":
    print("report run directly via -m:", show(), __name__, __package__)
```

```text
shop/__init__ running
shop.cart running
report run directly via -m: $10.00 __main__ shop
```

Note that `shop/__init__.py` ran first, then `report` ran with `__name__ == "__main__"` and `__package__ == "shop"`, which is what lets the relative import succeed. (`__name__ == "__main__"` is Lesson 61.)

---

## 7. How Python finds your modules

When you write `import greet`, where does Python look? In the folders listed in **`sys.path`**, in order. We study the full mechanism in Lesson 60. For now the key facts:

1. The **folder of the script you ran** is first. That is why `import greet` worked when `greet.py` sat next to `main1.py`.
2. Then folders from the `PYTHONPATH` environment variable, if set.
3. Then the standard library, and the `site-packages` folder where installed packages live.

```python
import sys
print(sys.path[0])       # the folder of the running script
```

This is also why the project layout matters: run commands **from the project root** so that `import shop` finds the `shop` folder.

---

## 8. Good habits for organising code

- One module = one cohesive idea (`money.py`, not `stuff.py`).
- Keep modules small enough that a reader can hold them in their head.
- Avoid module names that clash with the standard library (Lesson 60 shows the nasty bug when you do).
- Put reusable logic in modules and keep scripts thin (Lesson 61).
- Group related modules into a package; expose the public pieces in `__init__.py`.
- Put imports at the **top** of the file, grouped as: standard library, third-party, your own (separated by blank lines).

```python
import json                      # standard library
import sys

import requests                  # third-party (installed with pip)

from shop.utils.money import fmt     # your own code
```

---

## ✅ Takeaways

- A **module** is a `.py` file; importing it runs the file once and gives you a module object whose attributes are its top-level names.
- A **package** is a folder of modules, normally with an `__init__.py`.
- `__init__.py` runs on first import and can expose the package's public names.
- `import x`, `import x as y`, `from x import a, b`. Avoid `import *`.
- `__all__` controls what `import *` exports and documents the public interface.
- Absolute imports (`from shop.utils.money import fmt`) are clearest. Relative imports (`from .utils.money import fmt`) work only inside a package.
- Run package code from the project root with `python -m package.module`.
- Never run a file with relative imports as a plain script.

---

## 🎯 Checkpoint 59

**Q1**

```python
# greet.py
print("greet running")
message = "hello"

# main.py
import greet
import greet
print(greet.message)
```

**Q2**

```python
import greet as g
import greet
print(g is greet)
```

**Q3 — map the dotted name to a file** in the layout from section 4:

a) `shop.cart`
b) `shop.utils`
c) `shop.utils.money`

**Q4**

```python
# star.py
__all__ = ["a"]
a = 1
b = 2

# elsewhere
from star import *
print("a" in dir(), "b" in dir())
```

**Q5 — what happens, and why?**

```bat
python shop\report.py
```

where `report.py` begins with `from .utils.money import fmt`.

**Q6 — explain in words:** What is the job of `__init__.py`?

**Q7 — explain in words:** Why is `from module import *` discouraged?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
greet running
hello
```

The module runs only once, even though it is imported twice.

**Q2**

```text
True
```

Both names refer to the same cached module object.

**Q3**

a) `shop/cart.py` b) `shop/utils/__init__.py` c) `shop/utils/money.py`

**Q4**

```text
True False
```

**Q5**

`ImportError: attempted relative import with no known parent package`. Run as a script, the file is `__main__` with no package, so the relative import can't be resolved. Run `python -m shop.report` from the project root instead.

**Q6**

It marks the folder as a package, runs once when the package is first imported, and can define or re-export names so users can import them directly from the package.

**Q7**

You can't tell where a name came from, it can silently overwrite existing names, and tools can't analyse it well. Explicit imports make code readable and predictable.

</details>

---

**Next: import mechanics.** We know how to import. Now let's see what Python actually does, and the traps hidden in it.

---

# Lesson 60 — Imports and Import Mechanics

`import greet` looks like one simple line. Behind it, Python searches, loads, runs, caches and binds. Knowing the steps explains a whole family of mysterious bugs: modules that run twice, edits that don't take effect, circular imports, and files that mysteriously "break" the standard library.

---

## 1. What `import x` does, step by step

```text
1. Is "x" already in sys.modules?        YES → use the cached module. Done.
                                          NO  ↓
2. FIND it: ask each "finder" where x lives (searching sys.path for files).
3. LOAD it: create an empty module object.
4. Put it in sys.modules["x"]   ← before running (this matters for circular imports)
5. RUN the module's code, filling the module's namespace.
6. BIND the name "x" in the importing scope to the module object.
```

### `sys.modules`: the cache

```python
import sys
import greet

print("greet" in sys.modules)         # True
print(type(sys.modules["json"]).__name__ if "json" in sys.modules else "not loaded")
```

`sys.modules` is a dictionary from module name to module object. Every import checks it first. This is why:

- importing twice does not re-run the module,
- all parts of your program share **one** copy of each module (a module is effectively a singleton, which is why a module-level variable is a decent place for shared state).

### The finders

The finding step is done by a list of "finders" in `sys.meta_path`. In a typical installation it contains (among others) one for built-in modules, one for frozen modules, and the **path-based finder**, which searches the folders in `sys.path`:

```python
import sys
print(sys.meta_path)
```

The path-based finder is the one you deal with most. It walks `sys.path` in order and takes the **first** match.

---

## 2. `sys.path`: the search order

```python
import sys
for p in sys.path:
    print(p)
```

Typical contents, in order:

1. The folder containing the script you ran (an empty string `''` when you start the interactive shell or use `python -c`).
2. Folders from the `PYTHONPATH` environment variable.
3. The standard library folders.
4. `site-packages`, where `pip` installs things.

The first match wins. That has an important consequence.

### Adding a folder temporarily with `PYTHONPATH` (CMD)

```bat
set PYTHONPATH=C:\libs\extra
python myscript.py
```

`set` in CMD lasts for that terminal session only. Prefer proper packaging (Lessons 62–63) over editing `PYTHONPATH`, but this is useful for quick experiments.

---

## 3. ⚠️ The classic bug: shadowing a standard-library module

Because your script's folder comes **first** in `sys.path`, a file of yours with the same name as a standard-library module hides the real one.

Create `random.py` in your project:

```python
# random.py
print("MY random.py")
```

and `shadow.py` next to it:

```python
# shadow.py
import random
print(random.__file__.endswith("random.py"), hasattr(random, "randint"))
```

```text
MY random.py
True False
```

Python imported *your* `random.py`, which has no `randint`. Code that expects the real `random` breaks with confusing errors, such as `AttributeError: module 'random' has no attribute 'randint'`.

Common victims: `random.py`, `email.py`, `json.py`, `test.py`, `string.py`, `typing.py`, `logging.py`, `socket.py`, `queue.py`.

**Fix:** rename your file (and delete the stale `__pycache__` folder). **Prevention:** never name a file after a standard-library module. If in doubt, check with:

```python
import importlib.util
print(importlib.util.find_spec("json") is not None)        # True: it exists
print(importlib.util.find_spec("nope_nope"))               # None: it doesn't
```

---

## 4. Import errors and what they mean

```python
import nothing_here
# ModuleNotFoundError: No module named 'nothing_here'
```

`ModuleNotFoundError` (a subclass of `ImportError`, Lesson 53): Python could not find the module at all. Typical causes: a typo, the package isn't installed (in the **current** environment, see Lesson 62), or the file isn't on `sys.path`.

```python
from greet import nothing
# ImportError: cannot import name 'nothing' from 'greet' (.../greet.py)
```

`ImportError`: the module was found, but it does not contain that name. Typical causes: a typo, a name that was renamed, or a **circular import** (section 6).

---

## 5. Modules run once, so edits need a restart

Because of the cache, changing a module's file while your program is running has no effect on already-imported code.

```python
# rl.py
import counter_mod, importlib, time
print(counter_mod.value)             # 1

time.sleep(1.1)
open("counter_mod.py", "w").write("value = 2\n")   # change the file

import counter_mod as c2
print(c2.value, c2 is counter_mod)   # 1 True   ← still the cached object

importlib.reload(counter_mod)        # explicitly re-run the module
print(counter_mod.value, c2.value)   # 2 2
```

`importlib.reload(module)` re-executes the module's code **in the same module object**. So everything that holds that module sees the update. It is meant for experimentation in an interactive session.

### ⚠️ `reload` doesn't update names copied with `from`

```python
import importlib, counter_mod
from counter_mod import value        # value is now a separate reference

# ... the file changes to "value = 3" ...
importlib.reload(counter_mod)
print(value, counter_mod.value)      # old value, 3
```

`from counter_mod import value` bound a new name pointing at the *old object*. Reloading rebinds `counter_mod.value`, but not your copy (Phase 2, Lesson 23: names point to objects; re-assigning one doesn't move the others).

The same logic explains why `from module import name` gives you a **snapshot of the binding** at import time. If the module later rebinds its own `name`, your copy won't follow. Importing the module itself (`import module`; `module.name`) always looks up the current value.

---

## 6. Circular imports

Two modules that import each other cause trouble, and it all comes down to steps 4 and 5 above: a module is put in `sys.modules` **before it finishes running**.

```python
# a.py
print("a start")
import b
print("a end")
def fa(): return "fa"
```

```python
# b.py
print("b start")
import a
print("b end, a has fa?", hasattr(a, "fa"))
def fb(): return "fb"
```

Run `python a.py`:

```text
a start
b start
a start
a end
b end, a has fa? True
a end
```

Whoa: `a start` printed **twice**. Because the script you run is named `__main__`, not `a`. So when `b` does `import a`, Python doesn't find `a` in `sys.modules` (it only knows `__main__`), and it runs `a.py` again as a separate module called `a`. A very common surprise.

Now the dangerous variety: use names with `from ... import` during the cycle.

```python
# c1.py
from c2 import f2
def f1(): return "f1"
```

```python
# c2.py
from c1 import f1
def f2(): return "f2"
```

Importing `c1`:

1. Python starts running `c1`; `c1` is in `sys.modules` but still empty (it is stuck on line 1).
2. `c1` imports `c2`; Python starts running `c2`.
3. `c2` asks `c1` for `f1` — but `c1` hasn't reached `def f1` yet.

```text
ImportError: cannot import name 'f1' from 'c1' ...
```

(The wording after the name differs between Python versions; many say *"from partially initialized module 'c1' (most likely due to a circular import)"*. That phrase is the giveaway.)

### How to fix circular imports

| Fix | How |
|-----|-----|
| **Restructure** (best) | Move the shared pieces into a third module that both import; or merge the two modules. A cycle usually signals a design problem. |
| `import module` instead of `from module import name` | The module object exists even if incomplete; names are looked up only when used (at call time), by which point both have finished loading. |
| Import inside the function | Delays the import until it's needed. |

The second fix in action:

```python
# cs1.py
import cs2
def f1(): return "f1"
def use(): return cs2.f2()
```

```python
# cs2.py
import cs1
def f2(): return "f2"
def use(): return cs1.f1()
```

```python
import cs1, cs2
print(cs1.use(), cs2.use())       # f2 f1
```

It works because neither module touches a name from the other at import time, only inside functions that run later.

---

## 7. Imports inside functions

```python
def to_json(data):
    import json                 # runs the import when the function is called
    return json.dumps(data)
```

- The first call does the import work; later calls find the module in `sys.modules`, a fast lookup.
- Reasons to do it: break a circular import; avoid slow or optional heavy dependencies unless needed.
- Reason not to: it hides the module's dependencies from the top of the file. Default to top-level imports.

---

## 8. `__pycache__` and `.pyc` files

After importing, you will see a `__pycache__` folder:

```text
__pycache__/
    greet.cpython-313.pyc
```

Python translates your source into **bytecode** (instructions for its virtual machine) and saves it as `.pyc` so the next import can skip the translation. It's purely a speed-up, safe to delete, and should not be committed to version control (add `__pycache__/` to `.gitignore`). Python compares the source file's timestamp and size with what is stored in the `.pyc` to decide when it is stale.

(The `.pyc` is not what makes the script *run* faster once it's loaded. It only speeds up *starting*.)

---

## 9. Importing by name at runtime

When the module name is only known while running (plugins, configuration), use `importlib`:

```python
import importlib

m = importlib.import_module("json")
print(m.__name__)                  # json
print(m.dumps([1]))                # [1]
```

This does exactly what the `import` statement does, but with the name as a string.

---

## 10. Quick diagnostic checklist

When an import misbehaves:

```text
ModuleNotFoundError      → Is it installed in THIS environment?  Is the folder on sys.path?  Typo?
cannot import name       → Does the module really define it?  Circular import?  Name shadowing?
Module has no attribute  → Did you shadow a standard-library module with your own file?
Code runs twice          → Importing the entry script by name creates a second copy ("__main__" vs name).
Edits not applied        → The old module is cached in sys.modules. Restart (or reload while experimenting).
```

Two printing aids:

```python
import mymodule
print(mymodule.__file__)           # WHICH file did Python actually load?
```

```bat
python -c "import sys; print(sys.executable)"
python -c "import sys; print('\n'.join(sys.path))"
```

---

## ✅ Takeaways

- `import x`: check `sys.modules` → find (search `sys.path`) → create module → cache it → **run its code once** → bind the name.
- `sys.path` is searched in order and the first match wins; the script's folder is first.
- A file named like a standard-library module (`random.py`, `json.py`) **shadows** it, a classic source of strange errors.
- `ModuleNotFoundError` = not found at all. `ImportError: cannot import name` = found, but the name isn't there (often a circular import).
- Modules are cached: re-importing does not re-run them. `importlib.reload` re-runs; `from m import x` copies the binding and won't follow later changes.
- Circular imports: restructure, or `import module` and use names later, or import inside functions.
- `.pyc` files in `__pycache__` are a harmless, ignorable cache.

---

## 🎯 Checkpoint 60

**Q1**

```python
# counter_mod.py
print("loading counter_mod")
value = 1

# main.py
import counter_mod
import counter_mod
from counter_mod import value
print(value)
```

**Q2 — what is wrong?** You create `random.py` in your project folder to test something, and later `import random; random.randint(1, 6)` raises `AttributeError: module 'random' has no attribute 'randint'`. Why, and what do you do?

**Q3 — diagnose each message:**

a) `ModuleNotFoundError: No module named 'requests'`
b) `ImportError: cannot import name 'f1' from partially initialized module 'c1' (most likely due to a circular import)`
c) `ImportError: cannot import name 'nothing' from 'greet'`

**Q4**

```python
import importlib
import counter_mod
from counter_mod import value
# the file is edited so that value = 3
importlib.reload(counter_mod)
print(value, counter_mod.value)
```

(Assume the file previously had `value = 2`.)

**Q5 — explain in words:** Why does `a start` print twice when you run `python a.py` and `a.py` is part of a circular import?

**Q6 — explain in words:** Why is `import module` safer than `from module import name` when two modules import each other?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
loading counter_mod
1
```

It loads only once.

**Q2**

Python searches the script's folder first, so `import random` finds your `random.py` instead of the standard library's. Rename your file to something else, and delete the stale `__pycache__` folder.

**Q3**

a) The package isn't installed in the environment running this Python (or there's a typo): install it with pip in the right environment (Lesson 62). b) A circular import between modules. c) The module `greet` was found but it doesn't define `nothing` (typo, renamed or missing).

**Q4**

```text
2 3
```

`value` is the old binding copied by `from`; `counter_mod.value` is the reloaded one.

**Q5**

The script you run is named `__main__`, not `a`. When `b` runs `import a`, Python doesn't find `a` in `sys.modules`, so it loads and runs `a.py` again as a second module named `a`.

**Q6**

`import module` only needs the module object to exist, and it does as soon as loading begins. Names are looked up later when the code runs, by which time both modules have finished loading. `from module import name` needs the name to exist at import time, which may not be true yet in the middle of a cycle.

</details>

---

**Next: `__name__ == "__main__"`.** You've seen that a file can be run or imported. Now we'll make a file behave correctly in both situations.

---

# Lesson 61 — `if __name__ == "__main__"`

You have probably already copied this line from tutorials:

```python
if __name__ == "__main__":
    main()
```

This lesson explains exactly what it does and why every serious script has it.

---

## 1. A file can be used in two ways

```text
Run it:       python tool.py          →  the file is the PROGRAM
Import it:    import tool             →  the file is a LIBRARY
```

Python tells the file which situation it's in through the built-in variable **`__name__`**:

| How the file is used | Value of `__name__` inside the file |
|----------------------|-------------------------------------|
| Run directly (`python tool.py`, `python -m tool`) | `"__main__"` |
| Imported by something else | The module's own name, such as `"tool"` |

---

## 2. Seeing it

Save as `tool.py`:

```python
def main():
    print("running main")
    return 0

print("tool __name__ =", __name__)

if __name__ == "__main__":
    import sys
    sys.exit(main())
```

Run it:

```bat
python tool.py
```

```text
tool __name__ = __main__
running main
```

Now import it from another file, `use_tool.py`:

```python
import tool
print("imported; not run")
```

```bat
python use_tool.py
```

```text
tool __name__ = tool
imported; not run
```

The same file printed a different `__name__` each time, and `main()` ran **only** when the file was the program.

---

## 3. Why it matters

Without the guard, any top-level code runs on import:

```python
# util.py  ❌ no guard
def helper():
    ...

print(helper())            # runs when anyone imports util!
launch_server()            # starts a server on import!
```

Importing the module for its functions would also trigger all of that. With the guard:

```python
# util.py  ✅
def helper():
    ...

def main():
    print(helper())
    launch_server()

if __name__ == "__main__":
    main()
```

Importing `util` just defines functions. Running it does the work.

Other benefits:

- **Testing:** test files can import your functions without side effects.
- **Reuse:** a script can double as a library.
- **Tools:** documentation generators and test collectors import your files; the guard prevents them from running your program.

---

## 4. The recommended shape of a script

```python
"""One-line description of what this script does."""

import sys


def process(data):
    ...


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    # parse arguments, call process(), print results
    return 0                      # exit status


if __name__ == "__main__":
    sys.exit(main())
```

Why this shape:

1. Real work lives in functions, which can be imported and tested.
2. `main()` is the single entry point.
3. It returns an exit status, and `sys.exit(...)` passes it to the operating system. `0` means success; non-zero means failure. Batch files and CI tools rely on it.

Check the status in CMD:

```bat
python tool.py
echo %ERRORLEVEL%
```

```text
tool __name__ = __main__
running main
0
```

`%ERRORLEVEL%` holds the exit code of the last command in CMD.

`sys.exit(main())` raises `SystemExit` (Lesson 53, a `BaseException` and not an `Exception`), which is how the program ends cleanly with the given code.

---

## 5. Command-line arguments: a first look

`sys.argv` is the list of arguments after `python`:

```python
# args.py
import sys
print(sys.argv)
```

```bat
python args.py hello 42
```

```text
['args.py', 'hello', '42']
```

`sys.argv[0]` is the script name; the rest are strings. For anything beyond a couple of simple arguments, the standard library's `argparse` module handles flags, help text and type conversion; you will meet it as needed.

---

## 6. Running a package: `python -m`

You met `-m` in Lesson 59. It runs a module **by its dotted name**, as the program, with its package context intact:

```bat
python -m shop.report
```

Inside, `__name__` is `"__main__"` and `__package__` is `"shop"` (so relative imports work).

### `__main__.py`: making a package runnable

If a package contains a file named `__main__.py`, then `python -m package` runs it:

```text
pkgm/
├── __init__.py
└── __main__.py
```

```python
# pkgm/__main__.py
print("pkgm.__main__ running, __name__ =", __name__)
```

```bat
python -m pkgm
```

```text
pkgm.__main__ running, __name__ = __main__
```

That is how tools like `python -m venv`, `python -m pip` and `python -m http.server` work: each is a package or module with a `__main__` entry point.

---

## 7. ⚠️ A subtle trap: circular imports with the entry script

As Lesson 60 showed, a script run directly is `__main__`. If another module imports it **by name**, Python loads a **second copy** and the code at the top level runs twice. Keep the entry script as a thin launcher that nothing else imports. Put shared logic in modules the script imports.

---

## 8. ⚠️ Windows and `multiprocessing` need the guard

On Windows, Python's `multiprocessing` starts new processes by importing the main module again (the "spawn" method). Without the guard, each child would re-run your top-level code, which would start more children, and so on.

```python
import multiprocessing

def work(n):
    return n * n

if __name__ == "__main__":                 # ← required on Windows
    with multiprocessing.Pool(2) as pool:
        print(pool.map(work, [1, 2, 3]))
```

```text
[1, 4, 9]
```

Without the guard, the children re-run the process-creating code and Python stops them with an error that mentions the *bootstrapping phase*:

```text
RuntimeError:
        An attempt has been made to start a new process before the
        current process has finished its bootstrapping phase.

        This probably means that you are not using fork to start your
        child processes and you have forgotten to use the proper idiom
        in the main module:

            if __name__ == '__main__':
                freeze_support()
                ...
```

(Linux normally starts processes with "fork", so this error is a Windows-and-macOS surprise for people who develop elsewhere. Windows always uses "spawn".) Since you develop on Windows, treat the guard as mandatory in any script that creates processes.

---

## 9. What if I forget it?

For tiny throwaway scripts nothing breaks. The guard starts to matter when:

- the file might be imported (by you, a test, or a tool),
- you use `multiprocessing` on Windows,
- other code reuses your functions.

It costs two lines, so make it a habit.

---

## ✅ Takeaways

- `__name__` is `"__main__"` when a file is run directly, and the module's name when imported.
- `if __name__ == "__main__":` makes a file work as both a program and a library.
- Put real logic in functions, with a `main()` entry point, and finish with `sys.exit(main())`.
- Exit status `0` means success. In CMD, read it with `%ERRORLEVEL%`.
- `sys.argv` holds the command-line arguments (as strings); use `argparse` for more.
- `python -m package.module` runs a module within its package; a `__main__.py` makes a package runnable with `python -m package`.
- On Windows, `multiprocessing` requires the guard.

---

## 🎯 Checkpoint 61

**Q1**

```python
# tool.py
print("name:", __name__)
if __name__ == "__main__":
    print("running as program")

# other.py
import tool
print("imported")
```

What does each of these print?

```bat
python tool.py
python other.py
```

**Q2**

What exit code is printed here?

```python
# tool.py
import sys
def main():
    return 3
if __name__ == "__main__":
    sys.exit(main())
```

```bat
python tool.py
echo %ERRORLEVEL%
```

**Q3**

```python
# args.py
import sys
print(sys.argv)
```

```bat
python args.py hello 42
```

**Q4 — explain in words:** Why does importing a module with no guard sometimes launch the whole program?

**Q5 — explain in words:** Why is `main()` returning a status code and `sys.exit(main())` useful?

**Q6 — explain in words:** Why is the guard essential for `multiprocessing` scripts on Windows?

<details>
<summary><b>Show answers</b></summary>

**Q1**

`python tool.py`:

```text
name: __main__
running as program
```

`python other.py`:

```text
name: tool
imported
```

**Q2**

```text
3
```

**Q3**

```text
['args.py', 'hello', '42']
```

**Q4**

Importing a module executes all of its top-level code. Without the guard, the code that starts the program is top-level, so it runs on import.

**Q5**

The status code tells the operating system, batch files and CI tools whether the program succeeded (`0`) or failed (non-zero), so other tools can react. Keeping `main()` as a function also makes it testable.

**Q6**

On Windows, new processes are started by importing the main module again. Without the guard, that import re-runs the process-creating code in every child, causing runaway process creation or errors.

</details>

---

**Next: virtual environments.** We've organised our own code. Now: how do we keep *other people's* code (installed packages) under control?

---

# Lesson 62 — Virtual Environments

Your own code is organised. Now think about the code you didn't write: `requests`, `fastapi`, `pandas`, an agent framework. Where does it live, and what happens when two projects need different versions of the same package?

A **virtual environment** is the standard answer.

---

## 1. The problem

When you run `pip install requests` with no virtual environment, the package goes into the **single global location** of your Python installation. Every project on your machine shares it.

```text
Project A needs  library X  version 1.x
Project B needs  library X  version 2.x

Global Python can hold only ONE version of X.   ← conflict
```

Other problems with installing everything globally:

- Upgrading a package for one project can silently break another.
- You can't tell which packages a given project actually needs.
- A colleague (or a server) can't recreate your setup.
- You need administrator rights for some installs, and you pollute your system Python.

---

## 2. The idea

A virtual environment is a **private folder containing its own Python executable and its own `site-packages`**. Each project gets its own folder, so each has its own set of installed packages, independent of every other project and of the global installation.

```text
Global Python           (leave it alone)
Project A/.venv   →     its own Python + requests 2.x
Project B/.venv   →     its own Python + requests 3.x
```

---

## 3. Creating one

From the project folder, in **CMD**:

```bat
python -m venv .venv
```

- `python -m venv` runs the standard-library `venv` module.
- `.venv` is the folder name. It's a widely used convention (hidden in many tools and recognised by editors). You will also see `venv` or `env`.

If you have several Python versions on Windows, the `py` launcher lets you choose one:

```bat
py -0
py -3.13 -m venv .venv
```

(`py -0` lists the installed versions.)

### What's inside (Windows layout)

```text
.venv\
├── Include\
├── Lib\
│   └── site-packages\        ← packages you install go here
├── Scripts\
│   ├── activate.bat          ← activation script for CMD
│   ├── Activate.ps1          ← activation script for PowerShell
│   ├── deactivate.bat
│   ├── python.exe            ← this environment's Python
│   └── pip.exe
└── pyvenv.cfg                ← a small settings file
```

(On Linux and macOS the folders are named `bin` and `lib` instead of `Scripts` and `Lib`.)

`pyvenv.cfg` is a tiny text file that records where the base Python lives. Its main lines look like this:

```text
home = C:\Python313
include-system-site-packages = false
version = 3.13.x
```

`include-system-site-packages = false` is what keeps the environment isolated: packages in the global installation are **not** visible inside it.

---

## 4. Activating it

Activation makes the *current terminal* use this environment's Python.

**CMD:**

```bat
.venv\Scripts\activate.bat
```

Your prompt gains a prefix:

```text
(.venv) C:\projects\myapp>
```

From now on, `python` and `pip` in this terminal refer to the environment's own copies. To leave:

```bat
deactivate
```

**PowerShell** (only if you use PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell refuses with an error about scripts being disabled on this system, that is its *execution policy*. You can allow local scripts for your user (**PowerShell** command):

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

CMD has no such restriction, which is one reason `activate.bat` is the smoother route.

### What does activation actually do?

Almost nothing magical:

1. It puts `.venv\Scripts` at the **front** of your `PATH`, so typing `python` finds the environment's `python.exe` first.
2. It sets the variable `VIRTUAL_ENV`.
3. It changes the prompt.

You can see the effect in CMD:

```bat
where python
```

```text
C:\projects\myapp\.venv\Scripts\python.exe
C:\Python313\python.exe
```

The first line is the one that runs. And:

```bat
echo %VIRTUAL_ENV%
```

---

## 5. How does Python know it's in a virtual environment?

When the environment's `python.exe` starts, it finds `pyvenv.cfg` next to itself and sets up its paths accordingly. Two built-in values tell you where you are:

```python
import sys
print(sys.prefix)         # the environment folder (…\.venv)
print(sys.base_prefix)    # the underlying Python installation
print(sys.prefix != sys.base_prefix)     # True inside a venv
```

Run that from inside an activated environment and the first two lines differ. Outside one, they're identical. That comparison is the standard test for "am I in a venv?".

This is also why packages installed in the environment land in *its* `site-packages`:

```bat
python -c "import sys; print(sys.executable)"
```

prints the path of `…\.venv\Scripts\python.exe`.

---

## 6. You don't need to activate

Activation is a convenience. You can always call the environment's Python directly:

```bat
.venv\Scripts\python.exe myscript.py
.venv\Scripts\python.exe -m pip install requests
```

This is handy in batch files, scheduled tasks and editor settings, where nobody is around to activate anything.

---

## 7. Using `python -m pip`

Always install with:

```bat
python -m pip install requests
```

rather than bare `pip install requests`. The `-m` form guarantees that the `pip` belonging to **that** `python` is used. A bare `pip` on your `PATH` might belong to a different Python, and then the package gets installed somewhere you didn't intend (a very common source of "I installed it but it says ModuleNotFoundError").

A quick sanity check when in doubt:

```bat
python -m pip --version
```

It prints the path of the pip in use. It should be inside your `.venv`.

---

## 8. Rules of good practice

| Rule | Why |
|------|-----|
| One environment **per project** | Isolation |
| Create it **inside** the project folder (`.venv`) | Easy to find; editors detect it |
| **Don't commit** it (`.venv/` in `.gitignore`) | It's large, machine-specific, and recreatable |
| **Don't move or rename** the folder | Scripts inside contain absolute paths; create a fresh one instead |
| Record dependencies in a file (Lesson 63) | So you or anyone can rebuild it |
| Delete and rebuild freely | It's disposable by design |

Delete an environment in CMD:

```bat
rmdir /s /q .venv
```

A `.gitignore` for a Python project typically includes:

```text
.venv/
__pycache__/
*.pyc
```

---

## 9. Editors

An editor needs to know which interpreter to use, otherwise it may show "import could not be resolved" for packages you did install. In VS Code, open the Command Palette (`Ctrl+Shift+P`), choose **Python: Select Interpreter**, and pick the one inside `.venv`. Most editors also detect a folder named `.venv` automatically.

---

## 10. Related tools you'll hear about

- **`virtualenv`**: the older third-party tool `venv` was modelled on.
- **`uv`**: a newer, very fast tool that creates environments and installs packages (and can manage Python versions).
- **`pipx`**: installs command-line *applications* each in their own isolated environment, so they don't clash with your projects.
- **`conda`**: a different ecosystem (common in data science) that manages environments and non-Python libraries.

They solve the same isolation problem. `venv` + `pip` comes with Python and is enough to learn the idea thoroughly.

---

## ✅ Takeaways

- A virtual environment is a private folder with its own Python and `site-packages`: one per project, so packages and versions never clash.
- Create it with `python -m venv .venv`; activate it with `.venv\Scripts\activate.bat` (CMD) or `.venv\Scripts\Activate.ps1` (PowerShell).
- Activation only adjusts `PATH`, sets `VIRTUAL_ENV` and changes the prompt. You can instead call `.venv\Scripts\python.exe` directly.
- Inside a venv `sys.prefix != sys.base_prefix`.
- Install with `python -m pip ...` so the right pip is used.
- Never commit `.venv`; never move it; delete and rebuild whenever you like.
- Select the environment's interpreter in your editor.

---

## 🎯 Checkpoint 62

**Q1 — write the CMD commands** to create an environment named `.venv`, activate it, check which `python` is used, and leave it.

**Q2**

```python
import sys
print(sys.prefix != sys.base_prefix)
```

What does this print (a) in a normal terminal with the global Python, (b) inside an activated venv?

**Q3 — diagnose:** You ran `pip install requests`, but `import requests` still gives `ModuleNotFoundError`. Give two likely causes and a fix.

**Q4 — write the command** to run `myscript.py` with the environment's Python **without** activating it.

**Q5 — explain in words:** What does "activating" a virtual environment really do?

**Q6 — explain in words:** Why shouldn't you commit the `.venv` folder to version control?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```bat
python -m venv .venv
.venv\Scripts\activate.bat
where python
deactivate
```

**Q2**

(a) `False`. (b) `True`.

**Q3**

Likely causes: `pip` belongs to a different Python than the one running your script, or you installed into the global Python but the script runs in a virtual environment (or vice versa). Fix: activate the right environment and use `python -m pip install requests`, then confirm with `python -m pip --version`.

**Q4**

```bat
.venv\Scripts\python.exe myscript.py
```

**Q5**

It puts the environment's `Scripts` folder at the front of `PATH`, sets `VIRTUAL_ENV`, and changes the prompt, so that `python` and `pip` in that terminal resolve to the environment's copies. The isolation itself comes from the environment's own `python.exe` and `pyvenv.cfg`.

**Q6**

It is large, specific to one machine (it contains absolute paths), and can be recreated at any time from the recorded dependency list.

</details>

---

**Next: dependency management.** An environment is only useful if we can *describe* what's inside it, and rebuild it anywhere.

---

# Lesson 63 — Dependency Management

Your project uses other people's packages. **Dependency management** is the discipline of recording exactly what you need, installing it reproducibly, and updating it safely.

This lesson uses CMD throughout. Run it inside an activated virtual environment (Lesson 62).

---

## 1. `pip`: the essentials

```bat
python -m pip install requests
python -m pip install "requests==2.32.3"
python -m pip install --upgrade requests
python -m pip uninstall requests
python -m pip list
python -m pip show requests
python -m pip freeze
```

### ⚠️ Quote version specifiers in CMD

In CMD (and in other shells), the characters `<` and `>` mean **redirection**. This line does not do what it looks like:

```bat
python -m pip install requests>=2.31
```

It would install `requests` and write the output into a *file named `=2.31`*. Always wrap the requirement in double quotes:

```bat
python -m pip install "requests>=2.31"
```

---

## 2. Direct and transitive dependencies

Install one package into a fresh environment:

```bat
python -m pip install "requests==2.32.3"
```

and `pip` installs it **plus everything it needs**:

```text
Successfully installed certifi-2026.7.22 charset-normalizer-3.5.2 idna-3.20 requests-2.32.3 urllib3-2.8.0
```

(The versions of the helper packages will differ on your machine and date.)

```bat
python -m pip freeze
```

```text
certifi==2026.7.22
charset-normalizer==3.5.2
idna==3.20
requests==2.32.3
urllib3==2.8.0
```

You asked for **one** package (a *direct* dependency). The other four are *transitive* dependencies: dependencies of your dependency. Your real project may have dozens.

`pip show` reveals the relationships:

```bat
python -m pip show requests
```

```text
Name: requests
Version: 2.32.3
Summary: Python HTTP for Humans.
...
Requires: certifi, charset-normalizer, idna, urllib3
Required-by:
```

`Requires` lists what it depends on. `Required-by` lists what in your environment depends on it. (Output trimmed.)

---

## 3. `requirements.txt`: recording an environment

The simplest approach is to write the installed versions to a text file:

```bat
python -m pip freeze > requirements.txt
type requirements.txt
```

Anyone (or any server) can now rebuild the environment:

```bat
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

`-r` means "install everything listed in this file".

This is **pinning**: recording exact versions (`==`) so you get the same result every time.

> ⚠️ **PowerShell note.** In older Windows PowerShell, the `>` redirection writes the file in UTF-16 encoding, which `pip` may fail to read. If you use PowerShell, write the file with `python -m pip freeze | Out-File -Encoding utf8 requirements.txt` (a **PowerShell** command), or simply use CMD for this step.

### Checking an environment

```bat
python -m pip check
```

```text
No broken requirements found.
```

It reports packages whose requirements aren't satisfied.

```bat
python -m pip list --outdated
```

```text
Package  Version Latest Type
-------- ------- ------ -----
requests 2.32.3  2.34.2 wheel
```

It shows what newer versions exist (the numbers will differ by when you run it).

---

## 4. Version specifiers

A requirement line has a package name and an optional constraint:

| Specifier | Meaning |
|-----------|---------|
| `requests` | Any version |
| `requests==2.32.3` | Exactly this version |
| `requests>=2.31` | This or newer |
| `requests>=2.31,<3` | At least 2.31 but below 3 (comma means AND) |
| `requests!=2.5` | Anything except 2.5 |
| `requests~=2.32` | "Compatible release": `>=2.32` and `<3.0` |
| `requests~=2.32.3` | "Compatible release": `>=2.32.3` and `<2.33` |
| `requests==2.*` | Any 2.x version |

Checking the compatible-release rule: with `~=2.32`, versions 2.32 and 2.99 are accepted but 2.31 and 3.0 are not; with `~=2.32.3`, 2.32.9 is accepted but 2.33.0 is not. The rule of thumb: `~=` lets the **last** number you wrote move up, but not the one before it.

### Semantic versioning (the convention behind this)

Most packages number their releases `MAJOR.MINOR.PATCH`:

```text
2.32.3
│  │  └── PATCH: bug fixes only
│  └───── MINOR: new features, backwards compatible
└──────── MAJOR: breaking changes allowed
```

So `>=2.31,<3` means "any release with the same major version", the usual safe range. (Not every project follows the convention perfectly.)

---

## 5. Two kinds of lists: what you *need* vs what you *got*

This is the key distinction in dependency management:

| | Purpose | Contents | Written by |
|---|---------|----------|-----------|
| **Requirements (abstract)** | What my project needs | `requests>=2.31,<3` (loose, direct only) | You |
| **Lock / pinned (concrete)** | Exactly what to install to reproduce | `requests==2.32.3`, `idna==3.20`, … (exact, includes transitive) | A tool |

`pip freeze` produces the second kind, but mixes together direct and transitive packages, so you can't tell which ones you actually chose. For small projects that's fine. For larger ones, keep the two separate.

---

## 6. `pyproject.toml`: the modern project file

Modern Python projects describe themselves in a single file, `pyproject.toml` (TOML is a simple configuration file format):

```toml
[project]
name = "myapp"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = [
    "requests>=2.31,<3",
]

[project.optional-dependencies]
dev = [
    "pytest>=8",
]
```

- `dependencies`: the direct runtime requirements, as loose ranges.
- `optional-dependencies`: named extras. Here a `dev` group for tools used only during development (testing, formatting).
- `requires-python`: the Python versions the project supports.

Install your project and its dependencies in *editable* mode, so changes to your source take effect without reinstalling:

```bat
python -m pip install -e .
python -m pip install -e ".[dev]"
```

(The quotes around `".[dev]"` protect the square brackets in some shells. Use them in PowerShell, and they're harmless in CMD.)

> `requirements.txt` still has its place: it is the simplest way to pin a **deployed** environment. A common arrangement: `pyproject.toml` states what the project needs, and a generated pinned file records what was actually installed.

---

## 7. Lock files and tools that manage everything

Writing and updating pinned files by hand gets tedious. Tools automate it:

| Tool | What it does |
|------|--------------|
| `pip-tools` (`pip-compile`) | Turns loose requirements into a fully pinned file |
| `uv` | Very fast installer and project manager; creates environments, resolves, and writes a lock file |
| `poetry`, `pdm`, `hatch` | Project managers that keep `pyproject.toml` and a lock file in sync |

A **lock file** records exact versions of every package (direct and transitive), and often file hashes, so every machine installs the identical set. Whichever tool you choose later, the ideas in this lesson (direct vs transitive, loose vs pinned, dev vs runtime) are the same.

---

## 8. Good habits

1. **One environment per project** (Lesson 62).
2. **Commit** `pyproject.toml` / `requirements.txt` (and lock file). **Don't commit** `.venv`.
3. **Pin for applications** you deploy; use **ranges for libraries** other people will install (pinning a library's dependencies exactly forces conflicts on its users).
4. **Separate dev dependencies** from runtime ones.
5. **Update deliberately**: use `pip list --outdated`, upgrade one thing at a time, run your tests.
6. **Install only packages you trust.** Typo-squatted names (a package named almost like a popular one) are a real attack. Check the exact spelling and the project's page.
7. **Run `python -m pip check`** after changes.
8. **Audit** known vulnerabilities with a tool such as `pip-audit` before deploying anything serious.

---

## 9. A complete workflow, start to finish

In CMD, in a new project folder:

```bat
mkdir myapp
cd myapp
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install "requests>=2.31,<3"
python -m pip freeze > requirements.txt
```

Later, on another machine (or after deleting `.venv`):

```bat
cd myapp
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python myscript.py
```

Two minutes, and the environment is identical.

---

## ✅ Takeaways

- Use `python -m pip` inside an activated virtual environment.
- Quote version specifiers in CMD: `"requests>=2.31"` (an unquoted `>` is a redirection).
- Installing one package also installs its **transitive** dependencies. `pip show` shows `Requires` / `Required-by`.
- `pip freeze > requirements.txt` records exact versions; `pip install -r requirements.txt` rebuilds them.
- Specifiers: `==`, `>=`, `<`, `!=`, `~=` (compatible release), and `==2.*`.
- Distinguish **what you need** (loose ranges, direct) from **what you got** (pinned, complete). `pyproject.toml` holds the first, lock/pinned files the second.
- Separate dev dependencies, update deliberately, and install only trusted packages.

---

## 🎯 Checkpoint 63

**Q1 — what's wrong?**

```bat
python -m pip install requests>=2.31
```

**Q2 — write the command** to record the environment's exact versions into `requirements.txt`, and the command to rebuild from it.

**Q3 — which versions satisfy it?** Choose from 2.30, 2.31, 2.40, 3.0:

a) `requests>=2.31,<3`
b) `requests~=2.31`
c) `requests==2.31.*`
d) `requests!=2.40`

**Q4 — explain in words:** What is a transitive dependency? Where could you see which packages your package pulls in?

**Q5 — explain in words:** Why should a *library* use loose version ranges while a deployed *application* pins exact versions?

**Q6 — explain in words:** What's the benefit of `python -m pip` over `pip`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

In CMD, `>` is redirection. The command installs plain `requests` and writes its output to a file named `=2.31`. Quote it: `python -m pip install "requests>=2.31"`.

**Q2**

```bat
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

**Q3**

a) 2.31, 2.40. b) `~=2.31` means `>=2.31, <3.0`: 2.31, 2.40. c) `==2.31.*`: 2.31 only (no 2.31.x in the list besides 2.31 itself). d) 2.30, 2.31, 3.0 (everything except 2.40).

**Q4**

A dependency of one of your dependencies. `python -m pip show <package>` lists `Requires` and `Required-by`.

**Q5**

A library is installed alongside many other packages in other people's projects; exact pins would clash with their requirements, so ranges let the resolver find a compatible combination. An application is a finished product in its own environment, and exact pins make deployments reproducible.

**Q6**

It guarantees you use the `pip` belonging to that exact `python`, so packages are installed into the environment you intend, not another Python installation.

</details>

---

**Next: logging.** The last topic of Phase 3 completes the picture. Once your code is organised, installed and handling errors, you need to *see what it is doing* when it runs.

---

# Lesson 64 — Logging

When a program runs on your laptop you can watch it. When it runs on a server overnight, inside a scheduled job, or as an agent calling tools, you can't. **Logging** is how a program leaves a trail that you can read afterwards.

Beginners reach for `print()`. It works until you need to turn messages off, send them to a file, tell serious problems from chatter, or see *when* and *where* something happened. The `logging` module does all of that.

---

## 1. Why not `print`?

| | `print` | `logging` |
|---|---------|-----------|
| Importance levels | No | Yes (`DEBUG` … `CRITICAL`) |
| Turn verbosity up/down without editing code | No | Yes |
| Timestamp, module, line number | Manual | Automatic via format |
| Send to file, console, network at once | Manual | Handlers |
| Tracebacks recorded | Manual | `logger.exception(...)` |
| Library code can be quiet by default | No | Yes |

---

## 2. The five levels

```text
DEBUG     10    detailed information for diagnosing problems
INFO      20    normal events: "server started", "job finished"
WARNING   30    something unexpected, but the program carries on
ERROR     40    a task failed
CRITICAL  50    the program may not be able to continue
```

```python
import logging
print(logging.DEBUG, logging.INFO, logging.WARNING, logging.ERROR, logging.CRITICAL)
# 10 20 30 40 50
```

Each logging call has a level. A logger has a **threshold**: messages below it are discarded.

---

## 3. The very first use

```python
import logging

logging.debug("debug")
logging.info("info")
logging.warning("warning msg")
logging.error("error msg")
```

Output (to the error stream):

```text
WARNING:root:warning msg
ERROR:root:error msg
```

Only the last two appeared. By default, the threshold is `WARNING`, so `debug` and `info` are dropped.

(The format `LEVEL:logger name:message` and the name `root` come from the default setup that these module-level functions create for you the first time you call them.)

---

## 4. `basicConfig`: configure once

At the start of your program (in `main()`, Lesson 61) configure the output:

```python
import logging
import sys

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    datefmt="%H:%M:%S",
    stream=sys.stdout,
)

logger = logging.getLogger(__name__)

logger.debug("dbg")
logger.info("inf")
logger.warning("warn")
```

```text
10:42:07 DEBUG __main__: dbg
10:42:07 INFO __main__: inf
10:42:07 WARNING __main__: warn
```

(The time will be whatever it is when you run it.)

Parameters you will use most:

| Parameter | Meaning |
|-----------|---------|
| `level` | Minimum level to record |
| `format` | The layout of each line |
| `datefmt` | How `%(asctime)s` looks |
| `filename` | Write to this file instead of the console |
| `stream` | A stream such as `sys.stdout` (default is `stderr`) |
| `force=True` | Replace existing configuration |

### ⚠️ `basicConfig` only works the first time

```python
logging.basicConfig(level=logging.ERROR, format="NEW %(message)s", stream=sys.stdout)
logger.info("still old format?")
```

The second call is **ignored**, because the root logger already has a handler. So the message printed in the original format and level (`INFO` was still allowed). To reconfigure, pass `force=True`:

```python
logging.basicConfig(level=logging.ERROR, format="NEW %(message)s",
                    stream=sys.stdout, force=True)
logger.info("hidden")            # below ERROR: dropped
logger.error("shown new")        # NEW shown new
```

Common reason for "my `basicConfig` does nothing": something (often an imported library, or an earlier call like `logging.warning(...)`) already configured the root logger.

### Useful format fields

| Field | Meaning |
|-------|---------|
| `%(asctime)s` | Time of the event |
| `%(levelname)s` | `DEBUG`, `INFO`, … |
| `%(name)s` | The logger's name |
| `%(message)s` | Your message |
| `%(funcName)s` | Function that logged |
| `%(lineno)d` | Line number |
| `%(module)s` | Module (file) name |
| `%(process)d`, `%(thread)d`, `%(threadName)s` | Process and thread |

With the format `%(levelname)-8s|%(name)s|%(funcName)s|%(lineno)d|%(module)s|%(message)s`, a call to `log.warning("inside work")` from a function `work` on line 12 of `demo.py` prints:

```text
WARNING |app|work|12|demo|inside work
```

(The `-8` pads the level to 8 characters so columns line up.)

---

## 5. One logger per module: `getLogger(__name__)`

```python
import logging

logger = logging.getLogger(__name__)      # put this near the top of EVERY module
```

- `__name__` is the module's name (Lesson 61), such as `shop.cart`. So each module has its own logger, and every line says where it came from.
- `logging.getLogger("x")` always returns the **same** object for the same name:

```python
print(logging.getLogger("x") is logging.getLogger("x"))     # True
```

Log through that logger:

```python
logger.info("order %s created", order_id)
```

---

## 6. Don't format messages yourself: use `%s` arguments

```python
user = "john"

logger.info("user %s logged in, id=%d", user, 7)     # ✅ preferred
logger.info(f"user {user} logged in")                # works, but eager
```

With the first form, logging builds the final string **only if the message will actually be recorded**. This matters for expensive messages:

```python
class Costly:
    def __str__(self):
        print("  (str called)")
        return "costly"

logger.debug("value: %s", Costly())       # DEBUG is disabled: __str__ never runs
logger.info("value: %s", Costly())        # prints "  (str called)" then the log line
```

With an f-string, the formatting work happens before the call, even when the message is going to be thrown away.

You can ask whether a level is active:

```python
if logger.isEnabledFor(logging.DEBUG):
    logger.debug("details: %s", expensive_summary())
```

If the arguments don't match the format, logging prints a "Logging error" report to the error stream with the problem and carries on. It never crashes your program, but that message is lost:

```python
logging.getLogger("bad").warning("count: %d", "notanumber")
# --- Logging error ---
# ... TypeError: %d format: a real number is required, not str
print("continues after bad format")      # continues after bad format
```

---

## 7. Logging errors: `logger.exception`

Inside an `except` block, `logger.exception(...)` logs at `ERROR` level **and appends the full traceback**:

```python
try:
    1 / 0
except ZeroDivisionError:
    logger.exception("calc failed")
```

```text
ERROR:app:calc failed
Traceback (most recent call last):
  File "demo.py", line 5, in <module>
    1/0
    ~^~
ZeroDivisionError: division by zero
```

Compare:

```python
logger.error("calc failed (no trace)")             # message only
logger.error("with exc_info", exc_info=True)       # message + traceback (same as exception())
```

The pattern from Lesson 57 now makes sense in full:

```python
try:
    run_job()
except Exception:
    logger.exception("job failed")
    raise                       # let the caller decide
```

> Log an exception **once**. If you log it at every level it passes through, the same error appears many times and the logs become noise. Typically: log where you *handle* it (or at the top level), not at every `raise`.

---

## 8. Loggers, handlers, formatters: the three roles

`basicConfig` hides how logging is built. The real structure:

```text
 your code ──► Logger  ──► Handler(s) ──► destination
              (decides       (decides       (console, file,
               whether to     where it       network, email…)
               record it)     goes, and
                              uses a Formatter
                              to decide
                              how it looks)
```

| Part | Job |
|------|-----|
| **Logger** | What your code calls (`logger.info(...)`). Has a name and a level. |
| **Handler** | Sends records to a destination: `StreamHandler` (console), `FileHandler`, `RotatingFileHandler`, … Has its own level. |
| **Formatter** | The layout of the line. |

Building the pieces by hand:

```python
import logging, sys

logger = logging.getLogger("two")
logger.setLevel(logging.DEBUG)                  # the logger lets everything through
logger.propagate = False                        # don't also pass to the root logger

handler = logging.StreamHandler(sys.stdout)
handler.setLevel(logging.WARNING)               # but this handler only shows warnings+
handler.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
logger.addHandler(handler)

logger.debug("d")                # logger accepts it, handler rejects it: nothing shown
logger.warning("w shown")        # [WARNING] w shown
```

So **two** level checks apply: first the logger's level, then each handler's level. A common design: send everything (`DEBUG`) to a file handler and only `WARNING` and above to the console.

### Log to a file

```python
import logging

fh = logging.FileHandler("app.log", encoding="utf-8")
fh.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))

logger = logging.getLogger("demo")
logger.setLevel(logging.INFO)
logger.addHandler(fh)

logger.info("to file")
logger.debug("not logged")        # below INFO
```

Read it in CMD:

```bat
type app.log
findstr ERROR app.log
```

(`findstr` is CMD's search tool, the counterpart of `grep`.)

### Rotating files, so logs don't grow forever

```python
from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler("rot.log", maxBytes=200, backupCount=2)
```

When `rot.log` reaches the size limit it is renamed to `rot.log.1` (and older ones shift to `.2`), keeping at most `backupCount` old files:

```text
['rot.log', 'rot.log.1', 'rot.log.2']
```

(In real use `maxBytes` is something like 5 million, not 200.)

---

## 9. The logger hierarchy and propagation

Logger names with dots form a **tree**: `shop` is the parent of `shop.cart`, and every logger's ultimate ancestor is the **root** logger.

```python
print(logging.getLogger("a.b.c").parent.name)
# root     (when "a" and "a.b" haven't been created, the nearest real ancestor is root)
```

Two rules make this useful:

1. **Level inheritance.** A logger whose own level is unset (`NOTSET`, 0) uses its nearest ancestor's level:

```python
parent = logging.getLogger("svc")
parent.setLevel(logging.ERROR)
child = logging.getLogger("svc.db")
print(child.level, child.getEffectiveLevel())       # 0 40
child.warning("hidden by parent level")             # dropped
child.error("child error shown")                    # shown
```

2. **Propagation.** After a logger's own handlers handle a record, the record is passed **up** to its parent's handlers, all the way to the root.

This is why you usually configure handlers **once, on the root logger** (that is what `basicConfig` does), and let every module's logger simply inherit it.

### ⚠️ The duplicate-lines trap

```python
l3 = logging.getLogger("three")
l3.addHandler(logging.StreamHandler(sys.stdout))      # a handler on this logger...
# ...and the root logger already has one from basicConfig
l3.warning("twice?")
```

```text
twice?
WARNING:three:twice?
```

The message printed twice: once by the logger's own handler, once from the root's handler via propagation. Either don't add handlers to module loggers (configure the root once), or set `logger.propagate = False`.

Also: calling `addHandler` repeatedly (for example in a function that runs more than once) stacks duplicate handlers, so each message prints several times.

---

## 10. Libraries versus applications

An important rule: **code in a library must never configure logging.** Only the application, at its entry point, decides levels and destinations.

A library should create its logger and attach a `NullHandler`, which does nothing, so that if the application hasn't configured logging, nothing unexpected is printed:

```python
# in a library
import logging
logging.getLogger("mylib").addHandler(logging.NullHandler())
```

Without any handler at all, Python falls back to a "last resort" handler that prints `WARNING` and above to the error stream. For example, a lone logger with no configuration prints its warning but not its info:

```python
l = logging.getLogger("noconfig")
l.info("info hidden")
l.warning("lastResort shows this")
# lastResort shows this
```

Your own application code, by contrast, calls `basicConfig` (or `dictConfig`) **once**, in `main()`.

---

## 11. Configuring with a dictionary

For larger programs, describe the whole setup in one dictionary:

```python
import logging.config

config = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "simple": {"format": "%(levelname)s %(name)s %(message)s"},
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "simple",
            "stream": "ext://sys.stdout",
            "level": "INFO",
        },
    },
    "loggers": {
        "cfgapp": {"handlers": ["console"], "level": "DEBUG", "propagate": False},
    },
}

logging.config.dictConfig(config)

log = logging.getLogger("cfgapp")
log.debug("hidden by the handler level")
log.info("info shown")              # INFO cfgapp info shown
```

This dictionary can be loaded from a JSON or YAML file, so operations people can change logging without editing code.

---

## 12. Structured (JSON) logs

Modern systems prefer logs that machines can parse. A custom `Formatter` can output JSON:

```python
import json, logging, sys

class JsonFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps({
            "level": record.levelname,
            "logger": record.name,
            "msg": record.getMessage(),
        })

handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(JsonFormatter())

log = logging.getLogger("json")
log.propagate = False
log.addHandler(handler)
log.setLevel(logging.INFO)

log.info("hello %s", "world")
# {"level": "INFO", "logger": "json", "msg": "hello world"}
```

(`record.getMessage()` applies the `%s` arguments.) For agent and service work, JSON lines with fields such as request ID, tool name and duration are easy to search later.

---

## 13. Temporarily silencing everything

```python
logging.disable(logging.CRITICAL)       # nothing at or below CRITICAL is emitted
logger.error("silenced")
logging.disable(logging.NOTSET)         # back to normal
logger.error("back")
```

Handy in tests.

---

## 14. Good practice

1. `logger = logging.getLogger(__name__)` in every module.
2. Configure logging once, in the application's entry point (`main()`).
3. Use `%s`-style arguments, not f-strings, in log calls.
4. Use the right level: `INFO` for normal milestones, `WARNING` for recoverable oddities, `ERROR` for failures, `DEBUG` for detail.
5. Use `logger.exception(...)` inside `except` blocks; log an error **once**.
6. **Never log secrets** (passwords, tokens, personal data). Logs are copied, stored and shared.
7. Include context: IDs, names, sizes: *what* was being processed.
8. Rotate log files; don't let them grow without bound.
9. Libraries: `NullHandler` only.

---

## ✅ Takeaways

- Use `logging` instead of `print` for anything beyond a throwaway script: levels, timestamps, files, and tracebacks.
- Levels: `DEBUG` 10 < `INFO` 20 < `WARNING` 30 < `ERROR` 40 < `CRITICAL` 50. The default threshold is `WARNING`.
- Configure once at the entry point with `basicConfig` (it's ignored if already configured; use `force=True`).
- One logger per module: `logging.getLogger(__name__)`.
- Pass values as arguments (`logger.info("x %s", x)`), not f-strings.
- `logger.exception(...)` in an `except` block records the traceback.
- Structure: **Logger** (level) → **Handler** (destination and its own level) → **Formatter** (layout). Names form a tree; records **propagate** up to the root.
- Duplicate lines usually mean a handler on both a child logger and the root.
- Libraries add only a `NullHandler`; applications configure the output.
- Never log secrets.

---

## 🎯 Checkpoint 64

**Q1**

```python
import logging
logging.debug("debug")
logging.info("info")
logging.warning("warning msg")
logging.error("error msg")
```

Which lines are printed?

**Q2**

```python
import logging, sys
logging.basicConfig(level=logging.DEBUG, stream=sys.stdout)
logging.basicConfig(level=logging.ERROR, stream=sys.stdout)
logging.getLogger("x").info("hello")
```

Is `hello` printed? Why?

**Q3**

```python
import logging
parent = logging.getLogger("svc")
parent.setLevel(logging.ERROR)
child = logging.getLogger("svc.db")
print(child.level, child.getEffectiveLevel())
```

**Q4**

The output of a script shows every message twice. Give the two most likely causes and a fix.

**Q5 — fix it:** What's wrong with this, and how would you improve it?

```python
try:
    result = call_api()
except Exception as e:
    print("error:", e)
```

**Q6 — explain in words:** Why use `logger.info("user %s", name)` instead of `logger.info(f"user {name}")`?

**Q7 — explain in words:** Why should a library never call `basicConfig`?

**Q8 — design:** You want everything (`DEBUG` and up) written to a rotating file and only `WARNING` and above shown on the console. Which objects do you create and which levels do you set?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
WARNING:root:warning msg
ERROR:root:error msg
```

The default threshold is `WARNING`.

**Q2**

Yes. The second `basicConfig` call is ignored because the root logger already has a handler, so the first call's level (`DEBUG`) still applies and the `INFO` message gets through. It prints as `INFO:x:hello` (the default format). To change the setup you must pass `force=True`.

**Q3**

```text
0 40
```

`child.level` is unset (0); the effective level is inherited from its parent (`ERROR`, 40).

**Q4**

Most likely: (1) a handler was added to a child logger *and* the root logger also has one, so the record propagates and prints twice; (2) `addHandler` or `basicConfig` ran more than once and stacked duplicate handlers. Fix: configure handlers once at the entry point, don't add handlers to module loggers, or set `propagate = False` on a logger that has its own handler.

**Q5**

`print` leaves no timestamp, level, logger name or traceback, can't be redirected or filtered, and swallowing the error hides it. Better:

```python
import logging
logger = logging.getLogger(__name__)

try:
    result = call_api()
except Exception:
    logger.exception("API call failed")
    raise
```

**Q6**

Logging only builds the final string if the message will actually be recorded, so discarded messages (like `DEBUG` when the level is `INFO`) cost almost nothing. An f-string is always built first.

**Q7**

Configuration (levels, destinations, formats) is the application's decision. If a library configures the root logger, it overrides or conflicts with the application's choices. Libraries should only create their logger and attach a `NullHandler`.

**Q8**

Set the logger level to `DEBUG`. Create a `RotatingFileHandler` with level `DEBUG` and a formatter, and a `StreamHandler(sys.stdout)` with level `WARNING` and a formatter. Add both handlers to the logger (or to the root logger). A record must pass the logger's level, and then each handler applies its own.

</details>

---

**Next: Phase 3 wrap-up.** One more section: challenges that combine everything, a checklist, and a cheat sheet.

---

# 🏁 Phase 3 Capstone Challenges

These combine ideas from several lessons. Try each one **before** opening the hints. Run your code; don't just read it.

### Challenge 1 — Decorator stack (Lessons 43–45)

Write two decorators:

- `timed`: prints how long the call took (even if the call fails).
- `retry(attempts, exceptions)`: retries on the listed exceptions only, and re-raises after the last failure.

Stack them on a function that fails twice and then succeeds. Check that the final function still reports the right `__name__` and `__doc__`. Decide which decorator should be on top, and explain what each choice would measure.

### Challenge 2 — A tool registry for an agent (Lessons 43–45)

Write a `@tool` decorator that registers a function in a dictionary and records its **name**, its **docstring**, and its **parameter names with their type annotations**, using `inspect.signature`. This is the basic mechanism behind how agent frameworks describe functions to a model.

### Challenge 3 — A lazy log pipeline (Lessons 46, 49)

Given a list of log lines such as `"2026-10-09 10:01 ERROR db down"` (including some blank lines), build a pipeline of generators `nonblank → parse` and use it to (a) count lines per level, and (b) find the first `ERROR` message without processing the remaining lines.

### Challenge 4 — Infinite generators and coroutines (Lessons 46–47)

Write `take(n, iterable)`, an infinite generator of prime numbers, and a running-average coroutine using `send`. Show the first 8 primes and the averages after sending 10 and 20.

### Challenge 5 — Delegation with a return value (Lesson 48)

Write a recursive `flatten`, then a wrapper generator that counts the items it yields and **returns** the count. Use `yield from` in an outer generator to capture that count and print it.

### Challenge 6 — Two context managers (Lessons 50–52)

Write (a) a `@contextmanager` function `working_dir(path)` that changes directory and restores it even when the body raises, and (b) a class-based `Transaction` that records `BEGIN`, then `COMMIT` or `ROLLBACK` depending on whether the block raised. Show that the error still propagates.

### Challenge 7 — Exception hierarchy with chaining (Lessons 53, 55–57)

Design `SapError` as a base class with `SapConnectionError` and `SapCallError` (the latter carrying `function`, `code` and `message`). Write `call_rfc(name)` that catches a low-level `OSError` and raises `SapConnectionError` **from** it. Show how a caller can catch either the specific class or the base class, and how to see the original cause.

### Challenge 8 — A careful loader (Lesson 54)

Write `load_config(path)` using all four clauses sensibly: a missing file returns `{}` with a message; invalid JSON raises a `ValueError` whose cause is the original `JSONDecodeError`; the file is always closed.

### Challenge 9 — Package and entry point (Lessons 59–61)

Build the `shop` package layout from Lesson 59 with a `money.py`, a `cart.py` and a `report.py`. Give `report.py` a `main()` and the `__main__` guard. Run it from the project root with `python -m shop.report`, and show what happens if you run `python shop\report.py` instead. Explain why.

### Challenge 10 — Rebuild an environment (Lessons 62–63)

In CMD: create a project folder, create and activate a `.venv`, install one package with a version range, record the exact versions in `requirements.txt`, deactivate and delete `.venv`, then rebuild it from the file and run `python -m pip check`. Confirm with `where python` that the environment's Python is used.

### Challenge 11 — Logging setup (Lesson 64)

Write `setup_logging()` that sends everything (`DEBUG` and above) to a rotating file, and only `WARNING` and above to the console, both with a sensible format. Then log from a module-level `logging.getLogger(__name__)`, including an exception with a traceback, and confirm the file contains the debug line and the traceback while the console doesn't show the debug line.

<details>
<summary><b>Show hints and answers</b></summary>

**Challenge 1**

```python
import functools, time

def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"{func.__name__} took {time.perf_counter() - start:.3f}s")
    return wrapper

def retry(attempts=3, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    print(f"attempt {i} failed: {e}")
                    if i == attempts:
                        raise
        return wrapper
    return decorator

calls = {"n": 0}

@timed
@retry(attempts=3, exceptions=(ConnectionError,))
def fetch():
    """Fetch data."""
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("down")
    return "data"

print(fetch(), fetch.__name__, fetch.__doc__)
```

```text
attempt 1 failed: down
attempt 2 failed: down
fetch took 0.000s
data fetch Fetch data.
```

With `@timed` on top, the timer covers **all attempts** (it's the outermost wrapper). Putting `@retry` on top would time each attempt separately and print several lines. Neither is wrong; they measure different things. The `try / finally` in `timed` ensures the time is printed even when the call fails. Both use `functools.wraps`, so the name and docstring survive both layers.

**Challenge 2**

```python
import inspect

TOOLS = {}

def tool(func):
    sig = inspect.signature(func)
    TOOLS[func.__name__] = {
        "name": func.__name__,
        "description": inspect.getdoc(func),
        "parameters": {
            n: (p.annotation.__name__ if p.annotation is not inspect.Parameter.empty else "any")
            for n, p in sig.parameters.items()
        },
        "func": func,
    }
    return func

@tool
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b
```

```text
add | Add two integers. | {'a': 'int', 'b': 'int'}
```

The decorator returns the original function unchanged (the registry pattern from Lesson 43). This works because `inspect.signature` reads the real signature; if you wrapped the function, you'd need `functools.wraps` (Lesson 45) to keep it readable.

**Challenge 3**

```python
from collections import Counter

def nonblank(lines):
    for line in lines:
        if line.strip():
            yield line

def parse(lines):
    for line in lines:
        date, clock, level, *msg = line.split()
        yield level, " ".join(msg)

print(Counter(level for level, _ in parse(nonblank(lines))))
print(next((m for lvl, m in parse(nonblank(lines)) if lvl == "ERROR"), None))
```

```text
Counter({'ERROR': 2, 'INFO': 1, 'WARNING': 1})
db down
```

For (b), `next(generator_expression, default)` stops at the first match; the remaining lines are never parsed.

**Challenge 4**

```python
import itertools

def take(n, it):
    return list(itertools.islice(it, n))

def primes():
    found = []
    n = 2
    while True:
        if all(n % p for p in found):
            found.append(n)
            yield n
        n += 1

def averager():
    total = n = 0
    avg = None
    while True:
        value = yield avg
        total += value
        n += 1
        avg = total / n

print(take(8, primes()))          # [2, 3, 5, 7, 11, 13, 17, 19]

a = averager()
next(a)                           # prime it
print(a.send(10), a.send(20))     # 10.0 15.0
```

**Challenge 5**

```python
def flatten(x):
    for item in x:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item

def counting_flatten(x):
    count = 0
    for item in flatten(x):
        count += 1
        yield item
    return count                       # delivered via StopIteration.value

def outer(x):
    n = yield from counting_flatten(x)     # captures the return value
    print("items:", n)

print(list(outer([1, [2, [3, [4]]], 5])))
```

```text
items: 5
[1, 2, 3, 4, 5]
```

**Challenge 6**

```python
import contextlib, os

@contextlib.contextmanager
def working_dir(path):
    old = os.getcwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)

class Transaction:
    def __init__(self, log):
        self.log = log
    def __enter__(self):
        self.log.append("BEGIN")
        return self
    def __exit__(self, exc_type, exc_value, tb):
        self.log.append("COMMIT" if exc_type is None else "ROLLBACK")
        return False                 # don't suppress the error
```

Test: run the body with `raise RuntimeError("boom")` inside `with working_dir(...)` inside a `try/except RuntimeError`, then check `os.getcwd()` equals the starting directory. For `Transaction`, a normal block produces `['BEGIN', 'COMMIT']` and a failing one adds `['BEGIN', 'ROLLBACK']`, while the `ValueError` still reaches the outer `except`.

**Challenge 7**

```python
class SapError(Exception):
    """Base class for SAP-related errors."""

class SapConnectionError(SapError):
    pass

class SapCallError(SapError):
    def __init__(self, function, code, message):
        super().__init__(function, code, message)     # keeps args complete
        self.function = function
        self.code = code
        self.message = message

    def __str__(self):
        return f"{self.function} failed ({self.code}): {self.message}"

def low_level_call(name):
    raise OSError("socket closed")

def call_rfc(name):
    try:
        return low_level_call(name)
    except OSError as e:
        raise SapConnectionError(f"cannot reach SAP for {name}") from e

try:
    call_rfc("STFC_CONNECTION")
except SapError as e:
    print(type(e).__name__, "|", e, "|", repr(e.__cause__))
```

```text
SapConnectionError | cannot reach SAP for STFC_CONNECTION | OSError('socket closed')
```

`except SapConnectionError` handles only connection problems; `except SapError` handles everything from this layer. `e.__cause__` gives the low-level error.

**Challenge 8**

```python
import json

def load_config(path):
    f = None
    try:
        f = open(path, encoding="utf-8")
    except FileNotFoundError:
        print("no config, using defaults")
        return {}
    else:
        try:
            return json.load(f)
        except json.JSONDecodeError as err:
            raise ValueError(f"bad JSON in {path}") from err
    finally:
        if f:
            f.close()
            print("closed")
```

A shorter version uses `with open(...) as f:` inside the `try` and removes the manual `finally`. Try rewriting it that way and compare.

**Challenge 9**

Run `python -m shop.report` from the folder that contains `shop`: it works, because `shop` is imported as a package and `__package__` is `"shop"`. Running `python shop\report.py` gives `ImportError: attempted relative import with no known parent package`: run as a script the file is `__main__` with no package, so `from .utils.money import fmt` can't be resolved.

**Challenge 10**

```bat
mkdir myapp
cd myapp
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install "requests>=2.31,<3"
python -m pip freeze > requirements.txt
deactivate
rmdir /s /q .venv
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m pip check
where python
```

`where python` should list `...\myapp\.venv\Scripts\python.exe` first.

**Challenge 11**

```python
import logging, logging.handlers, sys

def setup_logging():
    root = logging.getLogger()
    root.setLevel(logging.DEBUG)                          # the logger lets everything through

    console = logging.StreamHandler(sys.stdout)
    console.setLevel(logging.WARNING)                     # handler filters for the console
    console.setFormatter(logging.Formatter("%(levelname)s %(name)s: %(message)s"))

    file = logging.handlers.RotatingFileHandler(
        "app.log", maxBytes=1_000_000, backupCount=3, encoding="utf-8")
    file.setLevel(logging.DEBUG)
    file.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))

    root.addHandler(console)
    root.addHandler(file)

setup_logging()
logger = logging.getLogger("shop.cart")      # in a module: logging.getLogger(__name__)
logger.debug("detail")
logger.info("normal")
logger.warning("careful")
try:
    1 / 0
except ZeroDivisionError:
    logger.exception("failed")
```

Console shows only the `WARNING` line, the `ERROR` line and the traceback. `app.log` contains all four messages, including `detail` and the traceback.

</details>

---

# ✅ Phase 3 Exit Checklist

Tick each item only when you can **explain it aloud** and **write a small example without looking**.

**Part 1 — Decorators**
- [ ] 43. I can write a decorator with `*args, **kwargs` that returns the original's result, and I know `@d` means `f = d(f)` and the decorator runs at definition time.
- [ ] 43. I know stacked decorators are applied bottom-to-top and run top-to-bottom.
- [ ] 44. I can write a decorator with arguments (three layers) and explain why `@repeat` without parentheses breaks.
- [ ] 45. I always use `@functools.wraps` and can explain what it copies and what `__wrapped__` is.

**Part 2 — Generators**
- [ ] 46. I can explain that calling a generator function runs nothing, that `next()` runs to the next `yield`, and that generators are lazy, single-use iterators.
- [ ] 47. I understand `yield` as an expression: `send`, priming, `close`/`GeneratorExit`, `throw`, and `finally` cleanup.
- [ ] 48. I can use `yield from` for delegation and recursion, and I know how it differs from a `for ... yield` loop.
- [ ] 49. I can write generator expressions, I know their one-shot nature, and I understand which part is evaluated immediately and which lazily.

**Part 3 — Context managers**
- [ ] 50. I can write a `@contextmanager` generator with `try / finally` around the `yield`, and I know several `contextlib` helpers.
- [ ] 51. I can trace what `with` does step by step, including the meaning of `as`, multiple managers, and reverse-order exit.
- [ ] 52. I can write a class with `__enter__` / `__exit__`, and I know what returning a truthy value from `__exit__` does.

**Part 4 — Exceptions**
- [ ] 53. I can draw the exception tree and explain why `except Parent` catches children and why `KeyboardInterrupt` is outside `Exception`.
- [ ] 54. I can explain the order of `try`/`except`/`else`/`finally`, the `return`-in-`finally` trap, and the deleted `e`.
- [ ] 55. I can design a custom exception hierarchy with a base class and attach structured data.
- [ ] 56. I can explain `__context__` versus `__cause__`, and use `raise ... from e` and `from None`.
- [ ] 57. I can use bare `raise` to re-raise, choose the right exception type, and write good messages.
- [ ] 58. I know when to use `assert`, and why it must never validate input (`python -O`).

**Part 5 — Real projects**
- [ ] 59. I can create a package with `__init__.py`, and use absolute and relative imports correctly.
- [ ] 60. I can explain `sys.modules`, `sys.path`, shadowing, circular imports, and why edits to an imported module don't take effect without a restart.
- [ ] 61. I always guard entry points with `if __name__ == "__main__":`, know `python -m`, and know why Windows `multiprocessing` needs the guard.
- [ ] 62. I can create, activate, use and delete a virtual environment from CMD.
- [ ] 63. I can record and rebuild dependencies, quote version specifiers in CMD, and tell direct from transitive dependencies.
- [ ] 64. I can configure logging once at the entry point, use `getLogger(__name__)`, log exceptions with tracebacks, and avoid duplicate output.

**Phase 3 is complete when every box is ticked and Capstone Challenges 1–11 run correctly.**

---

# 📌 Phase 3 Quick Reference

### Decorators

```python
import functools

def deco(func):                                   # plain decorator
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # before
        result = func(*args, **kwargs)
        # after
        return result
    return wrapper

def deco_with_args(setting):                      # decorator with arguments
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    return decorator

# @deco               ==  f = deco(f)
# @deco_with_args(3)  ==  f = deco_with_args(3)(f)
# stack:  @a @b def f  ==  f = a(b(f))   (applied bottom-up, run top-down)
```

### Generators

```python
def gen():
    x = yield 1            # x receives what send() delivers
    yield from other()     # delegate (forwards send/throw, captures return value)
    return "done"          # ends the generator; value is in StopIteration.value

g = gen()
next(g)                    # run to the first yield (also "priming")
g.send(v)                  # deliver v, run to the next yield
g.throw(Exc)               # raise Exc at the paused yield
g.close()                  # raise GeneratorExit at the paused yield
(x * x for x in data)      # generator expression (lazy, one-shot)
```

| Task | Use |
|------|-----|
| First match or default | `next((x for x in items if cond(x)), default)` |
| Take the first N of an endless generator | `itertools.islice(gen, N)` |
| Reusable iterable class | write `__iter__` as a generator |

### Context managers

```python
import contextlib

@contextlib.contextmanager
def managed():
    setup()
    try:
        yield value            # the with-block runs here
    finally:
        cleanup()

class Manager:
    def __enter__(self):
        return self            # what "as" receives
    def __exit__(self, exc_type, exc_value, tb):
        cleanup()
        return False           # True would suppress the exception

with open(path) as f, lock:    # enter left-to-right, exit in reverse
    ...
```

### Exceptions

```text
BaseException
 ├── SystemExit, KeyboardInterrupt, GeneratorExit
 └── Exception
      ├── ArithmeticError → ZeroDivisionError, OverflowError
      ├── LookupError → KeyError, IndexError
      ├── OSError → FileNotFoundError, PermissionError, TimeoutError, ConnectionError
      ├── ImportError → ModuleNotFoundError
      ├── NameError → UnboundLocalError
      ├── RuntimeError → NotImplementedError, RecursionError
      ├── ValueError → UnicodeError
      └── TypeError, AttributeError, AssertionError, StopIteration, ...
```

```python
try:
    risky()                       # keep small
except (KeyError, IndexError) as e:   # specific first
    handle(e)
except Exception:
    logger.exception("unexpected")
    raise                         # bare raise = re-raise
else:
    only_if_no_error()
finally:
    always_runs()                 # never return/raise from here

class AppError(Exception): ...    # custom base
raise AppError("clear message") from original      # explicit cause
raise AppError("message") from None                # hide the chain
assert cond, "internal assumption"                 # not for input validation
```

### Modules, imports and entry points

```text
project\
├── main.py
└── shop\
    ├── __init__.py
    ├── cart.py
    └── utils\
        ├── __init__.py
        └── money.py
```

```python
import shop                         # runs shop\__init__.py once
from shop.utils.money import fmt    # absolute import
from .utils.money import fmt        # relative import (inside a package only)

def main():
    ...
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
```

```bat
python -m shop.report
python main.py hello 42
echo %ERRORLEVEL%
```

### Environments and dependencies (CMD)

```bat
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install "requests>=2.31,<3"
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
python -m pip list --outdated
python -m pip check
deactivate
rmdir /s /q .venv
```

| Specifier | Meaning |
|-----------|---------|
| `==2.32.3` | exactly |
| `>=2.31,<3` | range (comma = AND) |
| `~=2.32` | `>=2.32,<3.0` |
| `~=2.32.3` | `>=2.32.3,<2.33` |
| `!=2.5` | anything except |

### Logging

```python
import logging, sys

logger = logging.getLogger(__name__)           # every module

def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        stream=sys.stdout,
    )
    logger.info("started %s", "now")
    try:
        ...
    except Exception:
        logger.exception("failed")             # message + traceback
```

| Level | Number | Meaning |
|-------|:------:|---------|
| DEBUG | 10 | diagnostic detail |
| INFO | 20 | normal events |
| WARNING | 30 | unexpected but continuing (default threshold) |
| ERROR | 40 | something failed |
| CRITICAL | 50 | may not continue |

### Common mistakes

| Mistake | Fix |
|---------|-----|
| Wrapper doesn't `return` the result | `return func(*args, **kwargs)` |
| Decorator forgets `return wrapper` | add it (otherwise the name becomes `None`) |
| `@repeat` instead of `@repeat(3)` | call the decorator factory |
| No `functools.wraps` | add it on the inner wrapper |
| Looping a generator twice | create a new one or use a list |
| Cleanup after the last `yield` | put it in `finally` |
| `__exit__` returning a truthy value by accident | return `None`/`False` unless suppressing deliberately |
| `except Exception: pass` | catch specific errors, log, or re-raise |
| `return` inside `finally` | use `finally` only for cleanup |
| `raise NotImplemented` | `raise NotImplementedError` |
| `assert` used to validate input | use `raise ValueError(...)` |
| File named `random.py` / `json.py` | rename it (shadowing) |
| Running a package file as a script | `python -m package.module` |
| `pip install pkg>=1.0` in CMD | quote it: `"pkg>=1.0"` |
| Bare `pip` installs into the wrong Python | `python -m pip` |
| Committing `.venv` | `.gitignore` it |
| f-strings in log calls | `logger.info("x %s", x)` |
| Duplicate log lines | one configuration point; avoid extra handlers on child loggers |

---

# 🌉 Bridge to Phase 4

Phase 3 gave you the tools for writing **robust, structured, real-world Python**: wrapping behaviour with decorators, streaming data with generators, releasing resources with context managers, failing gracefully with exceptions, organising code into packages, isolating dependencies, and leaving a trail with logs.

Phase 4 (**Modern Python**) builds directly on it:

- **Type hints** (#65–71): describe what functions accept and return. `typing.Protocol` (#70) is the formal version of the duck typing you learned in Phase 2, and generics (#71) type the containers you've been using.
- **`dataclass`** (#72) is a **class decorator**: it takes a class and returns it with `__init__`, `__repr__` and `__eq__` written for you. Everything in Lessons 43–45 applies.
- **`Enum`** (#73): named constants as classes, from Phase 2's object model.
- **`functools`** (#77) returns to what you met here: `wraps`, `lru_cache`, `partial`, `singledispatch`, `cached_property`.
- **`itertools`** (#78) is a toolbox of lazy iterators, the natural companion to Lessons 46–49.
- **`collections`** (#79): `defaultdict`, `Counter`, `deque`, `namedtuple`, which you've used already in places.

> **Next:** Lesson 65 — Type hints, once you have ticked every box in the checklist above.

---
*End of Phase 3.*
