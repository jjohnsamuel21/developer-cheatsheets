# Python Interview Cheatsheet

> 30-minute pre-interview review — syntax, built-ins, patterns, and gotchas

---

## 1. Variables & Types

```python
# Python is dynamically typed — variables have no fixed type
x = 10          # int
y = 3.14        # float
z = "hello"     # str
b = True        # bool (note capital T/F)
n = None        # NoneType (Python's null)
c = 2 + 3j      # complex number

# Type checking
type(x)         # <class 'int'>
isinstance(x, int)      # True — preferred for checks (handles inheritance)
isinstance(x, (int, float))  # True if x is int OR float

# Multiple assignment
a, b, c = 1, 2, 3
a = b = c = 0   # all point to same value

# Type conversion
int("42")        # 42
int(3.9)         # 3     — truncates, doesn't round
float("3.14")    # 3.14
str(42)          # "42"
bool(0)          # False — 0, "", None, [], {}, set() are falsy
list("abc")      # ['a','b','c']
tuple([1,2])     # (1, 2)
```

---

## 2. Numbers & Math

```python
# Integer operations
10 // 3         # 3    — floor division (rounds toward -infinity)
10 % 3          # 1    — modulo
2 ** 10         # 1024 — exponentiation
abs(-5)         # 5
divmod(10, 3)   # (3, 1) — (quotient, remainder)

# Python integers have unlimited precision (no overflow)
2 ** 100        # works fine

# Float
round(3.14159, 2)  # 3.14
round(2.5)         # 2   ← banker's rounding (rounds to even)
round(3.5)         # 4

import math
math.floor(4.9)    # 4
math.ceil(4.1)     # 5
math.trunc(4.9)    # 4   — removes decimal part
math.sqrt(16)      # 4.0
math.log(math.e)   # 1.0
math.log2(8)       # 3.0
math.log10(1000)   # 3.0
math.pi            # 3.14159...
math.inf           # infinity
math.isnan(x)      # check for NaN
math.isinf(x)      # check for infinity
math.gcd(12, 8)    # 4    — greatest common divisor
math.lcm(4, 6)     # 12   — least common multiple (Python 3.9+)
math.factorial(5)  # 120
math.comb(10, 3)   # 120  — combinations (n choose k)
math.perm(10, 3)   # 720  — permutations

import random
random.random()           # float in [0.0, 1.0)
random.randint(1, 10)     # int in [1, 10] inclusive
random.choice([1,2,3])    # random element from sequence
random.shuffle(lst)       # shuffles list in-place
random.sample(lst, k=3)  # k unique random elements (no replacement)
random.seed(42)           # set seed for reproducibility
```

---

## 3. String Methods

Strings are immutable — all methods return a new string.

```python
s = "Hello, World!"

# Case
s.upper()           # "HELLO, WORLD!"
s.lower()           # "hello, world!"
s.title()           # "Hello, World!"  — first letter of each word capitalized
s.swapcase()        # "hELLO, wORLD!"  — swap case of each char
s.capitalize()      # "Hello, world!"  — only first char capitalized

# Check / test (return bool)
"abc".isalpha()     # True  — all alphabetic
"123".isdigit()     # True  — all digits
"abc123".isalnum()  # True  — all alphanumeric
"   ".isspace()     # True  — all whitespace
"hello".islower()   # True
"HELLO".isupper()   # True
"Hello World".istitle() # True

# Search / find
s.find("World")      # 7   — index of first match, -1 if not found
s.rfind("l")         # 10  — last occurrence
s.index("World")     # 7   — like find but raises ValueError if not found
s.rindex("l")        # 10
s.count("l")         # 3   — count non-overlapping occurrences
s.startswith("He")   # True
s.endswith("!")      # True

# Strip / pad
"  hello  ".strip()       # "hello"   — removes leading+trailing whitespace
"  hello  ".lstrip()      # "hello  " — left strip
"  hello  ".rstrip()      # "  hello" — right strip
"***hello***".strip("*")  # "hello"   — strip specific chars
"hi".center(10, "-")      # "----hi----"
"hi".ljust(10, ".")       # "hi........"
"hi".rjust(10, ".")       # "........hi"
"42".zfill(5)             # "00042"   — zero-pad on left

# Split / join
"a,b,c".split(",")        # ["a","b","c"]
"a  b  c".split()         # ["a","b","c"] — splits on any whitespace
"a,b,c".rsplit(",", 1)    # ["a,b","c"]   — split from right, max 1 split
"hello\nworld".splitlines()  # ["hello","world"]
",".join(["a","b","c"])   # "a,b,c"  — NOTE: join is on the separator string

# Replace
s.replace("World", "Python")    # "Hello, Python!"
s.replace("l", "L", 1)         # replace first 1 occurrence only

# Slice (same as list slicing)
s[0:5]      # "Hello"
s[-6:]      # "orld!"
s[::-1]     # "!dlroW ,olleH"  — reverse string

# Encoding
"hello".encode("utf-8")    # b'hello' — str to bytes
b"hello".decode("utf-8")   # "hello"  — bytes to str

# Misc
ord("A")         # 65    — Unicode code point of char
chr(65)          # "A"   — char from code point
"abc" * 3        # "abcabcabc"
len("hello")     # 5
"," in "a,b"     # True

# f-strings (preferred formatting)
name, price = "Alice", 9.99
f"Hello {name}, price is {price:.2f}"  # "Hello Alice, price is 9.99"
f"{100/3:.3f}"        # "33.333"
f"{42:>10}"           # "        42"  (right-align in width 10)
f"{42:<10}"           # "42        "  (left-align)
f"{42:010}"           # "0000000042"  (zero-pad)
f"{1234567:,}"        # "1,234,567"   (thousands separator)
f"{0.15:.1%}"         # "15.0%"       (percentage)
f"{'hello'!r}"        # "'hello'"     (repr)
f"{'hello'!u}"        # not valid — use !r, !s, !a
```

