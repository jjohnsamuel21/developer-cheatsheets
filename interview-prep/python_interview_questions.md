# Python Interview Questions — Beginner to Advanced

> Covers core Python concepts asked in real interviews. Each question includes a detailed explanation and code example.

---

## 🟢 BEGINNER

---

### 1. What is the difference between a list, tuple, and set in Python?

**Answer:**

| Feature | List | Tuple | Set |
|---------|------|-------|-----|
| Mutable | ✅ | ❌ | ✅ |
| Ordered | ✅ | ✅ | ❌ |
| Duplicates | ✅ | ✅ | ❌ |
| Hashable | ❌ | ✅ (if elements are) | ❌ |
| Syntax | `[1,2,3]` | `(1,2,3)` | `{1,2,3}` |

```python
# List — mutable ordered sequence
lst = [1, 2, 2, 3]
lst[0] = 99           # ✅ can change elements
lst.append(4)         # ✅ can grow
lst.sort()            # ✅ can sort in-place

# Tuple — immutable ordered sequence (used for records, function return values)
tup = (1, 2, 2, 3)
# tup[0] = 99        # ❌ TypeError: 'tuple' object does not support item assignment
point = (3.0, 4.0)   # use for things that shouldn't change
x, y = point         # easy unpacking

# Set — mutable unordered unique elements (fast membership testing O(1))
s = {1, 2, 2, 3}     # {1,2,3} — duplicates removed
s.add(4)
4 in s               # True — O(1) lookup
s & {2, 3, 5}        # {2,3} — intersection

# When to use which:
# List → ordered, mutable collection (most common)
# Tuple → fixed data structure, dict key, multiple return values
# Set → deduplication, fast lookup, mathematical set operations
```

---

### 2. What are Python's mutable and immutable types?

**Answer:**
- **Immutable** types cannot be changed after creation. When you "modify" them, you create a new object. Examples: `int`, `float`, `str`, `tuple`, `frozenset`, `bytes`
- **Mutable** types can be changed in-place. Examples: `list`, `dict`, `set`, `bytearray`, custom objects

This matters for default arguments, dict keys, and function parameter behavior.

```python
# Immutable — operations create new objects
s = "hello"
s += " world"   # creates a NEW string, original "hello" unchanged
id_before = id(s)
s = s.upper()
id(s) == id_before  # False — different object

# Mutable — modified in-place
lst = [1, 2, 3]
id_before = id(lst)
lst.append(4)
id(lst) == id_before  # True — same object

# Why it matters: function arguments
def bad_default(lst=[]):   # ❌ same list reused across calls!
    lst.append(1)
    return lst

bad_default()  # [1]
bad_default()  # [1,1] — not [1]!

def good_default(lst=None): # ✅ create new list each time
    if lst is None:
        lst = []
    lst.append(1)
    return lst

# Tuple as dict key (hashable because immutable)
cache = {(1, 2): "point A", (3, 4): "point B"}
cache[(1, 2)]  # "point A"
# {[1,2]: "value"}  # ❌ TypeError: unhashable type: 'list'
```

---

### 3. What is the difference between `is` and `==`?

**Answer:**
- `==` checks **value equality** — are the values the same?
- `is` checks **identity** — are they the exact same object in memory?

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

a == b   # True  — same values
a is b   # False — different objects in memory
a is c   # True  — c points to the same object as a

# Correct usage of `is`
x = None
if x is None:     # ✅ always use `is` for None check
    print("no value")
if x is not None: # ✅ preferred over != None
    print("has value")

# Integer caching gotcha — CPython caches small ints (-5 to 256)
a = 256
b = 256
a is b   # True  — cached

a = 257
b = 257
a is b   # False — not cached (implementation detail, don't rely on this)

# String interning (also implementation-specific)
a = "hello"
b = "hello"
a is b   # True  — interned (simple strings)
a = "hello world"
b = "hello world"
a is b   # may be False — not always interned
```

---

### 4. How does Python's `*args` and `**kwargs` work?

**Answer:**
- `*args` collects extra **positional** arguments as a tuple
- `**kwargs` collects extra **keyword** arguments as a dict
- Together they make functions accept any number of arguments

```python
# *args — variable positional arguments (collected as tuple)
def add(*args):
    return sum(args)

add(1, 2, 3)    # 6
add(1)          # 1
add()           # 0

# **kwargs — variable keyword arguments (collected as dict)
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30, city="NYC")

# Combining — order matters: regular, *args, keyword-only, **kwargs
def full_example(required, *args, keyword_only="default", **kwargs):
    print(f"required: {required}")
    print(f"args: {args}")
    print(f"keyword_only: {keyword_only}")
    print(f"kwargs: {kwargs}")

full_example("must", 1, 2, keyword_only="kw", extra="val")
# required: must, args: (1,2), keyword_only: kw, kwargs: {"extra":"val"}

# Unpacking in calls (spread equivalent)
def greet(name, age): return f"{name} is {age}"
params = {"name": "Alice", "age": 30}
greet(**params)   # keyword unpacking

nums = [1, 2, 3]
print(*nums)      # print(1, 2, 3) — positional unpacking

