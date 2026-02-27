# JavaScript Interview Questions — Beginner to Advanced

> Covers core JS concepts asked in real interviews. Each question includes a detailed explanation and code example.

---

## 🟢 BEGINNER

---

### 1. What are the differences between `var`, `let`, and `const`?

**Answer:**

| Feature | `var` | `let` | `const` |
|---------|-------|-------|---------|
| Scope | Function | Block | Block |
| Hoisted | Yes (as `undefined`) | Yes (TDZ) | Yes (TDZ) |
| Re-declarable | Yes | No | No |
| Reassignable | Yes | Yes | No |

- **`var`** is function-scoped and hoisted to the top of its function. If used in a block (like `if`), it leaks outside.
- **`let`** is block-scoped. It's hoisted but lives in the **Temporal Dead Zone (TDZ)** until the declaration line — accessing it before throws a `ReferenceError`.
- **`const`** works like `let` but the binding cannot be reassigned. The value itself can still be mutated (e.g. you can push to a `const` array).

```js
// var leaks out of blocks
if (true) { var x = 1; }
console.log(x); // 1 — var is accessible outside the if block

// let is block-scoped
if (true) { let y = 2; }
console.log(y); // ReferenceError: y is not defined

// const binding can't be reassigned
const obj = { a: 1 };
obj.a = 2;    // ✅ mutation is fine
obj = {};     // ❌ TypeError: Assignment to constant variable
```

---

### 2. What is the difference between `==` and `===`?

**Answer:**
- `==` is **loose equality** — performs type coercion before comparing. JavaScript converts operands to the same type first.
- `===` is **strict equality** — no coercion. Both value AND type must match.
- Always prefer `===` to avoid confusing coercion bugs.

```js
0 == false     // true  — false is coerced to 0
0 === false    // false — different types (number vs boolean)
"" == false    // true  — both coerce to 0
null == undefined  // true  — special case in spec
null === undefined // false

// NaN is never equal to itself
NaN == NaN   // false
NaN === NaN  // false
Number.isNaN(NaN) // true — correct way to check
```

---

### 3. What are JavaScript data types?

**Answer:**
JavaScript has **7 primitive types** and **1 reference type** (object).

- **Primitives** (immutable, compared by value): `number`, `string`, `boolean`, `undefined`, `null`, `symbol`, `bigint`
- **Reference types** (mutable, compared by reference): `object` (includes arrays, functions, dates, etc.)

```js
typeof 42          // "number"
typeof "hello"     // "string"
typeof true        // "boolean"
typeof undefined   // "undefined"
typeof null        // "object"   ← famous bug, null is a primitive
typeof Symbol()    // "symbol"
typeof 9n          // "bigint"
typeof {}          // "object"
typeof []          // "object"   — use Array.isArray()
typeof function(){} // "function"

// Reference type comparison
const a = [1, 2];
const b = [1, 2];
a === b  // false — different objects in memory
const c = a;
a === c  // true — same reference
```

---

### 4. What is `null` vs `undefined`?

**Answer:**
- **`undefined`** means a variable has been declared but not assigned a value. It's the default value for uninitialized variables, missing function arguments, and missing object properties.
- **`null`** is an intentional absence of value. It must be explicitly assigned — it means "this variable intentionally has no value."

```js
let x;
console.log(x);   // undefined — declared but not assigned

function greet(name) {
  console.log(name); // undefined if called without argument
}
greet();

const user = { name: "Alice", age: null }; // age intentionally empty
console.log(user.age);    // null
console.log(user.phone);  // undefined — property doesn't exist

// Checking
x == null    // true for both null and undefined (loose)
x === null   // false (x is undefined, not null)
x === undefined  // true
```

---

### 5. What is type coercion? Give examples.

**Answer:**
Type coercion is JavaScript's automatic conversion of values from one type to another when an operation expects a different type. It happens in comparisons (`==`), arithmetic, string concatenation, and boolean contexts.

```js
// String coercion with +
"5" + 3      // "53" — 3 is coerced to string
"5" - 3      // 2   — "5" is coerced to number (- only works with numbers)
"5" * "3"    // 15  — both coerced to numbers

// Boolean coercion (falsy values)
// false, 0, "", null, undefined, NaN are falsy — everything else is truthy
Boolean(0)         // false
Boolean("")        // false
Boolean([])        // true  — empty array is truthy!
Boolean({})        // true  — empty object is truthy!
Boolean("false")   // true  — non-empty string is truthy

// Explicit conversion (best practice)
Number("42")   // 42
String(42)     // "42"
Boolean(1)     // true
```

---

### 6. What is a closure?

**Answer:**
A closure is a function that **retains access to its outer (lexical) scope** even after the outer function has returned. The inner function "closes over" the variables from the outer scope.