---

## 4. Lists

Lists are mutable, ordered, allow duplicates.

```python
lst = [1, 2, 3, 4, 5]

# Mutating methods
lst.append(6)           # adds 6 to end — O(1)
lst.extend([7, 8])      # adds multiple items to end
lst.insert(0, 0)        # insert 0 at index 0 — O(n)
lst.pop()               # removes & returns last element — O(1)
lst.pop(1)              # removes & returns element at index 1 — O(n)
lst.remove(3)           # removes FIRST occurrence of value 3 — O(n), raises ValueError if not found
lst.reverse()           # reverses in-place
lst.sort()              # sorts in-place, ascending
lst.sort(reverse=True)  # descending
lst.sort(key=lambda x: x[1])  # sort by second element
lst.clear()             # removes all elements

# Non-mutating
lst.index(3)            # index of first 3, raises ValueError if not found
lst.count(3)            # count occurrences of 3
lst.copy()              # shallow copy

# Slicing
lst[1:3]      # [2,3]       — elements at indices 1,2
lst[::2]      # [1,3,5]     — every 2nd element
lst[::-1]     # reverse
lst[1:4:2]    # [2,4]       — indices 1,2,3 step 2

# Sorted (non-mutating — returns new list)
sorted([3,1,2])                # [1,2,3]
sorted("hello")                # ["e","h","l","l","o"]
sorted(lst, key=abs, reverse=True)  # sort by abs value descending

# List comprehension — concise way to create lists
squares = [x**2 for x in range(10)]            # [0,1,4,9,...,81]
evens = [x for x in range(20) if x % 2 == 0]  # filter
pairs = [(x,y) for x in [1,2] for y in [3,4]] # nested loops
flat = [x for sublist in nested for x in sublist]  # flatten

# Useful functions with lists
len(lst)         # length
sum(lst)         # sum of elements
min(lst)         # smallest
max(lst)         # largest
enumerate(lst)   # pairs of (index, value)
zip(a, b)        # pairs corresponding elements

for i, val in enumerate(["a","b","c"]):
    print(i, val)   # 0 a, 1 b, 2 c

for x, y in zip([1,2], ["a","b"]):
    print(x, y)     # 1 a, 2 b

# Unpacking
a, *rest = [1,2,3,4]    # a=1, rest=[2,3,4]
first, *_, last = [1,2,3,4]  # first=1, last=4

# Copying
shallow = lst[:]          # shallow copy via slice
shallow = lst.copy()      # same
import copy
deep = copy.deepcopy(lst) # deep copy (copies nested objects too)
```

---

## 5. Tuples

Tuples are immutable, ordered, allow duplicates. Use when data shouldn't change.

```python
t = (1, 2, 3)
t = 1, 2, 3      # parentheses optional
t = (42,)        # single-element tuple — trailing comma required!
t = ()           # empty tuple

# Access (same as list)
t[0]       # 1
t[-1]      # 3
t[1:3]     # (2, 3)

t.count(1)  # 1
t.index(2)  # 1

# Unpacking
a, b, c = (1, 2, 3)
x, *rest = (1, 2, 3, 4)  # x=1, rest=[2,3,4]

# Named tuple — tuples with named fields
from collections import namedtuple
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
p.x  # 3
p.y  # 4

# dataclass (modern alternative, mutable by default)
from dataclasses import dataclass, field
@dataclass
class Point:
    x: float
    y: float
    label: str = "origin"  # default value
    tags: list = field(default_factory=list)  # mutable default

p = Point(1.0, 2.0)
```

---

## 6. Dictionaries

Ordered (Python 3.7+), mutable, keys must be hashable.