# Forwarding all arguments
def wrapper(*args, **kwargs):
    return original_function(*args, **kwargs)
```

---

### 5. What is a list comprehension? How does it compare to a loop?

**Answer:**
A list comprehension is a concise, readable way to create lists. It's generally faster than an equivalent `for` loop because the iteration is performed in C internally.

```python
# Regular loop
squares = []
for x in range(10):
    squares.append(x**2)

# List comprehension — same result, more Pythonic
squares = [x**2 for x in range(10)]

# With condition (filter)
even_squares = [x**2 for x in range(10) if x % 2 == 0]
# [0, 4, 16, 36, 64]

# Nested loops
pairs = [(x, y) for x in range(3) for y in range(3) if x != y]
# [(0,1),(0,2),(1,0),(1,2),(2,0),(2,1)]

# Flatten nested list
matrix = [[1,2,3],[4,5,6],[7,8,9]]
flat = [x for row in matrix for x in row]   # [1,2,3,4,5,6,7,8,9]

# Other comprehension types
{x: x**2 for x in range(5)}     # dict comprehension
{x**2 for x in range(5)}        # set comprehension
(x**2 for x in range(5))        # generator expression (lazy, use () not [])

# When NOT to use comprehension
# If logic is complex (multiple if/else, nested ifs) → use a regular loop
# If you need side effects (like printing) → use a loop (or map)
# If the result is very large → use a generator expression instead
result = sum(x**2 for x in range(10**7))  # generator — no big list in memory
```

---

### 6. What is the difference between `append` and `extend` in Python?

**Answer:**
- `append(item)` — adds a **single item** to the end of the list (even if that item is a list)
- `extend(iterable)` — adds **each element** from the iterable to the list

```python
lst = [1, 2, 3]

lst.append([4, 5])   # [1, 2, 3, [4, 5]] — nested list added as one item
lst.extend([4, 5])   # [1, 2, 3, 4, 5]  — elements individually added
lst.extend("abc")    # [1, 2, 3, 'a', 'b', 'c'] — strings are iterable

# append + list → nested
lst = [1, 2]
lst.append([3, 4])   # [1, 2, [3, 4]]

# extend + list → flat
lst = [1, 2]
lst.extend([3, 4])   # [1, 2, 3, 4]

# Concatenation (non-mutating — creates new list)
result = [1, 2] + [3, 4]   # [1, 2, 3, 4]
result = [0] * 5            # [0, 0, 0, 0, 0]

# += on lists uses extend behavior (mutates original)
lst = [1, 2]
lst += [3, 4]    # same as lst.extend([3,4]) — mutates in place
```

---

### 7. What is a dictionary and how is it different from a list?

**Answer:**
- **List** — ordered sequence accessed by integer index (0, 1, 2...)
- **Dict** — mapping of key→value pairs, accessed by key (any hashable type)

```python
# List — positional access, O(n) search by value
fruits = ["apple", "banana", "cherry"]
fruits[0]          # "apple"
fruits.index("banana")  # 1 — O(n)

# Dict — key access, O(1) average lookup by key
person = {"name": "Alice", "age": 30, "city": "NYC"}
person["name"]         # "Alice" — O(1)
person.get("phone")    # None — safe get, no KeyError
person.get("phone", "N/A") # "N/A" — default value

# Dict operations
person["email"] = "a@b.com"   # add key
del person["city"]             # delete key
"name" in person               # True — check membership (checks keys)
person.keys()                  # dict_keys(["name","age","email"])
person.values()                # dict_values(["Alice",30,"a@b.com"])
person.items()                 # dict_items([("name","Alice"), ...])

# Iteration
for key in person:               # iterates over keys
    print(key, person[key])

for key, val in person.items():  # iterates key-value pairs
    print(f"{key}: {val}")

# Dict comprehension
word_lengths = {word: len(word) for word in ["hi","hello","hey"]}
# {"hi":2, "hello":5, "hey":3}

# Merging (Python 3.9+)
merged = {"a": 1} | {"b": 2}    # {"a":1,"b":2}
d = {"a": 1}
d |= {"b": 2}                    # update in-place
```

---

### 8. How does Python handle exceptions?

**Answer:**
Python uses `try/except/else/finally` blocks. Exceptions are objects that inherit from `BaseException`. You should catch specific exception types, not bare `except:`.

```python
# Basic structure
try:
    result = 10 / 0                  # raises ZeroDivisionError
    data = int("abc")               # raises ValueError
except ZeroDivisionError:
    print("Cannot divide by zero")
except (TypeError, ValueError) as e: # catch multiple types
    print(f"Type or value error: {e}")
except Exception as e:               # catch ANY non-system exception
    print(f"Unexpected: {e}")
    raise                            # re-raise the same exception
else:
    print("No exception occurred")  # only runs if try succeeded
finally:
    print("Always runs")            # cleanup: close files, DB connections

# Raising exceptions
raise ValueError("Age must be positive")
raise TypeError("Expected int") from original_exception  # chain exceptions

# Custom exceptions
class ValidationError(Exception):
    def __init__(self, field, message):
        super().__init__(message)
        self.field = field

    def __str__(self):
        return f"Validation failed on '{self.field}': {super().__str__()}"