Closures are fundamental in JavaScript — they power module patterns, memoization, event handlers, and factory functions.

```js
function makeCounter() {
  let count = 0;  // this variable is "enclosed"

  return {
    increment() { count++; },
    decrement() { count--; },
    getCount() { return count; }
  };
}

const counter = makeCounter();
counter.increment();
counter.increment();
counter.getCount(); // 2
// `count` is private — can't be accessed directly from outside

// Classic closure trap with var (common interview question)
for (var i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 100);
}
// Prints: 3, 3, 3 — all share the same `i` (var is function-scoped)

// Fix with let (creates new binding per iteration)
for (let i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 100);
}
// Prints: 0, 1, 2
```

---

### 7. What is hoisting?

**Answer:**
Hoisting is JavaScript's behavior of moving **declarations** (not initializations) to the top of their scope during compilation. This means you can reference `var` variables and function declarations before their line of code.

- `var` → hoisted and initialized to `undefined`
- `function` declarations → fully hoisted (both declaration and body)
- `let`/`const` → hoisted but NOT initialized (live in Temporal Dead Zone)

```js
// var hoisting
console.log(x); // undefined — not an error
var x = 5;
console.log(x); // 5

// Function declaration hoisting — fully available before definition
sayHello(); // "Hello!" — works fine
function sayHello() { console.log("Hello!"); }

// let/const — TDZ (Temporal Dead Zone)
console.log(y); // ReferenceError: Cannot access 'y' before initialization
let y = 5;

// Function expression — NOT hoisted (treated like variable)
greet(); // TypeError: greet is not a function
var greet = function() { console.log("Hi"); };
```

---

### 8. What are arrow functions and how do they differ from regular functions?

**Answer:**
Arrow functions are a shorter syntax for writing functions. Key differences:

1. **No `this` binding** — they inherit `this` from the surrounding lexical scope
2. **No `arguments` object**
3. **Cannot be used as constructors** (no `new`)
4. **No `prototype` property**
5. **Implicit return** for single expressions

```js
// Regular function
function add(a, b) { return a + b; }

// Arrow function equivalents
const add = (a, b) => a + b;        // implicit return
const square = x => x * x;          // single param, no parens needed
const getObj = () => ({ key: 1 });  // wrap object literal in ()
const doNothing = () => {};          // empty body

// `this` difference — most important!
const timer = {
  seconds: 0,
  start() {
    // Regular function — `this` would be undefined (or window)
    setInterval(function() {
      this.seconds++; // ❌ `this` is not the timer object
    }, 1000);

    // Arrow function — `this` is inherited from start()
    setInterval(() => {
      this.seconds++; // ✅ `this` IS the timer object
    }, 1000);
  }
};

// arguments object not available in arrow functions
const fn = (...args) => args; // use rest params instead
```

---

### 9. What is the difference between `null`, `undefined`, and undeclared?

**Answer:**
- **Undeclared**: Variable was never declared with `var`/`let`/`const`. Accessing it throws a `ReferenceError` (except with `typeof`).
- **`undefined`**: Variable is declared but has no assigned value.
- **`null`**: Variable is declared and explicitly set to represent "no value."

```js
// Undeclared
console.log(z);     // ReferenceError: z is not defined
typeof z;           // "undefined" — typeof is safe even for undeclared

// Undefined
let a;
console.log(a);     // undefined

// Null
let b = null;
console.log(b);     // null

// Checking
typeof null        // "object" — historical bug
typeof undefined   // "undefined"
null == undefined  // true (loose)
null === undefined // false (strict)
```

---

### 10. What are truthy and falsy values?

**Answer:**
In a boolean context (like `if`, `while`, `&&`, `||`, `!`), JavaScript coerces values to `true` or `false`.

**Falsy values** (only 8): `false`, `0`, `-0`, `0n` (BigInt zero), `""`, `null`, `undefined`, `NaN`

**Everything else is truthy** — including `[]`, `{}`, `"false"`, `"0"`.

```js
// Practical usage
const name = "";
if (name) { ... }          // falsy — skipped
if (name || "Guest") { ... } // "Guest" is truthy

// Common gotchas
Boolean([])      // true  — empty array!
Boolean({})      // true  — empty object!
Boolean("0")     // true  — non-empty string!
Boolean("false") // true  — non-empty string!

// Short-circuit evaluation
const user = null;
const name = user && user.name;  // null — stops at user (falsy)
const display = name || "Guest"; // "Guest" — name is null (falsy)
const id = user?.id ?? "default"; // "default" — nullish coalescing
```

---

## 🟡 INTERMEDIATE

---

### 11. Explain the JavaScript event loop.