```python
d = {"a": 1, "b": 2, "c": 3}
d = dict(a=1, b=2)       # keyword arg creation
d = dict([("a",1), ("b",2)])  # from iterable of pairs

# Access
d["a"]              # 1 — raises KeyError if key missing
d.get("a")          # 1 — returns None if missing
d.get("x", 0)       # 0 — returns default if missing
d.setdefault("a", 0)  # returns existing value; inserts default only if key absent

# Mutation
d["d"] = 4          # add/update
del d["a"]          # delete key — raises KeyError if missing
d.pop("b")          # remove & return value — raises KeyError if missing
d.pop("x", None)    # remove & return, or None if missing
d.update({"e": 5})  # merge another dict in-place
d.update(e=5, f=6)  # keyword syntax
d.clear()           # remove all

# Views (live views — change as dict changes)
d.keys()    # dict_keys(["a","b","c"])
d.values()  # dict_values([1,2,3])
d.items()   # dict_items([("a",1),("b",2),("c",3)])

# Iteration
for k in d: print(k)           # iterate keys
for k, v in d.items(): ...     # iterate pairs
for v in d.values(): ...       # iterate values

# Merge (Python 3.9+)
merged = d1 | d2               # new dict, d2 values win on conflict
d1 |= d2                       # update d1 in-place

# Dict comprehension
squares = {x: x**2 for x in range(5)}   # {0:0, 1:1, 2:4, 3:9, 4:16}
filtered = {k: v for k, v in d.items() if v > 1}

# Check membership
"a" in d        # True — checks keys
"a" not in d    # False

# Useful collections
from collections import defaultdict, Counter, OrderedDict

# defaultdict — auto-creates default on missing key
dd = defaultdict(list)
dd["fruits"].append("apple")   # no KeyError — creates [] automatically
dd = defaultdict(int)          # default is 0
dd["count"] += 1

# Counter — count occurrences
c = Counter("aabbbcc")     # Counter({'b':3,'a':2,'c':2})
c = Counter([1,1,2,3])     # Counter({1:2, 2:1, 3:1})
c.most_common(2)           # [(most_freq_element, count), ...]
c["a"]                     # 2 — returns 0 for missing (not KeyError)
c + Counter("ab")          # add counts
c - Counter("a")           # subtract counts (removes zeros/negatives)
```

---

## 7. Sets

Unordered, mutable, unique elements only. Elements must be hashable.

```python
s = {1, 2, 3}
s = set([1, 2, 2, 3])   # {1,2,3} — deduplication
s = set()               # empty set — NOT {} (that's a dict!)

# Add / remove
s.add(4)
s.discard(4)   # removes if present, no error if absent
s.remove(4)    # removes — raises KeyError if absent
s.pop()        # removes and returns arbitrary element

# Set operations
a = {1, 2, 3}
b = {2, 3, 4}
a | b          # {1,2,3,4}  — union
a & b          # {2,3}      — intersection
a - b          # {1}        — difference (in a but not b)
a ^ b          # {1,4}      — symmetric difference (in one but not both)

# In-place operators
a |= b    # a.update(b)
a &= b    # a.intersection_update(b)
a -= b    # a.difference_update(b)

# Predicates
a.issubset(b)     # all of a in b
a.issuperset(b)   # all of b in a
a.isdisjoint(b)   # no common elements

# frozenset — immutable set (hashable, can be dict key)
fs = frozenset([1, 2, 3])

# Set comprehension
evens = {x for x in range(10) if x % 2 == 0}
```

---

## 8. Functions

```python
# Basic function
def add(a, b):
    return a + b   # returns None if no return statement

# Default arguments — defaults are evaluated ONCE at definition time
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

# *args — captures extra positional args as tuple
def sum_all(*args):
    return sum(args)
sum_all(1, 2, 3, 4)  # 10

# **kwargs — captures extra keyword args as dict
def print_info(**kwargs):
    for k, v in kwargs.items():
        print(f"{k}: {v}")
print_info(name="Alice", age=30)

# Combining — order must be: regular, *args, keyword-only, **kwargs
def full(*args, separator=",", **kwargs):
    pass

# Keyword-only arguments (after * or *args)
def create(name, *, required_keyword, optional_kw="default"):
    pass
create("Alice", required_keyword="value")  # must use keyword

# Positional-only arguments (before /)
def add(x, y, /):  # x and y can ONLY be passed positionally
    return x + y

# Lambda — anonymous single-expression function
square = lambda x: x ** 2
sorted(lst, key=lambda x: x[1])  # sort by second element

# Annotations (type hints, not enforced at runtime)
def add(a: int, b: int) -> int:
    return a + b

# Unpacking in calls
args = [1, 2, 3]
print(*args)         # print(1, 2, 3) — unpacks list as positional args
d = {"end": "\n"}
print("hello", **d)  # unpacks dict as keyword args
```

---

## 9. Comprehensions