raise ValidationError("email", "Invalid format")

# Exception hierarchy (know the key ones)
# BaseException
# ├── SystemExit          — process.exit() equivalent
# ├── KeyboardInterrupt   — Ctrl+C
# └── Exception           — most user exceptions inherit from here
#     ├── TypeError
#     ├── ValueError
#     ├── KeyError
#     ├── IndexError
#     ├── AttributeError
#     ├── NameError
#     ├── FileNotFoundError (OSError subclass)
#     ├── RuntimeError
#     └── StopIteration

# Context manager (with statement) for automatic cleanup
with open("file.txt") as f:
    data = f.read()
# File is automatically closed even if exception occurs
```

---

### 9. What is `None` in Python?

**Answer:**
`None` is Python's null value — a singleton representing the absence of a value. It's the return value of functions that don't explicitly return anything. Its type is `NoneType`.

```python
# None is a singleton
type(None)  # <class 'NoneType'>
None is None  # True — use `is` to check, not ==

# Functions return None implicitly
def greet(name):
    print(f"Hello {name}")  # no return statement

result = greet("Alice")
print(result)   # None

# Common uses
def find_user(id):
    user = db.query(id)
    return user if user else None   # signal "not found"

# Checking for None
x = None
if x is None:          # ✅ preferred
    print("no value")
if x is not None:      # ✅ preferred
    print("has value")
if not x:              # ❌ works but also catches 0, "", [], etc.
    print("falsy")

# Default mutable argument pattern
def append_to(element, lst=None):
    if lst is None:            # None as sentinel value
        lst = []
    lst.append(element)
    return lst

# Optional type hint
from typing import Optional
def find(id: int) -> Optional[str]:   # can return str or None
    ...
# Modern syntax (Python 3.10+)
def find(id: int) -> str | None:
    ...
```

---

### 10. What are Python's built-in data types?

**Answer:**

```python
# Numeric
x = 42           # int — unlimited precision
y = 3.14         # float — double precision
z = 2+3j         # complex
b = True         # bool (subclass of int: True==1, False==0)

# Sequence
s = "hello"      # str — immutable sequence of Unicode chars
lst = [1,2,3]    # list — mutable ordered sequence
t = (1,2,3)      # tuple — immutable ordered sequence
by = b"bytes"    # bytes — immutable sequence of bytes
ba = bytearray(b"bytes")  # bytearray — mutable bytes

# Mapping
d = {"key": "value"}  # dict

# Set types
s = {1, 2, 3}          # set — mutable, unique, unordered
fs = frozenset([1,2])  # frozenset — immutable set (hashable)

# None
n = None         # NoneType

# Check types
isinstance(42, int)     # True
isinstance(True, int)   # True — bool IS an int
isinstance(42, (int, float))  # True — multiple types

# Type conversion
int("42")         # 42
float("3.14")     # 3.14
str(42)           # "42"
list("abc")       # ['a','b','c']
list({1,2,3})     # [1,2,3] (order not guaranteed)
tuple([1,2,3])    # (1,2,3)
set([1,2,2,3])    # {1,2,3}
dict([("a",1)])   # {"a":1}
bool(0)           # False
bool([])          # False
bool("hi")        # True
```

---

## 🟡 INTERMEDIATE

---

### 11. What are Python decorators? How do you write one?

**Answer:**
A decorator is a function that takes another function as input, wraps it with additional behavior, and returns the wrapped function. They're applied using `@decorator_name` syntax above a function definition.

```python
import functools
import time

# A decorator is just a function that takes a function and returns a function
def my_decorator(func):
    @functools.wraps(func)  # preserves original function's __name__, __doc__, etc.
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)   # call original function
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@my_decorator  # equivalent to: greet = my_decorator(greet)
def greet(name):
    return f"Hello, {name}!"

greet("Alice")
# Calling greet
# greet returned Hello, Alice!
# Hello, Alice!

# Decorator with arguments (extra layer of nesting)
def repeat(n):               # outer function receives decorator args
    def decorator(func):     # actual decorator
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(n):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator          # return the decorator

@repeat(3)
def say_hi(): print("Hi!")
say_hi()  # prints "Hi!" three times

# Practical examples
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

