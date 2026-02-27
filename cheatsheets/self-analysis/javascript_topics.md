# JavaScript Topics for Revision

## I. VARIABLES AND SCOPING
- var, let, const differences
- Hoisting behavior
- Temporal Dead Zone (TDZ)
- Scope chain

## II. DATA TYPES
- Primitives (number, string, boolean, undefined, null, symbol, bigint)
- Reference types (object, array, function)
- typeof operator quirks (typeof null === "object")
- Truthy vs falsy values

## III. TYPE COERCION AND EQUALITY
- == (loose equality) vs === (strict equality)
- Type coercion rules
- Explicit conversion (Number, String, Boolean, parseInt, parseFloat)
- NaN handling (Number.isNaN vs isNaN)

## IV. STRING METHODS
- Case methods (toUpperCase, toLowerCase)
- Search methods (indexOf, lastIndexOf, includes, startsWith, endsWith, search)
- Extract methods (slice, substring, substr, at)
- Modify methods (replace, replaceAll, trim, trimStart, trimEnd, padStart, padEnd, repeat)
- Split/join methods (split)
- Template literals
- Character access and code methods (charAt, charCodeAt, fromCharCode)
- Match with regex (match, matchAll)

## V. NUMBER METHODS
- Formatting methods (toFixed, toPrecision, toString with radix)
- Checking methods (isInteger, isFinite, isNaN, parseInt, parseFloat)
- Math object methods (abs, ceil, floor, round, trunc, pow, sqrt, cbrt, log variants, max, min, random, sign, hypot)
- Number constants (MAX_SAFE_INTEGER, MIN_SAFE_INTEGER, EPSILON)

## VI. ARRAY METHODS
- Mutating methods (push, pop, shift, unshift, splice, reverse, sort, fill)
- Non-mutating methods (slice, concat, join, flat, flatMap)
- Iteration methods (forEach, map, filter, reduce, reduceRight, find, findIndex, findLast, findLastIndex, every, some, includes, indexOf, lastIndexOf)
- Creation methods (from, isArray)
- Destructuring and spread
- Unpacking

## VII. OBJECT METHODS
- Static methods (keys, values, entries, fromEntries, assign, freeze, isFrozen, create)
- Property access patterns
- Spread syntax
- Destructuring (nested, defaults)
- Computed property names
- Optional chaining (?.)
- Nullish coalescing (??)
- Logical assignment (??=, ||=, &&=)

## VIII. FUNCTIONS
- Function declarations vs expressions
- Arrow functions (syntax, this binding)
- Default parameters
- Rest parameters (...args)
- Spread in function calls
- Arguments object
- IIFE (Immediately Invoked Function Expressions)
- Closures
- Currying
- Higher-order functions

## IX. THIS KEYWORD
- Global context
- Method calls
- Arrow functions and lexical this
- Explicit binding (call, apply, bind)

## X. PROTOTYPES AND CLASSES
- Class syntax (constructor, methods, static methods)
- Private fields (#)
- Getters and setters
- Inheritance (extends, super)
- instanceof operator

## XI. DESTRUCTURING AND SPREAD (ADVANCED PATTERNS)
- Nested destructuring
- Destructuring in function parameters
- Array destructuring with skip
- Rest in destructuring
- Spread for merging and cloning

## XII. PROMISES AND ASYNC/AWAIT
- Promise states (pending, fulfilled, rejected)
- Creating promises
- Consuming promises (.then, .catch, .finally)
- Promise combinators (all, allSettled, race, any)
- async/await syntax
- Error handling in async functions
- Parallel vs sequential execution

## XIII. SLEEP / DELAY
- Promise-based sleep wrapper
- setTimeout, setInterval, clearTimeout, clearInterval
- Node.js timers/promises

## XIV. ERROR HANDLING
- try/catch/finally
- Built-in error types (Error, TypeError, RangeError, etc.)
- Custom errors
- Throwing and catching specific errors

## XV. ITERATORS AND GENERATORS
- Symbol.iterator
- Custom iterators
- Generator functions (function*)
- yield keyword
- Generator methods (next, return, throw)

## XVI. SYMBOLS, WEAKMAP, WEAKSET
- Symbol creation and uniqueness
- Symbol properties
- WeakMap usage and garbage collection
- WeakSet usage

## XVII. REGULAR EXPRESSIONS
- Creating regex (literal vs constructor)
- Flags (i, g, m, s, u, d)
- Methods (test, match, matchAll, replace, split)
- Common patterns (email, URL, phone, etc.)
- Capture groups (named groups)
- Character classes and quantifiers
- Lookaheads and lookbehinds

## XVIII. MAP AND SET
- Map operations (set, get, has, delete, size, clear)
- Map iteration (for...of, forEach, keys, values, entries)
- Creating Map from arrays
- Set operations (add, has, delete, size, clear)
- Set iteration
- Set operations (union, intersection, difference)
- Removing duplicates with Set

## XIX. MODULES (ES MODULES)
- Named exports and imports
- Default exports and imports
- Namespace imports
- Dynamic imports
- Tree shaking considerations

## XX. JSON
- JSON.stringify (replacer, space)
- JSON.parse (reviver)
- Common gotchas (undefined, functions, dates, circular refs, NaN/Infinity)

## XXI. CLOSURES, SCOPING TRAPS
- Classic var-in-loop bug
- Solutions (let, IIFE)
- Late binding in closures

## XXII. EVENT LOOP AND MICROTASKS
- Call stack execution
- Microtask queue (Promises, queueMicrotask)
- Macrotask queue (setTimeout, I/O, events)
- Execution order rules

## XXIII. ARRAY/OBJECT PATTERNS FOR INTERVIEWS
- Frequency counter pattern
- Group by pattern
- Flatten nested objects
- Deep clone methods (JSON.parse/stringify, structuredClone)
- Array deduplication

## XXIV. USEFUL MISCELLANEOUS
- Nullish coalescing assignment
- Optional chaining with method calls
- Tagged template literals
- Proxy objects
- Object.defineProperty
- Memoization function

## XXV. COMMON INTERVIEW GOTCHAS SUMMARY
- typeof null === "object"
- NaN !== NaN
- Type coercion surprises ([] == false)
- {} + [] → 0
- Floating point precision
- Arrow functions no this
- const doesn't prevent mutation
- var in loops
- Promise executor synchronous
- async always returns Promise</content>
<parameter name="filePath">c:\personal\study-material\javascript_topics.md