```python
# List comprehension
[expr for item in iterable if condition]
[x**2 for x in range(10) if x % 2 == 0]  # [0,4,16,36,64]

# Dict comprehension
{k: v for k, v in items if condition}
{word: len(word) for word in ["hi", "hello"]}  # {"hi":2, "hello":5}

# Set comprehension
{expr for item in iterable}
{len(word) for word in words}  # unique lengths

# Generator expression — lazy, memory-efficient, use () not []
sum(x**2 for x in range(1000000))   # computes lazily, doesn't build list
gen = (x**2 for x in range(10))     # generator object
next(gen)    # 0 — manually advance
next(gen)    # 1

# Nested comprehension
matrix = [[1,2,3],[4,5,6],[7,8,9]]
flat = [x for row in matrix for x in row]  # [1,2,3,4,5,6,7,8,9]
transposed = [[row[i] for row in matrix] for i in range(3)]
```

---

## 10. Iterators & Generators

```python
# Generators — functions that yield values lazily
def fibonacci():
    a, b = 0, 1
    while True:
        yield a          # pauses here, returns a, resumes on next()
        a, b = b, a + b

fib = fibonacci()
next(fib)   # 0
next(fib)   # 1
next(fib)   # 1

# Generator with return value
def gen():
    yield 1
    yield 2
    return "done"   # StopIteration.value = "done"

# yield from — delegate to sub-generator
def chain(*iterables):
    for it in iterables:
        yield from it

# Custom iterator — implement __iter__ and __next__
class Countdown:
    def __init__(self, n): self.n = n
    def __iter__(self): return self
    def __next__(self):
        if self.n <= 0: raise StopIteration
        self.n -= 1
        return self.n + 1

# Built-in iterator functions
iter([1,2,3])           # creates iterator from iterable
next(iterator, default) # get next, or default instead of StopIteration
list(map(f, iterable))  # apply f to each element
list(filter(pred, iterable))  # keep elements where pred is True
from functools import reduce
reduce(lambda a, b: a + b, [1,2,3,4])  # 10

# itertools — essential for interview problems
import itertools
list(itertools.count(1, 2))      # 1,3,5,7,... (infinite)
list(itertools.cycle("abc"))     # a,b,c,a,b,c,... (infinite)
list(itertools.repeat(0, 3))     # [0,0,0]
list(itertools.islice(gen, 5))   # take first 5 from generator
list(itertools.chain([1,2], [3,4]))  # [1,2,3,4]
list(itertools.combinations([1,2,3], 2))  # [(1,2),(1,3),(2,3)]
list(itertools.permutations([1,2,3], 2))  # all 2-length ordered arrangements
list(itertools.product([1,2], [3,4]))     # [(1,3),(1,4),(2,3),(2,4)]
list(itertools.groupby(sorted_data, key=lambda x: x[0]))  # group consecutive equal keys
list(itertools.accumulate([1,2,3,4]))     # [1,3,6,10] — running sum
list(itertools.starmap(pow, [(2,3),(3,2)]))  # [8, 9]
```

---

## 11. Decorators

Decorators wrap a function to add behavior without modifying the original function.

```python
import functools

# Simple decorator
def my_decorator(func):
    @functools.wraps(func)   # preserves original function's __name__, __doc__
    def wrapper(*args, **kwargs):
        print("Before")
        result = func(*args, **kwargs)   # call original
        print("After")
        return result
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

# @my_decorator is equivalent to: say_hello = my_decorator(say_hello)

# Decorator with arguments — extra wrapper layer
def repeat(n):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(n):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(): print("Hi!")

# Common patterns
# Timer decorator
import time
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__} took {end-start:.4f}s")
        return result
    return wrapper

# Memoization
@functools.lru_cache(maxsize=None)  # maxsize=None means unbounded cache
def fib(n):
    if n < 2: return n
    return fib(n-1) + fib(n-2)

fib.cache_info()   # CacheInfo(hits=..., misses=..., maxsize=None, currsize=...)
fib.cache_clear()  # clear the cache

# functools.cache (Python 3.9+) — same as lru_cache(maxsize=None) but simpler
from functools import cache
@cache
def fib(n): ...

# Class decorator
class Singleton:
    _instances = {}
    def __call__(self, cls):
        @functools.wraps(cls)
        def wrapper(*args, **kwargs):
            if cls not in self._instances:
                self._instances[cls] = cls(*args, **kwargs)
            return self._instances[cls]
        return wrapper
```

---

## 12. Classes & OOP

