# JavaScript Interview Cheatsheet

> 30-minute pre-interview review — syntax, built-ins, patterns, and gotchas

---

## 1. Variables & Scoping

```js
var x = 1;   // function-scoped, hoisted (declaration only), avoid in modern code
let y = 2;   // block-scoped, not hoisted (TDZ), reassignable
const z = 3; // block-scoped, not hoisted, must be initialized, cannot be reassigned
              // NOTE: const object/array contents CAN still be mutated
```

**Hoisting** — `var` declarations are moved to the top of their function scope at compile time. `let`/`const` exist in the Temporal Dead Zone (TDZ) until the line they're declared on.

**Scope chain** — JavaScript looks up variables from the innermost scope outward until it reaches the global scope.

---

## 2. Data Types

```js
// Primitives (immutable, compared by value)
typeof 42          // "number"
typeof "hello"     // "string"
typeof true        // "boolean"
typeof undefined   // "undefined"
typeof null        // "object" ← famous JS bug
typeof Symbol()    // "symbol"
typeof 9007199254740991n  // "bigint"

// Reference types (mutable, compared by reference)
typeof {}          // "object"
typeof []          // "object"  ← use Array.isArray() to check
typeof function(){} // "function"
```

**Truthy vs Falsy**
Falsy: `false`, `0`, `""`, `null`, `undefined`, `NaN`
Everything else is truthy (including `[]` and `{}`)

---

## 3. Type Coercion & Equality

```js
// == (loose) does type coercion; === (strict) does not
0 == false      // true  (coercion)
0 === false     // false (different types)
null == undefined  // true
null === undefined // false
NaN === NaN     // false  ← NaN is never equal to itself
Number.isNaN(NaN) // true ← use this instead of isNaN()
```

**Explicit conversion**
```js
Number("42")      // 42
Number("")        // 0
Number(null)      // 0
Number(undefined) // NaN
String(42)        // "42"
Boolean(0)        // false
parseInt("42px")  // 42  — parses until non-numeric char
parseFloat("3.14abc") // 3.14
```

---

## 4. String Methods

Strings are immutable — all methods return a new string.

```js
const s = "Hello, World!";

// Case
s.toUpperCase()         // "HELLO, WORLD!"
s.toLowerCase()         // "hello, world!"

// Search / test
s.indexOf("World")      // 7  — returns -1 if not found
s.lastIndexOf("l")      // 10
s.includes("Hello")     // true
s.startsWith("He")      // true
s.endsWith("!")         // true
s.search(/World/)       // 7  — like indexOf but accepts regex

// Extract
s.slice(7, 12)          // "World"  — negative indices count from end
s.slice(-6)             // "orld!"  — from 6th char from end
s.substring(7, 12)      // "World"  — no negatives (treats as 0)
s.at(-1)                // "!"     — last character

// Modify
s.replace("World", "JS")      // "Hello, JS!"  — replaces first match
s.replaceAll("l", "L")        // "HeLLo, WorLd!"
s.trim()                      // removes leading/trailing whitespace
s.trimStart()                 // removes leading whitespace only
s.trimEnd()                   // removes trailing whitespace only
s.padStart(15, "*")           // "**Hello, World!"
s.padEnd(15, "-")             // "Hello, World!--"
s.repeat(2)                   // "Hello, World!Hello, World!"

// Split / Join
s.split(", ")           // ["Hello", "World!"]
s.split("")             // array of individual chars

// Template Literals
const name = "Alice";
`Hello, ${name}!`       // "Hello, Alice!" — expression interpolation

// Length & char access
s.length                // 13
s[0]                    // "H"
s.charAt(0)             // "H"
s.charCodeAt(0)         // 72  — Unicode code point
String.fromCharCode(72) // "H"

// Match with regex
"abc123".match(/\d+/)         // ["123"]       — first match
"abc123def456".match(/\d+/g)  // ["123","456"] — all matches (global flag)
"abc".matchAll(/a(b)/g)       // iterator of match objects
```