def retry(max_attempts=3, delay=1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    time.sleep(delay)
        return wrapper
    return decorator

@retry(max_attempts=3, delay=0.5)
@timer
def fetch_data(url):
    return requests.get(url).json()

# Class-based decorator
class RateLimit:
    def __init__(self, calls_per_second):
        self.calls_per_second = calls_per_second
        self.calls = []

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            now = time.time()
            self.calls = [t for t in self.calls if now - t < 1.0]
            if len(self.calls) >= self.calls_per_second:
                raise Exception("Rate limit exceeded")
            self.calls.append(now)
            return func(*args, **kwargs)
        return wrapper
```

---

### 12. What is the difference between `@staticmethod`, `@classmethod`, and instance methods?

**Answer:**

| | Instance method | `@classmethod` | `@staticmethod` |
|-|----------------|----------------|-----------------|
| First param | `self` (instance) | `cls` (class) | nothing |
| Access instance | ✅ | ❌ | ❌ |
| Access class | via `self.__class__` | ✅ | ❌ |
| Called on | instance or class | instance or class | instance or class |
| Use case | instance behavior | alternative constructors | utility functions |

```python
class Temperature:
    _unit = "Celsius"  # class variable

    def __init__(self, degrees):
        self.degrees = degrees  # instance variable

    # Instance method — receives the specific instance via `self`
    def to_fahrenheit(self):
        return self.degrees * 9/5 + 32  # accesses instance data

    def __repr__(self):
        return f"Temperature({self.degrees}°{self._unit})"

    # Class method — receives the CLASS (not instance) as first arg
    # Used as alternative constructors (factory methods)
    @classmethod
    def from_fahrenheit(cls, fahrenheit):
        celsius = (fahrenheit - 32) * 5/9
        return cls(celsius)  # cls() works correctly even with subclasses

    @classmethod
    def set_unit(cls, unit):
        cls._unit = unit  # modifies class variable for all instances

    # Static method — no implicit first argument
    # Just a regular function logically grouped in the class
    @staticmethod
    def is_valid(degrees):
        return degrees >= -273.15  # absolute zero check

# Usage
t = Temperature(100)
t.to_fahrenheit()               # 212.0 — instance method
Temperature.from_fahrenheit(212) # Temperature(100°Celsius) — class method
Temperature.is_valid(-300)       # False — static method
t.is_valid(-300)                 # False — static also callable on instance
```

---

### 13. What is a generator in Python? When would you use one?

**Answer:**
A generator is a function that uses `yield` to produce values lazily, one at a time. It pauses execution at each `yield` and resumes from that point on the next call. Generators use very little memory because they don't compute all values at once.

```python
# Regular function — builds entire list in memory
def get_squares(n):
    return [x**2 for x in range(n)]   # all n values in memory at once

# Generator function — computes values lazily
def generate_squares(n):
    for x in range(n):
        yield x**2     # pauses here; resumes on next call

# Usage
gen = generate_squares(5)
next(gen)    # 0 — get next value
next(gen)    # 1
list(gen)    # [4, 9, 16] — exhaust remaining (0,1 already consumed)

# Generators are iterable
for sq in generate_squares(5):
    print(sq)   # 0, 1, 4, 9, 16

# Generator expression (concise, no function needed)
squares = (x**2 for x in range(1000000))  # lazy, no list created
total = sum(squares)  # computes without storing all values

# Real-world use case: reading large files
def read_large_file(filepath):
    with open(filepath) as f:
        for line in f:
            yield line.strip()  # yields one line at a time — no full file in memory

for line in read_large_file("huge_log.txt"):
    if "ERROR" in line:
        print(line)

# yield from — delegate to sub-generator
def chain(*iterables):
    for it in iterables:
        yield from it   # flattens one level

list(chain([1,2], [3,4], [5]))  # [1,2,3,4,5]

# Two-way communication via send()
def accumulator():
    total = 0
    while True:
        value = yield total    # receive via send(), emit total
        if value is None:
            break
        total += value

acc = accumulator()
next(acc)        # prime the generator (advance to first yield) → 0
acc.send(10)     # total = 10
acc.send(20)     # total = 30
acc.send(5)      # total = 35
```

---

### 14. What is the Global Interpreter Lock (GIL) in Python?

**Answer:**
The GIL (Global Interpreter Lock) is a mutex in CPython that allows only **one Python thread to execute at a time**, even on multi-core systems. This means Python threads don't provide true parallelism for CPU-bound tasks.

```python
# Threading is good for I/O-bound tasks (network calls, file I/O)
# — GIL is released during I/O operations
import threading
import requests

def fetch(url):
    response = requests.get(url)  # GIL released during network wait
    return response.json()

# Threads work well here because GIL is released during HTTP request
threads = [threading.Thread(target=fetch, args=(url,)) for url in urls]
for t in threads: t.start()
for t in threads: t.join()  # wait for all

# ❌ Threads do NOT help for CPU-bound tasks (GIL prevents true parallelism)
def compute(n):
    return sum(i**2 for i in range(n))

# ✅ Use multiprocessing for CPU-bound tasks (separate processes = no GIL)
from multiprocessing import Pool

def main():
    with Pool(processes=4) as pool:  # 4 separate Python processes
        results = pool.map(compute, [10**6, 10**6, 10**6, 10**6])

# ✅ concurrent.futures — unified high-level API
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

# I/O-bound: use threads
with ThreadPoolExecutor(max_workers=10) as executor:
    futures = [executor.submit(fetch, url) for url in urls]
    results = [f.result() for f in futures]

# CPU-bound: use processes
with ProcessPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(compute, [10**6]*4))

# GIL is NOT present in:
# - asyncio (cooperative multitasking, single thread)
# - C extensions (numpy, pandas release GIL for heavy ops)
# - PyPy (different implementation)
# - Jython, IronPython (no GIL)
```

---

### 15. What are Python context managers (`with` statement)?

**Answer:**
Context managers ensure that resources are properly acquired and released, even if exceptions occur. The `with` statement calls `__enter__` at the start and `__exit__` at the end.

```python
# Class-based context manager
class DatabaseConnection:
    def __init__(self, url):
        self.url = url
        self.conn = None

    def __enter__(self):
        print("Opening connection")
        self.conn = connect(self.url)
        return self.conn           # available as `as` target

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Closing connection")
        if self.conn:
            self.conn.close()
        # Return True to SUPPRESS exceptions, False (or None) to propagate
        return False