**Answer:**
JavaScript is **single-threaded** — it runs one piece of code at a time. The event loop is what allows it to handle async operations without blocking.

**Components:**
1. **Call Stack** — where currently executing code lives (LIFO)
2. **Web APIs** — browser/Node APIs that handle async work (setTimeout, fetch, etc.) off the main thread
3. **Callback Queue (Macro-task queue)** — callbacks from setTimeout, setInterval, I/O
4. **Microtask Queue** — Promise callbacks (`.then`), `queueMicrotask`, MutationObserver

**Rule:** After each task, ALL microtasks are drained before picking the next macro-task.

```js
console.log("1");                              // sync — runs first
setTimeout(() => console.log("2"), 0);         // macro-task — goes to callback queue
Promise.resolve().then(() => console.log("3")); // microtask — highest priority async
queueMicrotask(() => console.log("4"));         // microtask
console.log("5");                              // sync — runs before any async

// Output: 1, 5, 3, 4, 2
// Explanation:
// 1, 5 — synchronous code runs first (call stack)
// 3, 4 — microtasks run after call stack clears
// 2    — macro-task runs last
```

---

### 12. What is prototypal inheritance?

**Answer:**
In JavaScript, objects can inherit properties and methods from other objects via the **prototype chain**. Every object has an internal `[[Prototype]]` link. When you access a property, JS looks up the chain until it finds it or reaches `null`.

```js
// Every function has a .prototype object
function Animal(name) {
  this.name = name;
}
Animal.prototype.speak = function() {
  return `${this.name} makes a sound`;
};

const dog = new Animal("Rex");
dog.speak(); // "Rex makes a sound"

// Prototype chain: dog → Animal.prototype → Object.prototype → null
Object.getPrototypeOf(dog) === Animal.prototype; // true

// Class syntax is sugar over prototypal inheritance
class Animal {
  constructor(name) { this.name = name; }
  speak() { return `${this.name} makes a sound`; }
}
class Dog extends Animal {
  speak() { return super.speak() + " (woof!)"; }
}

// Object.create — explicit prototype setting
const proto = { greet() { return `Hello, I'm ${this.name}`; } };
const obj = Object.create(proto);
obj.name = "Alice";
obj.greet(); // "Hello, I'm Alice"
```

---

### 13. What is the difference between `call`, `apply`, and `bind`?

**Answer:**
All three explicitly set the `this` value for a function.

- **`call(thisArg, arg1, arg2, ...)`** — calls the function immediately, arguments passed individually
- **`apply(thisArg, [args])`** — calls immediately, arguments passed as an array
- **`bind(thisArg, arg1, ...)`** — returns a **new permanently bound function**, doesn't call immediately

```js
function introduce(greeting, punctuation) {
  return `${greeting}, I'm ${this.name}${punctuation}`;
}

const person = { name: "Alice" };

introduce.call(person, "Hello", "!");    // "Hello, I'm Alice!"
introduce.apply(person, ["Hello", "!"]); // "Hello, I'm Alice!"

const boundIntro = introduce.bind(person, "Hi"); // partially applied
boundIntro(".");  // "Hi, I'm Alice."
boundIntro("?");  // "Hi, I'm Alice?"

// Practical use: borrowing array methods for array-like objects
function example() {
  const argsArray = Array.prototype.slice.call(arguments);
  return argsArray.map(x => x * 2);
}
```

---

### 14. What is a Promise? Explain the three states.

**Answer:**
A Promise represents the eventual result of an asynchronous operation. It has three states:

1. **Pending** — initial state, neither fulfilled nor rejected
2. **Fulfilled** — operation completed successfully (`resolve` was called)
3. **Rejected** — operation failed (`reject` was called)

Once settled (fulfilled or rejected), a Promise is **immutable** — its state never changes.

```js
// Creating a Promise
const fetchData = (url) => new Promise((resolve, reject) => {
  // The executor runs synchronously
  setTimeout(() => {
    if (url.startsWith("https")) {
      resolve({ data: "success" }); // transitions to fulfilled
    } else {
      reject(new Error("HTTPS required")); // transitions to rejected
    }
  }, 1000);
});

// Consuming
fetchData("https://api.example.com")
  .then(result => console.log(result.data))  // on fulfilled
  .catch(err => console.error(err.message))  // on rejected
  .finally(() => console.log("done"));        // always runs