---

## 5. Number Methods

```js
const n = 3.14159;

n.toFixed(2)          // "3.14"    — returns string, rounds
n.toPrecision(4)      // "3.142"   — total significant digits
n.toString()          // "3.14159"
n.toString(2)         // binary representation
n.toString(16)        // hex representation

Number.isInteger(4)       // true
Number.isFinite(Infinity) // false
Number.isNaN(NaN)         // true  — safer than global isNaN()
Number.parseInt("42")     // 42
Number.parseFloat("3.14") // 3.14
Number.MAX_SAFE_INTEGER   // 9007199254740991
Number.MIN_SAFE_INTEGER   // -9007199254740991
Number.EPSILON            // ~2.22e-16 (smallest float difference)

// Math object
Math.abs(-5)        // 5
Math.ceil(4.1)      // 5
Math.floor(4.9)     // 4
Math.round(4.5)     // 5
Math.trunc(4.9)     // 4   — removes decimal, no rounding
Math.max(1,2,3)     // 3
Math.min(1,2,3)     // 1
Math.pow(2, 10)     // 1024
Math.sqrt(16)       // 4
Math.cbrt(27)       // 3
Math.log(Math.E)    // 1
Math.log2(8)        // 3
Math.log10(1000)    // 3
Math.random()       // float in [0, 1)
Math.PI             // 3.14159...
Math.sign(-5)       // -1
Math.hypot(3, 4)    // 5  — Pythagorean
```

---

## 6. Array Methods

Arrays are objects — reference types. `typeof [] === "object"`.

```js
const arr = [1, 2, 3, 4, 5];

// Mutating methods (change original array)
arr.push(6)           // adds to end, returns new length
arr.pop()             // removes from end, returns removed element
arr.unshift(0)        // adds to beginning, returns new length
arr.shift()           // removes from beginning, returns removed element
arr.splice(1, 2)      // remove 2 elements at index 1, returns removed
arr.splice(1, 0, 10)  // insert 10 at index 1 without removing
arr.reverse()         // reverses in place
arr.sort()            // sorts in place — default: lexicographic (alphabetical)
arr.sort((a, b) => a - b) // numeric ascending sort
arr.sort((a, b) => b - a) // numeric descending sort
arr.fill(0, 1, 3)     // fill indices 1-2 with 0

// Non-mutating methods (return new array/value)
arr.slice(1, 3)       // [2,3] — shallow copy from index 1 to 2
arr.concat([6,7])     // new array with elements appended
arr.join(" - ")       // "1 - 2 - 3 - 4 - 5"  — joins with separator
arr.flat()            // flattens one level of nested arrays
arr.flat(Infinity)    // fully flatten nested arrays
arr.flatMap(x => [x, x*2]) // map then flatten one level

// Iteration / transformation
arr.forEach(x => console.log(x))  // runs fn for each element, returns undefined
arr.map(x => x * 2)               // [2,4,6,8,10] — transforms each element
arr.filter(x => x > 2)            // [3,4,5]      — keeps elements where fn is truthy
arr.reduce((acc, x) => acc + x, 0) // 15          — accumulates to single value
arr.reduceRight((acc, x) => acc + x, 0) // same, right to left
arr.find(x => x > 3)              // 4            — first matching element or undefined
arr.findIndex(x => x > 3)         // 3            — index of first match or -1
arr.findLast(x => x < 4)          // 3            — last matching element
arr.every(x => x > 0)             // true         — all elements satisfy fn
arr.some(x => x > 4)              // true         — at least one satisfies fn
arr.includes(3)                   // true         — uses strict equality

// Index & search
arr.indexOf(3)        // 2    — first occurrence index, -1 if not found
arr.lastIndexOf(3)    // 2    — last occurrence index

// Creation
Array.from("hello")           // ["h","e","l","l","o"]
Array.from({length:3}, (_,i)=>i) // [0,1,2] — second arg is map fn
Array.isArray([])              // true
[...new Set(arr)]              // remove duplicates
new Array(5).fill(0)           // [0,0,0,0,0]

// Destructuring
const [a, b, ...rest] = [1,2,3,4,5];  // a=1, b=2, rest=[3,4,5]
const [,second] = arr;                 // skip first element

// Spread
const combined = [...arr1, ...arr2];   // shallow merge
```