with DatabaseConnection("postgresql://localhost/mydb") as conn:
    conn.execute("SELECT 1")
# conn.close() called automatically, even if exception occurred

# contextlib — easier way using a generator
from contextlib import contextmanager

@contextmanager
def timer(label=""):
    import time
    start = time.perf_counter()
    try:
        yield           # code inside `with` block runs here
    finally:            # always runs (like __exit__)
        elapsed = time.perf_counter() - start
        print(f"{label}: {elapsed:.4f}s")

with timer("database query"):
    result = db.query("SELECT * FROM users")

# Suppress exceptions
from contextlib import suppress
with suppress(FileNotFoundError):
    os.remove("might_not_exist.txt")  # won't raise if file missing

# Multiple context managers
with open("input.txt") as fin, open("output.txt", "w") as fout:
    fout.write(fin.read().upper())

# contextlib.ExitStack — dynamic number of context managers
from contextlib import ExitStack
files = ["a.txt", "b.txt", "c.txt"]
with ExitStack() as stack:
    handles = [stack.enter_context(open(f)) for f in files]
    data = [h.read() for h in handles]
```

---

### 16. How do Python's `*` and `**` work in different contexts?

**Answer:**

```python
# In FUNCTION DEFINITIONS — collecting
def f(*args, **kwargs):
    print(args)   # tuple of positional args
    print(kwargs) # dict of keyword args

# In FUNCTION CALLS — unpacking/spreading
def add(a, b, c): return a + b + c
nums = [1, 2, 3]
add(*nums)            # add(1, 2, 3) — unpack list
add(**{"a":1,"b":2,"c":3})  # unpack dict as keyword args

# In ASSIGNMENTS — rest/spread
a, *rest = [1, 2, 3, 4]   # rest = [2,3,4]
first, *_, last = [1,2,3,4,5]  # first=1, last=5

# In list/dict literals
combined = [*list1, *list2]     # merge lists
merged = {**dict1, **dict2}     # merge dicts (right wins on conflict)
unique = {*set1, *set2}         # union into set literal

# Keyword-only parameters (after *)
def config(host, port, *, timeout=30, retries=3):
    # timeout and retries MUST be passed as keywords
    pass
config("localhost", 5432, timeout=60)        # ✅
config("localhost", 5432, 60)                # ❌ TypeError

# Positional-only parameters (before /)
def pow(base, exp, /):  # base and exp can ONLY be positional
    return base ** exp
pow(2, 10)       # ✅
pow(base=2, exp=10)  # ❌ TypeError

# Combined (PEP 570)
def full(pos_only, /, normal, *, kw_only):
    pass
```

---

### 17. What is `@property` in Python?

**Answer:**
`@property` allows you to define methods that are accessed like attributes (no parentheses). It provides a clean interface for getters, setters, and deleters while keeping internal implementation private.

```python
class BankAccount:
    def __init__(self, initial_balance):
        self._balance = initial_balance  # private by convention

    @property
    def balance(self):
        """Getter — accessed as account.balance (not account.balance())"""
        return self._balance

    @balance.setter
    def balance(self, amount):
        """Setter — triggered by: account.balance = 100"""
        if not isinstance(amount, (int, float)):
            raise TypeError("Balance must be a number")
        if amount < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = amount

    @balance.deleter
    def balance(self):
        """Deleter — triggered by: del account.balance"""
        self._balance = 0

    # Computed property — no setter needed (read-only)
    @property
    def is_wealthy(self):
        return self._balance > 1_000_000

acc = BankAccount(1000)
acc.balance        # 1000 — calls getter
acc.balance = 500  # calls setter
acc.balance = -1   # raises ValueError
del acc.balance    # calls deleter
acc.is_wealthy     # False — computed property

# Property for caching (lazy evaluation)
class Circle:
    def __init__(self, radius):
        self.radius = radius
        self._area = None   # cache

    @property
    def area(self):
        if self._area is None:
            import math
            self._area = math.pi * self.radius ** 2  # computed once
        return self._area

    @radius.setter  # must redefine this if radius changes area
    def radius(self, value):
        self._radius = value
        self._area = None  # invalidate cache
```

---

### 18. How does Python's `collections` module help?

**Answer:**
The `collections` module provides specialized container types that extend dict, list, tuple, and set with extra functionality.

```python
from collections import (
    defaultdict, Counter, OrderedDict, deque, namedtuple, ChainMap
)

# defaultdict — auto-creates default value for missing keys
word_count = defaultdict(int)       # default: 0
for word in "hello world hello".split():
    word_count[word] += 1           # no KeyError on first access
# defaultdict(int, {"hello":2, "world":1})

graph = defaultdict(list)           # default: []
graph["A"].append("B")
graph["A"].append("C")