// Promise combinators
Promise.all([p1, p2])        // all must resolve; fails fast on any rejection
Promise.allSettled([p1, p2]) // waits for all, gives status of each
Promise.race([p1, p2])       // resolves/rejects with first to settle
Promise.any([p1, p2])        // resolves with first to resolve; fails only if ALL fail
```

---

### 15. What is async/await and how does it work under the hood?

**Answer:**
`async/await` is syntactic sugar over Promises. An `async` function always returns a Promise. `await` pauses execution of the async function until the awaited Promise settles, then resumes.

Under the hood, the JavaScript engine transforms `async/await` into a generator-like state machine using Promises. When you `await`, you're essentially calling `.then()` on the Promise.

```js
// These are equivalent
async function fetchUser(id) {
  const response = await fetch(`/api/users/${id}`);
  const data = await response.json();
  return data;
}

// Same thing with Promises
function fetchUser(id) {
  return fetch(`/api/users/${id}`)
    .then(response => response.json());
}

// Error handling
async function safe() {
  try {
    const data = await fetchUser(1);
    return data;
  } catch (err) {
    console.error(err);
    return null;  // recover gracefully
  }
}

// Sequential vs parallel — common interview question
async function sequential() {
  const a = await fetch("/api/a"); // starts, waits
  const b = await fetch("/api/b"); // only starts after a finishes
  // Total time = time(a) + time(b)
}

async function parallel() {
  const [a, b] = await Promise.all([fetch("/api/a"), fetch("/api/b")]);
  // Both start simultaneously
  // Total time = max(time(a), time(b))
}
```

---

### 16. What is event delegation?

**Answer:**
Event delegation is a technique where you attach **one event listener to a parent element** instead of many listeners to individual child elements. It works because events **bubble** up the DOM tree.

Benefits: fewer listeners (better memory), works for dynamically added elements.

```js
// ❌ Without delegation — attaches listener to each button
document.querySelectorAll(".btn").forEach(btn => {
  btn.addEventListener("click", handleClick);
});
// Problem: doesn't work for buttons added after this code runs

// ✅ With delegation — one listener on the parent
document.getElementById("button-container").addEventListener("click", (e) => {
  // e.target = the actual element clicked
  // e.currentTarget = the element the listener is on (the container)
  if (e.target.matches(".btn")) {
    handleClick(e.target);
  }
  // Can also use dataset for data
  if (e.target.dataset.action === "delete") {
    deleteItem(e.target.dataset.id);
  }
});

// stopPropagation — prevents bubbling up
element.addEventListener("click", (e) => {
  e.stopPropagation(); // stops the event from reaching parent listeners
});

// preventDefault — stops default browser behavior (link navigation, form submit)
form.addEventListener("submit", (e) => {
  e.preventDefault(); // prevents page reload
});
```

---

### 17. What is the difference between `map`, `filter`, and `reduce`?

**Answer:**
All three are higher-order array methods that return new values without mutating the original array.

- **`map`** — transforms each element, always returns array of same length
- **`filter`** — selects elements that pass a test, returns subset
- **`reduce`** — accumulates all elements into a single value (any type)

```js
const numbers = [1, 2, 3, 4, 5];

// map — transform each element
const doubled = numbers.map(n => n * 2);     // [2,4,6,8,10]
const strings = numbers.map(n => `#${n}`);   // ["#1","#2","#3","#4","#5"]

// filter — keep elements where callback returns true
const evens = numbers.filter(n => n % 2 === 0);   // [2,4]
const big = numbers.filter(n => n > 3);            // [4,5]

// reduce — accumulate to single value
// (accumulator, currentValue, currentIndex, array) => newAccumulator
const sum = numbers.reduce((acc, n) => acc + n, 0);  // 15 (0 is initial value)
const product = numbers.reduce((acc, n) => acc * n, 1); // 120

// Flatten array with reduce
[[1,2],[3,4]].reduce((acc, arr) => [...acc, ...arr], []); // [1,2,3,4]

// Group objects by property
const people = [{name:"Alice",age:25},{name:"Bob",age:25},{name:"Eve",age:30}];
const byAge = people.reduce((acc, p) => {
  (acc[p.age] ??= []).push(p);
  return acc;
}, {}); // {25:[Alice,Bob], 30:[Eve]}

// Chaining all three
const result = numbers
  .filter(n => n % 2 !== 0)  // [1,3,5]
  .map(n => n ** 2)           // [1,9,25]
  .reduce((a, b) => a + b, 0); // 35
```

---

### 18. What is the spread operator and rest parameters?

**Answer:**
Both use `...` syntax but in opposite contexts:
- **Spread** — **expands** an iterable into individual elements (in calls, arrays, objects)
- **Rest** — **collects** remaining elements into an array (in function params, destructuring)

```js
// SPREAD — expanding
const arr1 = [1, 2, 3];
const arr2 = [...arr1, 4, 5];       // [1,2,3,4,5] — array spread
Math.max(...arr1);                   // Math.max(1,2,3) — spread in function call