---

## 7. Object Methods

```js
const obj = { a: 1, b: 2, c: 3 };

// Static methods
Object.keys(obj)          // ["a","b","c"]   — array of keys
Object.values(obj)        // [1,2,3]         — array of values
Object.entries(obj)       // [["a",1],["b",2],["c",3]]
Object.fromEntries([["a",1],["b",2]]) // {a:1, b:2} — inverse of entries
Object.assign({}, obj, {d:4})   // shallow merge; first arg is target (mutated)
Object.freeze(obj)        // prevents all modifications (shallow)
Object.isFrozen(obj)      // true
Object.create(proto)      // create object with given prototype

// Spread (preferred over Object.assign for merging)
const copy = { ...obj };          // shallow clone
const merged = { ...obj, d: 4 }; // merge

// Destructuring
const { a, b } = obj;              // a=1, b=2
const { a: renamed } = obj;       // renamed=1
const { a, ...remaining } = obj;  // remaining={b:2,c:3}
const { x = 10 } = {};            // x=10 (default value)

// Property shorthand
const x = 1, y = 2;
const point = { x, y };    // { x:1, y:2 }

// Computed property keys
const key = "name";
const person = { [key]: "Alice" };  // { name: "Alice" }

// Optional chaining (?.): safely access nested props without throwing
const user = null;
user?.name          // undefined instead of TypeError
user?.address?.city // undefined
arr?.[0]            // undefined if arr is null/undefined
fn?.()              // calls fn only if it's a function

// Nullish coalescing (??): default only when null or undefined
null ?? "default"   // "default"
0 ?? "default"      // 0  ← 0 is NOT null/undefined
"" ?? "default"     // "" ← empty string is NOT null/undefined

// Logical assignment
obj.a ??= 5;  // assign only if a is null/undefined
obj.a ||= 5;  // assign only if a is falsy
obj.a &&= 5;  // assign only if a is truthy
```

---

## 8. Functions

```js
// Function declaration — hoisted (can be called before definition)
function add(a, b) { return a + b; }

// Function expression — not hoisted
const add = function(a, b) { return a + b; };

// Arrow function — shorter, no own `this`, `arguments`, or `super`
const add = (a, b) => a + b;          // implicit return (single expression)
const square = x => x * x;            // parentheses optional for single param
const getObj = () => ({ key: "val" }); // wrap object in () for implicit return

// Default parameters
function greet(name = "World") { return `Hello, ${name}`; }

// Rest parameters — collects remaining args into an array
function sum(...nums) { return nums.reduce((a, b) => a + b, 0); }

// Spread in calls
Math.max(...[1, 2, 3]);  // spreads array as separate arguments

// Arguments object (only in regular functions, NOT arrow functions)
function example() { console.log(arguments); } // array-like object

// IIFE — immediately invoked, creates isolated scope
(function() { console.log("runs once"); })();
(() => { console.log("arrow IIFE"); })();

// Closures — inner function retains access to outer scope even after outer returns
function counter() {
  let count = 0;
  return () => ++count;    // this inner fn "closes over" count
}
const inc = counter();
inc(); // 1
inc(); // 2

// Currying — transform f(a,b) into f(a)(b)
const multiply = a => b => a * b;
const double = multiply(2);
double(5); // 10

// Higher-order functions — functions that take or return functions
[1,2,3].map(x => x * 2);   // map takes a function
```

---

## 9. `this` Keyword

`this` refers to the object that is currently calling the function. Its value depends on **how** a function is called.

