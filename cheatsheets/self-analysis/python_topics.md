# Python Topics for Revision

## I. VARIABLES AND TYPES
- Variable declaration
- Type checking and instance, multiple instance check for datatypes
- Multiple variable assignment
- Type conversion - integer, decimal, float, string, Boolean, List, Tuple

## II. NUMBERS AND MATH
- Floor division, Modulo, Exponentiation, Absolute values, Round values
- Math packages - Flooring, ceiling, truncation, square root, not a number, is infinity, gcd, lcm, factorial, combination, permutation

## III. STRING METHODS
- Case conversion (upper, lower, title, swapcase, capitalize)
- Check/test methods (isalpha, isdigit, isalnum, isspace, islower, isupper, istitle)
- Search/find methods (find, rfind, index, rindex, count, startswith, endswith)
- Strip/pad methods (strip, lstrip, rstrip, center, ljust, rjust, zfill)
- Split/join methods (split, rsplit, splitlines, join)
- Replace method
- Slice operations
- Encoding methods (encode, decode)
- Miscellaneous (ord, chr, len, in operator, f-strings)

## IV. LISTS
- Mutating methods (append, extend, insert, pop, remove, reverse, sort, clear)
- Non-mutating methods (index, count, copy)
- Slicing operations
- Sorted function
- List comprehension
- Useful functions with lists (len, sum, min, max, enumerate, zip, unpacking, copying)

## V. TUPLES
- Creation and immutability
- Access methods (indexing, slicing)
- Methods (count, index)
- Unpacking
- Named tuples
- Dataclasses as alternative

## VI. DICTIONARIES
- Creation methods
- Access methods (get, setdefault, pop, popitem)
- Mutation methods (update, clear)
- Views (keys, values, items)
- Iteration methods
- Merge operations (|, |=)
- Dictionary comprehension
- Collections (defaultdict, Counter, OrderedDict)

## VII. SETS
- Creation and properties
- Add/remove methods (add, discard, remove, pop)
- Set operations (union, intersection, difference, symmetric difference)
- In-place operators (|=, &=, -=, ^=)
- Predicates (issubset, issuperset, isdisjoint)
- Frozenset
- Set comprehension

## VIII. FUNCTIONS
- Basic function definition
- Default arguments
- *args (variable positional arguments)
- **kwargs (variable keyword arguments)
- Keyword-only arguments
- Positional-only arguments
- Lambda functions
- Annotations (type hints)
- Unpacking in function calls

## IX. COMPREHENSIONS
- List comprehension
- Dictionary comprehension
- Set comprehension
- Generator expression
- Nested comprehensions

## X. ITERATORS AND GENERATORS
- Custom iterators (__iter__, __next__)
- Generator functions (yield)
- Generator methods (send, throw, close)
- yield from
- Built-in iterator functions (iter, next, map, filter, reduce, itertools)

## XI. DECORATORS
- Simple decorators
- Decorators with arguments
- @functools.wraps
- Common patterns (timer, memoization with @lru_cache, @cache)
- Class decorators
- Singleton pattern

## XII. CLASSES AND OOP
- Class definition and instance variables
- Class variables
- Methods (instance, class, static)
- Properties (getter, setter, deleter)
- Special methods (__repr__, __str__, __len__, __eq__, __lt__, __hash__, __contains__, __getitem__, __setitem__, __call__)
- Inheritance
- super() usage
- Abstract classes and methods (ABC, abstractmethod)
- isinstance and issubclass

## XIII. ERROR HANDLING AND EXCEPTIONS
- try/except/else/finally
- Exception types (built-in exceptions)
- Raising exceptions
- Custom exceptions
- Context managers (__enter__, __exit__)
- contextlib (contextmanager decorator)

## XIV. FILE I/O
- Reading files (read, readlines, iteration)
- Writing files (write, writelines)
- File modes (r, w, a, x, +, b, t)
- File position (tell, seek)
- Encoding
- pathlib (Path, read_text, write_text, read_bytes, write_bytes, exists, is_file, is_dir, mkdir, unlink, rename, glob, rglob)
- os module (getcwd, chdir, listdir, path.join, path.exists, path.isfile, makedirs, remove, rename)
- JSON files (load, dump, dumps, loads)
- CSV files (DictReader, DictWriter, writeheader, writerows)

## XV. ASYNC / AWAIT
- async functions and coroutines
- await keyword
- asyncio.run
- Concurrent execution (asyncio.gather, asyncio.gather with return_exceptions)
- Async context managers
- Async iterators
- Async generators
- Tasks (asyncio.create_task)
- Timeouts (asyncio.wait_for, asyncio.TimeoutError)
- asyncio.sleep

## XVI. SLEEP / DELAY
- Synchronous sleep (time.sleep)
- High-precision timing (time.perf_counter, time.monotonic, time.time)
- Async sleep (asyncio.sleep)
- Practical usage in retry loops with exponential backoff

## XVII. REGULAR EXPRESSIONS
- Creating patterns (re.compile, raw strings)
- Methods (match, search, findall, finditer, sub, subn, split, fullmatch)
- Match objects (group, groups, groupdict, start, end, span)
- Named groups
- Flags (IGNORECASE, MULTILINE, DOTALL, VERBOSE)
- Common patterns (phone, email, URL, whole words)
- Lookaheads and lookbehinds
- Character classes and quantifiers

## XVIII. SORTING AND ALGORITHMS PATTERNS
- sort() vs sorted()
- Key functions and reverse
- Stable sort
- heapq (heapify, heappush, heappop, nlargest, nsmallest)
- bisect (bisect_left, bisect_right, insort)
- collections.deque (appendleft, popleft, rotate, maxlen)
- Two pointers pattern
- Sliding window pattern
- Binary search
- BFS (breadth-first search)
- DFS (depth-first search)
- Prefix sum
- Memoization (via dict, @cache)

## XIX. USEFUL BUILT-INS
- Functional programming (map, filter, zip, enumerate, reversed, any, all)
- Type conversions (bin, oct, hex, int with base, str, bool)
- Input/Output (input, print with sep/end)
- Introspection (dir, help, vars, callable, hasattr, getattr, setattr, delattr, id, is)
- Type checking (isinstance, issubclass)

## XX. COMMON PATTERNS FOR INTERVIEWS
- Two pointers
- Sliding window
- Binary search
- BFS
- DFS
- Prefix sum
- Memoization
- Stack-based problems (valid parentheses)
- Frequency counter
- Group by

## XXI. TYPE HINTS (PYTHON 3.9+)
- Basic types (int, str, float, bool)
- Collections (list, dict, tuple, set)
- Optional and Union
- Callable
- TypeVar for generics
- Generic classes

## XXII. COMMON GOTCHAS SUMMARY
- Mutable default arguments
- is vs ==
- Integer caching
- Shallow vs deep copy
- sort() returns None
- Floating point precision (0.1 + 0.2 != 0.3)
- // floors toward -infinity
- Late binding closures
- Chained comparisons
- *args vs **kwargs
- None check with is
- Empty collections are falsy</content>
<parameter name="filePath">c:\personal\study-material\python_topics.md