const obj1 = { a: 1, b: 2 };
const obj2 = { ...obj1, c: 3 };     // {a:1,b:2,c:3} — object spread
const override = { ...obj1, b: 99 }; // {a:1,b:99} — later keys win

// Shallow clone
const clone = [...arr1];   // array clone
const cloneObj = {...obj1}; // object clone

// REST — collecting
function sum(...numbers) {           // rest param — all args as array
  return numbers.reduce((a, b) => a + b, 0);
}
sum(1, 2, 3, 4); // 10

function first(head, ...tail) {     // first arg separate, rest collected
  return { head, tail };
}
first(1, 2, 3); // {head:1, tail:[2,3]}

// REST in destructuring
const [a, b, ...rest] = [1, 2, 3, 4, 5]; // rest=[3,4,5]
const { x, y, ...remaining } = { x:1, y:2, z:3, w:4 }; // remaining={z:3,w:4}
```

---

### 19. What is `this` in JavaScript?

**Answer:**
`this` refers to the object that is **currently executing the function**. Its value is determined at call time, not at definition time (except for arrow functions).

```js
// 1. Global context
console.log(this); // window (browser) or global (Node)

// 2. Object method — this = the object
const user = {
  name: "Alice",
  greet() { return this.name; } // this = user
};
user.greet(); // "Alice"

// 3. Lost context — common bug
const greet = user.greet;
greet(); // undefined — `this` is global/undefined (strict mode)

// Fix: bind
const boundGreet = user.greet.bind(user);
boundGreet(); // "Alice"

// 4. Constructor (new)
function Person(name) {
  this.name = name; // this = newly created object
}
const p = new Person("Bob"); // this = {} initially, returned at end

// 5. Arrow functions — inherit this from enclosing scope
const obj = {
  name: "Eve",
  getGreeter() {
    return () => this.name; // arrow captures `this` from getGreeter
  }
};
const greeter = obj.getGreeter();
greeter(); // "Eve"

// 6. Explicit: call, apply, bind
function fn() { return this.x; }
fn.call({ x: 42 }); // 42
```

---

### 20. What are generators? How are they different from regular functions?

**Answer:**
Generator functions can **pause and resume** their execution. They use `function*` syntax and `yield` to emit values lazily. They return an iterator object.

Regular functions run to completion. Generators maintain state between calls.

```js
function* counter(start = 0) {
  while (true) {
    const reset = yield start;  // pauses here; resume sends value back
    start = reset !== undefined ? reset : start + 1;
  }
}

const gen = counter(5);
gen.next();       // {value: 5, done: false}
gen.next();       // {value: 6, done: false}
gen.next(0);      // {value: 0, done: false} — reset via next(value)

// Finite generator
function* range(start, end, step = 1) {
  for (let i = start; i < end; i += step) {
    yield i;
  }
}
[...range(0, 10, 2)] // [0,2,4,6,8]

// Generators are iterable — work with for...of, spread, destructuring
for (const n of range(1, 4)) {
  console.log(n); // 1, 2, 3
}

// Infinite sequence without crashing
function* fibonacci() {
  let [a, b] = [0, 1];
  while (true) { yield a; [a, b] = [b, a+b]; }
}
const fib = fibonacci();
Array.from({length: 8}, () => fib.next().value); // [0,1,1,2,3,5,8,13]
```

---

### 21. What is debouncing vs throttling?

**Answer:**
Both techniques limit how often a function executes, but in different ways:

- **Debouncing** — waits for a pause before executing. If the event keeps firing, the timer resets. Good for: search autocomplete, window resize, form validation.
- **Throttling** — executes at most once per time interval, regardless of how many times the event fires. Good for: scroll events, mousemove, game controls.

```js
// Debounce — delays execution until `delay` ms after last call
function debounce(fn, delay) {
  let timer;
  return function(...args) {
    clearTimeout(timer);              // cancel previous timer
    timer = setTimeout(() => {
      fn.apply(this, args);           // execute after quiet period
    }, delay);
  };
}

const handleSearch = debounce((query) => {
  fetch(`/search?q=${query}`);
}, 300); // only fires 300ms after user stops typing

// Throttle — executes at most once per `interval` ms
function throttle(fn, interval) {
  let lastTime = 0;
  return function(...args) {
    const now = Date.now();
    if (now - lastTime >= interval) {
      lastTime = now;
      fn.apply(this, args);
    }
  };
}

const handleScroll = throttle(() => {
  updateScrollPosition();
}, 100); // fires at most once every 100ms

window.addEventListener("scroll", handleScroll);
```

---

### 22. What is the difference between shallow copy and deep copy?

**Answer:**
- **Shallow copy** — creates a new object but nested objects/arrays are still shared references. Changing a nested property in the copy affects the original.
- **Deep copy** — creates a completely independent clone, including all nested objects.

```js
const original = { a: 1, nested: { b: 2 } };