```js
// Global context
console.log(this); // window (browser) or global (Node), or undefined in strict mode

// Method call — this = the object before the dot
const obj = {
  name: "Alice",
  greet() { return this.name; }
};
obj.greet(); // "Alice"

// Arrow functions inherit `this` from enclosing lexical scope
const obj2 = {
  name: "Bob",
  greet: () => this.name  // `this` here is the outer scope, NOT obj2
};

// Explicit binding
function greet() { return this.name; }
greet.call({ name: "Alice" });          // calls immediately, passes args one by one
greet.apply({ name: "Alice" }, []);     // calls immediately, passes args as array
const bound = greet.bind({ name: "Alice" }); // returns new permanently-bound function
bound();
```

---

## 10. Prototypes & Classes

```js
// Class syntax (syntactic sugar over prototype chain)
class Animal {
  #sound; // private field (truly private, not accessible outside)
  
  constructor(name, sound) {
    this.name = name;     // public instance property
    this.#sound = sound;
  }

  // Instance method
  speak() {
    return `${this.name} says ${this.#sound}`;
  }

  // Static method — called on class, not instance
  static create(name, sound) {
    return new Animal(name, sound);
  }

  // Getter
  get info() { return `Animal: ${this.name}`; }

  // Setter
  set nickname(val) { this._nickname = val; }
}

// Inheritance
class Dog extends Animal {
  constructor(name) {
    super(name, "woof");  // must call super() before using `this`
    this.tricks = [];
  }

  learn(trick) { this.tricks.push(trick); }

  // Override parent method
  speak() {
    return super.speak() + "!";  // call parent's version
  }
}

const dog = new Dog("Rex");
dog.speak(); // "Rex says woof!"
dog instanceof Dog    // true
dog instanceof Animal // true
```

---

## 11. Destructuring & Spread (Advanced Patterns)

```js
// Nested destructuring
const { address: { city, zip } } = { address: { city: "NYC", zip: "10001" } };

// Destructuring in function params
function render({ title, body = "No content", tags = [] }) {
  return `${title}: ${body} [${tags.join(", ")}]`;
}

// Swap variables without temp
let a = 1, b = 2;
[a, b] = [b, a]; // a=2, b=1

// Array destructuring with skip
const [,second,,fourth] = [1,2,3,4];
```

---

## 12. Promises & Async/Await

**Promises** represent an eventual value — they're either pending, fulfilled, or rejected.

```js
// Creating a Promise
const p = new Promise((resolve, reject) => {
  setTimeout(() => resolve("done"), 1000); // resolves after 1 second
  // call reject(error) on failure
});

// Consuming with .then / .catch / .finally
p
  .then(value => console.log(value))  // runs on resolve
  .catch(err => console.error(err))   // runs on reject
  .finally(() => console.log("always runs"));

// Promise combinators
Promise.all([p1, p2, p3])
  // resolves when ALL resolve; rejects if ANY reject
  .then(([r1, r2, r3]) => console.log(r1, r2, r3));

Promise.allSettled([p1, p2])
  // waits for ALL to settle (resolve or reject), never rejects
  .then(results => results.forEach(r => console.log(r.status)));

Promise.race([p1, p2])
  // resolves/rejects with whichever settles FIRST

Promise.any([p1, p2, p3])
  // resolves with first that RESOLVES; rejects only if ALL reject
```

**async/await** — syntactic sugar over Promises, makes async code look synchronous.

```js
async function fetchUser(id) {
  try {
    const response = await fetch(`/api/users/${id}`);
    if (!response.ok) throw new Error(`HTTP error: ${response.status}`);
    const data = await response.json(); // await pauses until promise resolves
    return data;
  } catch (err) {
    console.error("Fetch failed:", err);
    throw err; // re-throw if caller should handle it
  } finally {
    console.log("fetchUser complete");
  }
}