# Counter — count hashable objects
c = Counter("aabbbcc")              # Counter({'b':3,'a':2,'c':2})
c = Counter(["red","blue","red","red"])
c.most_common(2)                    # [("red",3),("blue",1)] — top 2
c["red"]                            # 3
c["green"]                          # 0 — returns 0 for missing (not KeyError)
c + Counter(["red"])                # add counts
c.elements()                        # iterator with each element repeated by count
c.subtract(["red","red"])          # subtract counts (can go negative)
c.total()                           # sum of all counts (Python 3.10+)

# deque — double-ended queue, O(1) append/pop from both ends
dq = deque([1, 2, 3], maxlen=5)   # optional max size
dq.appendleft(0)                   # [0,1,2,3]
dq.popleft()                       # 0, O(1) ← much faster than list.pop(0)
dq.rotate(2)                       # [2,3,1] — rotate right by 2
dq.rotate(-1)                      # [3,1,2] — rotate left by 1
# deque as queue: appendleft + pop, or append + popleft
# deque as stack: append + pop

# namedtuple — tuple with named fields
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
p.x, p.y         # 3, 4
p[0], p[1]       # 3, 4 — still works as tuple
p._asdict()      # OrderedDict([("x",3),("y",4)])
p._replace(x=10) # Point(x=10, y=4) — returns new instance

# ChainMap — chain multiple dicts into single view
defaults = {"color":"blue", "size":"md"}
user_prefs = {"color":"red"}
combined = ChainMap(user_prefs, defaults)
combined["color"]  # "red"  — user_prefs wins
combined["size"]   # "md"   — from defaults
```

---

### 19. What is the difference between deep copy and shallow copy?

**Answer:**

```python
import copy

original = {"a": 1, "nested": [1, 2, 3], "ref": {"inner": 42}}

# Assignment — NOT a copy (same reference)
same_ref = original
same_ref["a"] = 99          # ❌ changes original too
print(original["a"])        # 99

# Shallow copy — new outer object, but nested objects are still shared
shallow = original.copy()           # dict method
shallow = copy.copy(original)       # copy module
shallow = {**original}              # spread (dict only)
shallow = original[:]               # slice (list only)

shallow["a"] = 0                    # ✅ doesn't affect original["a"]
shallow["nested"].append(99)        # ❌ DOES affect original["nested"]!
print(original["nested"])           # [1,2,3,99] — shared reference!

# Deep copy — fully independent copy at all levels
deep = copy.deepcopy(original)
deep["nested"].append(99)           # ✅ doesn't affect original
print(original["nested"])           # [1,2,3] — untouched

# For simple (flat) objects, shallow is sufficient and faster
flat = {"a": 1, "b": 2}
flat_copy = flat.copy()             # safe for flat dicts

# For JSON-serializable data (quick deep clone, loses non-JSON types)
import json
deep_json = json.loads(json.dumps(original))  # loses datetime, set, etc.

# Custom __copy__ and __deepcopy__
class MyClass:
    def __copy__(self):
        new = MyClass()
        new.__dict__.update(self.__dict__)
        return new

    def __deepcopy__(self, memo):
        new = MyClass()
        memo[id(self)] = new   # prevents infinite recursion on circular refs
        for k, v in self.__dict__.items():
            setattr(new, k, copy.deepcopy(v, memo))
        return new
```

---

### 20. How does Python's `async`/`await` work?

**Answer:**
Python's `asyncio` enables concurrent I/O using cooperative multitasking on a single thread. `async def` creates a coroutine. `await` pauses the coroutine until the awaited thing is ready, allowing other coroutines to run.

```python
import asyncio
import aiohttp  # async HTTP client

# async function returns a coroutine object (not the result)
async def fetch_url(session, url):
    async with session.get(url) as response:
        return await response.json()    # await pauses until response is ready

# Sequential — one at a time (slow)
async def sequential(urls):
    async with aiohttp.ClientSession() as session:
        results = []
        for url in urls:
            result = await fetch_url(session, url)  # waits for each
            results.append(result)
        return results

# Concurrent — all at once (fast)
async def concurrent(urls):
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url(session, url) for url in urls]
        results = await asyncio.gather(*tasks)    # all run simultaneously
        return results

# asyncio.gather — run multiple coroutines concurrently
results = await asyncio.gather(coro1(), coro2(), coro3())

# asyncio.gather with exception handling
results = await asyncio.gather(
    coro1(), coro2(),
    return_exceptions=True  # failed coroutines return exception, don't cancel others
)

# Task — schedule a coroutine to run concurrently immediately
async def main():
    task1 = asyncio.create_task(fetch_url(...))  # starts immediately
    task2 = asyncio.create_task(fetch_url(...))  # starts immediately
    await asyncio.sleep(0)  # yield to let tasks run
    r1 = await task1
    r2 = await task2

# Timeout
async def with_timeout():
    try:
        result = await asyncio.wait_for(slow_operation(), timeout=5.0)
    except asyncio.TimeoutError:
        print("Operation timed out")

# Async context manager
async def managed_resource():
    async with aiofiles.open("file.txt") as f:  # pip install aiofiles
        content = await f.read()
        return content

# Async generator
async def paginate(api_client, endpoint):
    page = 1
    while True:
        data = await api_client.get(endpoint, params={"page": page})
        if not data: break
        for item in data:
            yield item          # async yield
        page += 1