// Shallow copy methods
const shallow1 = { ...original };
const shallow2 = Object.assign({}, original);
const shallow3 = original; // NOT a copy — same reference!

shallow1.a = 99;           // ✅ doesn't affect original
shallow1.nested.b = 99;    // ❌ DOES affect original (shared reference)
console.log(original.nested.b); // 99

// Deep copy methods
// 1. JSON (simple but loses functions, Dates, undefined, circular refs)
const deep1 = JSON.parse(JSON.stringify(original));

// 2. structuredClone (modern, handles most types, no functions)
const deep2 = structuredClone(original);

// 3. Lodash _.cloneDeep (most robust)
const deep3 = _.cloneDeep(original);

deep2.nested.b = 999;
console.log(original.nested.b); // still 99 — truly independent
```

---

## 🔴 ADVANCED

---

### 23. Explain the JavaScript module system (CommonJS vs ES Modules).

**Answer:**
Two major module systems exist in JavaScript:

**CommonJS (CJS)** — used in Node.js historically:
- `require()` / `module.exports`
- **Synchronous** loading (fine for server)
- Dynamic — can use require() inside conditions

**ES Modules (ESM)** — standard, now supported everywhere:
- `import` / `export`
- **Asynchronous** (can be statically analyzed)
- Static — imports must be at top level (enables tree-shaking)

```js
// CommonJS (Node.js)
const fs = require("fs");           // import
const { readFile } = require("fs"); // destructured import

module.exports = { add, subtract };  // export object
module.exports = function() {...};   // export single value

// ES Modules
import fs from "fs";                // default import
import { readFile, writeFile } from "fs"; // named imports
import * as FileSystem from "fs";   // namespace import
import("./heavy.js").then(m => m.default()); // dynamic import

export const PI = 3.14;             // named export
export default function main() {}   // default export
export { add, subtract };           // export list

// Key differences
// 1. CJS: require() can be called anywhere (dynamic)
//    ESM: import must be at top level (static)
// 2. CJS: synchronous
//    ESM: asynchronous (better for browsers)
// 3. CJS: this = module.exports
//    ESM: this = undefined at module level
// 4. ESM enables tree-shaking (dead code elimination)
```

---

### 24. What are WeakMap and WeakSet? When would you use them?

**Answer:**
`WeakMap` and `WeakSet` hold **weak references** to their keys/values. This means they don't prevent garbage collection — if the only reference to an object is in a WeakMap, it can be collected.

Use cases: caching per-object data without memory leaks, storing private data, tracking DOM nodes.

```js
// WeakMap — keys must be objects
const cache = new WeakMap();

function processUser(user) {
  if (cache.has(user)) return cache.get(user);
  const result = expensiveOperation(user);
  cache.set(user, result);  // will be GC'd when user is no longer referenced
  return result;
}

// Private class fields alternative
const _private = new WeakMap();
class BankAccount {
  constructor(balance) {
    _private.set(this, { balance }); // truly private, not on instance
  }
  deposit(amount) {
    _private.get(this).balance += amount;
  }
  get balance() { return _private.get(this).balance; }
}

// WeakSet — track objects without preventing GC
const visitedNodes = new WeakSet();
function traverse(node) {
  if (visitedNodes.has(node)) return; // already visited
  visitedNodes.add(node);
  node.children.forEach(traverse);
}

// Key limitations (by design):
// - No iteration (no forEach, no size, no keys/values)
// - Only objects as keys/values (not primitives)
```

---

### 25. How does the JavaScript garbage collector work?

**Answer:**
JavaScript uses **automatic memory management**. The most common algorithm is **mark-and-sweep**:

1. The GC starts from "roots" (global variables, call stack)
2. **Marks** all objects reachable from roots
3. **Sweeps** (deletes) all unmarked objects

Modern engines (V8) also use **generational collection** — objects are divided into "young" (newly allocated, collected frequently) and "old" (survived multiple GC cycles, collected less often).

```js
// Memory leak examples — GC can't collect these

// 1. Global variable accumulation
let cache = {};  // global — never collected
function addToCache(key, val) {
  cache[key] = val; // grows forever
}

// 2. Forgotten event listeners
const handler = () => doWork();
element.addEventListener("click", handler);
// Fix: element.removeEventListener("click", handler) when done

// 3. Closures holding references
function createHeavy() {
  const bigData = new Array(1000000).fill("data");
  return function() { return bigData.length; }; // bigData can't be collected
}

// 4. Detached DOM nodes
let detached = document.getElementById("btn");
document.body.removeChild(detached);
// detached variable still holds reference — node not GC'd
detached = null; // fix: set to null