```python
class Animal:
    # Class variable — shared by ALL instances
    species_count = 0

    def __init__(self, name, sound):
        # Instance variables — unique to each instance
        self.name = name
        self._sound = sound      # convention: single _ means "protected" (not enforced)
        self.__secret = "hidden" # double __ triggers name mangling → _Animal__secret
        Animal.species_count += 1

    def speak(self):             # regular method — receives instance as `self`
        return f"{self.name} says {self._sound}"

    @classmethod
    def from_file(cls, filename):    # class method — receives class as `cls`
        # used as alternative constructor
        data = open(filename).read().split()
        return cls(data[0], data[1])

    @staticmethod
    def is_valid_name(name):    # static method — no implicit first arg
        return isinstance(name, str) and len(name) > 0

    @property
    def info(self):             # getter — access as attribute, not method call
        return f"Animal: {self.name}"

    @info.setter
    def info(self, value):      # setter
        self.name = value.split(":")[1].strip()

    @info.deleter
    def info(self):             # deleter
        del self.name

    def __repr__(self):   # unambiguous string representation — for devs
        return f"Animal({self.name!r}, {self._sound!r})"

    def __str__(self):    # readable string — for users; falls back to __repr__
        return f"Animal: {self.name}"

    def __len__(self):    return len(self.name)
    def __eq__(self, other):   return self.name == other.name
    def __lt__(self, other):   return self.name < other.name
    def __hash__(self):   return hash(self.name)  # needed if __eq__ defined
    def __contains__(self, item): ...
    def __getitem__(self, key): ...
    def __setitem__(self, key, val): ...
    def __call__(self, *args): ...  # makes instance callable


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "woof")   # call parent __init__
        self.breed = breed

    def speak(self):                     # override parent method
        return super().speak() + "!"    # call parent's version

# Abstract classes — enforce interface
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...  # must be implemented by subclasses

    @abstractmethod
    def perimeter(self) -> float: ...

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return math.pi * self.r**2
    def perimeter(self): return 2 * math.pi * self.r

# isinstance and issubclass
isinstance(dog, Dog)     # True
isinstance(dog, Animal)  # True — includes parent classes
issubclass(Dog, Animal)  # True
```

---

## 13. Error Handling & Exceptions

```python
# Basic try/except/else/finally
try:
    result = 10 / 0
except ZeroDivisionError:                # catch specific type
    print("Division by zero!")
except (TypeError, ValueError) as e:     # catch multiple types
    print(f"Type or value error: {e}")
except Exception as e:                   # catch any non-system exception
    print(f"Unexpected: {e}")
    raise                                # re-raise the same exception
else:
    print("No exception occurred")      # runs only if no exception
finally:
    print("Always runs")                # cleanup: close files, connections

# Raise exceptions
raise ValueError("message")
raise TypeError("wrong type") from original_exception  # chain exceptions

# Common built-in exceptions
# Exception          — base for all non-system exceptions
# TypeError          — wrong type
# ValueError         — right type, wrong value (e.g., int("abc"))
# KeyError           — dict key not found
# IndexError         — list index out of range
# AttributeError     — object has no such attribute
# NameError          — name not defined
# FileNotFoundError  — file doesn't exist (subclass of OSError)
# PermissionError    — OS permission denied
# RuntimeError       — generic runtime error
# StopIteration      — iterator exhausted
# RecursionError     — max recursion depth exceeded
# MemoryError        — out of memory
# OverflowError      — numeric overflow
# ZeroDivisionError  — division by zero
# ImportError        — import failed
# ModuleNotFoundError — module not found

# Custom exceptions
class AppError(Exception):
    """Base exception for this application."""
    pass

class DatabaseError(AppError):
    def __init__(self, query, message):
        super().__init__(message)
        self.query = query

# Context manager — ensures cleanup with `with` statement
class ManagedResource:
    def __enter__(self):
        print("acquiring resource")
        return self   # available as `as` target
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("releasing resource")
        return False  # True would suppress exceptions

with ManagedResource() as r:
    r.do_something()

# contextlib — easier context managers
from contextlib import contextmanager

@contextmanager
def managed():
    print("setup")
    try:
        yield "resource"   # everything before yield is __enter__
    finally:
        print("teardown")  # everything in finally is __exit__

with managed() as r:
    print(r)
```

---

## 14. File I/O

```python
# Reading files
with open("file.txt", "r") as f:       # 'r' is default mode
    content = f.read()                 # entire file as string
    
with open("file.txt") as f:
    lines = f.readlines()              # list of lines including \n
    
with open("file.txt") as f:
    for line in f:                     # iterate line by line (memory efficient)
        print(line.strip())

# Writing files
with open("file.txt", "w") as f:      # 'w' overwrites, creates if missing
    f.write("hello\n")
    f.writelines(["line1\n", "line2\n"])

with open("file.txt", "a") as f:      # 'a' appends, creates if missing
    f.write("appended\n")

# Binary mode
with open("image.png", "rb") as f:    # 'rb' = read binary
    data = f.read()

with open("output.bin", "wb") as f:   # 'wb' = write binary
    f.write(data)

# Modes: r, w, a, x (exclusive create), + (read+write), b (binary), t (text)
# "r+" — read and write existing file; "w+" — read and write, truncate first

# File position
f.tell()          # current position (bytes from start)
f.seek(0)         # move to position (0 = start)
f.seek(0, 2)      # seek to end (second arg: 0=start, 1=current, 2=end)

# Encoding
open("file.txt", encoding="utf-8")    # always specify encoding!

# pathlib (modern, preferred)
from pathlib import Path

p = Path("data/file.txt")
p.read_text(encoding="utf-8")         # read entire file
p.write_text("content", encoding="utf-8")  # write (overwrites)
p.read_bytes()                        # read as bytes
p.write_bytes(b"data")

p.exists()        # True/False
p.is_file()       # True/False
p.is_dir()        # True/False
p.name            # "file.txt"
p.stem            # "file"
p.suffix          # ".txt"
p.parent          # Path("data")
p.parts           # ("data", "file.txt")

p.mkdir(parents=True, exist_ok=True)  # create directory (and parents)
p.unlink()        # delete file
p.rename("new_name.txt")
list(p.parent.glob("*.txt"))          # list matching files
list(p.parent.rglob("*.py"))          # recursive glob

# os module
import os
os.getcwd()                 # current working directory
os.chdir("/path")           # change directory
os.listdir(".")             # list directory contents
os.path.join("dir", "file") # OS-safe path join
os.path.exists("file.txt")
os.path.isfile("file.txt")
os.makedirs("a/b/c", exist_ok=True)
os.remove("file.txt")       # delete file
os.rename("old", "new")

# JSON files
import json
with open("data.json") as f:
    data = json.load(f)        # parse JSON from file

with open("out.json", "w") as f:
    json.dump(data, f, indent=2)   # write JSON to file

json.dumps(data)              # JSON string from Python object
json.loads('{"key": "val"}')  # Python object from JSON string

# CSV files
import csv
with open("data.csv") as f:
    reader = csv.DictReader(f)   # each row as dict using header as keys
    for row in reader:
        print(row["name"])

with open("out.csv", "w", newline="") as f:  # newline="" prevents extra blank lines
    writer = csv.DictWriter(f, fieldnames=["name","age"])
    writer.writeheader()
    writer.writerows([{"name":"Alice","age":30}])
```