async for item in paginate(client, "/api/users"):
    process(item)

# Run the event loop
asyncio.run(main())  # Python 3.7+ — preferred
```

---

## 🔴 ADVANCED

---

### 21. What are metaclasses in Python?

**Answer:**
A metaclass is the "class of a class." Just as classes define how instances behave, metaclasses define how classes themselves behave. The default metaclass is `type`. Metaclasses allow you to intercept and customize class creation.

```python
# type() is the metaclass of all classes
type(int)    # <class 'type'>
type(str)    # <class 'type'>
type(list)   # <class 'type'>

# type() can create classes dynamically
# type(name, bases, dict)
Dog = type("Dog", (object,), {
    "speak": lambda self: "Woof!",
    "legs": 4
})
d = Dog()
d.speak()  # "Woof!"

# Custom metaclass — controls class creation
class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        # __call__ runs when you do ClassName()
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]

class Database(metaclass=SingletonMeta):
    def __init__(self):
        self.connection = connect()

db1 = Database()
db2 = Database()
db1 is db2  # True — same instance always returned

# __init_subclass__ — simpler alternative to metaclasses (Python 3.6+)
class Plugin:
    _registry = {}

    def __init_subclass__(cls, plugin_name=None, **kwargs):
        super().__init_subclass__(**kwargs)
        if plugin_name:
            Plugin._registry[plugin_name] = cls

class CSVPlugin(Plugin, plugin_name="csv"):
    def load(self, path): ...

class JSONPlugin(Plugin, plugin_name="json"):
    def load(self, path): ...

Plugin._registry["csv"]()  # CSVPlugin instance

# __class_getitem__ — for generics/subscript notation
class Stack:
    def __class_getitem__(cls, item):
        return f"Stack[{item}]"

Stack[int]   # "Stack[int]"
```

---

### 22. What is `__slots__` and when would you use it?

**Answer:**
By default, Python instances use a dict (`__dict__`) to store attributes, which is flexible but uses more memory. `__slots__` replaces this with a fixed set of attributes stored in a C array — much more memory-efficient and slightly faster.

```python
# Default — uses __dict__ (flexible but memory-hungry)
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

p = Point(1, 2)
p.__dict__      # {"x":1, "y":2}
p.z = 3         # ✅ can add arbitrary attributes

# With __slots__ — no __dict__, fixed attributes only
class PointSlotted:
    __slots__ = ("x", "y")  # must declare all attributes

    def __init__(self, x, y):
        self.x = x
        self.y = y

p = PointSlotted(1, 2)
# p.__dict__  # ❌ AttributeError — no __dict__
# p.z = 3    # ❌ AttributeError — can't add new attributes

# Memory comparison
import sys
sys.getsizeof(Point(1,2))        # ~48 bytes for instance + ~232 for __dict__
sys.getsizeof(PointSlotted(1,2)) # ~56 bytes — no __dict__ overhead

# Benchmark: 1 million instances
# Regular: ~300MB, Slotted: ~56MB

# Inheritance with __slots__
class Base:
    __slots__ = ("x",)

class Child(Base):
    __slots__ = ("y",)   # add only new slots; base slots still available
    # If you omit __slots__ in child, __dict__ is re-added

# Use __slots__ when:
# ✅ Creating millions of instances (sensors, data records)
# ✅ Know exact set of attributes at design time
# ❌ Need to dynamically add attributes
# ❌ Using multiple inheritance (complex slot behavior)
```

---

### 23. How does Python's memory management work?

**Answer:**

```python
# Reference counting — primary mechanism
# Each object has a reference count; when it hits 0, memory is freed
import sys
x = [1, 2, 3]
sys.getrefcount(x)  # 2 (x + argument to getrefcount)
y = x               # refcount = 3
del x               # refcount = 2 (y still holds it)
del y               # refcount = 1... then 0 → freed

# Cyclic garbage collector — handles circular references
# Reference counting alone can't free these:
class Node:
    def __init__(self): self.next = None

a = Node()
b = Node()
a.next = b
b.next = a   # circular: a→b→a
del a, b     # refcount never hits 0! GC handles this

import gc
gc.collect()    # manually trigger GC
gc.get_count()  # (gen0_count, gen1_count, gen2_count) — three generations
gc.disable()    # disable GC (dangerous, only if you're sure no cycles)

# Memory pools — CPython maintains pools for small objects
# Objects < 512 bytes: allocated from private heap managed by CPython
# Objects ≥ 512 bytes: allocated directly via malloc

# Common memory leak patterns
leaks = []
def create_leak():
    data = [0] * 10000        # large list
    leaks.append(data)         # appended to global — never GC'd

# Profile memory
from tracemalloc import start, take_snapshot, compare_to, stop, clear_traces
start()
# ... run code ...
snapshot = take_snapshot()
stats = snapshot.statistics("lineno")
for stat in stats[:5]:
    print(stat)   # shows memory usage per line

# Weak references — don't prevent GC
import weakref
obj = SomeObject()
weak = weakref.ref(obj)
weak()   # returns obj if still alive, None if GC'd
del obj
weak()   # None
```

---

### 24. How do you implement design patterns in Python?

**Answer:**

```python
# Singleton — one instance only
class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