// WeakMap/WeakRef for GC-friendly caching
const cache2 = new WeakMap(); // GC can collect when key object is unreachable
```

---

### 26. What is the Proxy object? Give practical examples.

**Answer:**
`Proxy` lets you intercept and redefine fundamental operations on objects (property access, assignment, function calls, etc.). The object that defines the interceptions is called a "handler" with "traps."

```js
// Basic proxy — log all property accesses
const handler = {
  get(target, prop, receiver) {
    console.log(`Getting ${prop}`);
    return Reflect.get(target, prop, receiver); // Reflect mirrors all Object operations
  },
  set(target, prop, value, receiver) {
    if (typeof value !== "number") throw new TypeError("Numbers only");
    console.log(`Setting ${prop} = ${value}`);
    return Reflect.set(target, prop, value, receiver);
  },
  has(target, prop) { // intercepts `in` operator
    console.log(`Checking ${prop}`);
    return prop in target;
  },
  deleteProperty(target, prop) {
    console.log(`Deleting ${prop}`);
    return Reflect.deleteProperty(target, prop);
  }
};

const data = new Proxy({}, handler);
data.x = 42;      // "Setting x = 42"
data.x;           // "Getting x" → 42

// Practical: validation
const validator = (obj, schema) => new Proxy(obj, {
  set(target, prop, value) {
    if (schema[prop] && !schema[prop](value)) {
      throw new TypeError(`Invalid value for ${prop}`);
    }
    target[prop] = value;
    return true;
  }
});

const user = validator({}, {
  age: v => Number.isInteger(v) && v >= 0
});
user.age = 25;  // ✅
user.age = -1;  // ❌ TypeError

// Practical: observable/reactive data (like Vue 3's reactivity)
function reactive(obj, onChange) {
  return new Proxy(obj, {
    set(target, key, value) {
      target[key] = value;
      onChange(key, value);
      return true;
    }
  });
}
```

---

### 27. What is tail call optimization (TCO)?

**Answer:**
A **tail call** is when a function's last action is to call another function and return its result directly. Some engines optimize this to reuse the current stack frame instead of pushing a new one, preventing stack overflow for deep recursion.

**Note:** TCO is specified in ES6 but only Safari fully implements it. V8 (Chrome/Node) removed it. Use iteration or trampolines for large recursion in production.

```js
// Non-tail recursive — builds up stack frames
function factorial(n) {
  if (n <= 1) return 1;
  return n * factorial(n - 1); // ❌ NOT tail call — must multiply after recursive call
}

// Tail-recursive — result passed forward, no pending work
function factorial(n, acc = 1) {
  if (n <= 1) return acc;
  return factorial(n - 1, n * acc); // ✅ tail call — last action is the call
}

// Trampoline pattern — enables deep recursion without TCO
const trampoline = fn => (...args) => {
  let result = fn(...args);
  while (typeof result === "function") {
    result = result(); // keep calling returned function
  }
  return result;
};

const factTrampoline = trampoline(function fact(n, acc = 1) {
  if (n <= 1) return acc;
  return () => fact(n - 1, n * acc); // return thunk instead of calling
});
factTrampoline(100000); // works without stack overflow
```

---

### 28. What are Symbol and its use cases?

**Answer:**
`Symbol` creates unique, non-enumerable primitive values. No two symbols are ever equal, even with the same description. Used for unique property keys that won't collide.

```js
const s1 = Symbol("id");
const s2 = Symbol("id");
s1 === s2; // false — each symbol is unique

// As object keys — won't show in for...in or Object.keys
const ID = Symbol("id");
const user = { name: "Alice", [ID]: 123 };
Object.keys(user);     // ["name"]   — symbol hidden
user[ID];              // 123       — accessible if you have the symbol

// Well-known symbols — hooks into JS internals
class Range {
  constructor(a, b) { this.a = a; this.b = b; }
  [Symbol.iterator]() {     // makes the object iterable
    let current = this.a;
    const end = this.b;
    return { next() {
      return current <= end
        ? { value: current++, done: false }
        : { value: undefined, done: true };
    }};
  }
  [Symbol.toPrimitive](hint) { // controls type conversion
    if (hint === "number") return this.b - this.a;
    return `Range(${this.a}, ${this.b})`;
  }
}
[...new Range(1, 5)]; // [1,2,3,4,5]
+new Range(1, 5);     // 4 (hint = "number")