---

## 15. Async / Await

`asyncio` enables concurrent I/O operations using a single thread (event loop).

```python
import asyncio

# async function returns a coroutine (not the result directly)
async def fetch_data(url):
    await asyncio.sleep(1)   # simulate I/O; pauses this coroutine, lets others run
    return f"data from {url}"

# Run a single coroutine
asyncio.run(fetch_data("http://example.com"))  # Python 3.7+

# Concurrent execution — run multiple coroutines simultaneously
async def main():
    # Sequential — waits for each before starting next
    r1 = await fetch_data("url1")
    r2 = await fetch_data("url2")

    # Concurrent — both start immediately, wait for all to finish
    r1, r2 = await asyncio.gather(
        fetch_data("url1"),
        fetch_data("url2")
    )

    # gather with exceptions — return_exceptions=True prevents one failure from cancelling others
    results = await asyncio.gather(
        fetch_data("url1"),
        fetch_data("url2"),
        return_exceptions=True
    )

asyncio.run(main())

# Async context manager
class AsyncDB:
    async def __aenter__(self):
        self.conn = await connect()
        return self.conn
    async def __aexit__(self, *args):
        await self.conn.close()

async with AsyncDB() as db:
    await db.query("SELECT * FROM users")

# Async iterator
class AsyncCounter:
    def __init__(self, n): self.n = n; self.i = 0
    def __aiter__(self): return self
    async def __anext__(self):
        if self.i >= self.n: raise StopAsyncIteration
        await asyncio.sleep(0.1)
        self.i += 1
        return self.i

async for num in AsyncCounter(5):
    print(num)

# Async generator
async def async_range(n):
    for i in range(n):
        await asyncio.sleep(0.01)
        yield i

# Tasks — schedule coroutines to run concurrently
async def main():
    task1 = asyncio.create_task(fetch_data("url1"))  # starts immediately
    task2 = asyncio.create_task(fetch_data("url2"))  # starts immediately
    r1 = await task1  # wait for task1
    r2 = await task2  # wait for task2

# Timeouts
async def with_timeout():
    try:
        result = await asyncio.wait_for(fetch_data("url"), timeout=5.0)
    except asyncio.TimeoutError:
        print("Timed out!")

# asyncio.sleep — the async sleep (replaces time.sleep in async code)
await asyncio.sleep(1)     # pause 1 second (non-blocking)
await asyncio.sleep(0)     # yield control to event loop without pausing
```

---

## 16. Sleep / Delay

```python
# Synchronous sleep (blocks the thread)
import time
time.sleep(2)          # sleep 2 seconds
time.sleep(0.5)        # sleep 500ms

# High-precision timing
start = time.perf_counter()   # best for timing code (float seconds)
time.sleep(1)
elapsed = time.perf_counter() - start   # e.g. 1.001...

time.time()            # Unix timestamp (seconds since epoch)
time.monotonic()       # monotonic clock (never goes backward, for timing)
time.process_time()    # CPU time spent by this process (excludes sleep)

# Async sleep (non-blocking — other coroutines run during sleep)
import asyncio
await asyncio.sleep(2)   # pause 2 seconds without blocking event loop

# Practical usage in a retry loop
import time
def retry(fn, retries=3, delay=1.0):
    for attempt in range(retries):
        try:
            return fn()
        except Exception as e:
            if attempt == retries - 1:
                raise
            print(f"Attempt {attempt+1} failed: {e}, retrying in {delay}s")
            time.sleep(delay)
            delay *= 2   # exponential backoff
```