# Observer / Event System
class EventEmitter:
    def __init__(self):
        self._listeners = {}

    def on(self, event, callback):
        self._listeners.setdefault(event, []).append(callback)
        return lambda: self._listeners[event].remove(callback)  # returns unsubscribe fn

    def emit(self, event, *args, **kwargs):
        for callback in self._listeners.get(event, []):
            callback(*args, **kwargs)

emitter = EventEmitter()
unsubscribe = emitter.on("data", lambda d: print("received:", d))
emitter.emit("data", {"key": "value"})  # received: {"key": "value"}
unsubscribe()  # remove listener

# Strategy pattern — swap algorithms at runtime
from abc import ABC, abstractmethod
class SortStrategy(ABC):
    @abstractmethod
    def sort(self, data): ...

class QuickSort(SortStrategy):
    def sort(self, data): return sorted(data)  # simplified

class MergeSort(SortStrategy):
    def sort(self, data): return sorted(data, key=None)  # simplified

class Sorter:
    def __init__(self, strategy: SortStrategy):
        self.strategy = strategy
    def sort(self, data):
        return self.strategy.sort(data)

s = Sorter(QuickSort())
s.sort([3,1,2])
s.strategy = MergeSort()  # swap strategy at runtime

# Decorator pattern (structural, not Python decorator)
class Coffee:
    def cost(self): return 5
    def description(self): return "Coffee"

class MilkDecorator:
    def __init__(self, coffee): self.coffee = coffee
    def cost(self): return self.coffee.cost() + 1
    def description(self): return self.coffee.description() + " + Milk"

drink = MilkDecorator(Coffee())
drink.cost()         # 6
drink.description()  # "Coffee + Milk"

# Factory pattern
def get_database(db_type: str):
    factories = {
        "postgres": PostgresDB,
        "mysql": MySQLDB,
        "sqlite": SQLiteDB,
    }
    cls = factories.get(db_type)
    if not cls:
        raise ValueError(f"Unknown db type: {db_type}")
    return cls()
```

---

### 25. How do you optimize Python code for performance?

**Answer:**

```python
# 1. Use built-ins and library functions (implemented in C)
# ❌ Slow
result = 0
for x in range(1000000):
    result += x

# ✅ Fast — sum() is implemented in C
result = sum(range(1000000))

# 2. Comprehensions over loops (faster due to C-level loop)
# ❌ Slower
result = []
for x in range(1000):
    result.append(x**2)

# ✅ Faster
result = [x**2 for x in range(1000)]

# 3. Use sets/dicts for O(1) lookups
big_list = list(range(10000))
big_set = set(range(10000))

9999 in big_list   # O(n) — linear scan
9999 in big_set    # O(1) — hash lookup

# 4. Avoid redundant attribute lookups in loops
import math
# ❌
for i in range(1000): math.sqrt(i)

# ✅ Local variable lookup is faster
sqrt = math.sqrt
for i in range(1000): sqrt(i)

# 5. Use generators for large datasets
# ❌ Creates full list in memory
total = sum([x**2 for x in range(10**7)])

# ✅ Generator — no intermediate list
total = sum(x**2 for x in range(10**7))

# 6. Profile first — find actual bottlenecks
import cProfile
cProfile.run("my_function()")

import timeit
timeit.timeit("sum(range(1000))", number=10000)

# 7. NumPy for numerical operations
import numpy as np
arr = np.arange(1000000)
arr ** 2          # vectorized, runs in C — much faster than list

# 8. functools.lru_cache for memoization
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 2: return n
    return fib(n-1) + fib(n-2)

# 9. slots for memory-efficient classes (see Q22)

# 10. Use local variables instead of globals
x = 10  # global
def fast():
    x = 10  # local — faster access
    return x
```

---

## 💡 QUICK-FIRE ANSWERS

| Question | Answer |
|----------|--------|
| What is PEP 8? | Python's official style guide — 4-space indent, snake_case for variables, CamelCase for classes, max 79 chars per line |
| What is `__init__` vs `__new__`? | `__new__` creates the instance (rarely overridden). `__init__` initializes it. `__new__` runs first, receives the class; `__init__` receives the newly created instance |
| What is duck typing? | "If it walks like a duck and quacks like a duck, it's a duck." Python checks for capabilities (methods/attributes), not exact types |
| What is `*` in `from module import *`? | Imports all public names (those not starting with `_`). Controlled by `__all__` list in the module |
| What does `if __name__ == "__main__"` do? | Runs the block only when the file is run directly, not when it's imported as a module |
| What is `enumerate()`? | Returns `(index, value)` pairs: `for i, val in enumerate(lst, start=1)` |
| What is `zip()`? | Pairs corresponding elements from multiple iterables: `zip([1,2],[3,4])` → `(1,3),(2,4)` |
| What is the Walrus operator `:=`? | Assignment expression (Python 3.8+): assigns and returns value: `while chunk := f.read(1024): process(chunk)` |
| What is `super()`? | Returns a proxy to the parent class, used to call parent methods: `super().__init__()` |
| What is `__all__` in a module? | A list of names exported when `from module import *` is used. Controls public API |