// Global symbol registry
const globalSym = Symbol.for("shared"); // creates or retrieves
Symbol.for("shared") === Symbol.for("shared"); // true
Symbol.keyFor(globalSym); // "shared"
```

---

### 29. What is `Object.defineProperty` and property descriptors?

**Answer:**
Every object property has a **descriptor** that controls its behavior beyond just its value. You can configure whether a property can be changed, enumerated, or deleted.

```js
// Property descriptor attributes:
// value        — the value
// writable     — can it be reassigned?
// enumerable   — does it show in for...in, Object.keys?
// configurable — can it be deleted or its descriptor changed?

const obj = {};
Object.defineProperty(obj, "id", {
  value: 42,
  writable: false,     // read-only
  enumerable: false,   // hidden from loops
  configurable: false  // can't be deleted or redefined
});

obj.id = 99;           // silently fails (throws in strict mode)
obj.id;                // 42
Object.keys(obj);      // [] — id is hidden
delete obj.id;         // false — can't delete

// Getters and setters via descriptor
const person = { _name: "Alice" };
Object.defineProperty(person, "name", {
  get() { return this._name.toUpperCase(); },
  set(val) { this._name = val.trim(); },
  enumerable: true,
  configurable: true
});

// Object.getOwnPropertyDescriptor — inspect
Object.getOwnPropertyDescriptor(person, "name");
// {get: fn, set: fn, enumerable: true, configurable: true}

// Object.freeze vs Object.seal
Object.freeze(obj);  // writable:false + configurable:false for all properties
Object.seal(obj);    // configurable:false, but writable stays as-is
```

---

### 30. What are some JavaScript performance optimization techniques?

**Answer:**

```js
// 1. Avoid layout thrashing — batch reads then writes
// ❌ Each write forces re-layout before next read
elements.forEach(el => {
  el.style.width = el.offsetWidth + 10 + "px"; // read then write in loop
});

// ✅ Read all, then write all
const widths = elements.map(el => el.offsetWidth); // all reads
elements.forEach((el, i) => { el.style.width = widths[i] + 10 + "px"; }); // all writes

// 2. Memoization — cache expensive results
const memo = new Map();
function expensiveCalc(n) {
  if (memo.has(n)) return memo.get(n);
  const result = /* expensive computation */ n * n;
  memo.set(n, result);
  return result;
}

// 3. Lazy evaluation — only compute when needed
class LazyProperty {
  get value() {
    const result = expensiveOperation();
    Object.defineProperty(this, "value", { value: result }); // replace getter
    return result;
  }
}

// 4. Virtual DOM / document fragments — batch DOM inserts
const fragment = document.createDocumentFragment();
items.forEach(item => {
  const li = document.createElement("li");
  li.textContent = item;
  fragment.appendChild(li); // no reflow yet
});
list.appendChild(fragment); // ONE reflow

// 5. Web Workers — offload heavy computation off main thread
const worker = new Worker("worker.js");
worker.postMessage({ data: bigArray });
worker.onmessage = (e) => console.log(e.data.result);

// 6. Use efficient data structures
// Array → Set for O(1) lookup instead of O(n) Array.includes
const set = new Set(bigArray);
set.has(value); // O(1) vs bigArray.includes(value) O(n)
```

---

## 💡 QUICK-FIRE ANSWERS

| Question | Answer |
|----------|--------|
| What does `use strict` do? | Enables strict mode: prevents accidental globals, disallows duplicates, disables `with`, makes `this` undefined in functions called without context |
| What is `NaN`? | "Not a Number" — result of invalid math like `0/0` or `Number("abc")`. `typeof NaN === "number"` (confusingly). Never equals itself. |
| What is the difference between `for...in` and `for...of`? | `for...in` iterates over **enumerable property keys** (including inherited). `for...of` iterates over **iterable values** (arrays, strings, Maps, Sets, generators) |
| What is optional chaining `?.`? | Safely access nested properties without throwing if an intermediate value is `null`/`undefined`. Returns `undefined` instead. |
| What is nullish coalescing `??`? | Returns right operand only if left is `null` or `undefined`. Unlike `\|\|`, doesn't treat `0` or `""` as fallback triggers. |
| What is `structuredClone`? | Modern browser/Node API for deep cloning objects. Handles circular refs, Dates, Maps, Sets. Doesn't handle functions. |
| What is `Object.freeze`? | Makes an object's properties non-writable and non-configurable. Shallow — nested objects are still mutable. |
| How does `new` work? | 1) Creates a new empty object, 2) Sets its `[[Prototype]]` to `Constructor.prototype`, 3) Calls constructor with `this` = new object, 4) Returns the object (or constructor's return value if object) |
| What is a pure function? | A function that: 1) always returns same output for same input, 2) has no side effects. Core to functional programming and testability. |
| What is tree shaking? | Dead code elimination — bundlers (webpack, rollup) remove unused exports from ES Modules at build time. Only works with static ESM imports. |