// Parallel execution (don't await in sequence if independent)
async function loadAll() {
  const [users, posts] = await Promise.all([fetchUsers(), fetchPosts()]);
  // Both start simultaneously, not sequentially
}
```

---

## 13. Sleep / Delay

JavaScript has no built-in `sleep`. Use a Promise-based wrapper:

```js
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));

// Usage in async function
async function main() {
  console.log("start");
  await sleep(2000);   // pauses for 2 seconds
  console.log("after 2s");
}

// Also available: setTimeout, setInterval, clearTimeout, clearInterval
const id = setTimeout(() => console.log("once"), 1000);
clearTimeout(id);  // cancel before it fires

const intId = setInterval(() => console.log("repeat"), 500);
clearInterval(intId);  // stop repeating

// Node.js only: promise-based timer (no wrapper needed)
import { setTimeout as sleep } from "timers/promises";
await sleep(1000);
```

---

## 14. Error Handling

```js
// try / catch / finally
try {
  JSON.parse("invalid json");  // throws SyntaxError
} catch (err) {
  console.error(err.name);      // "SyntaxError"
  console.error(err.message);   // description
  console.error(err.stack);     // full stack trace
} finally {
  // always runs — even if catch re-throws
}

// Built-in Error types
new Error("generic")
new TypeError("wrong type")
new RangeError("out of range")
new ReferenceError("undefined variable")
new SyntaxError("invalid syntax")
new URIError("bad URI")

// Custom errors
class ValidationError extends Error {
  constructor(field, message) {
    super(message);
    this.name = "ValidationError";
    this.field = field;
  }
}

throw new ValidationError("email", "Invalid email format");

// Catching specific errors
try { ... }
catch (err) {
  if (err instanceof ValidationError) { ... }
  else if (err instanceof TypeError) { ... }
  else throw err; // re-throw unknown errors
}
```

---

## 15. Iterators & Generators

```js
// Symbol.iterator makes an object iterable (usable in for...of, spread, destructuring)
class Range {
  constructor(start, end) { this.start = start; this.end = end; }
  [Symbol.iterator]() {
    let current = this.start;
    const end = this.end;
    return {
      next() {
        return current <= end
          ? { value: current++, done: false }
          : { value: undefined, done: true };
      }
    };
  }
}
for (const n of new Range(1, 3)) console.log(n); // 1, 2, 3

// Generator function — lazy, produces values on demand
function* fibonacci() {
  let [a, b] = [0, 1];
  while (true) {
    yield a;           // pauses and returns a, resumes on .next()
    [a, b] = [b, a + b];
  }
}
const fib = fibonacci();
fib.next().value; // 0
fib.next().value; // 1
fib.next().value; // 1
```

---

## 16. Symbols, WeakMap, WeakSet

```js
// Symbol — unique, non-enumerable keys; good for private-like metadata
const id = Symbol("id");
const obj = { [id]: 42 };
obj[id];          // 42
Object.keys(obj); // [] — symbols not included

// WeakMap — keys must be objects; not enumerable; allows garbage collection
const wm = new WeakMap();
const key = {};
wm.set(key, "data");
wm.has(key); // true
// When `key` is garbage collected, the entry is automatically removed

// WeakSet — set of objects, same GC benefit
const ws = new WeakSet();
ws.add({});
```

---

## 17. Regular Expressions

```js
// Creation
const re1 = /pattern/flags;  // literal — preferred
const re2 = new RegExp("pattern", "flags"); // dynamic (variable patterns)

// Common flags
// i — case insensitive
// g — global (find all matches)
// m — multiline (^ and $ match line boundaries)
// s — dotAll (. matches newlines)
// u — unicode mode
// d — generate indices for match positions

// Test methods
/\d+/.test("abc123")         // true  — just checks if match exists
"abc123".match(/\d+/)        // ["123"] — first match object
"abc123".match(/\d+/g)       // ["123"] — all matches (g flag)
"a1b2".matchAll(/\d/g)       // iterator of all match objects
"hello".replace(/l/g, "r")   // "herro"
"a,b,,c".split(/,+/)         // ["a","b","c"]