---

## 17. Regular Expressions

```python
import re

# Creating patterns
pattern = re.compile(r"\d+")   # compile for reuse — more efficient
# Raw strings r"..." prevent Python from interpreting \d, \n etc. as escape sequences

# Methods
re.match(r"\d+", "123abc")   # matches at START of string only
re.search(r"\d+", "abc123")  # matches ANYWHERE in string
re.findall(r"\d+", "a1b22c")  # ["1","22"] — list of all matches
re.finditer(r"\d+", "a1b22c") # iterator of match objects
re.sub(r"\d+", "#", "a1b2")  # "a#b#" — replace matches
re.sub(r"(\w+)", r"[\1]", "hi")  # "[hi]" — backreference to group 1
re.subn(r"\d+", "#", "a1b2") # ("a#b#", 2) — returns (result, count)
re.split(r"\s+", "a  b   c") # ["a","b","c"]
re.fullmatch(r"\d+", "123")  # match entire string — None if not full match

# Match object methods
m = re.search(r"(\d{4})-(\d{2})", "date: 2024-01")
m.group()      # "2024-01" — entire match
m.group(1)     # "2024"    — group 1
m.group(2)     # "01"      — group 2
m.groups()     # ("2024","01") — all groups
m.start()      # start index of match
m.end()        # end index
m.span()       # (start, end)

# Named groups
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})", "2024-01")
m.group("year")       # "2024"
m.groupdict()         # {"year":"2024", "month":"01"}

# Flags
re.IGNORECASE or re.I  # case-insensitive
re.MULTILINE or re.M   # ^ and $ match line boundaries
re.DOTALL or re.S      # . matches newlines too
re.VERBOSE or re.X     # allows whitespace/comments in pattern
re.compile(r"\d+", re.I | re.M)  # combine flags

# Common patterns
r"^\d{3}-\d{4}$"        # phone number
r"^[\w.-]+@[\w-]+\.\w+$"  # email (simplified)
r"https?://\S+"         # URL
r"\b\w+\b"              # whole words
r"<[^>]+>"              # HTML tag

# Lookaheads and lookbehinds
r"\d+(?=px)"    # digits followed by "px" (positive lookahead)
r"\d+(?!px)"    # digits NOT followed by "px" (negative lookahead)
r"(?<=\$)\d+"   # digits preceded by "$" (positive lookbehind)
r"(?<!\$)\d+"   # digits NOT preceded by "$" (negative lookbehind)
```

---

## 18. Sorting & Algorithms Patterns

```python
# sort() vs sorted()
lst.sort()                   # in-place, returns None
sorted(lst)                  # returns new sorted list
sorted(lst, reverse=True)    # descending
sorted(lst, key=lambda x: x[1])  # sort by key function
sorted(words, key=str.lower)     # case-insensitive

# Stable sort — equal elements keep original order
# Python uses Timsort: O(n log n)

# heapq — min-heap (Python has no built-in max-heap)
import heapq
heap = [3,1,4,1,5,9]
heapq.heapify(heap)           # convert list to heap in-place O(n)
heapq.heappush(heap, 2)       # push element O(log n)
heapq.heappop(heap)           # pop smallest element O(log n)
heapq.nlargest(3, lst)        # 3 largest elements
heapq.nsmallest(3, lst)       # 3 smallest elements
# Max-heap trick: negate values
heapq.heappush(heap, -val)    # push negative
-heapq.heappop(heap)          # negate when popping

# bisect — binary search on sorted list
import bisect
bisect.bisect_left(sorted_lst, x)   # leftmost position to insert x
bisect.bisect_right(sorted_lst, x)  # rightmost position to insert x
bisect.insort(sorted_lst, x)        # insert x maintaining sort order

# collections.deque — O(1) append/pop from both ends
from collections import deque
dq = deque([1,2,3])
dq.appendleft(0)   # [0,1,2,3]
dq.popleft()       # returns 0; O(1) unlike list.pop(0)
dq.rotate(1)       # [3,1,2]  — rotate right
dq.rotate(-1)      # [2,3,1]  — rotate left
deque(maxlen=3)    # fixed size, auto-removes from other end on overflow
```

---

## 19. Useful Built-ins