// Common patterns
/^\d{3}-\d{4}$/   // phone number format (anchored)
/^[\w.-]+@[\w-]+\.[a-z]{2,}$/i  // simple email
/https?:\/\/\S+/  // URL
/\b\w+\b/g        // all whole words

// Capture groups
const m = "2024-01-15".match(/(\d{4})-(\d{2})-(\d{2})/);
m[1]; // "2024" — group 1
m[2]; // "01"   — group 2

// Named capture groups
const { groups: {year, month} } = "2024-01".match(/(?<year>\d{4})-(?<month>\d{2})/);

// Common character classes
// \d  — [0-9]           digit
// \D  — [^0-9]          non-digit
// \w  — [a-zA-Z0-9_]    word char
// \W  — non-word char
// \s  — whitespace
// \S  — non-whitespace
// .   — any char except newline (use /s flag for newline too)
// \b  — word boundary
// ^   — start of string / line (m flag)
// $   — end of string / line (m flag)

// Quantifiers
// *    0 or more
// +    1 or more
// ?    0 or 1 (also makes quantifiers lazy: *? +? ??)
// {n}  exactly n
// {n,m} n to m
```

---

## 18. Map & Set

```js
// Map — key-value store, any type as key, preserves insertion order
const map = new Map();
map.set("key", "value");
map.set(42, "number key");
map.set({}, "object key");
map.get("key");       // "value"
map.has("key");       // true
map.delete("key");    // removes entry
map.size;             // number of entries
map.clear();          // removes all

// Iterating
for (const [key, val] of map) { ... }
map.forEach((val, key) => { ... });
[...map.keys()]
[...map.values()]
[...map.entries()]

// Create from array of pairs
const m = new Map([["a", 1], ["b", 2]]);

// Set — unique values collection, preserves insertion order
const set = new Set([1, 2, 2, 3]); // {1, 2, 3}
set.add(4);
set.has(2);     // true
set.delete(2);
set.size;       // 3

// Remove duplicates from array
const unique = [...new Set([1,2,2,3])]; // [1,2,3]

// Set operations (manual)
const union = new Set([...setA, ...setB]);
const intersection = new Set([...setA].filter(x => setB.has(x)));
const difference = new Set([...setA].filter(x => !setB.has(x)));
```

---

## 19. Modules (ES Modules)

```js
// Named exports — export multiple things by name
export const PI = 3.14;
export function add(a, b) { return a + b; }
export class Calculator { ... }

// Default export — one per file
export default function main() { ... }

// Importing
import { PI, add } from "./math.js";         // named imports
import { add as sum } from "./math.js";       // rename on import
import * as Math from "./math.js";            // import all as namespace
import main from "./main.js";                 // default import
import main, { PI } from "./math.js";         // default + named

// Dynamic import — lazy loading (returns Promise)
const module = await import("./heavy.js");
module.default();         // use default export
module.namedExport();     // use named export
```

---

## 20. JSON

```js
// Serialize (object → string)
JSON.stringify({ name: "Alice", age: 30 });
// '{"name":"Alice","age":30}'

JSON.stringify(obj, null, 2);  // pretty-print with 2-space indent
JSON.stringify(obj, ["name"]); // only include listed keys (replacer array)
JSON.stringify(obj, (key, val) => val instanceof Date ? val.toISOString() : val);

// Parse (string → object)
JSON.parse('{"name":"Alice"}');  // { name: "Alice" }
JSON.parse(text, (key, val) => key === "date" ? new Date(val) : val); // reviver

// Common gotchas
// undefined, functions, symbols → omitted from JSON
// Dates → strings (not auto-converted back on parse)
// No circular references allowed
// NaN and Infinity → null
```

---

## 21. Closures, Scoping Traps

```js
// Classic var-in-loop bug
for (var i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 100); // prints 3,3,3 — var is function-scoped
}

// Fix 1: use let (block-scoped, new binding per iteration)
for (let i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 100); // prints 0,1,2
}

// Fix 2: IIFE closure
for (var i = 0; i < 3; i++) {
  (function(j) {
    setTimeout(() => console.log(j), 100);
  })(i);
}
```

---

## 22. Event Loop & Microtasks

Understanding execution order is crucial for interviews.

```
Call Stack → runs synchronous code
Microtask Queue → Promise callbacks (.then), queueMicrotask, MutationObserver
Macro-task Queue → setTimeout, setInterval, I/O, UI events
```

**Rule:** After each task, ALL microtasks are drained before next macro-task.

```js
console.log("1");                         // sync → prints 1
setTimeout(() => console.log("2"), 0);    // macro-task
Promise.resolve().then(() => console.log("3")); // microtask
console.log("4");                         // sync → prints 4

// Output: 1, 4, 3, 2
```

---

## 23. Array/Object Patterns for Interviews

```js
// Frequency counter
const freq = str.split("").reduce((acc, ch) => {
  acc[ch] = (acc[ch] || 0) + 1;
  return acc;
}, {});

// Group by property
const byAge = people.reduce((acc, p) => {
  (acc[p.age] ??= []).push(p);
  return acc;
}, {});

// Flatten nested object to dot notation
function flatten(obj, prefix = "") {
  return Object.entries(obj).reduce((acc, [k, v]) => {
    const key = prefix ? `${prefix}.${k}` : k;
    return typeof v === "object" && v !== null
      ? { ...acc, ...flatten(v, key) }
      : { ...acc, [key]: v };
  }, {});
}

// Deep clone (simple)
const clone = JSON.parse(JSON.stringify(obj)); // loses functions, Dates, undefined

// Deep clone (modern)
const clone = structuredClone(obj); // handles more types, circular refs
```

---

## 24. Useful Miscellaneous

```js
// Nullish coalescing assignment — set default if null/undefined
config.timeout ??= 5000;

// Optional chaining with method calls
user?.getName?.();   // calls only if user exists AND getName is a function

// Tagged template literals
function highlight(strings, ...vals) {
  return strings.reduce((acc, s, i) => acc + s + (vals[i] ? `<b>${vals[i]}</b>` : ""), "");
}
highlight`Hello ${name}, you have ${count} messages`;

// Proxy — intercept object operations
const handler = {
  get: (target, prop) => prop in target ? target[prop] : `${prop} not found`,
  set: (target, prop, val) => { target[prop] = val; return true; }
};
const proxy = new Proxy({}, handler);

// Object.defineProperty — fine-grained control
Object.defineProperty(obj, "id", {
  value: 42,
  writable: false,     // cannot be changed
  enumerable: false,   // won't show in for...in or Object.keys
  configurable: false  // cannot be deleted or redefined
});

// Memoization
function memoize(fn) {
  const cache = new Map();
  return (...args) => {
    const key = JSON.stringify(args);
    if (cache.has(key)) return cache.get(key);
    const result = fn(...args);
    cache.set(key, result);
    return result;
  };
}
```

---

## 25. Common Interview Gotchas Summary

| Gotcha | Explanation |
|--------|-------------|
| `typeof null === "object"` | Historical JS bug — always use `=== null` to check for null |
| `NaN !== NaN` | Use `Number.isNaN()` or `Object.is(x, NaN)` |
| `[] == false` is true | Type coercion: [] → "" → 0, false → 0 |
| `{} + []` → 0 | `{}` parsed as empty block, not object literal |
| `0.1 + 0.2 !== 0.3` | Floating point precision — use `Math.abs(a-b) < Number.EPSILON` |
| Arrow functions have no `this` | Use regular functions for methods needing `this` |
| `const` doesn't mean immutable | Object/array contents can still change |
| `var` in loops shares binding | Use `let` for block-scoped loop variable |
| Promise executor is synchronous | Code inside `new Promise(fn)` runs immediately |
| `async` always returns a Promise | Even if you return a plain value |