```python
# Functional
map(str, [1,2,3])              # iterator — applies str() to each element
filter(None, [0,1,None,2])     # iterator — filters falsy values
filter(lambda x: x>1, [1,2,3]) # keeps elements where fn is True
zip([1,2,3], ["a","b","c"])    # pairs — stops at shortest
zip([1,2,3], ["a","b","c"], strict=True)  # raises error if lengths differ
zip(*[[1,2],[3,4],[5,6]])      # unzip/transpose
enumerate(lst, start=1)        # (1,val), (2,val), ...
reversed([1,2,3])              # iterator in reverse order
any([False, True, False])      # True — at least one truthy
all([True, True, True])        # True — all truthy
all([])                        # True — vacuously true

# Type conversions
bin(10)    # "0b1010"  — binary string
oct(10)    # "0o12"    — octal string
hex(255)   # "0xff"    — hex string
int("0b1010", 2)   # 10 — parse binary
int("ff", 16)      # 255 — parse hex

# Input / Output
name = input("Enter name: ")  # always returns string
print("a", "b", sep="-")      # "a-b"
print("a", end="")            # no newline

# Introspection
dir(obj)           # list of attributes and methods
help(obj)          # documentation
vars(obj)          # __dict__ of object
callable(obj)      # True if obj is callable
hasattr(obj, "name")   # True if attribute exists
getattr(obj, "name", default)  # get attribute, or default
setattr(obj, "name", value)    # set attribute
delattr(obj, "name")           # delete attribute

# id and is
id(obj)            # memory address
a is b             # True if same object in memory (not just equal value)
a is None          # correct way to check for None (not ==)
```

---

## 20. Common Patterns for Interviews

```python
# Two pointers
def two_sum_sorted(arr, target):
    l, r = 0, len(arr) - 1
    while l < r:
        s = arr[l] + arr[r]
        if s == target: return [l, r]
        elif s < target: l += 1
        else: r -= 1
    return []

# Sliding window
def max_sum_subarray(arr, k):
    window = sum(arr[:k])
    max_sum = window
    for i in range(k, len(arr)):
        window += arr[i] - arr[i-k]  # slide: add new, remove old
        max_sum = max(max_sum, window)
    return max_sum

# Binary search
def binary_search(arr, target):
    l, r = 0, len(arr) - 1
    while l <= r:
        mid = l + (r - l) // 2  # avoids integer overflow
        if arr[mid] == target: return mid
        elif arr[mid] < target: l = mid + 1
        else: r = mid - 1
    return -1

# BFS
from collections import deque
def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# DFS
def dfs(graph, node, visited=None):
    if visited is None: visited = set()
    visited.add(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited

# Prefix sum
def prefix_sum(arr):
    prefix = [0] * (len(arr) + 1)
    for i, v in enumerate(arr):
        prefix[i+1] = prefix[i] + v
    return prefix
# range sum [l, r] = prefix[r+1] - prefix[l]

# Memoization via dict
def fib(n, memo={}):
    if n in memo: return memo[n]
    if n < 2: return n
    memo[n] = fib(n-1, memo) + fib(n-2, memo)
    return memo[n]
# Warning: default dict arg is shared across calls — prefer @cache

# Stack-based problems
def valid_parens(s):
    stack = []
    pairs = {")":"(", "]":"[", "}":"{"}
    for ch in s:
        if ch in "([{": stack.append(ch)
        elif stack and stack[-1] == pairs[ch]: stack.pop()
        else: return False
    return not stack
```

---

## 21. Type Hints (Python 3.9+)

```python
from typing import Optional, Union, List, Dict, Tuple, Set, Any, Callable

# Basic
def greet(name: str) -> str:
    return f"Hello {name}"

# Collections (Python 3.9+ — use built-in types directly)
def process(items: list[int]) -> dict[str, int]:
    return {}

# Optional — means the value can be None
def find(lst: list[int], val: int) -> int | None:  # Python 3.10+
    ...

def find(lst: List[int], val: int) -> Optional[int]:  # older style
    ...

# Union — can be one of multiple types
def process(x: int | str) -> None: ...   # Python 3.10+
def process(x: Union[int, str]) -> None: ...  # older style

# Callable
def apply(fn: Callable[[int, int], int], a: int, b: int) -> int:
    return fn(a, b)

# TypeVar — for generic functions
from typing import TypeVar
T = TypeVar("T")
def first(lst: list[T]) -> T:
    return lst[0]
```

---

## 22. Common Gotchas Summary

| Gotcha | Explanation |
|--------|-------------|
| Mutable default args | `def f(lst=[])` — same list shared across calls; use `None` and create inside |
| `is` vs `==` | `is` checks identity (same object); `==` checks equality (same value) |
| Integer caching | Python caches ints -5 to 256 — `a is b` may be True for small ints |
| Shallow vs deep copy | `lst[:]` and `.copy()` are shallow — nested objects still shared |
| `sort()` returns None | `sorted()` returns new list; `sort()` sorts in-place and returns None |
| `0.1 + 0.2 != 0.3` | Floating point — use `math.isclose(a, b)` for comparison |
| `//` floors toward -inf | `-7 // 2 == -4`, not -3 (rounds toward negative infinity) |
| Late binding closures | Variables in closures are looked up at call time, not definition time |
| Chained comparisons | `1 < x < 10` works (and is idiomatic!) unlike most languages |
| `*args` vs `**kwargs` | `*` unpacks iterables; `**` unpacks dicts; in def signature, collects extras |
| `None` check | Always use `if x is None:` not `if x == None:` |
| Empty collections are falsy | `if lst:` is idiomatic for "if list is non-empty" |
