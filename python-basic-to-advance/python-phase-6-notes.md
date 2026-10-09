# 🐍 Python Learning Plan — Phase 6: Production Python (Pydantic & FastAPI)

> Study notes for **Lessons 100 – 116**. Every lesson number matches its topic number in the Master Curriculum Index, so Lesson 100 is index topic #100, Lesson 101 is #101, and so on.
>
> This is the phase where everything you learned so far turns into a **real web service**. You will learn Pydantic (data validation) and FastAPI (the web framework) from the very beginning, and by the end you will have built and tested a complete application: users, login, projects, tasks, background jobs, error handling, a database and a production-style project layout.
>
> These notes are written to be read slowly. Each lesson builds the idea step by step, shows the code, explains *why* it behaves that way, walks through the edge cases, and ends with a checkpoint so you can test yourself.

---

## 📖 How to Study This File

1. **Read one lesson at a time, in order.** Lessons 100–104 are Pydantic: the validation layer that FastAPI is built on. If you skip them, FastAPI will feel like magic. Lessons 105–112 are the FastAPI core. Lessons 113–116 are what turns a demo into a product: authentication, API design, tests and project structure.
2. **Predict before you read the answer.** Whenever a lesson says *"Take a moment and predict it"*, stop and actually do it. A wrong guess on paper costs nothing; the same wrong guess in production costs a night.
3. **Run the code yourself.** Almost every snippet is complete and runnable. Save it as `test.py` and run it from CMD:

   ```bat
   python test.py
   ```

   The outputs shown were produced by actually running the code, so if yours differs, something in your setup differs, and that is worth investigating.
4. **Use a virtual environment for this phase** (Phase 3, Lesson 62). The setup is shown once, in Lesson 100, and reused after that.
5. **Most examples call the app in-process.** FastAPI ships a `TestClient` that lets Python call your app directly, with no server and no browser. That makes every example short, repeatable and checkable. Lesson 105 also shows how to run a real server and use the interactive `/docs` page; do that for every new endpoint you write. Seeing the API in a browser makes it click.
6. **Build TaskDesk as you go.** The running project of this phase is called **TaskDesk**. Every lesson ends by showing which part of TaskDesk it explains. The complete, tested source code is in the **TaskDesk capstone** at the end of this file, so you can read it, type it in, or run it.
7. **Use the checkpoints.** Each lesson ends with questions. Try them first, then open the *Show answers* block.
8. **Tick the exit checklist** at the end of the file once you can explain each item out loud.

> **A note on versions.** The ecosystem moves quickly, so here are the versions every output in this file was produced with: **Python 3.13**, **Pydantic 2.14**, **pydantic-settings 2.15**, **FastAPI 0.143**, **Starlette 1.7**, **SQLAlchemy 2.1**, **pytest 9.1**. Most of what you learn is stable across versions. Where something changed recently (and where an older tutorial on the internet will now be wrong), the lesson says so in a note.

> **A note on commands.** Everything you type in a terminal is given as **Windows CMD**. If a command is only for PowerShell, it is labelled **PowerShell** explicitly. One CMD trap appears in this phase: when you send JSON with `curl`, CMD needs the inner double quotes escaped as `\"`. Lesson 105 shows this carefully.

> **A note on the operating system.** The outputs were produced on Linux. HTTP, JSON, Pydantic, FastAPI and SQLite behave identically on Windows. The few places where Windows differs (virtual-environment activation, setting environment variables, `curl` quoting, the production server) are called out and given in CMD form.

---

## 🧰 What You Need from Earlier Phases

| Idea | Where | Why Phase 6 needs it |
|------|-------|----------------------|
| Type hints, `Optional`/`\|`, `Literal`, `Annotated`, generics | Phase 4, Lessons 65–71 | Pydantic and FastAPI **read your type hints at runtime** and act on them |
| `dataclass` | Phase 4, Lesson 72 | A Pydantic model looks like a dataclass that validates |
| `Enum` | Phase 4, Lesson 73 | Fixed choices (task status, roles) in models and in URLs |
| Decorators | Phase 3, Lessons 43–45 | `@app.get("/items")` is a decorator with arguments |
| Generators and `yield` | Phase 3, Lessons 46–48 | Dependencies with `yield`, streaming responses |
| Context managers | Phase 3, Lessons 50–52 | Database sessions, the app `lifespan`, cleanup that always runs |
| Exceptions, custom exceptions, chaining | Phase 3, Lessons 53–57 | Mapping failures to HTTP errors; `raise ... from None` |
| Modules, packages, `__main__` | Phase 3, Lessons 59–61 | The project layout in Lesson 116 |
| Virtual environments, `pip`, dependency files | Phase 3, Lessons 62–63 | Installing FastAPI; `requirements.txt` |
| Logging | Phase 3, Lesson 64 | Request logging, error logging, request ids |
| Closures | Phase 1, Lesson 5 | Parameterised dependencies (`require_role("admin")`) |
| `*args` / `**kwargs` and unpacking | Phase 1, Lesson 3 | `Model(**data)`, `add_task(func, *args, **kwargs)` |
| `functools.lru_cache`, `partial` | Phase 4, Lesson 77 | Cached settings |
| `datetime`, `json`, `pathlib`, `re` | Phase 4, Lessons 80–83 | Timestamps, JSON bodies, file paths, patterns |
| `asyncio`, `async`/`await`, tasks, queues, `to_thread` | Phase 5, Lessons 90–98 | FastAPI runs on an event loop; never block it |
| Threads and thread pools | Phase 5, Lessons 87, 89 | Plain `def` endpoints run in a thread pool |

---

## 🗺️ Phase 6 Roadmap

```text
Phase 5 (threads, processes, asyncio, performance)
        ↓
PART 1 — Pydantic: data you can trust                           Lessons 100 – 104
   what it is → models & validation → v2 concepts
   → serialization → settings / configuration
        ↓
PART 2 — FastAPI: the web layer                                 Lessons 105 – 112
   first app → routing → request/response models
   → dependency injection → middleware → exception handlers
   → async endpoints → background tasks
        ↓
PART 3 — From demo to product                                   Lessons 113 – 116
   authentication → API design → testing
   → production project structure (database, migrations, deployment)
        ↓
CAPSTONE — TaskDesk: the complete application, 47 passing tests
        ↓
Phase 7 → Data Structures & Algorithms (D1–D22)
```

---

## 🧱 The Project You Will Build: TaskDesk

TaskDesk is a small but **production-shaped** API for tracking tasks. It is deliberately ordinary, so the only new thing in each lesson is the technique, not the business rules. It has:

| Feature | Technique | Lesson |
|---------|-----------|:------:|
| Typed, validated input and output | Pydantic models | 100 – 103 |
| Configuration from environment variables, safe in production | `pydantic-settings` | 104 |
| Interactive documentation generated from the code | FastAPI + OpenAPI | 105 |
| Resources: users, projects, tasks, with filtering, sorting and pagination | Routing, query models | 106 |
| Responses that never leak password hashes; partial updates with `PATCH` | Request/response models | 107 |
| Database session per request, current user, role checks | Dependency injection | 108 |
| A request id on every response, timing, access log, CORS | Middleware | 109 |
| One consistent JSON error format | Exception handlers | 110 |
| Calling a **blocking** SAP-style RFC client without freezing the server; streaming | Async endpoints | 111 |
| E-mail notifications after the response; an export job queue with status polling | Background tasks | 112 |
| Register, log in, JWT bearer tokens, admin-only routes | Authentication | 113 |
| Versioned URLs, pagination envelope, status codes, error design | API design | 114 |
| 47 automated tests with a throw-away database per test | pytest + `TestClient` | 115 |
| Layers, app factory, async SQLAlchemy, migrations, Docker | Project structure | 116 |

The finished layout (shown in full in the capstone):

```text
taskdesk/
├── app/
│   ├── main.py            create_app(), lifespan, router wiring
│   ├── config.py          Settings (pydantic-settings)
│   ├── database.py        engine, session factory, get_session dependency
│   ├── models.py          SQLAlchemy tables
│   ├── schemas.py         Pydantic request / response models
│   ├── security.py        password hashing, JWT
│   ├── deps.py            current user, role checks, shared dependencies
│   ├── errors.py          domain errors + exception handlers
│   ├── middleware.py      request id, timing, access log
│   ├── jobs.py            in-process job queue
│   ├── notifier.py        pretend e-mail sender
│   ├── sap.py             pretend blocking SAP RFC client
│   ├── routers/           auth, users, projects, tasks, jobs, integrations, health
│   └── services/          business logic: users, projects, tasks
├── migrations/            Alembic: env.py + the versioned schema changes
├── tests/                 conftest.py + 6 test modules (47 tests)
├── alembic.ini
├── requirements.txt       requirements-dev.txt adds pytest, coverage, httpx2
├── pytest.ini             .coveragerc
├── Dockerfile             docker-compose.yml (PostgreSQL + migrate + API)
├── .env.example           .gitignore, .dockerignore
└── .github/workflows/ci.yml
```

---

## ✅ Phase 6 Progress Tracker

**Legend:** ✅ Studied · 🟡 In progress · ⬜ Not started

Update the status column as you finish each lesson.

| Lesson | Topic                                  | Status | Builds on                                          |
|:------:|----------------------------------------|:------:|----------------------------------------------------|
| 100    | Pydantic                               | ⬜ | Phase 4 (type hints, `dataclass`)                  |
| 101    | Models and validation                  | ⬜ | 100, Phase 3 (exceptions), Phase 4 (`Enum`, `Literal`) |
| 102    | Pydantic v2 concepts                   | ⬜ | 100, 101                                           |
| 103    | Serialization / deserialization        | ⬜ | 100 – 102, Phase 4 (`json`, `datetime`)            |
| 104    | Settings / configuration               | ⬜ | 101, 103, Phase 3 (modules, logging)               |
| 105    | FastAPI                                | ⬜ | 100 – 104, Phase 3 (decorators, venv)              |
| 106    | Routing                                | ⬜ | 105, Phase 4 (`Annotated`)                         |
| 107    | Request/response models                | ⬜ | 101, 103, 106                                      |
| 108    | Dependency injection                   | ⬜ | 106, Phase 1 (closures), Phase 3 (generators, `with`) |
| 109    | Middleware                             | ⬜ | 105, 108, Phase 3 (logging)                        |
| 110    | Exception handlers                     | ⬜ | 105, Phase 3 (exceptions)                          |
| 111    | Async endpoints                        | ⬜ | 105, 108, Phase 5 (Lessons 90 – 98)                |
| 112    | Background tasks                       | ⬜ | 108, 111, Phase 5 (queues, tasks)                  |
| 113    | Authentication concepts                | ⬜ | 107, 108, 110                                      |
| 114    | API design                             | ⬜ | 106 – 110, 113                                     |
| 115    | Testing Python / FastAPI               | ⬜ | 105 – 114                                          |
| 116    | Production project structure           | ⬜ | 100 – 115, Phase 3 (packages, venv)                |

---

# Lesson 100 — Pydantic

Imagine you run a customs desk. Parcels arrive from everywhere: some are labelled correctly, some are mislabelled, some are empty, some are not parcels at all. You do not want every employee downstream to open every box and wonder whether it is safe. You want **one desk at the border** that inspects each parcel once, rejects the bad ones with a clear reason, and stamps the good ones, so everything past the border can be trusted.

Pydantic is that desk, for **data**. It sits where data enters your program (a web request, a JSON file, an environment variable, an answer from an LLM, a response from SAP) and turns untrusted input into objects you can rely on.

This lesson builds the idea from the ground up. By the end you will know why type hints alone are not enough, how a Pydantic model works, what happens when data is wrong, and why so much of modern Python (FastAPI, agent frameworks, configuration) is built on it.

---

## 1. The problem: type hints are not enforced

You learned type hints in Phase 4. They document what you *intend*:

```python
def double(age: int) -> int:
    return age * 2

print(double(21))
print(double("21"))
print(double([1, 2]))
```

```text
42
2121
[1, 2, 1, 2]
```

Python ran all three calls without complaint. The hint `age: int` is **not checked at runtime**. It is a note for humans and for tools like `mypy`, which read your code *before* it runs (Phase 4, Lesson 65). The program itself ignores it.

That is fine for code you wrote. It is a serious problem for data you did not write.

Think about where real data comes from:

| Source | What it really is |
|--------|-------------------|
| A web request body | Text, parsed from JSON, written by *someone else's* program |
| A query string `?page=2` | Text. `"2"`, not `2` |
| An environment variable | Always text |
| A CSV or Excel file | Text, with surprises |
| An SAP RFC response | Whatever the system returns, with numbers as padded strings |
| An LLM's "JSON" reply | Hopefully JSON, hopefully with the right keys |

None of these arrive as the clean Python objects your hints describe. If you trust them blindly, the failure happens **far from the cause**:

```python
def monthly_cost(price, quantity):
    return price * quantity

# the "price" came from JSON and was a string
print(monthly_cost("19", 3))
```

```text
191919
```

No error, just a wrong answer: `"19"` repeated three times. The bug is silent, and it will show up later as a strange invoice.

> **Rule of thumb.** Hints describe what you *expect*. Validation checks what you *got*.

---

## 2. The idea: validate once, at the border

The fix is not to sprinkle `if isinstance(...)` checks everywhere. It is to pick the **boundaries** of your program and validate there, once:

```text
   OUTSIDE WORLD (untrusted)            THE BORDER              INSIDE YOUR PROGRAM (trusted)

   JSON request body  ─┐                                         ┌─►  business logic
   query string       ─┤                ┌────────────┐           │
   env variables      ─┼──── data ────► │  PYDANTIC  │ ──────────┼─►  database code
   SAP response       ─┤                │  validate  │           │
   LLM output         ─┘                │  convert   │           └─►  more functions
                                        └─────┬──────┘
                                              │ bad data
                                              ▼
                                      clear error, early
                                      (HTTP 422, startup failure, retry...)
```

Past the border, a function that receives a `User` object does not need to ask "is the email really a string? is the age really an integer?". The object could not have been created otherwise.

---

## 3. Setting up (CMD)

Create a project folder and a virtual environment (Phase 3, Lesson 62), activate it, and install Pydantic:

```bat
mkdir phase6
cd phase6
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install pydantic
```

Once the environment is active, the prompt starts with `(.venv)`. To confirm the installation and see the version:

```bat
python -c "import pydantic; print(pydantic.VERSION)"
```

The notes use **Pydantic v2** (2.x). This matters because Pydantic changed a lot between v1 and v2, and many tutorials online still show v1. If a tutorial uses `.dict()`, `.parse_obj()`, `@validator`, `class Config:` or `orm_mode`, it is the old API. Lesson 102 has a translation table.

Some features need extra packages. They are installed with "extras" in square brackets. Use quotes around the name in CMD to be safe:

```bat
pip install "pydantic[email]"
```

That adds `email-validator`, which `EmailStr` needs (Lesson 101).

---

## 4. Your first model

A Pydantic model is a **class that inherits from `BaseModel`** and declares its fields with type hints, exactly the way a `dataclass` does (Phase 4, Lesson 72).

```python
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    is_active: bool = True

user = User(id=1, name="Asha")
print(user)
print(user.id, user.name, user.is_active)
print(type(user))
```

```text
id=1 name='Asha' is_active=True
1 Asha True
<class '__main__.User'>
```

Notice what you got for free:

| You wrote | Pydantic gave you |
|-----------|-------------------|
| `class User(BaseModel)` with three annotated names | an `__init__` that takes `id`, `name`, `is_active` by keyword |
| nothing | a readable `repr` (`id=1 name='Asha' is_active=True`) |
| nothing | `==` that compares field values |
| `is_active: bool = True` | a default: this field is optional |
| `id: int`, no default | a field that is **required** |

The fields are ordinary attributes: `user.name` is a plain `str`. A model instance is a real Python object, and everything from Phase 2 (classes, inheritance, methods, properties) still applies. You can add methods to a model like to any class:

```python
from pydantic import BaseModel

class Rectangle(BaseModel):
    width: float
    height: float

    def area(self) -> float:
        return self.width * self.height

print(Rectangle(width=3, height=4).area())
```

```text
12.0
```

---

## 5. Take a moment and predict it

What happens when the data does not match the hints? Here the `id` is the *string* `"7"`, and `is_active` is the *string* `"no"`:

```python
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    is_active: bool = True

user = User(id="7", name="Asha", is_active="no")
print(user)
print(type(user.id), type(user.is_active))
```

Will it raise an error, or will it work? And if it works, what are the types of `id` and `is_active`?

Take a moment and predict it.

```text
id=7 name='Asha' is_active=False
<class 'int'> <class 'bool'>
```

Pydantic did not reject the data. It **converted** it: `"7"` became the integer `7`, and `"no"` became `False`. This is called **coercion**, and Pydantic's default mode is called *lax mode*: "if I can sensibly convert it to the declared type, I will".

Coercion is exactly what you want at a border. A query string `?page=2` and a JSON number `2` should both mean "page 2". The key point is that **after validation, the object always has the declared types**. Whatever came in, `user.id` is an `int`.

---

## 6. What gets converted (and what does not)

Lax mode follows documented rules. The common ones for beginners:

```python
from pydantic import BaseModel, ValidationError

class Sample(BaseModel):
    n: int
    f: float
    flag: bool
    text: str

def try_it(**data):
    try:
        print("OK  ", Sample(**data))
    except ValidationError as e:
        problems = [f"{'.'.join(map(str, err['loc']))}: {err['type']}" for err in e.errors()]
        print("FAIL", problems)

try_it(n="5", f="2.5", flag="true", text="hi")        # strings that look right
try_it(n=5.0, f=3, flag=1, text="hi")                 # 5.0 is a whole number; int 3 -> float
try_it(n=5.5, f="abc", flag="maybe", text="hi")        # lossy or nonsense
try_it(n=True, f=1, flag=0, text=123)                 # bool as int, int as str
```

```text
OK   n=5 f=2.5 flag=True text='hi'
OK   n=5 f=3.0 flag=True text='hi'
FAIL ['n: int_from_float', 'f: float_parsing', 'flag: bool_parsing']
FAIL ['text: string_type']
```

Read the four lines carefully:

1. **Strings that look right are converted.** `"5"` → `5`, `"2.5"` → `2.5`, `"true"` → `True`.
2. **Whole floats become ints**, and ints become floats. `5.0` → `5`.
3. **Lossy or nonsensical conversions fail.** `5.5` cannot become an `int` without losing the `.5`, so Pydantic refuses. `"abc"` is not a number. `"maybe"` is not a boolean. All three problems are reported **at once**.
4. **Some conversions you might expect do not happen, and some you might not expect do.** Look at the last line: only `text` failed. `n=True` was accepted as an integer (in Python, `bool` is a subclass of `int`, so `True` is `1`) and `flag=0` was accepted as `False`. But the integer `123` was **not** accepted as a `str`: Pydantic v2 does not turn numbers into strings (v1 did). If you want fewer surprises, *strict mode* (Lesson 101) switches the lax conversions off.

The full conversion table lives in the Pydantic documentation ("Conversion Table"). You do not need to memorise it, only to remember that **conversion happens, and it follows rules, not guesses**.

---

## 7. `ValidationError`: how bad data is reported

When data cannot be fixed, Pydantic raises `pydantic.ValidationError`. It is carefully designed, because in a web API its contents become the response your caller sees.

```python
from pydantic import BaseModel, ValidationError

class Product(BaseModel):
    name: str
    price: float
    quantity: int

try:
    Product(name="Pen", price="cheap", quantity="lots")
except ValidationError as e:
    print("count:", e.error_count())
    for err in e.errors(include_url=False):
        print(err)
```

```text
count: 2
{'type': 'float_parsing', 'loc': ('price',), 'msg': 'Input should be a valid number, unable to parse string as a number', 'input': 'cheap'}
{'type': 'int_parsing', 'loc': ('quantity',), 'msg': 'Input should be a valid integer, unable to parse string as an integer', 'input': 'lots'}
```

Each error is a dictionary with these keys:

| Key | Meaning |
|-----|---------|
| `type` | a stable machine-readable code (`float_parsing`, `int_parsing`, `missing`, `string_too_short`...). Safe to branch on in code |
| `loc` | the **location** of the problem, as a tuple. For nested data it is a path such as `('items', 0, 'price')` |
| `msg` | a human-readable explanation |
| `input` | the offending value, exactly as it was received |
| `ctx` | extra details, such as the limit that was broken (only present for some errors) |

Two things to notice:

1. **All problems are reported together.** You do not fix one error, resubmit, and find the next. A client gets the full list in one round trip.
2. The `type` and `loc` fields are what a frontend uses to highlight the right form field.

You can also print the error directly, which gives a readable multi-line summary:

```python
from pydantic import BaseModel, ValidationError

class Product(BaseModel):
    name: str
    price: float

try:
    Product(price="cheap")
except ValidationError as e:
    for line in str(e).splitlines():
        if not line.strip().startswith("For further"):      # hide the documentation links
            print(line)
```

```text
2 validation errors for Product
name
  Field required [type=missing, input_value={'price': 'cheap'}, input_type=dict]
price
  Input should be a valid number, unable to parse string as a number [type=float_parsing, input_value='cheap', input_type=str]
```

(The real message also adds a "For further information visit ..." link under each error; the code above hides those lines to keep the output short.) A missing required field gives the error type `missing`.

`ValidationError` is itself a subclass of `ValueError`, so existing code that catches `ValueError` also catches it. The exception hierarchy from Phase 3, Lesson 53 applies:

```python
from pydantic import ValidationError

print(ValidationError.__mro__[1].__name__)
print(issubclass(ValidationError, ValueError))
```

```text
ValueError
True
```

---

## 8. Required, optional, and "nullable": three different things

This is the single most common source of confusion, so it gets its own section. There are **two separate questions** about a field:

1. Must the caller **provide** it?
2. May its value be `None`?

```python
from pydantic import BaseModel, ValidationError

class Profile(BaseModel):
    username: str                    # required, cannot be None
    nickname: str | None = None      # optional (default None), may be None
    bio: str | None                  # REQUIRED, but may be None
    age: int = 18                    # optional (default 18), cannot be None

def attempt(**data):
    try:
        p = Profile(**data)
        print("OK  ", p)
    except ValidationError as e:
        print("FAIL", [(".".join(map(str, x["loc"])), x["type"]) for x in e.errors(include_url=False)])

attempt(username="a", bio=None)               # minimum valid input
attempt(username="a")                          # bio omitted
attempt(username="a", bio="hi", age=None)      # None for a non-nullable field
attempt(username=None, bio="hi")               # None for a required str
```

```text
OK   username='a' nickname=None bio=None age=18
FAIL [('bio', 'missing')]
FAIL [('age', 'int_type')]
FAIL [('username', 'string_type')]
```

| Declaration | Required? | `None` allowed? |
|-------------|:---------:|:---------------:|
| `x: int` | yes | no |
| `x: int = 5` | no | no |
| `x: int \| None` | **yes** | yes |
| `x: int \| None = None` | no | yes |

Look at the third row. `bio: str | None` with **no default** is *required*: you must pass it, even if the value is `None`. This differs from Pydantic v1, where `Optional[str]` silently meant "optional". In v2 the rule is the honest one: **a field is optional only if it has a default**.

For almost every API field you want the fourth row: `x: int | None = None`.

> **Why this matters in practice.** A `PATCH` endpoint ("update only the fields I send") needs to tell "not provided" apart from "set to `null`". Lesson 107 solves that with `model_fields_set` and `exclude_unset`. Both rely on understanding this table.

---

## 9. Mutable defaults are safe here

Remember the trap from Lesson 3: a list used as a default argument is shared by all calls. And `dataclass` refuses a mutable default outright (Phase 4, Lesson 72). Pydantic handles it differently:

```python
from pydantic import BaseModel

class Team(BaseModel):
    name: str
    members: list[str] = []          # looks dangerous...

a = Team(name="A")
b = Team(name="B")
a.members.append("Asha")

print(a.members)
print(b.members)
print(a.members is b.members)
```

```text
['Asha']
[]
False
```

Pydantic **copies** the default for each instance, so no sharing happens. You can write `= []` safely in a model. When the default must be *computed* each time (a timestamp, a unique id), use `Field(default_factory=...)`, which Lesson 101 covers. This safe-copy behaviour is a Pydantic convenience; do not carry the habit back to ordinary function arguments.

---

## 10. Models are two-way: data in, data out

So far data went *into* a model. Models also turn themselves back into plain data, which is what you send as a response. Here is the shape of the whole round trip, which Lessons 101 – 103 explore in depth:

```python
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str

# a dict (for example from json.loads) -> model
user = User.model_validate({"id": "1", "name": "Asha"})

# JSON text -> model
user2 = User.model_validate_json('{"id": 2, "name": "Ravi"}')

# model -> dict, model -> JSON text
print(user.model_dump())
print(user2.model_dump_json())

# a model can also be unpacked into keyword arguments or built from them
same = User(**user.model_dump())
print(same == user)
```

```text
{'id': 1, 'name': 'Asha'}
{"id":2,"name":"Ravi"}
True
```

| Direction | Method |
|-----------|--------|
| dict → model | `Model.model_validate(data)` or `Model(**data)` |
| JSON text → model | `Model.model_validate_json(text)` |
| model → dict | `instance.model_dump()` |
| model → JSON text | `instance.model_dump_json()` |

All Pydantic v2 method names start with `model_`, so they never clash with your own field names. (v1 used `.dict()`, `.json()`, `.parse_obj()`; they still exist in v2 but are deprecated.)

---

## 11. Three behaviours that surprise beginners

### 11.1 Extra input fields are ignored

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str

user = User(name="Asha", is_admin=True)       # is_admin is not a field
print(user)
print(hasattr(user, "is_admin"))
```

```text
name='Asha'
False
```

By default unknown keys are silently **dropped**. That is forgiving, but it also hides typos: `User(nmae="Asha")` would fail only because `name` is missing, while `User(name="Asha", emial="x")` would quietly lose the email. Lesson 101 shows `extra="forbid"` for stricter models.

### 11.2 Assigning a new value is not validated

```python
from pydantic import BaseModel

class User(BaseModel):
    age: int

user = User(age=30)
user.age = "not a number"          # no error!
print(repr(user.age))
```

```text
'not a number'
```

Validation runs when the model is **created**, not when you set an attribute later. The object you hold can be put into an invalid state by plain assignment. Lesson 101 shows two fixes: `validate_assignment=True` to validate every assignment, or `frozen=True` to make the model immutable.

### 11.3 Validation happens in `__init__`, so `Model(...)` is the check

There is no separate `validate()` call. If you hold a model instance that was created through the normal constructor, it **is** valid at that moment. The only way around that is `model_construct()` (Lesson 102), which deliberately skips validation and should be used rarely.

---

## 12. A realistic example: an SAP-style material record

SAP data is a good test because it is messy. Quantities arrive as strings with decimals, material numbers come with leading zeros, and flags are single characters. Here is a tiny model that cleans such a record, and what a valid and an invalid record look like:

```python
from datetime import date
from decimal import Decimal
from pydantic import BaseModel, ValidationError

class Material(BaseModel):
    material_number: str
    description: str
    base_unit: str
    stock: Decimal
    created_on: date
    blocked: bool = False

raw = {
    "material_number": "000000000012345678",
    "description": "Hex bolt M8",
    "base_unit": "EA",
    "stock": "1250.500",
    "created_on": "2026-03-14",
}

material = Material(**raw)
print(material)
print(type(material.stock), type(material.created_on))

bad = {**raw, "stock": "12,5", "created_on": "14.03.2026"}
try:
    Material(**bad)
except ValidationError as e:
    for err in e.errors(include_url=False):
        print(err["loc"][0], "->", err["msg"])
```

```text
material_number='000000000012345678' description='Hex bolt M8' base_unit='EA' stock=Decimal('1250.500') created_on=datetime.date(2026, 3, 14) blocked=False
<class 'decimal.Decimal'> <class 'datetime.date'>
stock -> Input should be a valid decimal
created_on -> Input should be a valid date or datetime, invalid character in year
```

Two things happened that plain Python would have made you write by hand:

1. The good record came out with **real types**: a `Decimal` for the quantity (no floating-point rounding for money and stock, Phase 4) and a `datetime.date` for the date.
2. The bad record was rejected with **precise messages**, each tied to a field name: the comma-decimal and the German-style date.

This is the pattern behind everything in this phase: describe the shape once, as a class; let Pydantic enforce it at the border.

---

## 13. Pydantic is also how AI tools describe themselves

Because a model knows its own fields, types and constraints, it can describe itself as **JSON Schema**, the standard format for "what does valid data look like". That is the same format agent frameworks and LLM APIs use to define tool parameters. Lesson 103 covers it properly; here is a taste:

```python
import json
from pydantic import BaseModel, Field

class SearchOrders(BaseModel):
    """Find sales orders for a customer."""
    customer_id: str = Field(description="SAP customer number")
    max_results: int = Field(default=10, ge=1, le=100)

print(json.dumps(SearchOrders.model_json_schema(), indent=2))
```

```text
{
  "description": "Find sales orders for a customer.",
  "properties": {
    "customer_id": {
      "description": "SAP customer number",
      "title": "Customer Id",
      "type": "string"
    },
    "max_results": {
      "default": 10,
      "maximum": 100,
      "minimum": 1,
      "title": "Max Results",
      "type": "integer"
    }
  },
  "required": [
    "customer_id"
  ],
  "title": "SearchOrders",
  "type": "object"
}
```

Write the model once and you get (a) validation of whatever an LLM sends back, (b) a schema to give the LLM so it knows what to send, and (c) documentation. For your agentic work that is a big deal, and it is the reason Pydantic appears in almost every agent framework.

---

## 14. Pydantic vs `dataclass` vs `TypedDict` vs a plain class

You now know four ways to describe "a thing with fields". Choosing between them:

| | Plain class | `dataclass` | `TypedDict` | Pydantic `BaseModel` |
|---|:---:|:---:|:---:|:---:|
| Boilerplate | lots | little | little | little |
| Checks types at runtime | no | no | no | **yes** |
| Converts input (`"5"` → `5`) | no | no | no | **yes** |
| Reports all errors at once | no | no | no | **yes** |
| JSON in / JSON out | manual | manual | it *is* a dict | **built in** |
| JSON Schema | no | no | no | **yes** |
| Speed of creating an instance | fastest | fast | fastest (it is a dict) | slower (it does work) |
| Best for | behaviour | internal data you already trust | typing dicts for `mypy` | **untrusted data at a boundary** |

A good habit: use **Pydantic at the boundaries** (requests, responses, settings, configuration, LLM output) and plain `dataclass`es or classes for internal objects that were already validated. Validation costs time, and re-validating the same data at every layer is wasted work.

---

## 15. Where this appears in TaskDesk

Everything in the TaskDesk API is described by Pydantic models in `app/schemas.py`. A first look at two of them:

```python
from typing import Annotated
from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    email: EmailStr
    full_name: Annotated[str, Field(min_length=1, max_length=100)]
    password: Annotated[str, Field(min_length=8, max_length=128, repr=False)]

class ProjectCreate(BaseModel):
    name: Annotated[str, Field(min_length=1, max_length=100)]
    description: Annotated[str | None, Field(max_length=2000)] = None

data = UserCreate(email="asha@example.com", full_name="Asha", password="correct-horse-battery")
print(data)
print(ProjectCreate(name="Website"))
```

```text
email='asha@example.com' full_name='Asha'
name='Website' description=None
```

Notice `repr=False` on `password`: the password is never printed when the object is logged. Lesson 101 explains every piece of `Field(...)`.

---

## ✅ Takeaways

- Type hints are **not enforced at runtime**. Data from outside the program (requests, files, environment, SAP, LLMs) needs checking where it enters.
- **Pydantic validates at the boundary**: you describe the data as a `BaseModel` class, and constructing the model validates and converts the input.
- Default mode is **lax**: sensible conversions happen (`"5"` → `5`), but lossy or nonsensical ones fail. After validation the object always has the declared types.
- Bad input raises `ValidationError` (a `ValueError`) containing **every** problem, each with `type`, `loc`, `msg`, `input`.
- A field is **required unless it has a default**. `x: int | None` with no default is required but nullable; `x: int | None = None` is optional.
- Mutable defaults such as `= []` are copied per instance, so they are safe in a model.
- Extra input keys are ignored, and assignment after creation is **not** validated, unless you configure otherwise (Lesson 101).
- A model converts both ways: `model_validate` / `model_validate_json` in, `model_dump` / `model_dump_json` out. Models can describe themselves as JSON Schema.
- Use Pydantic at boundaries; use plain classes or dataclasses for internal, already-trusted data.

---

## 🎯 Checkpoint 100

**Q1**

```python
# Q1
from pydantic import BaseModel

class Item(BaseModel):
    qty: int

print(Item(qty="12").qty + 1)
```

**Q2**

```python
# Q2
from pydantic import BaseModel, ValidationError

class Item(BaseModel):
    qty: int
    price: float

try:
    Item(qty="x", price="y")
except ValidationError as e:
    print(e.error_count())
```

**Q3**

```python
# Q3
from pydantic import BaseModel

class Box(BaseModel):
    label: str | None

try:
    Box()
except Exception as e:
    print(type(e).__name__)
print(Box(label=None))
```

**Q4**

```python
# Q4
from pydantic import BaseModel

class Cart(BaseModel):
    items: list[str] = []

a, b = Cart(), Cart()
a.items.append("pen")
print(b.items)
```

**Q5 — explain in words:** A colleague says "I added `age: int` to my class, so it will always be an integer." For a normal class, a `dataclass` and a Pydantic model, say whether they are right and why.

**Q6 — explain in words:** Why does it matter that a `ValidationError` reports *all* problems at once rather than stopping at the first?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
13
```

`"12"` was converted to the integer `12` during validation, so `+ 1` is integer addition.

**Q2**

```text
2
```

Both fields are wrong, and both problems are collected into one error.

**Q3**

```text
ValidationError
label=None
```

`label: str | None` has no default, so it is **required** (it just allows `None`). Omitting it raises `ValidationError`; passing `None` explicitly is fine.

**Q4**

```text
[]
```

Pydantic copies the default list for every instance, so `b` is not affected by changes to `a`.

**Q5**

Only the Pydantic model makes that true. In a normal class the hint is just a comment: `Person(age="x")` is accepted. A `dataclass` is the same: it generates `__init__` from the hints but does not check or convert anything. Pydantic validates (and converts) when the object is created, so after construction `age` is guaranteed to be an `int`. (It can still be broken afterwards by plain assignment unless `validate_assignment` or `frozen` is set.)

**Q6**

Because the caller gets the full list of problems in a single round trip: an API client can show every invalid form field at once, and a developer reading a log sees everything that was wrong with the payload instead of fixing one problem per attempt.

</details>

**Next: Lesson 101 — Models and validation. `Field` constraints, nested models, `Literal` and unions, validators, strict mode and model configuration.**

---

# Lesson 101 — Models and Validation

Lesson 100 showed that a Pydantic model checks *types*. Real data needs more than types. A `str` is not enough for a password (it needs a minimum length), an `int` is not enough for a priority (it must be between 1 and 5), a `str` is not enough for a status (it must be one of three words), and two fields may only make sense together (a start date must come before an end date).

This lesson is the toolbox for those rules. It is the longest Pydantic lesson, because it is the one you will use every day: `Field` constraints, defaults, rich types, nested models, choices, unions, validators and model configuration.

---

## 1. `Field`: rules attached to a single field

You attach rules to a field with `pydantic.Field`. The most common ones:

| For | Constraint | Meaning |
|-----|-----------|---------|
| `str`, `list`, `dict`, `set` | `min_length`, `max_length` | size limits |
| `str` | `pattern` | must match a regular expression (Phase 4, Lesson 83) |
| `int`, `float`, `Decimal` | `gt`, `ge`, `lt`, `le` | greater than, greater or equal, less than, less or equal |
| `int`, `float`, `Decimal` | `multiple_of` | e.g. `multiple_of=5` |
| `Decimal` | `max_digits`, `decimal_places` | money-style limits |
| any | `description`, `title`, `examples` | documentation, shown in the OpenAPI page of FastAPI |

Here are the numeric and text constraints in action. Each failing value shows the error `type` Pydantic assigns:

```python
from pydantic import BaseModel, Field, ValidationError

class Task(BaseModel):
    title: str = Field(min_length=3, max_length=20)
    priority: int = Field(ge=1, le=5)
    code: str = Field(pattern=r"^[A-Z]{2}-\d{3}$")
    tags: list[str] = Field(default=[], max_length=2)

def attempt(**data):
    try:
        print("OK  ", Task(**data))
    except ValidationError as e:
        for err in e.errors(include_url=False):
            print("FAIL", err["loc"][0], err["type"], "|", err["msg"])

attempt(title="Fix login", priority=3, code="AB-123")
attempt(title="x", priority=3, code="AB-123")
attempt(title="Fix login", priority=0, code="AB-123")
attempt(title="Fix login", priority=6, code="AB-123")
attempt(title="Fix login", priority=3, code="ab-123")
attempt(title="Fix login", priority=3, code="AB-123", tags=["a", "b", "c"])
```

```text
OK   title='Fix login' priority=3 code='AB-123' tags=[]
FAIL title string_too_short | String should have at least 3 characters
FAIL priority greater_than_equal | Input should be greater than or equal to 1
FAIL priority less_than_equal | Input should be less than or equal to 5
FAIL code string_pattern_mismatch | String should match pattern '^[A-Z]{2}-\d{3}$'
FAIL tags too_long | List should have at most 2 items after validation, not 3
```

Notice three things:

1. The **error `type`** (`string_too_short`, `greater_than_equal`, `less_than_equal`, `string_pattern_mismatch`, `too_long`) is a stable code. Your code can branch on it even if the English message is reworded in a later version.
2. The **`msg`** already contains the limit, so you never have to write "must be at least 3 characters" yourself.
3. `pattern` uses the Rust regex engine, which is fast but slightly different from Python's `re`: it does not support look-around or back-references. For everyday patterns like the one above there is no difference.

> **Keyword names.** `ge` means *greater than or equal* (≥), `gt` means *greater than* (>). They are easy to mix up; the error type names (`greater_than_equal`) spell it out.

---

## 2. Two ways to write the same rule: `= Field(...)` and `Annotated`

There are two equivalent syntaxes:

```python
from typing import Annotated
from pydantic import BaseModel, Field

class A(BaseModel):
    priority: int = Field(default=3, ge=1, le=5)          # style 1: Field as the default value

class B(BaseModel):
    priority: Annotated[int, Field(ge=1, le=5)] = 3        # style 2: Field inside Annotated

print(A().priority, B().priority)
print(A.model_json_schema()["properties"]["priority"] == B.model_json_schema()["properties"]["priority"])
```

```text
3 3
True
```

Both produce the same behaviour and the same schema. **Style 2 (`Annotated`) is the modern one** and the one used throughout FastAPI, for a practical reason: the default value stays a normal Python default (`= 3`), so type checkers and editors understand it, and **the constrained type can be named and reused** (Phase 4, Lesson 68, `TypeAlias`):

```python
from typing import Annotated
from pydantic import BaseModel, Field, ValidationError

Priority = Annotated[int, Field(ge=1, le=5)]
ShortText = Annotated[str, Field(min_length=1, max_length=50)]

class Task(BaseModel):
    title: ShortText
    priority: Priority = 3

class Bug(BaseModel):
    summary: ShortText
    severity: Priority

try:
    Bug(summary="", severity=9)
except ValidationError as e:
    print([(err["loc"][0], err["type"]) for err in e.errors()])
```

```text
[('summary', 'string_too_short'), ('severity', 'less_than_equal')]
```

Define the rule once, name it, use it everywhere. Pydantic also ships ready-made ones such as `PositiveInt`, `NonNegativeInt`, `PositiveFloat`, `StrictInt` (from `pydantic`). Older code uses the functions `conint(...)` / `constr(...)`; prefer `Annotated` in new code, because those functions confuse type checkers.

---

## 3. Defaults: `default` and `default_factory`

A plain default is evaluated **once**, when the class is defined. That is fine for constants (`3`, `"todo"`, `None`) and, as you saw, Pydantic copies mutable ones. But some defaults must be computed **fresh for each instance**: a timestamp, a unique id, a new set. Use `default_factory`, a function Pydantic calls each time:

```python
from datetime import UTC, datetime
from uuid import UUID, uuid4
from pydantic import BaseModel, Field

class Event(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    tags: set[str] = Field(default_factory=set)

e1, e2 = Event(), Event()
print(e1.id != e2.id)
print(e1.created_at.tzinfo)
print(e1.tags is e2.tags)
```

```text
True
UTC
False
```

Here is the classic mistake, written by many developers once:

```python
from datetime import datetime
from time import sleep
from pydantic import BaseModel

class Wrong(BaseModel):
    created_at: datetime = datetime.now()        # evaluated ONCE, when the class is defined

first = Wrong()
sleep(0.01)
second = Wrong()
print(first.created_at == second.created_at)
```

```text
True
```

Every instance gets the **same** timestamp, the moment the module was imported. This is the same idea as the mutable default argument of Lesson 3: *the default expression runs once*. The fix is `default_factory=lambda: datetime.now(UTC)`.

Two more facts about defaults:

- **Defaults are not validated.** `priority: int = Field(default="oops", ge=1)` is accepted silently, because Pydantic trusts the developer. Add `validate_default=True` to the field (or to the model config) if you want defaults checked too.
- A field with a `default_factory` cannot also have a `default`; pick one.

---

## 4. Rich built-in types

Beyond `int` and `str`, Pydantic understands many types that carry their own validation. You pick the type and get the rule for free:

```python
from datetime import date, datetime, timedelta
from decimal import Decimal
from uuid import UUID
from pydantic import BaseModel, EmailStr, HttpUrl, SecretStr, ValidationError

class Account(BaseModel):
    owner: EmailStr
    website: HttpUrl
    api_key: SecretStr
    balance: Decimal
    opened: date
    last_login: datetime
    session_ttl: timedelta
    account_id: UUID

account = Account(
    owner="asha@example.com",
    website="https://example.com/profile",
    api_key="s3cr3t-value",
    balance="1999.90",
    opened="2026-01-31",
    last_login="2026-10-09T08:30:00+05:30",
    session_ttl=3600,
    account_id="12345678-1234-5678-1234-567812345678",
)
print(account)
print(account.api_key.get_secret_value())
print(type(account.session_ttl), account.session_ttl)
print(account.last_login.utcoffset())

try:
    Account(**{**account.model_dump(), "owner": "not-an-email", "website": "ftp//oops"})
except ValidationError as e:
    for err in e.errors(include_url=False):
        print(err["loc"][0], "->", err["msg"])
```

```text
owner='asha@example.com' website=HttpUrl('https://example.com/profile') api_key=SecretStr('**********') balance=Decimal('1999.90') opened=datetime.date(2026, 1, 31) last_login=datetime.datetime(2026, 10, 9, 8, 30, tzinfo=TzInfo(19800)) session_ttl=datetime.timedelta(seconds=3600) account_id=UUID('12345678-1234-5678-1234-567812345678')
s3cr3t-value
<class 'datetime.timedelta'> 1:00:00
5:30:00
owner -> value is not a valid email address: An email address must have an @-sign.
website -> Input should be a valid URL, relative URL without a base
```

What each special type does:

| Type | Accepts | You get |
|------|---------|---------|
| `EmailStr` | `"asha@example.com"` (needs `pydantic[email]`) | a validated `str`; the domain part is normalised |
| `HttpUrl` | an `http`/`https` URL | a `Url` object with `.host`, `.path`, and so on |
| `SecretStr` | any string | an object whose `repr` shows `**********`; call `.get_secret_value()` to read it. Use it for passwords, keys, tokens so they never appear in logs |
| `Decimal` | `"1999.90"`, `1999.9`, `3` | a `decimal.Decimal` (exact arithmetic, Phase 4) |
| `date` / `datetime` | ISO-8601 text, timestamps | `date` / `datetime` objects |
| `timedelta` | seconds as a number, ISO-8601 durations | a `timedelta` |
| `UUID` | the 36-character text form | a `uuid.UUID` |

Note the timezone offset: the `datetime` kept its `+05:30`. If your system stores everything in UTC (a good rule), convert at the boundary. Lesson 114 comes back to this.

> **`SecretStr` is about accidents, not security.** It stops a password from appearing in a `print` or a log line. It does not encrypt anything in memory.

---

## 5. Collections and nested models

Models can contain other models, and collections of models. Pydantic validates the whole tree and reports a **path** to any problem inside it:

```python
from pydantic import BaseModel, ValidationError

class Address(BaseModel):
    city: str
    postcode: str

class OrderLine(BaseModel):
    sku: str
    quantity: int
    unit_price: float

class Order(BaseModel):
    order_id: int
    ship_to: Address
    lines: list[OrderLine]
    notes: dict[str, str] = {}

payload = {
    "order_id": "1001",
    "ship_to": {"city": "Madurai", "postcode": "625001"},
    "lines": [
        {"sku": "BOLT-M8", "quantity": "10", "unit_price": "0.25"},
        {"sku": "NUT-M8", "quantity": 20, "unit_price": 0.1},
    ],
}

order = Order(**payload)
print(order.ship_to.city)
print(order.lines[0])
print(sum(line.quantity * line.unit_price for line in order.lines))
```

```text
Madurai
sku='BOLT-M8' quantity=10 unit_price=0.25
4.5
```

Dictionaries were turned into `Address` and `OrderLine` **objects** automatically, and the strings in the first line were converted. Now break one value deep inside:

```python
from pydantic import BaseModel, ValidationError

class Address(BaseModel):
    city: str
    postcode: str

class OrderLine(BaseModel):
    sku: str
    quantity: int

class Order(BaseModel):
    ship_to: Address
    lines: list[OrderLine]

try:
    Order(
        ship_to={"city": "Madurai"},
        lines=[{"sku": "A", "quantity": 1}, {"sku": "B", "quantity": "many"}],
    )
except ValidationError as e:
    for err in e.errors(include_url=False):
        print(err["loc"], "|", err["type"])
```

```text
('ship_to', 'postcode') | missing
('lines', 1, 'quantity') | int_parsing
```

The `loc` tuple is a path: `('lines', 1, 'quantity')` means "in `lines`, the item at index 1, its `quantity`". A web client can use the path to highlight exactly the right input.

The other collection types work the same way: `set[str]`, `tuple[int, str]` (fixed shape), `tuple[int, ...]` (any length), `dict[str, OrderLine]`, `frozenset`, `deque`. A bare `list` or `dict` accepts anything inside, which defeats the purpose; always say what the contents are.

---

## 6. Choices: `Literal` and `Enum`

When a field may only hold one of a few fixed values, say so in the type. Two tools (Phase 4, Lessons 66 and 73):

```python
from enum import StrEnum
from typing import Literal
from pydantic import BaseModel, ValidationError

class Status(StrEnum):
    todo = "todo"
    in_progress = "in_progress"
    done = "done"

class Task(BaseModel):
    status: Status = Status.todo
    sort: Literal["asc", "desc"] = "asc"

task = Task(status="done")
print(task.status, repr(task.status), task.status == "done")

for bad in ({"status": "finished"}, {"sort": "random"}):
    try:
        Task(**bad)
    except ValidationError as e:
        err = e.errors(include_url=False)[0]
        print(err["type"], "|", err["msg"])
```

```text
done <Status.done: 'done'> True
enum | Input should be 'todo', 'in_progress' or 'done'
literal_error | Input should be 'asc' or 'desc'
```

| | `Literal["a", "b"]` | `Enum` / `StrEnum` |
|---|---|---|
| Values live | right in the type hint | in a separate class |
| The value in your code is | a plain `str` | an enum member (`Status.done`) |
| Best for | a few options used in one place | options shared across modules, with names and methods |

Both give an error that **lists the allowed values**, which is useful straight from the API. With a `StrEnum` the member *is* a string (`task.status == "done"` is true), so it also serialises to JSON naturally.

---

## 7. Unions: when a field can be one of several types

`int | str` means "an int or a str". Which one is chosen when the input could be both, such as `"123"`? Pydantic's default is **smart mode**: it tries to pick the *most exact* match, not simply the first.

```python
from pydantic import BaseModel

class A(BaseModel):
    value: int | str

class B(BaseModel):
    value: str | int

for raw in (123, "123", "abc", 1.0):
    print(repr(raw).ljust(6), "->", repr(A(value=raw).value).ljust(6), repr(B(value=raw).value))
```

```text
123    -> 123    123
'123'  -> '123'  '123'
'abc'  -> 'abc'  'abc'
1.0    -> 1      1
```

The order of the members in the hint did not change the result. The integer `123` stays an `int`, and, more interestingly, the string `"123"` stays a **`str`** even though it *could* have been converted to an int: it already is an exact match for one member. Conversions are only tried when no member matches exactly, which is why the float `1.0` (neither an `int` nor a `str`) ends up as the integer `1` through the lax float-to-int rule. If you want plain left-to-right behaviour (try the first member, then the next), use `Field(union_mode="left_to_right")`.

### 7.1 Discriminated unions: choosing by a tag

Unions of *models* are common: a webhook can deliver different event types, an LLM can ask for one of several tools. Each payload carries a field (such as `"type"`) that says which shape it has. Telling Pydantic that field's name makes validation faster and the errors far clearer:

```python
from typing import Annotated, Literal
from pydantic import BaseModel, Field, ValidationError

class Click(BaseModel):
    type: Literal["click"]
    x: int
    y: int

class KeyPress(BaseModel):
    type: Literal["key"]
    key: str

class Scroll(BaseModel):
    type: Literal["scroll"]
    delta: int

Event = Annotated[Click | KeyPress | Scroll, Field(discriminator="type")]

class Session(BaseModel):
    events: list[Event]

session = Session(events=[
    {"type": "click", "x": 10, "y": 20},
    {"type": "key", "key": "Enter"},
])
print([type(e).__name__ for e in session.events])

for bad in ({"type": "key", "ky": "Enter"}, {"type": "drag"}):
    try:
        Session(events=[bad])
    except ValidationError as e:
        err = e.errors(include_url=False)[0]
        print(err["loc"], "|", err["type"], "|", err["msg"])
```

```text
['Click', 'KeyPress']
('events', 0, 'key', 'key') | missing | Field required
('events', 0) | union_tag_invalid | Input tag 'drag' found using 'type' does not match any of the expected tags: 'click', 'key', 'scroll'
```

Without `discriminator`, Pydantic would try every model and report the failures of *all* of them, a confusing wall of errors. With it, Pydantic reads `type`, jumps straight to the right model, and reports only that model's problem, or says that the tag itself is unknown (`union_tag_invalid`, which lists the tags it expected).

Look at the first `loc`: `('events', 0, 'key', 'key')`. After the list name and the index comes the **tag of the variant** (`'key'`, the `KeyPress` model), and only then the field name (`key`, the missing key). Remember this pattern for agent tool calls and webhook handlers.

---

## 8. Validators: your own rules

Constraints cover the common rules. For the rest, you write a **validator**, a function Pydantic calls while validating a field.

### 8.1 `field_validator`

```python
from pydantic import BaseModel, ValidationError, field_validator

class Signup(BaseModel):
    username: str
    email: str

    @field_validator("username")
    @classmethod
    def username_rules(cls, value: str) -> str:
        value = value.strip().lower()
        if not value.isalnum():
            raise ValueError("must contain only letters and digits")
        return value

    @field_validator("email")
    @classmethod
    def email_rules(cls, value: str) -> str:
        if "@" not in value:
            raise ValueError("must contain @")
        return value.lower()

print(Signup(username="  Asha99 ", email="ASHA@Example.com"))

try:
    Signup(username="as ha!", email="nope")
except ValidationError as e:
    for err in e.errors(include_url=False):
        print(err["loc"][0], "|", err["type"], "|", err["msg"])
```

```text
username='asha99' email='asha@example.com'
username | value_error | Value error, must contain only letters and digits
email | value_error | Value error, must contain @
```

The rules of a validator:

1. Decorate with `@field_validator("field_name")` and stack `@classmethod` **underneath** it. The method receives the class and the value.
2. It **returns the value** (possibly changed). Forgetting `return` silently sets the field to `None`, a very common slip.
3. To reject, **raise `ValueError`** (or `AssertionError`, or a `PydanticCustomError`). Do *not* raise `ValidationError` yourself: Pydantic collects your `ValueError`s and wraps them, which is why both problems above were reported together. Its message appears as `Value error, ...`.
4. One validator can serve several fields: `@field_validator("a", "b")`; or `"*"` for all fields.

### 8.2 `mode="before"` and `mode="after"`

By default a validator runs **after** Pydantic's own checks, so it receives a value that is already the right type (a `str` above). When you need to see the **raw** input first, to clean something that would otherwise fail, use `mode="before"`. The SAP convention of using `"X"` and `" "` for a flag is a good example, since Pydantic does not know `"X"` means true:

```python
from pydantic import BaseModel, ValidationError, field_validator

class Plain(BaseModel):
    blocked: bool

try:
    Plain(blocked="X")
except ValidationError as e:
    print("without a validator:", e.errors(include_url=False)[0]["type"])

class SapRecord(BaseModel):
    blocked: bool
    material_number: str

    @field_validator("blocked", mode="before")
    @classmethod
    def sap_flag(cls, raw):
        if isinstance(raw, str):
            return raw.strip().upper() == "X"
        return raw

    @field_validator("material_number")
    @classmethod
    def strip_leading_zeros(cls, value: str) -> str:
        return value.lstrip("0") or "0"

print(SapRecord(blocked="X", material_number="000000000012345678"))
print(SapRecord(blocked=" ", material_number="000000000000000000"))
print(SapRecord(blocked=True, material_number="42"))
```

```text
without a validator: bool_parsing
blocked=True material_number='12345678'
blocked=False material_number='0'
blocked=True material_number='42'
```

Look at the `before` validator: it receives whatever the caller sent (a string, a bool, anything), so it must be defensive (`isinstance`). The later checks still run on its return value.

### 8.3 Looking at other fields: `ValidationInfo`

A field validator can see the fields that were **already validated** (the ones declared above it) through `info.data`:

```python
from pydantic import BaseModel, ValidationError, ValidationInfo, field_validator

class PasswordChange(BaseModel):
    password: str
    confirm: str

    @field_validator("confirm")
    @classmethod
    def must_match(cls, value: str, info: ValidationInfo) -> str:
        if value != info.data.get("password"):
            raise ValueError("passwords do not match")
        return value

print(PasswordChange(password="abc12345", confirm="abc12345"))
try:
    PasswordChange(password="abc12345", confirm="different")
except ValidationError as e:
    print(e.errors(include_url=False)[0]["msg"])
```

```text
password='abc12345' confirm='abc12345'
Value error, passwords do not match
```

This works because fields are validated **in the order they are declared**. If `password` itself failed, it would be missing from `info.data`, which is why the code uses `.get`.

### 8.4 `model_validator`: rules that involve several fields

When a rule is about the *relationship* between fields, validate the whole model with `@model_validator(mode="after")`. It runs once every field has been validated and receives the finished instance (`self`):

```python
from datetime import date
from pydantic import BaseModel, ValidationError, model_validator

class Sprint(BaseModel):
    name: str
    start: date
    end: date

    @model_validator(mode="after")
    def end_after_start(self):
        if self.end <= self.start:
            raise ValueError("end must be after start")
        return self

print(Sprint(name="S1", start="2026-10-01", end="2026-10-14"))
try:
    Sprint(name="S2", start="2026-10-14", end="2026-10-01")
except ValidationError as e:
    err = e.errors(include_url=False)[0]
    print(err["loc"], "|", err["msg"])
```

```text
name='S1' start=datetime.date(2026, 10, 1) end=datetime.date(2026, 10, 14)
() | Value error, end must be after start
```

Two details: an `after` model validator **returns `self`**, and its error has an empty `loc` (`()`), because it belongs to the model, not to one field.

`mode="before"` receives the **raw input** (usually a `dict`) before any field is validated. It is the place to rename keys, fill gaps, or accept an alternative shape:

```python
from typing import Any
from pydantic import BaseModel, model_validator

class FullName(BaseModel):
    first: str
    last: str

    @model_validator(mode="before")
    @classmethod
    def accept_single_string(cls, data: Any) -> Any:
        if isinstance(data, str):                      # "Asha Rao" -> {"first": "Asha", "last": "Rao"}
            first, _, last = data.partition(" ")
            return {"first": first, "last": last}
        return data

print(FullName.model_validate("Asha Rao"))
print(FullName.model_validate({"first": "Ravi", "last": "Kumar"}))
```

```text
first='Asha' last='Rao'
first='Ravi' last='Kumar'
```

The `before` model validator is a `@classmethod` (there is no instance yet) and gets `Any`, so check the type first.

### 8.5 Which tool for which rule

| The rule is about… | Use |
|--------------------|-----|
| a number or text range, a regex | `Field(...)` constraint, no code |
| one field, needs custom logic | `@field_validator` |
| one field, needs to see raw input | `@field_validator(..., mode="before")` |
| two or more fields together | `@model_validator(mode="after")` |
| the shape of the raw input | `@model_validator(mode="before")` |

---

## 9. Model configuration: `model_config`

Behaviour that applies to the **whole model** is set in `model_config`, using `ConfigDict`. (In v1 this was a nested `class Config:`.) The settings you will actually use:

| Setting | Effect |
|---------|--------|
| `extra="forbid"` | unknown input keys are an error (`"ignore"` is the default, `"allow"` keeps them) |
| `frozen=True` | instances are immutable (and hashable) |
| `validate_assignment=True` | assigning to a field re-validates it |
| `str_strip_whitespace=True` | trims every `str` |
| `str_to_lower=True` | lower-cases every `str` |
| `strict=True` | turns off lax conversions for all fields (section 10) |
| `use_enum_values=True` | stores the enum's value, not the member |
| `from_attributes=True` | build from objects with attributes (ORM rows), Lesson 102 |
| `validate_default=True` | validate default values too |

### 9.1 `extra`

```python
from pydantic import BaseModel, ConfigDict, ValidationError

class Lenient(BaseModel):
    name: str

class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str

class Keeper(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: str

data = {"name": "Asha", "nmae_typo": 1}
print(Lenient(**data))
print(Keeper(**data), Keeper(**data).model_extra)
try:
    Strict(**data)
except ValidationError as e:
    err = e.errors(include_url=False)[0]
    print(err["loc"], err["type"], err["msg"])
```

```text
name='Asha'
name='Asha' nmae_typo=1 {'nmae_typo': 1}
('nmae_typo',) extra_forbidden Extra inputs are not permitted
```

`extra="forbid"` is a good default for **request** models: it turns a client's typo into a clear 422 instead of a silently ignored field. TaskDesk's `TaskQuery` uses it.

### 9.2 `frozen` and `validate_assignment`: the two fixes for Lesson 100's gotcha

```python
from pydantic import BaseModel, ConfigDict, ValidationError

class Live(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    age: int

class Locked(BaseModel):
    model_config = ConfigDict(frozen=True)
    age: int

live = Live(age=30)
live.age = "31"
print(repr(live.age))
try:
    live.age = "abc"
except ValidationError as e:
    print("rejected:", e.errors(include_url=False)[0]["type"])

locked = Locked(age=30)
try:
    locked.age = 31
except ValidationError as e:
    print("frozen:", e.errors(include_url=False)[0]["type"])
print(hash(locked) == hash(Locked(age=30)))
```

```text
31
rejected: int_parsing
frozen: frozen_instance
True
```

With `validate_assignment`, an assignment is checked (and converted) just like construction. With `frozen`, assignment is simply not allowed, and the model becomes **hashable**, so it can be a dictionary key or a set member (Phase 2, `__hash__`). Immutable models are the safest way to pass "configuration-like" data around.

### 9.3 Cleaning every string at once

```python
from pydantic import BaseModel, ConfigDict

class Form(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, str_to_lower=True)
    email: str
    city: str

print(Form(email="  ASHA@Example.COM ", city=" Madurai"))
```

```text
email='asha@example.com' city='madurai'
```

### 9.4 Configuration is inherited

Child models inherit the parent's configuration and can add or override settings. This is how a project defines one shared base:

```python
from pydantic import BaseModel, ConfigDict

class AppModel(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

class Customer(AppModel):
    model_config = ConfigDict(frozen=True)       # merged with the parent's settings
    name: str

print(Customer.model_config)
```

```text
{'extra': 'forbid', 'str_strip_whitespace': True, 'frozen': True}
```

---

## 10. Strict mode: no conversions

If you do not want `"5"` to become `5`, turn conversions off:

```python
from pydantic import BaseModel, ConfigDict, Field, StrictInt, ValidationError

class Lax(BaseModel):
    n: int

class StrictModel(BaseModel):
    model_config = ConfigDict(strict=True)
    n: int

class OneStrictField(BaseModel):
    a: int
    b: int = Field(strict=True)

class WithStrictType(BaseModel):
    n: StrictInt

print(Lax(n="5"))
for cls, data in ((StrictModel, {"n": "5"}), (OneStrictField, {"a": "1", "b": "2"}), (WithStrictType, {"n": 5.0})):
    try:
        cls(**data)
    except ValidationError as e:
        err = e.errors(include_url=False)[0]
        print(cls.__name__, "->", err["loc"], err["type"])
print(OneStrictField(a="1", b=2))
```

```text
n=5
StrictModel -> ('n',) int_type
OneStrictField -> ('b',) int_type
WithStrictType -> ('n',) int_type
a=1 b=2
```

You can be strict on the whole model, on one field (`Field(strict=True)`), or with a type (`StrictInt`, `StrictStr`, `StrictBool`). Be aware of one subtlety: strictness is about **Python** input. When you validate **JSON** with `model_validate_json`, the JSON text can only express strings and numbers, so strict mode still accepts an ISO date string for a `date` field, which it would reject as Python input. Strict mode is rarely used for web APIs (the data is text by nature), but it is valuable in internal code where you want type errors to be loud.

---

## 11. Aliases: when external names are not Python names

External systems have their own naming: SAP uses `MATNR` and `MAKTX`, JSON APIs often use `camelCase`, some keys contain characters that are illegal in Python names. An **alias** maps the external name to your field:

```python
from pydantic import BaseModel, ConfigDict, Field

class MaterialRow(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    material_number: str = Field(alias="MATNR")
    description: str = Field(alias="MAKTX")
    base_unit: str = Field(alias="MEINS", default="EA")

row = MaterialRow(**{"MATNR": "4711", "MAKTX": "Hex bolt"})
print(row)
print(row.material_number)
print(MaterialRow(material_number="1", description="by python name"))
```

```text
material_number='4711' description='Hex bolt' base_unit='EA'
4711
material_number='1' description='by python name' base_unit='EA'
```

By default, **only the alias** is accepted for input. Setting `populate_by_name=True` also accepts the Python field name, handy in your own code and in tests. Aliases for the *output* direction, and a quicker way to do `camelCase`, come in Lesson 103.

---

## 12. Reuse: inheritance for related models

One resource usually needs several shapes: what the client sends to create it, what the client sees back, what is stored. Writing the shared fields once with inheritance avoids drift (Phase 2, Lesson 36):

```python
from datetime import datetime
from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    email: EmailStr
    full_name: str

class UserCreate(UserBase):
    password: str                      # only ever INPUT

class UserRead(UserBase):
    id: int                            # only ever OUTPUT
    created_at: datetime

print(list(UserCreate.model_fields))
print(list(UserRead.model_fields))
```

```text
['email', 'full_name', 'password']
['email', 'full_name', 'id', 'created_at']
```

The password exists in `UserCreate` but not in `UserRead`, so it cannot leak into a response by accident. This is the foundation of Lesson 107.

A related pattern is the **update model**, where every field is optional, so a client can change one thing without resending the rest:

```python
from pydantic import BaseModel

class TaskUpdate(BaseModel):
    title: str | None = None
    priority: int | None = None

patch = TaskUpdate(priority=5)
print(patch.model_dump())
print(patch.model_dump(exclude_unset=True))
print(patch.model_fields_set)
```

```text
{'title': None, 'priority': 5}
{'priority': 5}
{'priority'}
```

`model_fields_set` records which fields the caller **actually provided**. The difference between `model_dump()` (everything, including the `None` defaults) and `model_dump(exclude_unset=True)` (only what was sent) is precisely what makes a correct `PATCH` endpoint possible.

---

## 13. Edge cases worth knowing

```python
from decimal import Decimal
from pydantic import BaseModel, Field, ValidationError

class T(BaseModel):
    n: int
    f: float = Field(allow_inf_nan=False, default=0.0)
    d: Decimal = Decimal("0")
    s: str = ""

def attempt(**data):
    try:
        print("OK  ", T(**data))
    except ValidationError as e:
        print("FAIL", [(err["loc"][0], err["type"]) for err in e.errors(include_url=False)])

attempt(n=" 42 ")                    # surrounding spaces in numeric text
attempt(n="1_000")                   # underscores in numeric text
attempt(n="")                        # empty string is not zero
attempt(n=None)
attempt(n=1, f="nan")                # NaN / infinity can be forbidden per field
attempt(n=1, d=0.1)                  # Decimal built from a float
attempt(n=1, d="0.1")                # Decimal built from text
attempt(n=10**30)                    # Python ints do not overflow
print(Decimal(0.1))                  # what plain Python gives for a float
```

```text
OK   n=42 f=0.0 d=Decimal('0') s=''
OK   n=1000 f=0.0 d=Decimal('0') s=''
FAIL [('n', 'int_parsing')]
FAIL [('n', 'int_type')]
FAIL [('f', 'finite_number')]
OK   n=1 f=0.0 d=Decimal('0.1') s=''
OK   n=1 f=0.0 d=Decimal('0.1') s=''
OK   n=1000000000000000000000000000000 f=0.0 d=Decimal('0') s=''
0.1000000000000000055511151231257827021181583404541015625
```

Points to take away:

- Numeric text is parsed leniently (spaces, underscores), but an **empty string is an error**, not `0`. A frontend that sends `""` for an empty number box must send `null` instead.
- `float` accepts `"nan"` and `"inf"` unless you pass `allow_inf_nan=False`. In a JSON API `NaN` is not valid JSON, so forbidding it prevents trouble later.
- Pydantic is kind to `Decimal`: the float `0.1` becomes `Decimal('0.1')`, not the noisy value plain Python gives (`Decimal(0.1)`, printed in the last line). But by the time a number has become a float it may already have lost digits, so for money send **strings** (`"0.1"`).

---

## 14. Where this appears in TaskDesk

`app/schemas.py` uses most of this lesson. Here are the pieces, runnable on their own:

```python
from datetime import date
from enum import StrEnum
from typing import Annotated, Literal
from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator

class TaskStatus(StrEnum):
    todo = "todo"
    in_progress = "in_progress"
    done = "done"

class UserCreate(BaseModel):
    email: str
    full_name: Annotated[str, Field(min_length=1, max_length=100)]
    password: Annotated[str, Field(min_length=8, max_length=128, repr=False)]

    @field_validator("full_name")
    @classmethod
    def _clean_name(cls, value: str) -> str:
        value = " ".join(value.split())              # collapse runs of whitespace
        if not value:
            raise ValueError("full_name must not be blank")
        return value

class TaskCreate(BaseModel):
    title: Annotated[str, Field(min_length=1, max_length=200)]
    priority: Annotated[int, Field(ge=1, le=5)] = 3
    due_date: date | None = None

class TaskQuery(BaseModel):
    model_config = ConfigDict(extra="forbid")        # a typo in the query string is an error
    status: TaskStatus | None = None
    sort: Literal["created_at", "-created_at", "priority", "-priority"] = "-created_at"
    limit: Annotated[int, Field(ge=1, le=100)] = 20

print(UserCreate(email="a@b.co", full_name="  Asha   Rao ", password="correct-horse"))
print(TaskCreate(title="Write notes", due_date="2026-12-31"))
try:
    TaskQuery(status="blocked", limit=500, colour="red")
except ValidationError as e:
    for err in e.errors(include_url=False):
        print(err["loc"][0], "|", err["type"])
```

```text
email='a@b.co' full_name='Asha Rao'
title='Write notes' priority=3 due_date=datetime.date(2026, 12, 31)
status | enum
limit | less_than_equal
colour | extra_forbidden
```

Three rules from this lesson are visible here: every text field has a size limit (an API without limits is an invitation to send 1 GB of text); `priority` has a range; and the query model forbids unknown keys.

---

## ✅ Takeaways

- Attach rules to a field with `Field(...)`: `min_length`, `max_length`, `pattern`, `gt`/`ge`/`lt`/`le`, `multiple_of`. Prefer the `Annotated[type, Field(...)]` style and **name** reusable constrained types.
- Use `default_factory` for defaults computed per instance (timestamps, ids). A plain default is evaluated once. Defaults are not validated unless `validate_default=True`.
- Pick rich types (`EmailStr`, `HttpUrl`, `Decimal`, `UUID`, `datetime`, `SecretStr`) instead of validating strings by hand.
- Nested models and collections are validated recursively; `loc` is the path to the problem.
- Use `Literal` or `Enum` for fixed choices. Unions use **smart mode**; for unions of models use a **discriminator**.
- Validators: `@field_validator` (return the value, raise `ValueError`), `mode="before"` for raw input, `ValidationInfo` for earlier fields, `@model_validator(mode="after")` for cross-field rules, `mode="before"` to reshape raw input.
- `model_config = ConfigDict(...)`: `extra="forbid"` for requests, `frozen=True` for immutable, `validate_assignment=True` for checked mutation, `strict=True` for no conversions.
- Aliases map external names (`MATNR`, `camelCase`) to Python names.
- One resource, several models (`Create`, `Read`, `Update`) via inheritance; `model_fields_set` / `exclude_unset` tell "not sent" from "sent as null".

---

## 🎯 Checkpoint 101

**Q1**

```python
# Q1
from pydantic import BaseModel, Field, ValidationError

class P(BaseModel):
    qty: int = Field(ge=1, le=10)

for value in (0, 10, "7", 11):
    try:
        print(P(qty=value).qty)
    except ValidationError:
        print("bad", value)
```

**Q2**

```python
# Q2
from pydantic import BaseModel, field_validator

class Name(BaseModel):
    value: str

    @field_validator("value")
    @classmethod
    def clean(cls, v):
        v.strip().title()

print(Name(value="  asha rao ").value)
```

**Q3**

```python
# Q3
from pydantic import BaseModel, ConfigDict, ValidationError

class M(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    x: int

m = M(x=1)
try:
    m.x = 2
except ValidationError as e:
    print(e.errors(include_url=False)[0]["type"])
try:
    M(x=1, y=2)
except ValidationError as e:
    print(e.errors(include_url=False)[0]["type"])
```

**Q4**

```python
# Q4
from pydantic import BaseModel

class T(BaseModel):
    a: int | None = None
    b: int | None = None

t = T(a=1)
print(t.model_dump(exclude_unset=True))
print(sorted(t.model_fields_set))
```

**Q5 — explain in words:** You write `created: datetime = datetime.now()` in a model. Describe exactly what goes wrong, and fix it.

**Q6 — explain in words:** A webhook can carry three different event shapes, each with a `"type"` field. Which Pydantic feature should you use, and what is the advantage over a plain `A | B | C` union?

**Q7 — explain in words:** A validator for `end_date` needs to compare with `start_date`. Show the two ways (a field validator and a model validator) and say which you would choose.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
bad 0
10
7
bad 11
```

`0` is below `ge=1`, `11` is above `le=10`, and `"7"` is converted to `7`.

**Q2**

```text
None
```

The validator forgot to `return` the cleaned value, so it returns `None` and the field becomes `None`. It works as an "after" validator, so no type error is raised either: a silent bug. The fix is `return v.strip().title()`.

**Q3**

```text
frozen_instance
extra_forbidden
```

Assigning to a frozen model is rejected (`frozen_instance`), and the unknown key `y` is rejected because of `extra="forbid"` (`extra_forbidden`).

**Q4**

```text
{'a': 1}
['a']
```

Only `a` was provided. `b` exists with its default `None` but was not "set", so `exclude_unset=True` leaves it out.

**Q5**

`datetime.now()` runs once, when the class body is executed (at import time). Every instance gets that same moment. Fix: `created: datetime = Field(default_factory=lambda: datetime.now(UTC))`, which calls the function for each new instance.

**Q6**

A **discriminated union**: `Annotated[A | B | C, Field(discriminator="type")]`, with each model declaring `type: Literal["..."]`. Pydantic reads the tag and validates against only the matching model, which is faster and gives one precise error, instead of trying every member and reporting a confusing set of failures.

**Q7**

Field validator: `@field_validator("end_date")` with `info: ValidationInfo`, comparing to `info.data.get("start_date")`; it only works if `start_date` is declared first and itself valid. Model validator: `@model_validator(mode="after")` comparing `self.start_date` and `self.end_date` once both exist. The model validator is usually the better choice for a rule about *two fields together*: it does not depend on declaration order, and it reads naturally.

</details>

**Next: Lesson 102 — Pydantic v2 concepts. What changed from v1 and why, `TypeAdapter`, `RootModel`, computed fields, annotated validators, generics, forward references and `from_attributes`.**

---

# Lesson 102 — Pydantic v2 Concepts

Lessons 100 and 101 taught you the daily use of Pydantic. This lesson goes one level deeper. It answers questions you will meet the first time you read someone else's code or an older tutorial:

- *Why do some examples use `.dict()` and others `.model_dump()`?*
- *How can I validate something that is not a model, such as a plain `list[int]` or a JSON array?*
- *How do I build a model from a database row, or write a generic `Page[T]`?*
- *What are all those `Annotated[..., AfterValidator(...)]` types?*

Everything here is Pydantic **v2**. Knowing how v2 thinks makes the rest of the phase (and FastAPI itself) much easier to read.

---

## 1. What changed from v1, and why

Pydantic v1 was written in pure Python. In 2023, version 2 replaced its engine with **`pydantic-core`, written in Rust**. Validation runs in compiled code, which makes it many times faster, and the redesign also allowed a cleaner API. The cost was a set of renamed methods and a few behaviour changes. The old names still exist for now but are **deprecated** and print a warning:

```python
import warnings
from pydantic import BaseModel

class User(BaseModel):
    name: str

with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    user = User.parse_obj({"name": "Asha"})      # v1 name
    print(user.dict())                            # v1 name

for w in caught:
    print(w.category.__name__, "|", str(w.message).split(".")[0])
```

```text
{'name': 'Asha'}
PydanticDeprecatedSince20 | The `parse_obj` method is deprecated; use `model_validate` instead
PydanticDeprecatedSince20 | The `dict` method is deprecated; use `model_dump` instead
```

Use this table whenever you meet old code. It is the most useful table in this lesson:

| v1 (old, deprecated) | v2 (use this) |
|----------------------|---------------|
| `Model.parse_obj(d)` | `Model.model_validate(d)` |
| `Model.parse_raw(text)` | `Model.model_validate_json(text)` |
| `obj.dict()` | `obj.model_dump()` |
| `obj.json()` | `obj.model_dump_json()` |
| `obj.copy(update=...)` | `obj.model_copy(update=...)` |
| `Model.schema()` | `Model.model_json_schema()` |
| `Model.__fields__` | `Model.model_fields` |
| `Model.update_forward_refs()` | `Model.model_rebuild()` |
| `@validator("x")` | `@field_validator("x")` (+ `@classmethod`) |
| `@root_validator` | `@model_validator(mode="before" \| "after")` |
| `class Config:` with `orm_mode = True` | `model_config = ConfigDict(from_attributes=True)` |
| `class Config: allow_population_by_field_name` | `ConfigDict(populate_by_name=True)` |
| `__root__ = ...` | `RootModel[...]` |
| `constr(min_length=1)`, `conint(ge=1)` | `Annotated[str, Field(min_length=1)]` |
| `Field(regex=...)` | `Field(pattern=...)` |
| `Field(min_items=...)` | `Field(min_length=...)` |
| `from pydantic import BaseSettings` | `from pydantic_settings import BaseSettings` (a separate package, Lesson 104) |

And the behaviour changes that actually bite:

| Behaviour | v1 | v2 |
|-----------|----|----|
| `x: Optional[int]` with no default | optional | **required** (Lesson 100) |
| an `int` given to a `str` field | converted to `"123"` | **error** (`string_type`) |
| validators run on | `Optional` and defaults sometimes | only provided values (use `validate_default`) |
| `Model.model_fields` | n/a | class attribute (reading it from an *instance* is deprecated) |
| unions | left to right | **smart mode** (Lesson 101) |

If you must run old code unchanged, `from pydantic.v1 import BaseModel` gives the v1 engine inside v2. That is a stop-gap for migration, not something to write in new code. There is also an automatic migration tool called `bump-pydantic`.

---

## 2. How a model really works: schema once, validate many times

When Python executes the line `class User(BaseModel): ...`, Pydantic does real work **right then**: it reads the annotations, builds a *schema* describing every field and rule, and compiles it into a fast Rust validator. Creating an instance later just feeds data through that ready-made validator.

```python
from pydantic import BaseModel, Field

class User(BaseModel):
    id: int
    name: str = Field(min_length=2, description="Display name")
    active: bool = True

for name, info in User.model_fields.items():
    print(name, "| required:", info.is_required(), "| default:", info.default, "| annotation:", info.annotation)

print(User.model_config)
print(User.__pydantic_core_schema__["type"])
```

```text
id | required: True | default: PydanticUndefined | annotation: <class 'int'>
name | required: True | default: PydanticUndefined | annotation: <class 'str'>
active | required: False | default: True | annotation: <class 'bool'>
{}
model
```

`model_fields` maps each name to a `FieldInfo` (its annotation, default, constraints). `model_config` is the configuration from Lesson 101. And the compiled schema is stored on the class.

This design has a practical consequence: **building a model class is relatively expensive, and using it is cheap**. So:

- Define models at **module level**, once, not inside functions that run on every request.
- Reuse a single `TypeAdapter` (next section) instead of creating one per call.

---

## 3. `TypeAdapter`: validating things that are not models

`BaseModel` validates *objects with named fields*. Often you need to validate something else: a JSON array of numbers, a `dict[str, int]`, a `Literal`, a union, a `TypedDict`, a list of models. `TypeAdapter` gives any type model-like powers:

```python
from pydantic import BaseModel, TypeAdapter, ValidationError

numbers = TypeAdapter(list[int])
print(numbers.validate_python(["1", 2, 3.0]))
print(numbers.validate_json("[4, 5, 6]"))

try:
    numbers.validate_python([1, "two"])
except ValidationError as e:
    print(e.errors(include_url=False)[0]["loc"], e.errors(include_url=False)[0]["type"])

class Point(BaseModel):
    x: int
    y: int

points = TypeAdapter(list[Point])
parsed = points.validate_json('[{"x": 1, "y": "2"}, {"x": 3, "y": 4}]')
print(parsed)
print(points.dump_json(parsed))
print(points.json_schema()["items"]["$ref"])
```

```text
[1, 2, 3]
[4, 5, 6]
(1,) int_parsing
[Point(x=1, y=2), Point(x=3, y=4)]
b'[{"x":1,"y":2},{"x":3,"y":4}]'
#/$defs/Point
```

A `TypeAdapter` offers the same operations as a model, for any type:

| Operation | Method |
|-----------|--------|
| validate Python data | `validate_python(obj)` |
| validate JSON text | `validate_json(text)` |
| convert to plain data | `dump_python(obj)` |
| convert to JSON (bytes) | `dump_json(obj)` |
| JSON Schema | `json_schema()` |

This is how you parse "a JSON list of `Point`" without inventing a wrapper model. Create the adapter **once** (module level) and reuse it, because constructing one compiles a validator.

---

## 4. `RootModel`: a model whose value is not a dictionary

Sometimes the whole payload is a list or a mapping, not an object with named fields. In v1 that needed a magic `__root__` field. In v2 it is a dedicated class, `RootModel`:

```python
from pydantic import RootModel

class Tags(RootModel[list[str]]):
    pass

tags = Tags(["python", "api", "api"])
print(tags)
print(tags.root)
print(tags.model_dump())
print(tags.model_dump_json())
print(Tags.model_validate_json('["a", "b"]').root)

class Scores(RootModel[dict[str, int]]):
    def best(self) -> str:
        return max(self.root, key=self.root.get)

print(Scores({"asha": 90, "ravi": 95}).best())
```

```text
root=['python', 'api', 'api']
['python', 'api', 'api']
['python', 'api', 'api']
["python","api","api"]
['a', 'b']
ravi
```

The value lives in `.root`; dumping gives the bare list or dict, not `{"root": [...]}`. Use `RootModel` when you want a **named, reusable, method-carrying type** for a list or a dict. When a one-off validation is enough, `TypeAdapter` is lighter.

---

## 5. `computed_field`: derived values that appear in the output

A `@property` on a model is not part of its dump. `@computed_field` promotes a property into the serialized output and the JSON Schema, which is ideal for derived values:

```python
from pydantic import BaseModel, computed_field

class OrderLine(BaseModel):
    sku: str
    quantity: int
    unit_price: float

    @computed_field
    @property
    def total(self) -> float:
        return round(self.quantity * self.unit_price, 2)

line = OrderLine(sku="BOLT", quantity=3, unit_price=0.35)
print(line.total)
print(line.model_dump())
print(list(OrderLine.model_json_schema(mode="serialization")["properties"]))
```

```text
1.05
{'sku': 'BOLT', 'quantity': 3, 'unit_price': 0.35, 'total': 1.05}
['sku', 'quantity', 'unit_price', 'total']
```

`total` is recalculated whenever you read it and included when dumping. It is never *accepted* as input; the schema in "serialization" mode lists it, while the "validation" schema (what a client may send) does not.

---

## 6. Reusable validated types with `Annotated`

In Lesson 101 you wrote validators with decorators inside one class. v2 lets you attach a validator **to a type**, so the rule travels with it into every model that uses the type. Four building blocks, all from `pydantic`:

| Class | Runs | Typical use |
|-------|------|-------------|
| `AfterValidator(fn)` | after Pydantic's own check | normalise a value that is already the right type |
| `BeforeValidator(fn)` | before Pydantic's own check | clean up raw input |
| `PlainValidator(fn)` | *instead of* Pydantic's check | you do the whole validation yourself |
| `WrapValidator(fn)` | around Pydantic's check | catch errors, fall back, or skip the inner check |

```python
from typing import Annotated
from pydantic import AfterValidator, BaseModel, BeforeValidator, PlainValidator, ValidationError, WrapValidator

def to_lower(value: str) -> str:
    return value.lower()

def sap_flag(raw):
    return raw.strip().upper() == "X" if isinstance(raw, str) else raw

def parse_hhmm(value: str) -> int:
    hours, minutes = value.split(":")
    return int(hours) * 60 + int(minutes)

def clamp_or_default(value, handler):
    try:
        return handler(value)
    except ValidationError:
        return 0

LowerStr = Annotated[str, AfterValidator(to_lower)]
SapFlag = Annotated[bool, BeforeValidator(sap_flag)]
Minutes = Annotated[int, PlainValidator(parse_hhmm)]
LenientInt = Annotated[int, WrapValidator(clamp_or_default)]

class Record(BaseModel):
    email: LowerStr
    blocked: SapFlag
    duration: Minutes
    retries: LenientInt

print(Record(email="ASHA@Example.com", blocked="X", duration="01:30", retries="3"))
print(Record(email="B@C.D", blocked=" ", duration="00:45", retries="not a number"))
```

```text
email='asha@example.com' blocked=True duration=90 retries=3
email='b@c.d' blocked=False duration=45 retries=0
```

The same `LowerStr` can be used in fifty models. Compare with the decorator approach:

| | Decorator (`@field_validator`) | `Annotated` validator |
|---|---|---|
| Lives in | one class | the type itself, reusable everywhere |
| Can see other fields | yes (`info.data`) | no (it sees one value) |
| Best for | rules specific to one model | rules that belong to a *kind of value* (e-mail, SAP flag, duration) |

A common team practice: a small `types.py` module with named validated types (`NormalizedEmail`, `SapFlag`, `Money`), used by all schemas.

---

## 7. Generic models

A **generic model** has a type parameter, exactly like `list[T]` (Phase 4, Lesson 71). The classic use is the pagination envelope that wraps *any* kind of item, which TaskDesk uses:

```python
from pydantic import BaseModel, ValidationError

class Page[T](BaseModel):          # Python 3.12+ syntax; older: class Page(BaseModel, Generic[T])
    items: list[T]
    total: int
    limit: int = 20
    offset: int = 0

class Product(BaseModel):
    sku: str
    price: float

page = Page[Product](items=[{"sku": "A", "price": "9.5"}], total=1)
print(page)
print(type(page).__name__, type(page.items[0]).__name__)

try:
    Page[Product](items=[{"sku": "A", "price": "free"}], total=1)
except ValidationError as e:
    print(e.errors(include_url=False)[0]["loc"])

print(Page[int](items=["1", "2"], total=2).items)
```

```text
items=[Product(sku='A', price=9.5)] total=1 limit=20 offset=0
Page[Product] Product
('items', 0, 'price')
[1, 2]
```

`Page[Product]` and `Page[int]` are **two distinct classes**, each validating its items with the right type. The error location shows the path `('items', 0, 'price')`. Without the parameter (`Page(items=[...])`) the items are accepted as `Any`, which loses the point. FastAPI uses `Page[TaskRead]` as a `response_model` and documents the correct item schema automatically.

---

## 8. Forward references and self-referencing models

A model can refer to itself, for example a tree of comments, a category with sub-categories, an org chart. Write the class name as a **string** (or rely on `from __future__ import annotations`):

```python
from pydantic import BaseModel, Field

class Comment(BaseModel):
    author: str
    text: str
    replies: list["Comment"] = Field(default_factory=list)

tree = Comment.model_validate({
    "author": "Asha", "text": "Shall we ship?",
    "replies": [
        {"author": "Ravi", "text": "Yes", "replies": [{"author": "Asha", "text": "Done"}]},
        {"author": "Meena", "text": "Wait for QA"},
    ],
})

def count(c: Comment) -> int:
    return 1 + sum(count(r) for r in c.replies)

print(count(tree))
print(tree.replies[0].replies[0].text)
```

```text
4
Done
```

Self-reference works automatically. A harder case is **two models that refer to each other** across modules, or a model that mentions a class defined later in the file. Pydantic cannot resolve the name when the class is created, so the model stays "not fully defined" until you call `model_rebuild()` after the other class exists:

```python
from pydantic import BaseModel, PydanticUserError

class Team(BaseModel):
    name: str
    lead: "Person"

try:
    Team(name="Core", lead={"name": "Asha"})
except PydanticUserError as e:
    print(type(e).__name__, "|", e.code)

class Person(BaseModel):
    name: str

Team.model_rebuild()
print(Team(name="Core", lead={"name": "Asha"}))
```

```text
PydanticUserError | class-not-fully-defined
name='Core' lead=Person(name='Asha')
```

Typically Pydantic rebuilds automatically on first use once the name exists, but explicit `model_rebuild()` is the documented fix when it cannot (for example when `Person` is imported only under `if TYPE_CHECKING:` to avoid a circular import, Phase 3, Lesson 60).

---

## 9. `from_attributes`: building a model from any object

Data does not always arrive as a dict. A database library returns **objects with attributes** (ORM rows), and dataclasses are objects too. Normally Pydantic refuses an object where it expects a dict. With `from_attributes=True` it reads the attributes instead:

```python
from dataclasses import dataclass
from datetime import datetime
from pydantic import BaseModel, ConfigDict, ValidationError

class UserRow:                                    # imagine an ORM / database row
    def __init__(self, id, email, password_hash):
        self.id = id
        self.email = email
        self.password_hash = password_hash
        self.created_at = datetime(2026, 10, 9, 8, 0)

class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: str
    created_at: datetime

row = UserRow(7, "asha@example.com", "$argon2id$...")
read = UserRead.model_validate(row)
print(read)
print(hasattr(read, "password_hash"))

@dataclass
class Point:
    x: int
    y: int

class PointModel(BaseModel):
    x: int
    y: int

print(PointModel.model_validate(Point(1, 2), from_attributes=True))     # per-call switch
try:
    PointModel.model_validate(Point(1, 2))
except ValidationError as e:
    print(e.errors(include_url=False)[0]["type"])
```

```text
id=7 email='asha@example.com' created_at=datetime.datetime(2026, 10, 9, 8, 0)
False
x=1 y=2
model_type
```

Two things to notice. First, only the fields the model declares are copied, so `password_hash` never reaches `UserRead`. That is a built-in safety filter. Second, you can switch it on per call (`from_attributes=True`) or for the whole model in `model_config`. FastAPI relies on this: a route that returns a SQLAlchemy object with `response_model=UserRead` works because `UserRead` reads the object's attributes (Lesson 107). v1 called this setting `orm_mode`.

---

## 10. Copying, and creating without validating

`model_copy` makes a copy, optionally changing fields. Be aware of two details:

```python
from pydantic import BaseModel

class Settings(BaseModel):
    name: str
    retries: int
    tags: list[str] = []

original = Settings(name="svc", retries=3, tags=["a"])

shallow = original.model_copy(update={"retries": 5})
print(shallow.retries, original.retries)
print(shallow.tags is original.tags)                 # shallow: the list is shared!

deep = original.model_copy(deep=True)
print(deep.tags is original.tags)

unchecked = original.model_copy(update={"retries": "not a number"})
print(repr(unchecked.retries))                        # update values are NOT validated
```

```text
5 3
True
False
'not a number'
```

1. `model_copy()` is **shallow** by default, exactly the copy-vs-deepcopy issue from Phase 2, Lesson 26. Use `deep=True` when the model holds mutable collections.
2. Values passed in `update=` are **not validated**.

The most extreme version of "skip validation" is `model_construct`. It builds an instance from trusted data without any checking:

```python
from pydantic import BaseModel

class Item(BaseModel):
    qty: int

fast = Item.model_construct(qty="definitely not an int")
print(repr(fast.qty))
print(fast.model_dump())
```

```text
'definitely not an int'
{'qty': 'definitely not an int'}
```

`model_construct` exists for performance in code paths that already hold validated data (for example rows you just validated). It makes it trivially easy to break the guarantee that *a model instance is valid*. Never use it on external input.

---

## 11. Private attributes and `model_post_init`

Attributes whose name starts with an underscore are **not fields**: they are not validated, not dumped, not in the schema. Declare them with `PrivateAttr` to give them a default. `model_post_init` runs right after validation, a good place to compute them:

```python
from pydantic import BaseModel, PrivateAttr

class Document(BaseModel):
    title: str
    body: str
    _word_count: int = PrivateAttr(default=0)

    def model_post_init(self, __context) -> None:
        self._word_count = len(self.body.split())

    @property
    def word_count(self) -> int:
        return self._word_count

doc = Document(title="Notes", body="one two three four")
print(doc.word_count)
print(doc.model_dump())
```

```text
4
{'title': 'Notes', 'body': 'one two three four'}
```

---

## 12. `validate_call`: validating function arguments

Pydantic can validate and convert the arguments of an **ordinary function**, using its type hints. It is a decorator (Phase 3, Lesson 43) and it turns the hints from comments into checks:

```python
from pydantic import ValidationError, validate_call

@validate_call
def schedule(task: str, hours: float, repeat: int = 1) -> str:
    return f"{task}: {hours * repeat} hours"

print(schedule("backup", "1.5", repeat="2"))

try:
    schedule("backup", "soon")
except ValidationError as e:
    err = e.errors(include_url=False)[0]
    print(err["loc"], err["type"])
```

```text
backup: 3.0 hours
(1,) float_parsing
```

This is useful for **tools that an LLM calls**: the model may send `"1.5"` where you expect a float, and `validate_call` converts it or raises a detailed error you can send back to the model so it can correct itself. (Check the signature of the function you decorate: positional-only and keyword-only rules from Lesson 3 still apply.)

---

## 13. Pydantic dataclasses

If you like `@dataclass` but want validation, Pydantic provides a drop-in version:

```python
import dataclasses
from pydantic import ValidationError
from pydantic.dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int = 0

p = Point("3")
print(p, dataclasses.is_dataclass(p))

try:
    Point("three")
except ValidationError as e:
    print(e.errors(include_url=False)[0]["type"])
```

```text
Point(x=3, y=0) True
int_parsing
```

It is still a real dataclass (`dataclasses.fields`, `asdict` and `replace` work), with validation on `__init__`. Prefer `BaseModel` for data that crosses a boundary (it has the richer API: `model_dump`, `model_validate_json`, JSON Schema). Use the Pydantic dataclass when you must stay compatible with code that expects dataclasses.

---

## 14. Speed: two habits worth having

1. **Parse JSON text with `model_validate_json`**, not `json.loads` followed by `model_validate`. The JSON is parsed *and* validated in one pass inside Rust, without first building a big intermediate Python dict. FastAPI does this internally for request bodies.
2. **Keep model definitions at module level** (section 2).

Here is a small experiment you can run on your own data. I deliberately print only whether the two ways give the **same result**, because the *timings* are noisy: on the shared 2-core machine used for these notes, the one-step version came out anywhere from "about equal" to "about 2–3× faster" for a 20,000-row payload, and for payloads of a few hundred rows the difference was not reliably measurable. Measure with your own payloads before you decide anything.

```python
import json
import timeit
from pydantic import BaseModel, TypeAdapter

class Row(BaseModel):
    id: int
    name: str
    price: float

adapter = TypeAdapter(list[Row])        # created once, reused
text = json.dumps([{"id": i, "name": f"item-{i}", "price": i * 0.5} for i in range(20000)])

print("same result:", adapter.validate_python(json.loads(text)) == adapter.validate_json(text))

# Uncomment to time them yourself (best of 5 removes most noise):
# print(min(timeit.repeat(lambda: adapter.validate_python(json.loads(text)), number=3, repeat=5)))
# print(min(timeit.repeat(lambda: adapter.validate_json(text),               number=3, repeat=5)))
```

```text
same result: True
```

The honest summary: `validate_json` always gives the same result, avoids building a big intermediate dict, and helps most on large payloads. Treat it as a good default for big bodies, not as a magic switch.

---

## 15. Where this appears in TaskDesk

Three v2 ideas are visible in `app/schemas.py`:

```python
from datetime import datetime
from pydantic import BaseModel, ConfigDict

class ORMModel(BaseModel):
    """Response models can be built straight from SQLAlchemy objects."""
    model_config = ConfigDict(from_attributes=True)

class ProjectRead(ORMModel):
    id: int
    name: str
    owner_id: int
    created_at: datetime

class Page[T](BaseModel):
    items: list[T]
    total: int
    limit: int
    offset: int

class ProjectRow:                       # stands in for the SQLAlchemy object
    id, name, owner_id = 1, "Website", 7
    created_at = datetime(2026, 10, 9, 8, 0)
    secret_internal_flag = True

page = Page[ProjectRead](items=[ProjectRead.model_validate(ProjectRow())], total=1, limit=20, offset=0)
print(page.model_dump())
```

```text
{'items': [{'id': 1, 'name': 'Website', 'owner_id': 7, 'created_at': datetime.datetime(2026, 10, 9, 8, 0)}], 'total': 1, 'limit': 20, 'offset': 0}
```

`from_attributes` (section 9) lets a route return database objects directly; the generic `Page[T]` (section 7) wraps any list endpoint; and the field list on `ProjectRead` acts as the filter that keeps internal attributes out of responses.

---

## ✅ Takeaways

- Pydantic v2 is a rewrite whose core is written in Rust. Old v1 names (`parse_obj`, `.dict()`, `@validator`, `class Config`, `orm_mode`, `__root__`) are deprecated; use the table in section 1.
- Behaviour changes to remember: `Optional[X]` with no default is **required**, numbers are not coerced to `str`, unions use smart mode, `BaseSettings` moved to `pydantic-settings`.
- A model class compiles its validator when it is defined: define models once, at module level. `Model.model_fields` and `Model.model_config` expose what Pydantic learned.
- `TypeAdapter(T)` validates, dumps and describes **any** type (`list[int]`, a list of models, a union). `RootModel[T]` is the named version for a list or dict payload.
- `@computed_field` adds a derived property to the dump and schema.
- `Annotated[T, AfterValidator | BeforeValidator | PlainValidator | WrapValidator]` makes reusable validated types.
- Generic models (`Page[T]`) produce a separate, correctly-validating class per type argument.
- Self-referencing models use string annotations; `model_rebuild()` resolves forward references that Pydantic cannot resolve itself.
- `from_attributes=True` builds models from objects (ORM rows, dataclasses) and copies only the declared fields.
- `model_copy` is shallow and does not validate `update=`; `model_construct` skips validation entirely: both are for trusted data only.
- `validate_call` validates function arguments (excellent for LLM tools). Use `model_validate_json` to parse and validate JSON in one pass.

---

## 🎯 Checkpoint 102

**Q1**

```python
# Q1
from pydantic import TypeAdapter

print(TypeAdapter(dict[str, int]).validate_python({"a": "1", "b": 2}))
```

**Q2**

```python
# Q2
from pydantic import RootModel

class Names(RootModel[list[str]]):
    pass

n = Names(["a", "b"])
print(n.model_dump(), len(n.root))
```

**Q3**

```python
# Q3
from pydantic import BaseModel, computed_field

class Rect(BaseModel):
    w: int
    h: int

    @computed_field
    @property
    def area(self) -> int:
        return self.w * self.h

print(Rect(w=2, h=3).model_dump())
```

**Q4**

```python
# Q4
from pydantic import BaseModel

class Box(BaseModel):
    items: list[int] = []

a = Box(items=[1])
b = a.model_copy()
b.items.append(2)
print(a.items)
```

**Q5**

```python
# Q5
from pydantic import BaseModel

class Item(BaseModel):
    qty: int

x = Item.model_construct(qty="oops")
y = Item(qty=1).model_copy(update={"qty": "oops"})
print(x.qty, y.qty)
```

**Q6 — explain in words:** Translate this v1 code to v2: `class User(BaseModel): ... class Config: orm_mode = True` and `u = User.from_orm(row); data = u.dict()`.

**Q7 — explain in words:** Why does `Page[Product](items=[...])` validate better than a plain `Page(items=[...])`, and what does FastAPI do with `Page[Product]`?

**Q8 — explain in words:** When would you choose an `Annotated[..., AfterValidator(...)]` type over `@field_validator`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{'a': 1, 'b': 2}
```

The string `"1"` is converted to `1`.

**Q2**

```text
['a', 'b'] 2
```

A `RootModel` dumps to the bare list; the data lives in `.root`.

**Q3**

```text
{'w': 2, 'h': 3, 'area': 6}
```

A computed field is included in the dump.

**Q4**

```text
[1, 2]
```

`model_copy()` is shallow: both models share the same list, so appending through `b` changes `a`. Use `model_copy(deep=True)` to avoid it.

**Q5**

```text
oops oops
```

Neither `model_construct` nor `update=` validates, so the invalid string is stored as it is.

**Q6**

```python
from pydantic import BaseModel, ConfigDict

class User(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    ...

u = User.model_validate(row)      # replaces from_orm(row)
data = u.model_dump()             # replaces .dict()
```

**Q7**

The parameter tells Pydantic what the items are, so it validates and converts each item as a `Product` and the error `loc` points inside it. Plain `Page` treats items as `Any`, so nothing is checked. FastAPI uses the parameterised class as a `response_model`, which documents the exact item schema in `/docs` and filters the response to it.

**Q8**

When the rule belongs to a *kind of value* used in many models (a normalised e-mail, an SAP flag, money), because the type carries the rule everywhere. Choose `@field_validator` when the rule is specific to one model or needs to look at other fields (`info.data`).

</details>

**Next: Lesson 103 — Serialization and deserialization. `model_dump` in depth, `exclude_unset`, aliases for output, custom serializers, JSON Schema for LLM tools.**

---

# Lesson 103 — Serialization and Deserialization

Lessons 100–102 were about data coming **in**: checking it and turning it into objects. This lesson is about data going **out**, and about the round trip between the two worlds.

Two words you will see constantly:

- **Deserialization** (also *parsing*): text or plain data → Python objects. `User.model_validate_json('{"id": 1}')`.
- **Serialization** (also *dumping*): Python objects → plain data or text. `user.model_dump_json()`.

Every API does both on every request: it deserializes the request body into models, and serializes the response models back into JSON. FastAPI calls the methods of this lesson for you, but you need to know how they behave, because that is where the bugs hide: a `datetime` that will not turn into JSON, a password that leaks into a response, a field name that changes case, a `Decimal` that arrives as a string.

---

## 1. The round trip at a glance

```text
     JSON text ──model_validate_json──►  MODEL  ──model_dump_json──► JSON text
                                           ▲  │
   dict (json.loads) ──model_validate──────┘  └──model_dump()──────► dict
                                                  model_dump(mode="json") ► dict of JSON-safe values
```

There are **two kinds of dict** you can dump to, and mixing them up is the number one serialization mistake. That is the next section.

---

## 2. Python mode vs JSON mode

```python
import json
from datetime import datetime, UTC
from decimal import Decimal
from enum import StrEnum
from uuid import UUID
from pydantic import BaseModel

class Status(StrEnum):
    open = "open"
    closed = "closed"

class Ticket(BaseModel):
    id: UUID
    status: Status
    opened_at: datetime
    cost: Decimal
    tags: set[str]

ticket = Ticket(
    id="12345678-1234-5678-1234-567812345678",
    status="open",
    opened_at=datetime(2026, 10, 9, 8, 30, tzinfo=UTC),
    cost="19.90",
    tags={"urgent"},
)

print(ticket.model_dump())
print(ticket.model_dump(mode="json"))
print(ticket.model_dump_json())

try:
    json.dumps(ticket.model_dump())
except TypeError as e:
    print("json.dumps failed:", e)
print(json.dumps(ticket.model_dump(mode="json")))
```

```text
{'id': UUID('12345678-1234-5678-1234-567812345678'), 'status': <Status.open: 'open'>, 'opened_at': datetime.datetime(2026, 10, 9, 8, 30, tzinfo=datetime.timezone.utc), 'cost': Decimal('19.90'), 'tags': {'urgent'}}
{'id': '12345678-1234-5678-1234-567812345678', 'status': 'open', 'opened_at': '2026-10-09T08:30:00Z', 'cost': '19.90', 'tags': ['urgent']}
{"id":"12345678-1234-5678-1234-567812345678","status":"open","opened_at":"2026-10-09T08:30:00Z","cost":"19.90","tags":["urgent"]}
json.dumps failed: Object of type UUID is not JSON serializable
{"id": "12345678-1234-5678-1234-567812345678", "status": "open", "opened_at": "2026-10-09T08:30:00Z", "cost": "19.90", "tags": ["urgent"]}
```

| Call | Returns | Values inside |
|------|---------|---------------|
| `model_dump()` | `dict` | **Python objects** kept as they are: `UUID`, `datetime`, `Decimal`, `set`, enum members |
| `model_dump(mode="json")` | `dict` | only JSON-compatible values: `str`, `int`, `float`, `bool`, `None`, `list`, `dict` |
| `model_dump_json()` | `str` | JSON text, ready to send |

So:

- Want to **keep working in Python** (pass to another function, save to a database layer)? `model_dump()`.
- Want to **send it over the wire or store it as JSON**? `model_dump_json()`.
- Need a JSON-safe **dict** (for example to hand to `json.dumps` with your own options, or to a library that wants dicts)? `model_dump(mode="json")`.
- `json.dumps(model.model_dump())` fails as soon as there is a `datetime` or `Decimal`. That is why the line above raised `TypeError`.

Look at what JSON mode decided: the `datetime` became ISO-8601 text with `Z` for UTC; the `Decimal` became the **string** `"19.90"` (so no precision is lost in transit); the `UUID` became its text form; the `set` became a list.

You can also pretty-print: `model_dump_json(indent=2)`.

---

## 3. Choosing what comes out

Not every dump should contain everything. Five filters cover almost every case:

```python
from pydantic import BaseModel

class Profile(BaseModel):
    username: str
    email: str | None = None
    bio: str | None = None
    followers: int = 0
    is_admin: bool = False

p = Profile(username="asha", email="asha@example.com", followers=12)

print("all           ", p.model_dump())
print("exclude_unset ", p.model_dump(exclude_unset=True))
print("exclude_none  ", p.model_dump(exclude_none=True))
print("exclude_defaults", p.model_dump(exclude_defaults=True))
print("include       ", p.model_dump(include={"username", "followers"}))
print("exclude       ", p.model_dump(exclude={"is_admin", "bio"}))
```

```text
all            {'username': 'asha', 'email': 'asha@example.com', 'bio': None, 'followers': 12, 'is_admin': False}
exclude_unset  {'username': 'asha', 'email': 'asha@example.com', 'followers': 12}
exclude_none   {'username': 'asha', 'email': 'asha@example.com', 'followers': 12, 'is_admin': False}
exclude_defaults {'username': 'asha', 'email': 'asha@example.com', 'followers': 12}
include        {'username': 'asha', 'followers': 12}
exclude        {'username': 'asha', 'email': 'asha@example.com', 'followers': 12}
```

| Option | Leaves out… | Typical use |
|--------|-------------|-------------|
| `exclude_unset=True` | fields the caller never provided | **`PATCH`** updates (Lesson 107) |
| `exclude_none=True` | fields whose value is `None` | compact responses |
| `exclude_defaults=True` | fields equal to their default | storing only what differs |
| `include={...}` | everything not listed | ad-hoc projections |
| `exclude={...}` | the listed fields | removing sensitive ones |

Look carefully at `exclude_unset` vs `exclude_defaults`: `email` and `followers` were provided, so `exclude_unset` keeps them; `exclude_defaults` keeps `email` (default `None`, value differs) and `followers` (default `0`, value `12`).

### 3.1 Nested models

`include` and `exclude` accept nested dictionaries to reach inside child models and lists:

```python
from pydantic import BaseModel

class Address(BaseModel):
    city: str
    postcode: str

class Customer(BaseModel):
    name: str
    address: Address
    orders: list[dict[str, int]]

c = Customer(name="Asha", address={"city": "Madurai", "postcode": "625001"}, orders=[{"id": 1, "total": 50}, {"id": 2, "total": 70}])

print(c.model_dump(exclude={"address": {"postcode"}}))
print(c.model_dump(exclude={"orders": {0: {"total"}}}))
print(c.model_dump(include={"name": True, "address": {"city"}}))
```

```text
{'name': 'Asha', 'address': {'city': 'Madurai'}, 'orders': [{'id': 1, 'total': 50}, {'id': 2, 'total': 70}]}
{'name': 'Asha', 'address': {'city': 'Madurai', 'postcode': '625001'}, 'orders': [{'id': 1}, {'id': 2, 'total': 70}]}
{'name': 'Asha', 'address': {'city': 'Madurai'}}
```

### 3.2 A field that is never serialized

For a value that must **never** appear in any dump (an internal flag, a hashed password), mark the field itself:

```python
from pydantic import BaseModel, Field

class Account(BaseModel):
    email: str
    password_hash: str = Field(exclude=True)

acc = Account(email="a@b.co", password_hash="$argon2id$...")
print(acc.model_dump())
print(acc.model_dump_json())
print(acc.password_hash[:9])
```

```text
{'email': 'a@b.co'}
{"email":"a@b.co"}
$argon2id
```

The attribute is still there in Python, but no dump will ever include it. Remember that in a FastAPI app the better protection is a separate **response model** that simply does not declare the field (Lesson 107). `exclude=True` is a second line of defence.

---

## 4. Aliases: different names in and out

Lesson 101 introduced `alias` for reading data. There are three related settings, and the difference matters:

| Setting | Used when | Example |
|---------|-----------|---------|
| `alias` | **both** reading and writing (when `by_alias=True`) | `Field(alias="MATNR")` |
| `validation_alias` | only **reading** | accept `"MATNR"` (or others) as input |
| `serialization_alias` | only **writing** (when `by_alias=True`) | output `"materialNumber"` |

```python
from pydantic import AliasChoices, BaseModel, ConfigDict, Field

class Material(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    material_number: str = Field(
        validation_alias=AliasChoices("MATNR", "matnr", "material"),   # any of these on input
        serialization_alias="materialNumber",                           # this one on output
    )
    description: str = Field(alias="MAKTX")

m = Material(MATNR="4711", MAKTX="Hex bolt")
print(m)
print(Material(material="4712", MAKTX="Nut").material_number)

print(m.model_dump())                    # Python names by default
print(m.model_dump(by_alias=True))       # serialization aliases (alias where there is no serialization_alias)
```

```text
material_number='4711' description='Hex bolt'
4712
{'material_number': '4711', 'description': 'Hex bolt'}
{'materialNumber': '4711', 'MAKTX': 'Hex bolt'}
```

Important: **`model_dump()` uses the Python field names by default.** You must pass `by_alias=True` to get the aliases. (FastAPI defaults to `by_alias=True` when it serializes a response, which surprises people. Lesson 107 covers it.)

### 4.1 camelCase for JavaScript front ends

JavaScript clients expect `camelCase`; Python uses `snake_case`. Write the models in Python style and let an **alias generator** translate:

```python
from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

class CamelModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

class Task(CamelModel):
    task_id: int
    due_date: str
    is_done: bool = False

t = Task.model_validate({"taskId": 7, "dueDate": "2026-12-31"})
print(t)
print(t.model_dump(by_alias=True))
print(Task(task_id=8, due_date="2027-01-01").is_done)
```

```text
task_id=7 due_date='2026-12-31' is_done=False
{'taskId': 7, 'dueDate': '2026-12-31', 'isDone': False}
False
```

One base class (`CamelModel`) gives every model in the project camelCase on the wire and snake_case in Python.

---

## 5. Custom serialization

Sometimes the default JSON is not what the consumer wants: money must have two decimals, a timestamp must be a Unix number, a set must be sorted so the output is stable. Three tools, from smallest to largest.

### 5.1 `@field_serializer`

```python
from datetime import datetime, UTC
from decimal import Decimal
from pydantic import BaseModel, field_serializer

class Invoice(BaseModel):
    number: str
    amount: Decimal
    issued: datetime
    tags: set[str]

    @field_serializer("amount")
    def money(self, value: Decimal) -> str:
        return f"{value:.2f}"

    @field_serializer("issued")
    def epoch(self, value: datetime) -> int:
        return int(value.timestamp())

    @field_serializer("tags")
    def stable_order(self, value: set[str]) -> list[str]:
        return sorted(value)

inv = Invoice(number="INV-1", amount="1250.5", issued=datetime(2026, 10, 9, tzinfo=UTC), tags={"b", "a"})
print(inv.model_dump_json())
print(inv.model_dump())
```

```text
{"number":"INV-1","amount":"1250.50","issued":1791504000,"tags":["a","b"]}
{'number': 'INV-1', 'amount': '1250.50', 'issued': 1791504000, 'tags': ['a', 'b']}
```

The serializer ran in both Python and JSON mode. You can limit it with `when_used="json"` (only for JSON output), `"json-unless-none"`, or `"unless-none"`. For example, `@field_serializer("issued", when_used="json")` would keep a real `datetime` for Python dumps and use the custom form only when producing JSON.

### 5.2 `PlainSerializer` in `Annotated` (reusable)

Like validators in Lesson 102, a serializer can live in the **type**:

```python
from decimal import Decimal
from typing import Annotated
from pydantic import BaseModel, PlainSerializer

Money = Annotated[Decimal, PlainSerializer(lambda d: f"{d:.2f}", return_type=str, when_used="json")]

class Line(BaseModel):
    price: Money
    tax: Money

line = Line(price="10", tax="1.8")
print(line.model_dump())
print(line.model_dump_json())
```

```text
{'price': Decimal('10'), 'tax': Decimal('1.8')}
{"price":"10.00","tax":"1.80"}
```

`Money` is now one name you can use in every model. In Python mode the values stay `Decimal`; in JSON mode they become `"10.00"` and `"1.80"` (`when_used="json"`).

### 5.3 `@model_serializer`: reshape the whole object

When the output shape differs from the field layout, take over the whole model:

```python
from pydantic import BaseModel, model_serializer

class Money(BaseModel):
    amount: int            # in cents
    currency: str

    @model_serializer
    def as_text(self) -> str:
        return f"{self.amount / 100:.2f} {self.currency}"

class Order(BaseModel):
    id: int
    total: Money

order = Order(id=1, total=Money(amount=12345, currency="EUR"))
print(order.model_dump())
print(order.model_dump_json())
```

```text
{'id': 1, 'total': '123.45 EUR'}
{"id":1,"total":"123.45 EUR"}
```

---

## 6. Secrets never serialize their value

Remember `SecretStr` from Lesson 101? Here is how it behaves on output:

```python
from pydantic import BaseModel, SecretStr

class Login(BaseModel):
    user: str
    password: SecretStr

login = Login(user="asha", password="hunter2-hunter2")
print(login)
print(login.model_dump())
print(login.model_dump(mode="json"))
print(login.model_dump_json())
print(login.password.get_secret_value())
```

```text
user='asha' password=SecretStr('**********')
{'user': 'asha', 'password': SecretStr('**********')}
{'user': 'asha', 'password': '**********'}
{"user":"asha","password":"**********"}
hunter2-hunter2
```

- In **JSON output** the value is replaced by `**********`. A response model with a `SecretStr` cannot leak the secret, which is the point.
- In **Python mode** the dump still contains the `SecretStr` object (so you can pass it along), which is *safe to print* but needs `.get_secret_value()` to read.
- This also means a round trip loses the secret: `Login.model_validate_json(login.model_dump_json())` would read `"**********"` back as the password. Never serialize a model with secrets and expect to reload it.

---

## 7. Deserializing JSON, and its errors

`model_validate_json` handles two kinds of failure: invalid **JSON syntax**, and valid JSON with invalid **content**. They are reported with different error types:

```python
from pydantic import BaseModel, ValidationError

class Item(BaseModel):
    name: str
    qty: int

def attempt(text: str):
    try:
        print("OK  ", Item.model_validate_json(text))
    except ValidationError as e:
        err = e.errors(include_url=False)[0]
        print("FAIL", err["type"], "|", err["loc"], "|", err["msg"])

attempt('{"name": "Pen", "qty": 3}')
attempt('{"name": "Pen", "qty": "3"}')
attempt('{"name": "Pen", "qty": }')
attempt('{"name": "Pen"')
attempt('["not", "an", "object"]')
attempt('{"name": "Pen", "qty": 3, "qty": 4}')
```

```text
OK   name='Pen' qty=3
OK   name='Pen' qty=3
FAIL json_invalid | () | Invalid JSON: expected value at line 1 column 24
FAIL json_invalid | () | Invalid JSON: EOF while parsing an object at line 1 column 14
FAIL model_type | () | Input should be an object
OK   name='Pen' qty=4
```

Points worth noticing:

- Broken JSON gives `json_invalid`. In a web API that is a **400/422** for the client, never a 500 for you.
- A JSON **array** where an object was expected is `model_type`.
- Duplicate keys do not error: the last one wins (`qty` is 4), which is standard JSON-parser behaviour. Be aware if you validate signed payloads.

### 7.1 Streaming JSON from an LLM: partial validation

When an LLM streams a structured answer token by token, you may want to validate the **unfinished** JSON so far and show progress. Pydantic can accept incomplete input (an experimental but useful feature):

```python
from pydantic import BaseModel, TypeAdapter

class Answer(BaseModel):
    title: str
    steps: list[str]
    confidence: float | None = None

adapter = TypeAdapter(Answer)
stream = '{"title": "Reset the router", "steps": ["Unplug it", "Wait 30 seconds", "Plug it in'

partial = adapter.validate_json(stream, experimental_allow_partial=True)
print(partial)
```

```text
title='Reset the router' steps=['Unplug it', 'Wait 30 seconds'] confidence=None
```

The text stops in the middle of the last step; Pydantic returned what it could, and dropped the unfinished string. It is a handy tool for showing live progress in a UI. Because the feature is marked *experimental*, check the Pydantic documentation for its current limits before building on it.

---

## 8. JSON Schema: your model describes itself

Every model can produce a **JSON Schema**: a standard description of what valid data looks like. It has two big consumers:

1. **OpenAPI** (the `/docs` page of FastAPI) is built from these schemas.
2. **LLM tool definitions**: "here is a function, and here is the JSON Schema of its arguments".

```python
import json
from typing import Annotated, Literal
from pydantic import BaseModel, Field

class Address(BaseModel):
    city: str
    postcode: str

class CreateTicket(BaseModel):
    """Open a support ticket."""
    title: Annotated[str, Field(min_length=5, max_length=80, description="Short summary")]
    severity: Literal["low", "medium", "high"] = "medium"
    contact: Address
    labels: list[str] = Field(default_factory=list, max_length=5)

print(json.dumps(CreateTicket.model_json_schema(), indent=2))
```

```text
{
  "$defs": {
    "Address": {
      "properties": {
        "city": {
          "title": "City",
          "type": "string"
        },
        "postcode": {
          "title": "Postcode",
          "type": "string"
        }
      },
      "required": [
        "city",
        "postcode"
      ],
      "title": "Address",
      "type": "object"
    }
  },
  "description": "Open a support ticket.",
  "properties": {
    "title": {
      "description": "Short summary",
      "maxLength": 80,
      "minLength": 5,
      "title": "Title",
      "type": "string"
    },
    "severity": {
      "default": "medium",
      "enum": [
        "low",
        "medium",
        "high"
      ],
      "title": "Severity",
      "type": "string"
    },
    "contact": {
      "$ref": "#/$defs/Address"
    },
    "labels": {
      "items": {
        "type": "string"
      },
      "maxItems": 5,
      "title": "Labels",
      "type": "array"
    }
  },
  "required": [
    "title",
    "contact"
  ],
  "title": "CreateTicket",
  "type": "object"
}
```

Read the result against the class:

- `required` lists only fields without a default.
- Constraints you wrote (`minLength`, `maxLength`, `maxItems`) appear as schema keywords; `Literal` becomes `enum`.
- The class docstring became the `description`.
- The nested `Address` model lives under `$defs` and is referenced with `$ref`.

You can enrich the schema with `examples`, `title`, and `json_schema_extra`:

```python
from pydantic import BaseModel, ConfigDict, Field

class Login(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={"examples": [{"email": "asha@example.com", "password": "correct-horse"}]}
    )
    email: str = Field(description="The account e-mail", examples=["asha@example.com"])
    password: str = Field(description="At least 8 characters", min_length=8)

schema = Login.model_json_schema()
print(schema["examples"])
print(schema["properties"]["email"]["examples"])
```

```text
[{'email': 'asha@example.com', 'password': 'correct-horse'}]
['asha@example.com']
```

FastAPI shows these examples in `/docs`, so write them: an API with good examples is much easier for a front-end colleague to use.

### 8.1 Input schema vs output schema

A model may accept different data than it produces (aliases, computed fields, serializers). `model_json_schema(mode="validation")` describes what the model **accepts**; `mode="serialization"` describes what it **emits**. FastAPI keeps both straight automatically: request bodies use the first, responses the second.

---

## 9. Putting it together: a tool schema and a self-correcting LLM loop

Here is a pattern worth knowing for your agentic work. A tool is defined by a Pydantic model; its schema goes to the LLM; the LLM's reply is validated; if validation fails, the **error is sent back** so the model can fix its own mistake. The "LLM" below is a deterministic stand-in so the example can run anywhere.

```python
import json
from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class SearchOrders(BaseModel):
    """Find sales orders for a customer."""
    customer_id: str = Field(pattern=r"^\d{6}$", description="6-digit SAP customer number")
    status: Literal["open", "closed"] = "open"
    max_results: int = Field(default=10, ge=1, le=50)

tool_definition = {
    "name": "search_orders",
    "description": SearchOrders.__doc__,
    "input_schema": SearchOrders.model_json_schema(),
}
print(list(tool_definition["input_schema"]["properties"]))

replies = iter([
    '{"customer_id": "ACME", "max_results": 500}',                       # the model's first attempt: wrong
    '{"customer_id": "100234", "status": "open", "max_results": 20}',    # after seeing the errors: right
])

def fake_llm(feedback: str | None) -> str:
    return next(replies)

feedback = None
for attempt in range(1, 4):
    raw = fake_llm(feedback)
    try:
        call = SearchOrders.model_validate_json(raw)
        print(f"attempt {attempt}: accepted ->", call)
        break
    except ValidationError as e:
        feedback = json.dumps(
            [{"field": ".".join(map(str, err["loc"])), "problem": err["msg"]} for err in e.errors(include_url=False)]
        )
        print(f"attempt {attempt}: rejected ->", feedback)
```

```text
['customer_id', 'status', 'max_results']
attempt 1: rejected -> [{"field": "customer_id", "problem": "String should match pattern '^\\d{6}$'"}, {"field": "max_results", "problem": "Input should be less than or equal to 50"}]
attempt 2: accepted -> customer_id='100234' status='open' max_results=20
```

The `feedback` string is exactly what you would append to the conversation as the tool result. The structured error (`field` + `problem`) is far more useful to a model than a stack trace. Different LLM providers want the schema wrapped slightly differently (some want `$defs` inlined or `title` fields removed), so check your provider's tool-calling documentation; the Pydantic part stays the same.

---

## 10. Dumping lists of models, and `TypeAdapter` for output

A list of models has no `model_dump` of its own. Use `TypeAdapter` (Lesson 102), or a comprehension:

```python
from pydantic import BaseModel, TypeAdapter

class Row(BaseModel):
    id: int
    name: str

rows = [Row(id=1, name="a"), Row(id=2, name="b")]

print([r.model_dump() for r in rows])
adapter = TypeAdapter(list[Row])
print(adapter.dump_python(rows))
print(adapter.dump_json(rows))
print(adapter.dump_json(rows).decode())
```

```text
[{'id': 1, 'name': 'a'}, {'id': 2, 'name': 'b'}]
[{'id': 1, 'name': 'a'}, {'id': 2, 'name': 'b'}]
b'[{"id":1,"name":"a"},{"id":2,"name":"b"}]'
[{"id":1,"name":"a"},{"id":2,"name":"b"}]
```

Note `dump_json` returns **bytes**, while `model_dump_json` returns `str`. Bytes are what a web server wants to write to the socket, and what FastAPI uses internally.

---

## 11. Subclasses and `serialize_as_any`

A subtle trap, relevant to inheritance: when a field is typed as a base class, Pydantic serializes using the **declared type's** fields, not the actual instance's:

```python
from pydantic import BaseModel

class Animal(BaseModel):
    name: str

class Dog(Animal):
    tricks: list[str]

class Shelter(BaseModel):
    resident: Animal

shelter = Shelter(resident=Dog(name="Rex", tricks=["sit"]))
print(shelter.model_dump())
print(shelter.model_dump(serialize_as_any=True))
print(type(shelter.resident).__name__)
```

```text
{'resident': {'name': 'Rex'}}
{'resident': {'name': 'Rex', 'tricks': ['sit']}}
Dog
```

The `tricks` field vanished from the default dump, because the field is declared as `Animal`. This is a **feature** (it stops subclass fields from leaking out of an API that promised only the base shape) but it is surprising the first time. `serialize_as_any=True` serializes the real object instead. If you actually want different shapes, a discriminated union (Lesson 101) is the cleaner design.

---

## 12. Where this appears in TaskDesk

Everything TaskDesk sends back is a serialized `*Read` model. Here is what `TaskRead` looks like on the wire, and why the response never contains a password hash:

```python
from datetime import UTC, date, datetime
from enum import StrEnum
from pydantic import BaseModel, ConfigDict

class TaskStatus(StrEnum):
    todo = "todo"
    done = "done"

class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    status: TaskStatus
    due_date: date | None
    created_at: datetime
    completed_at: datetime | None

class TaskRow:                                            # what the database layer returns
    id, title, status = 7, "Write the report", TaskStatus.todo
    due_date = date(2026, 12, 31)
    created_at = datetime(2026, 10, 9, 8, 30, tzinfo=UTC)
    completed_at = None
    internal_notes = "never shown"

task = TaskRead.model_validate(TaskRow())
print(task.model_dump_json(indent=2))
```

```text
{
  "id": 7,
  "title": "Write the report",
  "status": "todo",
  "due_date": "2026-12-31",
  "created_at": "2026-10-09T08:30:00Z",
  "completed_at": null
}
```

`status` is a plain string, dates are ISO-8601 (`Z` for UTC), `None` becomes `null`, and `internal_notes` was dropped because `TaskRead` never declared it.

---

## ✅ Takeaways

- **Deserialize** with `model_validate` (dict) / `model_validate_json` (text). **Serialize** with `model_dump` (Python values), `model_dump(mode="json")` (JSON-safe dict), `model_dump_json` (text).
- `json.dumps(model.model_dump())` breaks on `datetime`/`Decimal`/`UUID`; use JSON mode instead. JSON mode writes `Decimal` and `UUID` as strings, `datetime` as ISO-8601, `set` as list.
- Filter output with `exclude_unset` (PATCH), `exclude_none`, `exclude_defaults`, `include`, `exclude` (nested dicts allowed), or `Field(exclude=True)` for fields that must never leave the model.
- `alias` works both ways, `validation_alias` for input only (`AliasChoices` for several), `serialization_alias` for output only. Dumps use Python names unless `by_alias=True`. `alias_generator=to_camel` gives camelCase APIs.
- Custom output: `@field_serializer` (one field), `PlainSerializer` in `Annotated` (reusable type), `@model_serializer` (whole object). `when_used="json"` limits it to JSON output.
- `SecretStr` never writes its value in JSON; a model with secrets cannot round-trip.
- `model_validate_json` separates syntax errors (`json_invalid`) from content errors; duplicate keys: last wins; `experimental_allow_partial` validates unfinished streamed JSON.
- `model_json_schema()` describes the model for OpenAPI and for LLM tools; `mode="validation"` vs `"serialization"` describe input vs output. A validate-and-feed-the-errors-back loop lets an LLM correct itself.
- Use `TypeAdapter(list[Model])` to dump lists; `dump_json` returns bytes. A field typed as a base class serializes only the base's fields unless `serialize_as_any=True`.

---

## 🎯 Checkpoint 103

**Q1**

```python
# Q1
from datetime import date
from pydantic import BaseModel

class E(BaseModel):
    when: date

e = E(when="2026-10-09")
print(e.model_dump())
print(e.model_dump(mode="json"))
```

**Q2**

```python
# Q2
from pydantic import BaseModel

class U(BaseModel):
    name: str
    email: str | None = None
    age: int = 0

u = U(name="Asha", age=0)
print(u.model_dump(exclude_unset=True))
print(u.model_dump(exclude_defaults=True))
print(u.model_dump(exclude_none=True))
```

**Q3**

```python
# Q3
from pydantic import BaseModel, Field

class P(BaseModel):
    login: str = Field(validation_alias="user", serialization_alias="userName")

p = P(user="asha")
print(p.model_dump())
print(p.model_dump(by_alias=True))
```

**Q4**

```python
# Q4
from pydantic import BaseModel

class Item(BaseModel):
    qty: int

for text in ('{"qty": 2}', '{"qty": "x"}', '{"qty": '):
    try:
        print(Item.model_validate_json(text).qty)
    except Exception as e:
        print(e.errors(include_url=False)[0]["type"])
```

**Q5 — explain in words:** Why does `json.dumps(order.model_dump())` fail for a model with a `datetime` field, and what are two correct alternatives?

**Q6 — explain in words:** A `PATCH` request body is `{"priority": null}`. How do you tell it apart from a body that just omits `priority`, and why does that matter?

**Q7 — explain in words:** What is the difference between `alias`, `validation_alias` and `serialization_alias`? Why does `model_dump()` still show the Python names?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{'when': datetime.date(2026, 10, 9)}
{'when': '2026-10-09'}
```

Python mode keeps the `date` object; JSON mode converts it to ISO text.

**Q2**

```text
{'name': 'Asha', 'age': 0}
{'name': 'Asha'}
{'name': 'Asha', 'age': 0}
```

`exclude_unset` drops only `email` (never provided). `exclude_defaults` drops `email` (still `None`) and `age` (still the default `0`), even though `age` was provided. `exclude_none` drops only `email`.

**Q3**

```text
{'login': 'asha'}
{'userName': 'asha'}
```

`user` is accepted on input only; `model_dump()` uses the Python name unless `by_alias=True`, which then uses the `serialization_alias`.

**Q4**

```text
2
int_parsing
json_invalid
```

Valid input gives `2`; wrong content gives `int_parsing`; broken JSON syntax gives `json_invalid`.

**Q5**

`model_dump()` in Python mode keeps the `datetime` object, which `json.dumps` cannot encode. Use `order.model_dump_json()` for text, or `order.model_dump(mode="json")` for a JSON-safe dict (then `json.dumps` it).

**Q6**

With `exclude_unset=True` (or by inspecting `model_fields_set`): `{"priority": null}` has `priority` in the set (the client *wants it cleared*), while a body without the key leaves it out (the client *did not mention it*). If both produce `None`, the server cannot tell "clear this value" from "leave it alone", and it either wipes data by accident or can never clear a field.

**Q7**

`alias` applies both on input and on output (with `by_alias=True`); `validation_alias` only on input (and can list several names with `AliasChoices`); `serialization_alias` only on output. `model_dump()` defaults to `by_alias=False`, so it reports the Python field names unless you ask for the aliases.

</details>

**Next: Lesson 104 — Settings and configuration. Reading configuration from environment variables and `.env` files with `pydantic-settings`, failing fast, and keeping secrets out of the code.**

---

# Lesson 104 — Settings and Configuration

Every real application needs values that are **not part of the code**: the address of the database, a secret signing key, the number of minutes a login stays valid, the URL of an SAP system, a flag that turns debug logging on. These values change between your laptop, the test server and production, and some of them (passwords, keys) must never be written into the source code or committed to Git.

This lesson shows the standard way to handle them in Python: read them from the **environment**, validate them with Pydantic, and make the application refuse to start if they are wrong.

---

## 1. The problem with hard-coded and scattered configuration

You have probably written something like this:

```python
# config.py (the bad version)
DATABASE_URL = "postgresql://admin:SuperSecret@prod-db/app"
DEBUG = True
TOKEN_MINUTES = 30
```

Four things are wrong:

1. **The password is in the source code**, and therefore in Git history forever.
2. To run on another machine you must **edit the code**, and you will forget to edit it back.
3. Nothing checks the values. `TOKEN_MINUTES = "30"` (a string) will break something far away.
4. Every module that needs a setting imports the file, so a mistake affects the whole program invisibly.

The widely used rule, from the "Twelve-Factor App" methodology, is: **store configuration in environment variables**. The same code runs everywhere; only the environment differs.

---

## 2. Environment variables, and why raw `os.environ` is not enough

An **environment variable** is a named piece of text that the operating system gives to every program it starts. Python reads them through `os.environ` (Phase 3):

```python
import os

os.environ["APP_PORT"] = "8000"            # normally set OUTSIDE the program; set here for the demo
os.environ["APP_DEBUG"] = "true"

port = os.environ.get("APP_PORT", "8080")
debug = os.environ.get("APP_DEBUG", "false")

print(port, type(port))
print(debug, type(debug))
print(debug == True, bool("false"))
print(os.environ.get("APP_MISSING"))
```

```text
8000 <class 'str'>
true <class 'str'>
False True
None
```

Look at the traps:

- **Everything is a string.** `"8000"` is not `8000`, and `"true"` is not `True`. Worse, `bool("false")` is `True`, because any non-empty string is truthy.
- A missing variable is silently `None` (or the default). The program starts, and crashes later, deep inside a request, when someone finally uses the value.
- Names are scattered as strings across the code; a typo (`"APP_PROT"`) is not an error.

You want one class that lists **every setting once, with its type**, converts the text, and checks it when the application starts. That is exactly what `pydantic-settings` does.

---

## 3. `BaseSettings`: a model that reads the environment

Since Pydantic v2, settings live in a **separate package**:

```bat
pip install pydantic-settings
```

A settings class looks like a model (Lesson 100), but it fills its fields from the environment:

```python
import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Demo"
    port: int = 8080
    debug: bool = False
    token_minutes: int = 30

os.environ["PORT"] = "8000"
os.environ["DEBUG"] = "true"

settings = Settings()
print(settings)
print(type(settings.port), type(settings.debug))
```

```text
app_name='Demo' port=8000 debug=True token_minutes=30
<class 'int'> <class 'bool'>
```

The field `port` was filled from the variable `PORT`, `debug` from `DEBUG`; both were converted to the right types. `app_name` and `token_minutes` had no variable, so they kept their defaults. Three rules govern the matching:

| Rule | Detail |
|------|--------|
| Field name → variable name | the field `token_minutes` reads `TOKEN_MINUTES` |
| **Case-insensitive** | `token_minutes`, `TOKEN_MINUTES` and `Token_Minutes` all match |
| Type conversion | the same lax rules as models: `"8000"` → `8000`, `"true"`, `"1"`, `"yes"`, `"on"` → `True` |

(On Windows, environment variable names are case-insensitive anyway; on Linux and macOS they are case-sensitive, which is why Pydantic's case-insensitivity is helpful.)

### 3.1 Bad configuration stops the program

```python
import os
from pydantic import ValidationError
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    port: int = 8080
    debug: bool = False

os.environ["PORT"] = "eighty"
os.environ["DEBUG"] = "maybe"

try:
    Settings()
except ValidationError as e:
    for err in e.errors(include_url=False):
        print(err["loc"], "|", err["type"], "|", err["input"])
```

```text
('port',) | int_parsing | eighty
('debug',) | bool_parsing | maybe
```

This is a *feature*. If the configuration is wrong, the application should fail **at startup**, with a message naming the variable, rather than limp along and fail at 3 a.m. This principle is called **fail fast**.

---

## 4. Required settings, and where values come from

A field with **no default** is required. If nothing provides it, the program does not start:

```python
import os
from pydantic import ValidationError
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str          # required: no default
    debug: bool = False

os.environ.pop("DATABASE_URL", None)

try:
    Settings()
except ValidationError as e:
    err = e.errors(include_url=False)[0]
    print(err["loc"], err["type"], err["msg"])

os.environ["DATABASE_URL"] = "sqlite:///./app.db"
print(Settings().database_url)
```

```text
('database_url',) missing Field required
sqlite:///./app.db
```

Settings can come from several **sources**. When two sources provide the same setting, the higher one in this table wins:

| Priority | Source |
|:--------:|--------|
| 1 (highest) | arguments passed to the constructor: `Settings(debug=True)` |
| 2 | **environment variables** |
| 3 | a **`.env` file** (section 7) |
| 4 | files in a **secrets directory** (section 8) |
| 5 (lowest) | the **defaults** in the class |

Take a moment and predict it: what does each of these three `print` lines show?

```python
import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    mode: str = "default"

print("defaults only        :", Settings().mode)

os.environ["MODE"] = "from-environment"
print("environment variable :", Settings().mode)

print("constructor argument :", Settings(mode="from-constructor").mode)
```

```text
defaults only        : default
environment variable : from-environment
constructor argument : from-constructor
```

Constructor arguments beat the environment, which beats the class defaults. This is exactly why tests are easy to write: build `Settings(...)` with the values you want, and nothing in the machine's environment can interfere (as long as the constructor argument covers that field).

---

## 5. Prefixes, and variable names that don't match the field

If every application on a server reads a variable called `PORT`, they clash. Give your settings a **prefix** with `model_config` (Lesson 101):

```python
import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="TASKDESK_")

    port: int = 8080
    debug: bool = False

os.environ["PORT"] = "1111"                    # someone else's variable: ignored
os.environ["TASKDESK_PORT"] = "9000"
os.environ["TASKDESK_DEBUG"] = "yes"

print(Settings())
```

```text
port=9000 debug=True
```

Sometimes you must accept a name you do not control, such as `DATABASE_URL`, which hosting platforms set for you. Use `validation_alias` (Lesson 103) to choose the exact variable name. `AliasChoices` accepts several:

```python
import os
from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="TASKDESK_")

    database_url: str = Field(
        default="sqlite:///./dev.db",
        validation_alias=AliasChoices("DATABASE_URL", "TASKDESK_DATABASE_URL"),
    )

os.environ["DATABASE_URL"] = "postgresql://platform-provided"
print(Settings().database_url)

os.environ.pop("DATABASE_URL")
os.environ["TASKDESK_DATABASE_URL"] = "postgresql://ours"
print(Settings().database_url)
```

```text
postgresql://platform-provided
postgresql://ours
```

Note that when you set a `validation_alias`, the `env_prefix` is **not** added to it automatically; list the full names you want.

---

## 6. Lists, dictionaries and nested settings

An environment variable is text, so a list must be written in a text form. By default `pydantic-settings` expects **JSON** for complex types:

```python
import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    cors_origins: list[str] = []
    limits: dict[str, int] = {}

os.environ["CORS_ORIGINS"] = '["https://app.example.com", "https://admin.example.com"]'
os.environ["LIMITS"] = '{"login": 5, "export": 2}'

s = Settings()
print(s.cors_origins)
print(s.limits)
```

```text
['https://app.example.com', 'https://admin.example.com']
{'login': 5, 'export': 2}
```

Writing JSON inside a variable is awkward (and, in CMD, quoting is painful; see section 12). If you prefer a comma-separated list, tell `pydantic-settings` not to decode it as JSON with `NoDecode` and split it yourself:

```python
import os
from typing import Annotated
from pydantic import field_validator
from pydantic_settings import BaseSettings, NoDecode

class Settings(BaseSettings):
    cors_origins: Annotated[list[str], NoDecode] = []

    @field_validator("cors_origins", mode="before")
    @classmethod
    def split_commas(cls, value):
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value

os.environ["CORS_ORIGINS"] = "https://app.example.com, https://admin.example.com"
print(Settings().cors_origins)
```

```text
['https://app.example.com', 'https://admin.example.com']
```

This uses a `mode="before"` field validator (Lesson 101) to reshape the raw text before Pydantic checks it.

### 6.1 Nested settings with a delimiter

For grouped settings, nest a model and choose a delimiter, usually `__` (two underscores), that separates the levels in the variable name:

```python
import os
from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict

class DatabaseSettings(BaseModel):
    host: str = "localhost"
    port: int = 5432
    name: str = "taskdesk"

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_nested_delimiter="__", env_prefix="APP_")
    db: DatabaseSettings = DatabaseSettings()

os.environ["APP_DB__HOST"] = "db.internal"
os.environ["APP_DB__PORT"] = "6543"

s = Settings()
print(s.db)
print(s.db.host, s.db.port, s.db.name)
```

```text
host='db.internal' port=6543 name='taskdesk'
db.internal 6543 taskdesk
```

`APP_DB__HOST` means "inside `APP_`, the field `db`, its field `host`". The unset `name` keeps its default. Nested settings keep related values together, but plain flat settings are simpler. Use nesting only when the groups are real.

---

## 7. `.env` files

Typing twenty `set` commands before every run is unbearable. A **`.env` file** is a plain text file of `NAME=value` lines that `pydantic-settings` reads for you during development.

```text
# .env  (this file is NOT committed to Git)
TASKDESK_DEBUG=true
TASKDESK_DATABASE_URL=sqlite+aiosqlite:///./dev.db
TASKDESK_SECRET_KEY=dev-only-secret-change-me
```

Tell the class where to look:

```python
import os
import tempfile
from pathlib import Path
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

tmp = Path(tempfile.mkdtemp())
(tmp / ".env").write_text(
    "# comments are allowed\n"
    "TASKDESK_DEBUG=true\n"
    "TASKDESK_DATABASE_URL=sqlite+aiosqlite:///./dev.db\n"
    'TASKDESK_SECRET_KEY="quoted values are fine"\n',
    encoding="utf-8",
)

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="TASKDESK_", env_file=tmp / ".env", env_file_encoding="utf-8")

    debug: bool = False
    database_url: str = "sqlite+aiosqlite:///./other.db"
    secret_key: SecretStr = SecretStr("unset")

print(Settings())

os.environ["TASKDESK_DEBUG"] = "false"            # a real environment variable beats the .env file
print(Settings().debug)
```

```text
debug=True database_url='sqlite+aiosqlite:///./dev.db' secret_key=SecretStr('**********')
False
```

Five facts about `.env` files:

1. **A real environment variable overrides the `.env` file** (the table in section 4). So production can set variables without touching any file.
2. A relative `env_file="​.env"` is looked up relative to the **current working directory**, not relative to your Python file. If you run the program from another folder, the file silently is not found. For robustness, build an absolute path from `__file__` (Phase 4, `pathlib`) or run from the project root.
3. A missing `.env` file is **not** an error. This is convenient in production (no file, real variables) but dangerous if you mistype the file name.
4. **By default, a settings class rejects `.env` entries it has no field for.** The option you want in most projects is `extra="ignore"`, which TaskDesk uses, so one `.env` file can serve several tools.
5. **Never commit `.env`.** Add it to `.gitignore`, and commit a `.env.example` with fake values to document what is needed.

```python
import tempfile
from pathlib import Path
from pydantic import ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

tmp = Path(tempfile.mkdtemp())
(tmp / ".env").write_text("DEBUG=true\nUNRELATED_TOOL_SETTING=1\n", encoding="utf-8")

class Strict(BaseSettings):
    model_config = SettingsConfigDict(env_file=tmp / ".env")
    debug: bool = False

class Tolerant(BaseSettings):
    model_config = SettingsConfigDict(env_file=tmp / ".env", extra="ignore")
    debug: bool = False

try:
    Strict()
except ValidationError as e:
    print("Strict  ->", e.errors(include_url=False)[0]["type"], e.errors(include_url=False)[0]["loc"])
print("Tolerant ->", Tolerant())
```

```text
Strict  -> extra_forbidden ('unrelated_tool_setting',)
Tolerant -> debug=True
```

### 7.1 Creating a `.env` file in CMD

There is a classic CMD trap. This looks right but is wrong:

```bat
echo TASKDESK_DEBUG=true > .env
```

CMD includes the **space before `>`** in what it writes, so the value becomes `true ` (with a trailing space) and, on the next `echo`, `>>` appends. Write it with **no space before the redirection**:

```bat
echo TASKDESK_DEBUG=true> .env
echo TASKDESK_DATABASE_URL=sqlite+aiosqlite:///./dev.db>> .env
type .env
```

Or simply create the file in your editor, or copy the example: `copy .env.example .env`.

---

## 8. Secrets: `SecretStr` and the secrets directory

A secret (database password, signing key, API token) needs two protections: it must not be **committed**, and it must not be **printed**.

```python
import os
from pydantic import SecretStr
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_password: SecretStr
    api_key: SecretStr = SecretStr("")

os.environ["DATABASE_PASSWORD"] = "p@ssw0rd-very-secret"
settings = Settings()

print(settings)                                         # safe to log
print(repr(settings.database_password))
print(settings.database_password.get_secret_value())    # only where you truly need it
```

```text
database_password=SecretStr('**********') api_key=SecretStr('')
SecretStr('**********')
p@ssw0rd-very-secret
```

Container platforms (Docker, Kubernetes) often deliver secrets as **files** rather than variables: one file per secret, named after the setting. Point `secrets_dir` at that folder and each file's content becomes the value:

```python
import tempfile
from pathlib import Path
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

secrets = Path(tempfile.mkdtemp())
(secrets / "database_password").write_text("from-a-secret-file\n", encoding="utf-8")

class Settings(BaseSettings):
    model_config = SettingsConfigDict(secrets_dir=secrets)
    database_password: SecretStr

print(Settings().database_password.get_secret_value())
```

```text
from-a-secret-file
```

The trailing newline in the file was removed for you. This is the lowest-priority source (table in section 4), so an environment variable still wins.

---

## 9. Validating configuration: fail fast on unsafe values

Because `BaseSettings` is a Pydantic model, everything from Lesson 101 applies: constraints, validators, and cross-field rules. Use them to make unsafe configurations impossible to start:

```python
import os
from typing import Literal
from pydantic import Field, SecretStr, ValidationError, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

INSECURE_DEFAULT = "dev-only-secret-change-me"

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="TASKDESK_")

    environment: Literal["dev", "test", "prod"] = "dev"
    debug: bool = False
    secret_key: SecretStr = SecretStr(INSECURE_DEFAULT)
    token_minutes: int = Field(default=30, ge=1, le=1440)

    @model_validator(mode="after")
    def production_must_be_safe(self):
        if self.environment == "prod":
            if self.secret_key.get_secret_value() == INSECURE_DEFAULT:
                raise ValueError("TASKDESK_SECRET_KEY must be set in production")
            if self.debug:
                raise ValueError("debug must be off in production")
        return self

print(Settings().environment)          # dev: the insecure default is fine on a laptop

os.environ["TASKDESK_ENVIRONMENT"] = "prod"
for label, extra in (("no secret ", {}), ("debug on  ", {"TASKDESK_SECRET_KEY": "x" * 40, "TASKDESK_DEBUG": "1"}), ("all good  ", {"TASKDESK_SECRET_KEY": "x" * 40})):
    os.environ.pop("TASKDESK_DEBUG", None)
    os.environ.pop("TASKDESK_SECRET_KEY", None)
    os.environ.update(extra)
    try:
        Settings()
        print(label, "-> starts")
    except ValidationError as e:
        print(label, "->", e.errors(include_url=False)[0]["msg"])
```

```text
dev
no secret  -> Value error, TASKDESK_SECRET_KEY must be set in production
debug on   -> Value error, debug must be off in production
all good   -> starts
```

A deployment with the development secret still in place would be a serious security hole (anyone who read the source could forge login tokens). Now it simply **cannot start**. This pattern is in TaskDesk's `config.py`.

---

## 10. One settings object for the whole application

Reading and validating the environment on every use would be wasteful and could even give different answers if the environment changes. The standard answer is a function that builds the settings **once** and returns the same object afterwards, using `functools.lru_cache` (Phase 4, Lesson 77):

```python
import os
from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "TaskDesk"

@lru_cache
def get_settings() -> Settings:
    print("  (reading the environment)")
    return Settings()

a = get_settings()
b = get_settings()
print(a is b)

os.environ["APP_NAME"] = "Changed"
print(get_settings().app_name)            # still the cached object

get_settings.cache_clear()
print(get_settings().app_name)
```

```text
  (reading the environment)
True
TaskDesk
  (reading the environment)
Changed
```

Three rules for using it:

1. **Do not create `Settings()` at import time** in library code. Importing a module should not read the environment or crash. Call `get_settings()` where it is needed (in FastAPI, through a dependency, Lesson 108).
2. In **tests**, you usually do not touch the cache: build your own `Settings(...)` with exactly the values the test needs and pass it to the code under test. TaskDesk's `create_app(settings)` takes the settings as an argument for this reason.
3. If you must change the environment in a test, call `get_settings.cache_clear()` afterwards (and use pytest's `monkeypatch.setenv`, Lesson 115).

---

## 11. Different settings for dev, test and production

There are two clean ways to vary configuration by environment:

1. **Real environment variables on each server.** The code is identical; production sets `TASKDESK_ENVIRONMENT=prod` and the rest. Best for production.
2. **One `.env` file per environment** on your machine. The class lists several files; later files override earlier ones:

```python
import tempfile
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

tmp = Path(tempfile.mkdtemp())
(tmp / ".env").write_text("DEBUG=false\nDATABASE_URL=sqlite:///./base.db\n")
(tmp / ".env.local").write_text("DEBUG=true\n")                       # personal overrides

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=(tmp / ".env", tmp / ".env.local"))
    debug: bool = False
    database_url: str = ""

print(Settings())
```

```text
debug=True database_url='sqlite:///./base.db'
```

`.env.local` overrides `.env` for `debug`, while `database_url` still comes from `.env`. A common convention: `.env` holds shared defaults (and can be committed *if it contains no secrets*), `.env.local` holds personal overrides and is git-ignored.

You can also override per instance: `Settings(_env_file=".env.test")` reads a different file for that one object.

---

## 12. Setting environment variables in CMD

For quick experiments you can set variables for the current terminal session with `set`:

```bat
set TASKDESK_DEBUG=true
set TASKDESK_ENVIRONMENT=dev
echo %TASKDESK_DEBUG%
python main.py
```

Pitfalls specific to CMD:

| Pitfall | Detail |
|---------|--------|
| **Quotes become part of the value** | `set X="abc"` stores `"abc"` *with* the quote characters. Write `set X=abc`. If a value has special characters (`&`, `^`, `|`, spaces), use the form `set "X=a & b"`, which puts the quotes around the whole assignment, not inside the value |
| **Trailing spaces** | `set X=abc ` (space before pressing Enter) stores `abc ` with the space |
| **Lifetime** | `set` lasts only for that terminal window. `setx NAME value` stores it permanently for **future** terminals (not the current one) |
| **Unset** | `set TASKDESK_DEBUG=` removes it |
| **See all** | `set` alone lists them; `set TASKDESK` lists those starting with that text |
| **JSON values** | `set TASKDESK_CORS_ORIGINS=["https://a.com"]` works, but characters like `&` or `|` inside would break it; prefer the comma-separated approach of section 6, or a `.env` file |

The same command in **PowerShell** (labelled, because it differs): `$env:TASKDESK_DEBUG = "true"`, and `Remove-Item Env:TASKDESK_DEBUG` to unset.

On Windows, variable *names* are not case-sensitive, so `TASKDESK_DEBUG` and `taskdesk_debug` are the same variable.

---

## 13. Where this appears in TaskDesk

`app/config.py` is the class you built piece by piece in this lesson. Here it is, trimmed to the essentials, exercised the way the application and its tests use it:

```python
import os
from functools import lru_cache
from typing import Literal
from pydantic import SecretStr, ValidationError, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

INSECURE_DEFAULT_KEY = "dev-only-secret-change-me-dev-only-secret"

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="TASKDESK_", env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "TaskDesk"
    environment: Literal["dev", "test", "prod"] = "dev"
    debug: bool = False
    database_url: str = "sqlite+aiosqlite:///./taskdesk.db"
    secret_key: SecretStr = SecretStr(INSECURE_DEFAULT_KEY)
    access_token_expire_minutes: int = 30
    cors_origins: list[str] = []

    @model_validator(mode="after")
    def _no_default_secret_in_prod(self) -> "Settings":
        if self.environment == "prod" and self.secret_key.get_secret_value() == INSECURE_DEFAULT_KEY:
            raise ValueError("TASKDESK_SECRET_KEY must be set in production")
        return self

@lru_cache
def get_settings() -> Settings:
    return Settings()

# 1. in a test: explicit values, independent of the machine
test_settings = Settings(environment="test", database_url="sqlite+aiosqlite:///:memory:", secret_key="t" * 40)
print(test_settings.environment, test_settings.database_url)

# 2. in production: environment variables
os.environ["TASKDESK_ENVIRONMENT"] = "prod"
os.environ["TASKDESK_CORS_ORIGINS"] = '["https://app.example.com"]'
try:
    get_settings()
except ValidationError as e:
    print(e.errors(include_url=False)[0]["msg"])

os.environ["TASKDESK_SECRET_KEY"] = "s" * 48
get_settings.cache_clear()
live = get_settings()
print(live.environment, live.cors_origins, live.secret_key)
```

```text
test sqlite+aiosqlite:///:memory:
Value error, TASKDESK_SECRET_KEY must be set in production
prod ['https://app.example.com'] **********
```

---

## ✅ Takeaways

- Keep configuration **out of the code**: read it from the environment (twelve-factor). Environment variables are always **strings**; do not use raw `os.environ` for typed settings.
- `pydantic-settings` (`pip install pydantic-settings`) gives `BaseSettings`: a model whose fields are filled from environment variables, converted and validated. Names are case-insensitive; use `env_prefix` to avoid clashes and `validation_alias` / `AliasChoices` for names you don't control.
- Priority, highest first: constructor arguments → environment variables → `.env` file → secrets directory → class defaults.
- Complex values: JSON in the variable by default; use `NoDecode` plus a `mode="before"` validator for comma-separated lists; `env_nested_delimiter="__"` for nested groups.
- `.env` files are for development: relative paths resolve from the **working directory**, a missing file is silent, `extra="ignore"` is usually wanted, and the file is **never committed** (commit `.env.example`). In CMD write `echo NAME=value> .env` with no space before `>`.
- Mark secrets `SecretStr`; use `secrets_dir` for file-based secrets. Never print or log `get_secret_value()`.
- **Fail fast**: validate settings so unsafe production configurations cannot start (`model_validator`).
- Build settings once with `@lru_cache` (`get_settings()`), do not read them at import time, and in tests pass explicit `Settings(...)` instead of fighting the environment. `get_settings.cache_clear()` if you change the environment.
- CMD: `set NAME=value` (no quotes, no trailing space), `setx` for permanent, `set "NAME=a & b"` for special characters; PowerShell uses `$env:NAME = "value"`.

---

## 🎯 Checkpoint 104

**Q1**

```python
# Q1
import os
from pydantic_settings import BaseSettings

class S(BaseSettings):
    workers: int = 1
    debug: bool = False

os.environ["WORKERS"] = "4"
os.environ["DEBUG"] = "off"
s = S()
print(s.workers + 1, s.debug)
```

**Q2**

```python
# Q2
import os
from pydantic_settings import BaseSettings, SettingsConfigDict

class S(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="APP_")
    port: int = 1

os.environ["PORT"] = "5000"
os.environ["APP_PORT"] = "6000"
print(S().port, S(port=7000).port)
```

**Q3**

```python
# Q3
import os
from pydantic import ValidationError
from pydantic_settings import BaseSettings

class S(BaseSettings):
    api_key: str

os.environ.pop("API_KEY", None)
try:
    S()
except ValidationError as e:
    print(e.errors(include_url=False)[0]["type"])
```

**Q4**

```python
# Q4
import os
from pydantic import SecretStr
from pydantic_settings import BaseSettings

class S(BaseSettings):
    token: SecretStr

os.environ["TOKEN"] = "abc123"
s = S()
print(s.token)
print(s.token.get_secret_value())
```

**Q5 — explain in words:** Why is `echo DEBUG=true > .env` risky in CMD, and what do you write instead?

**Q6 — explain in words:** Your Settings class works when you run the app from the project folder, but in the deployment script (started from another directory) it ignores the `.env` file. Why, and how do you fix it?

**Q7 — explain in words:** Give two reasons for building settings with `lru_cache` in `get_settings()` instead of calling `Settings()` inside every function, and one reason tests should not depend on it.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
5 False
```

`"4"` becomes `4` (so `+ 1` is `5`) and `"off"` is one of the accepted false values.

**Q2**

```text
6000 7000
```

With the prefix, only `APP_PORT` is read (`6000`); the unprefixed `PORT` is ignored. A constructor argument has the highest priority, so `S(port=7000)` gives `7000`.

**Q3**

```text
missing
```

A field with no default is required; if neither the environment nor a `.env` file provides it, the `ValidationError` has type `missing` and the application does not start.

**Q4**

```text
**********
abc123
```

Printing the `SecretStr` hides the value; you must call `.get_secret_value()` to read it.

**Q5**

CMD writes the space before `>` into the file, so the value becomes `true ` with a trailing space (and `>` overwrites an existing file). Write `echo DEBUG=true> .env`, and use `>>` (also with no space before it) to append further lines.

**Q6**

A relative `env_file=".env"` is resolved against the **current working directory**, not the location of the Python file, and a missing file is not an error, so it is silently skipped. Fix: run from the project root, or build an absolute path: `Path(__file__).resolve().parent.parent / ".env"`, or use real environment variables in deployment.

**Q7**

(1) The environment is read and validated once at start-up instead of on every call, which is faster and means every part of the program sees the same values. (2) The failure (a bad configuration) happens in one place, early. Tests should not depend on the cached global: they should create `Settings(...)` with explicit values and pass it into the code (as TaskDesk's `create_app(settings)` does), so no state leaks between tests.

</details>

**Next: Lesson 105 — FastAPI. What a web framework does, how HTTP works, your first API, running a server, and the interactive documentation that FastAPI generates for you.**

---

# Lesson 105 — FastAPI

You now know how to describe data and validate it (Lessons 100–104). This lesson puts that data on the network. By the end you will have written a working web API, run it, called it from a browser, from `curl` and from Python, and you will understand what FastAPI is doing for you at each step.

If you have never built a web API before, this lesson starts from zero. If you have (Node.js and Express in your MEAN-stack days, for instance), read it to see how FastAPI maps onto what you already know.

---

## 1. A quick HTTP refresher

A web API is a program that **answers HTTP requests**. HTTP is a simple text conversation between a **client** (a browser, a mobile app, another service, `curl`) and a **server** (your program).

```text
 CLIENT                                                   SERVER (your FastAPI app)
   │                                                           │
   │  POST /items/1 HTTP/1.1                                   │
   │  Host: api.example.com                                    │
   │  Content-Type: application/json                           │
   │                                                           │
   │  {"name": "Pen", "price": 9.5}            ─── request ──► │
   │                                                           │   routes it, validates it,
   │                                                           │   runs your function
   │  HTTP/1.1 201 Created                                     │
   │  Content-Type: application/json                           │
   │                                                           │
   │  {"id": 1, "name": "Pen", "price": 9.5}   ◄── response ── │
```

Every **request** has:

| Part | Example | Meaning |
|------|---------|---------|
| **Method** | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` | what you want to do |
| **Path** (+ query string) | `/items/1?expand=true` | which resource; `?key=value` pairs refine it |
| **Headers** | `Content-Type: application/json`, `Authorization: Bearer ...` | metadata about the request |
| **Body** (optional) | `{"name": "Pen"}` | the data you send (for `POST`, `PUT`, `PATCH`) |

Every **response** has a **status code**, headers and (usually) a body:

| Status family | Meaning | Common codes |
|---------------|---------|--------------|
| `2xx` success | it worked | `200 OK`, `201 Created`, `204 No Content` |
| `3xx` redirect | look elsewhere | `301`, `307`, `308` |
| `4xx` client error | **your request is wrong** | `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `405 Method Not Allowed`, `409 Conflict`, `422 Unprocessable Content` |
| `5xx` server error | **the server failed** | `500 Internal Server Error`, `502`, `503`, `504` |

The method names carry meaning, by convention:

| Method | Usually means | Safe (no changes)? | Repeating it is harmless (idempotent)? |
|--------|---------------|:------------------:|:--------------------------------------:|
| `GET` | read | yes | yes |
| `POST` | create / run an action | no | no |
| `PUT` | replace completely | no | yes |
| `PATCH` | change part of it | no | not guaranteed |
| `DELETE` | remove | no | yes |

Lesson 114 (API design) builds on this table. For now remember the split between `4xx` ("you did something wrong") and `5xx` ("we did something wrong"), because FastAPI uses it on every request.

---

## 2. What FastAPI is

**FastAPI** is a Python framework for building web APIs. It is built from two libraries you already know about, plus one you will meet:

```text
   YOUR CODE        @app.get("/items/{id}")  def read_item(id: int): ...
        │
   ┌────▼───────────────────────────────────────────────────────────┐
   │ FastAPI    reads your type hints, validates input (Pydantic),  │
   │            injects dependencies, builds the OpenAPI docs       │
   ├────────────────────────────────────────────────────────────────┤
   │ Starlette  the web toolkit: routing, requests, responses,      │
   │            middleware, WebSockets, test client                 │
   ├────────────────────────────────────────────────────────────────┤
   │ Uvicorn    the ASGI SERVER: speaks HTTP on a socket,           │
   │            runs the asyncio event loop (Phase 5)               │
   └────▲───────────────────────────────────────────────────────────┘
        │
   BROWSER / curl / mobile app / another service
```

- **Pydantic** (Lessons 100–104) validates and serializes the data.
- **Starlette** does the web plumbing underneath. FastAPI is a subclass of Starlette's application class, so everything Starlette can do, FastAPI can do.
- **Uvicorn** is the server process. It is not part of FastAPI; it *runs* your app.

**ASGI** (Asynchronous Server Gateway Interface) is the standard contract between a server like Uvicorn and a Python web application. It is the async successor of **WSGI**, the contract used by older frameworks such as Flask and classic Django. Because ASGI is built on `asyncio` (Phase 5), one process can keep thousands of connections open while it waits for databases and other services, which is the situation you studied in Lessons 90–98.

Why people choose FastAPI:

| Feature | What it means for you |
|---------|-----------------------|
| **Type hints drive everything** | You write `def read(item_id: int)` and get parsing, validation, error messages and documentation without extra code |
| **Automatic interactive docs** | A live "try it out" page at `/docs`, generated from your code, always up to date |
| **Standards-based** | Generates **OpenAPI** (the standard API description) and **JSON Schema**; any OpenAPI tool can generate client libraries |
| **Async-ready** | `async def` endpoints run on the event loop; plain `def` endpoints run in a thread pool (Lesson 111) |
| **Dependency injection** | Reusable building blocks for database sessions, authentication, settings (Lesson 108) |
| **Editor support** | Because it uses standard type hints, autocompletion and `mypy` work |

---

## 3. Setting up (CMD)

In your project folder, with the virtual environment from Lesson 100 active:

```bat
pip install "fastapi[standard]"
```

The `[standard]` extra installs everything you need for development in one go: Uvicorn (the server), the `fastapi` command-line tool, `python-multipart` (form data), `email-validator`, `pydantic-settings`, `jinja2` (templates) and `httpx`.

For tests, Starlette's `TestClient` needs an HTTP client library. The current recommendation is **`httpx2`**:

```bat
pip install httpx2
```

> **A note about a recent change.** Starlette's `TestClient` used to depend on `httpx`. In current versions it prefers `httpx2` and prints a `StarletteDeprecationWarning` ("Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead") when only `httpx` is installed. Both work, but installing `httpx2` makes the warning disappear. Older tutorials only mention `httpx`.

Check what you have:

```bat
pip show fastapi
fastapi --version
```

---

## 4. Your first API

Create a file named `main.py`:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello, TaskDesk"}
```

Four things to notice. Read them one at a time:

1. `app = FastAPI()` creates the application object. Its name, **`app`**, matters: servers are told to find it by that name.
2. `@app.get("/")` is a **decorator with arguments** (Phase 3, Lesson 44). It *registers* the function below it as the handler for `GET /`. The function itself is returned unchanged.
3. `def home():` is the **path operation function** (also called a handler, endpoint or view).
4. Returning a `dict` is enough: FastAPI converts it to JSON and sets `Content-Type: application/json`.

### 4.1 Run it

```bat
fastapi dev main.py
```

You will see something like this (shortened):

```text
 FastAPI   Starting development server 🚀

 🐍 Using import string: main:app

 🌐 Server started at http://127.0.0.1:8000
    Documentation at http://127.0.0.1:8000/docs

 Logs:

INFO:     Will watch for changes in these directories: ['C:\\phase6']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using WatchFiles
INFO:     Started server process [12347]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

(The banner text and emoji change between versions of the `fastapi` tool; the `INFO:` lines come from Uvicorn and are stable.) Now open **http://127.0.0.1:8000** in your browser: you will see `{"message":"Hello, TaskDesk"}`.

What `fastapi dev` did:

| Piece | Meaning |
|-------|---------|
| `main:app` | "import the module `main` (the file `main.py`) and take the variable `app` from it". The same notation Uvicorn uses |
| `127.0.0.1` | the **loopback** address: only your own computer can connect. Safe for development |
| port `8000` | the door number. Change it with `--port 8001` |
| **auto-reload** | the tool watches your files; when you save a change, the server restarts by itself. This is development mode only |
| `Ctrl+C` | stops the server |

There are three equivalent ways to start the server:

```bat
fastapi dev main.py
python -m uvicorn main:app --reload
fastapi run main.py
```

`fastapi dev` is for development (reload on, localhost only). `fastapi run` is the production-style start (no reload, listens on all interfaces). `uvicorn` is the underlying server, which you use directly when you need its extra options (Lesson 116). Note `python -m uvicorn` rather than just `uvicorn`: it guarantees you use the Uvicorn from the active virtual environment.

### 4.2 Common start-up errors

| Message | Cause | Fix |
|---------|-------|-----|
| `Error loading ASGI app. Attribute "app" not found in module "main"` | your variable is not called `app` | rename it, or run `main:my_app` |
| `Error loading ASGI app. Could not import module "main"` | you are in the wrong folder, or the file is not `main.py` | `cd` to the folder; check with `dir` |
| `[Errno 10048]` / `address already in use` | port 8000 is taken (often by your previous server still running) | use `--port 8001`, or free the port (below) |
| `'fastapi' is not recognized as an internal or external command` | virtual environment not active, or not installed | run `.venv\Scripts\activate`, then `pip install "fastapi[standard]"` |
| running `python main.py` and nothing happens | a file that only defines `app` does not start a server | start it with `fastapi dev main.py` |

To find and stop whatever holds a port on Windows (CMD):

```bat
netstat -ano | findstr :8000
taskkill /PID 12345 /F
```

(Replace `12345` with the PID, the last column of the `netstat` line.)

If you like starting the server by running the file, you can put Uvicorn in the `__main__` guard (Phase 3, Lesson 61):

```python
import uvicorn

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
```

Pass the app as the **import string** `"main:app"`, not the object, or `reload=True` cannot work.

---

## 5. The interactive documentation

Open **http://127.0.0.1:8000/docs**. FastAPI built this page from your code:

| URL | What it is |
|-----|-----------|
| `/docs` | **Swagger UI**: list every endpoint, read its schema, click *Try it out* to send a real request |
| `/redoc` | **ReDoc**: the same information as a clean reference document |
| `/openapi.json` | the raw **OpenAPI** description that both pages (and many tools) read |

The habit to build: **every time you write an endpoint, open `/docs` and use it.** Fill in the form, press *Execute*, and read the request and the response. It is the fastest feedback loop you have.

The OpenAPI document is plain data, and you can inspect it from Python. Here is what FastAPI "knows" about the app above:

```python
from fastapi import FastAPI

app = FastAPI(title="Hello API", version="0.1.0")

@app.get("/")
def home():
    return {"message": "Hello, TaskDesk"}

spec = app.openapi()
print(spec["openapi"])
print(spec["info"])
print(list(spec["paths"]))
print(spec["paths"]["/"]["get"]["summary"], "|", spec["paths"]["/"]["get"]["operationId"])
```

```text
3.1.0
{'title': 'Hello API', 'version': '0.1.0'}
['/']
Home | home__get
```

The summary `Home` was derived from the function name `home`, and the operation id from the function name plus the path. In Lesson 106 you will set these explicitly.

---

## 6. A real (small) API

Let us add a body, a path parameter and an error. This is `main.py` for the next experiments. It keeps items in a Python dictionary, which is fine for learning (data is lost when the server restarts; Lesson 116 adds a database):

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Hello API", version="0.1.0")


class Item(BaseModel):
    name: str
    price: float


items: dict[int, Item] = {}


@app.get("/")
def home():
    return {"message": "Hello, TaskDesk"}


@app.post("/items/{item_id}", status_code=201)
def create_item(item_id: int, item: Item):
    items[item_id] = item
    return {"id": item_id, **item.model_dump()}


@app.get("/items/{item_id}")
def read_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]
```

Look at how FastAPI decides where each parameter comes from. This is the heart of the framework:

| In the function signature | FastAPI treats it as… | Because… |
|---------------------------|-----------------------|----------|
| `item_id: int` in `/items/{item_id}` | a **path parameter** | its name appears in the path |
| `item: Item` where `Item` is a Pydantic model | the **request body** (JSON) | it is a `BaseModel` |
| `q: str = None` (not in the path, a simple type) | a **query parameter** (`?q=...`) | simple types not in the path are query parameters |

You never wrote code to read the body, parse the JSON, convert `item_id` to an integer or reject bad input. The type hints did it all.

### 6.1 Calling the API from a terminal with `curl`

Windows 10 and 11 include `curl.exe`. With the server running, a simple `GET`:

```bat
curl http://127.0.0.1:8000/
```

```text
{"message":"Hello, TaskDesk"}
```

A `GET` for an item that does not exist yet (`-i` shows the response headers too):

```bat
curl -i http://127.0.0.1:8000/items/1
```

```text
HTTP/1.1 404 Not Found
date: Fri, 09 Oct 2026 14:04:30 GMT
server: uvicorn
content-length: 27
content-type: application/json

{"detail":"Item not found"}
```

Now create an item with `POST`. **This is where CMD needs care.** The JSON contains double quotes, and CMD treats double quotes as its own delimiters. Wrap the whole JSON in double quotes and escape each inner quote as `\"`:

```bat
curl -i -X POST http://127.0.0.1:8000/items/1 -H "Content-Type: application/json" -d "{\"name\":\"Pen\",\"price\":9.5}"
```

```text
HTTP/1.1 201 Created
date: Fri, 09 Oct 2026 14:04:31 GMT
server: uvicorn
content-length: 33
content-type: application/json

{"id":1,"name":"Pen","price":9.5}
```

(The `date` line will differ.) Do **not** copy the single-quoted form `-d '{"name":...}'` you will see in many tutorials: single quotes work in Linux and macOS shells but not in CMD. If the escaping gets annoying, put the JSON in a file and send the file:

```bat
echo {"name":"Pen","price":9.5}> pen.json
curl -X POST http://127.0.0.1:8000/items/1 -H "Content-Type: application/json" -d @pen.json
```

(No space before `>`, as in Lesson 104.) And in **PowerShell**, `curl` is an alias for a different command (`Invoke-WebRequest`), so type `curl.exe` explicitly and use a here-string or `ConvertTo-Json`; to avoid the problem altogether, use the `/docs` page or Python.

Read it back:

```bat
curl http://127.0.0.1:8000/items/1
```

```text
{"name":"Pen","price":9.5}
```

Now send bad data, a price that is not a number:

```bat
curl -X POST http://127.0.0.1:8000/items/2 -H "Content-Type: application/json" -d "{\"name\":\"Pen\",\"price\":\"free\"}"
```

```text
{"detail":[{"type":"float_parsing","loc":["body","price"],"msg":"Input should be a valid number, unable to parse string as a number","input":"free"}]}
```

This is the `ValidationError` from Lesson 100, delivered over HTTP: status **422**, a list of problems, each with `type`, `loc` (now starting with `"body"`, telling you *where in the request* the problem is), `msg` and `input`. You wrote none of this. The same happens for a bad path parameter:

```bat
curl -X POST http://127.0.0.1:8000/items/abc -H "Content-Type: application/json" -d "{\"name\":\"Pen\",\"price\":1}"
```

```text
{"detail":[{"type":"int_parsing","loc":["path","item_id"],"msg":"Input should be a valid integer, unable to parse string as an integer","input":"abc"}]}
```

And calling the right path with the wrong method:

```bat
curl -i -X DELETE http://127.0.0.1:8000/items/1
```

```text
HTTP/1.1 405 Method Not Allowed
date: Fri, 09 Oct 2026 14:04:33 GMT
server: uvicorn
allow: POST
content-length: 31
content-type: application/json

{"detail":"Method Not Allowed"}
```

The `405` answer is what matters: the path exists, but not for that method. The `allow` header is meant to tell the client which methods the path accepts. Be aware that in this version it listed only `POST`, although the same path also has a `GET` handler: Starlette reports the methods of the first matching route. Treat `Allow` as a hint, not a complete list.

The server log shows each request as it happens:

```text
INFO:     127.0.0.1:33262 - "GET / HTTP/1.1" 200 OK
INFO:     127.0.0.1:33268 - "GET /items/1 HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:33270 - "POST /items/1 HTTP/1.1" 201 Created
INFO:     127.0.0.1:33284 - "POST /items/2 HTTP/1.1" 422 Unprocessable Content
INFO:     127.0.0.1:33308 - "DELETE /items/1 HTTP/1.1" 405 Method Not Allowed
```

(The official name of status 422 was changed from "Unprocessable Entity" to "Unprocessable Content" in the latest HTTP standard; you may see either, depending on versions.)

---

## 7. `TestClient`: calling the app without a server

Starting a server and typing `curl` is great for exploring but clumsy for repeatable checks. FastAPI provides a **`TestClient`** that calls your application **directly in Python**, with no network, no port and no second terminal:

```python
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

items: dict[int, Item] = {}

@app.post("/items/{item_id}", status_code=201)
def create_item(item_id: int, item: Item):
    items[item_id] = item
    return {"id": item_id, **item.model_dump()}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]

client = TestClient(app)

response = client.get("/items/1")
print(response.status_code, response.json())

response = client.post("/items/1", json={"name": "Pen", "price": 9.5})
print(response.status_code, response.json())

response = client.get("/items/1")
print(response.status_code, response.json())

response = client.post("/items/2", json={"name": "Pen", "price": "free"})
print(response.status_code, response.json()["detail"][0]["loc"], response.json()["detail"][0]["type"])
print(response.headers["content-type"])
```

```text
404 {'detail': 'Item not found'}
201 {'id': 1, 'name': 'Pen', 'price': 9.5}
200 {'name': 'Pen', 'price': 9.5}
422 ['body', 'price'] float_parsing
application/json
```

Every example in this phase uses `TestClient`, so learn its shape now:

| Call | Meaning |
|------|---------|
| `client.get(url)`, `client.post(url, json=...)`, `.put`, `.patch`, `.delete` | send a request |
| `json={...}` | send a JSON body (sets the header for you) |
| `data={...}` | send an HTML-form-encoded body (used for login in Lesson 113) |
| `params={...}` | the query string: `params={"q": "pen"}` → `?q=pen` |
| `headers={...}` | extra headers |
| `response.status_code`, `.json()`, `.text`, `.headers` | read the response |

Notice that you do **not** write `json.dumps` in `client.post(..., json=...)` (unlike the `curl` escaping above). Python dictionaries are much easier than shell quoting.

> **How it works.** `TestClient` implements the ASGI contract itself: instead of a socket, it hands your app a request description and collects the response. Your handlers, validation, error handling and middleware all run for real. What does *not* run is the network layer (Uvicorn), which is exactly the part you do not want in a unit test.

There is one detail to remember for later: startup and shutdown code (the **lifespan**, Lesson 111) only runs if you use the client as a context manager: `with TestClient(app) as client:`. TaskDesk's tests do that.

---

## 8. What happens during one request

Here is the journey of `POST /items/1` through the layers, in order. Knowing it makes every later lesson easier to place:

```text
 1. Uvicorn         receives the bytes, builds the ASGI request
 2. Middleware      (Lesson 109) can look at / change the request, and the response on its way back
 3. Routing         finds the path operation: method + path match → read_item, create_item...
 4. Parameters      collects path, query, header, cookie and body values using your type hints
 5. Validation      Pydantic checks them. Any problem → stop here, send 422 (your function NEVER runs)
 6. Dependencies    (Lesson 108) runs any Depends(...) functions: database session, current user...
 7. YOUR FUNCTION   runs with clean, typed arguments
 8. Response model  (Lesson 107) validates / filters what you returned, serializes it to JSON
 9. Middleware      sees the response going out
10. Uvicorn         writes the HTTP response to the socket
```

Step 5 deserves a proof: the function body does not run when validation fails.

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI()
calls = []

class Order(BaseModel):
    quantity: int = Field(ge=1)

@app.post("/orders")
def create_order(order: Order):
    calls.append(order.quantity)
    return {"accepted": order.quantity}

client = TestClient(app)
print(client.post("/orders", json={"quantity": 0}).status_code, calls)
print(client.post("/orders", json={"quantity": "3"}).json(), calls)
print(client.post("/orders", content="{broken json").status_code, calls)
```

```text
422 []
{'accepted': 3} [3]
422 [3]
```

Two bad requests, zero calls to the function. The third request was not even valid JSON, and it also produced a `422` without running your code. That is the "border" idea from Lesson 100, applied to HTTP: **inside your function, the data is already clean.**

---

## 9. What can a handler return?

You can return almost anything JSON-like; FastAPI converts it with the same machinery as `model_dump(mode="json")` (Lesson 103):

```python
from datetime import date
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()

class Point(BaseModel):
    x: int
    y: int

@app.get("/dict")
def a(): return {"when": date(2026, 10, 9), "tags": {"a"}}

@app.get("/list")
def b(): return [1, 2, 3]

@app.get("/model")
def c(): return Point(x=1, y=2)

@app.get("/str")
def d(): return "plain text"

@app.get("/number")
def e(): return 42

@app.get("/none")
def f(): return None

client = TestClient(app)
for path in ("/dict", "/list", "/model", "/str", "/number", "/none"):
    r = client.get(path)
    print(path.ljust(8), r.status_code, r.headers["content-type"], r.text)
```

```text
/dict    200 application/json {"when":"2026-10-09","tags":["a"]}
/list    200 application/json [1,2,3]
/model   200 application/json {"x":1,"y":2}
/str     200 application/json "plain text"
/number  200 application/json 42
/none    200 application/json null
```

Notice `/str`: the response is the JSON string `"plain text"` **with the quotes**, not plain text. FastAPI always serializes the return value as JSON. If you want to send HTML, a file or a redirect, you return a specific response class (Lesson 107).

---

## 10. Describing your API: titles, tags and metadata

The docs page is the front door of your API for every other developer. Spend two minutes on it:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

description = """
TaskDesk helps teams track **projects** and **tasks**.

* Create projects
* Add and filter tasks
"""

app = FastAPI(
    title="TaskDesk",
    summary="Task tracking API",
    description=description,
    version="1.0.0",
    openapi_tags=[
        {"name": "projects", "description": "Everything about projects."},
        {"name": "tasks", "description": "Tasks live inside projects."},
    ],
)

@app.get("/projects", tags=["projects"], summary="List projects")
def list_projects():
    """Return all projects visible to the caller."""
    return []

info = app.openapi()["info"]
print(info["title"], info["version"], "|", info["summary"])

operation = app.openapi()["paths"]["/projects"]["get"]
print(operation["tags"], "|", operation["summary"], "|", operation["description"])

client = TestClient(app)
print(client.get("/docs").status_code, client.get("/redoc").status_code, client.get("/openapi.json").status_code)
```

```text
TaskDesk 1.0.0 | Task tracking API
['projects'] | List projects | Return all projects visible to the caller.
200 200 200
```

- The **docstring** of a handler becomes its description in `/docs` (Markdown is supported).
- `tags` group endpoints in the UI; `openapi_tags` adds a description for each tag.
- In production you may want to hide the interactive pages: `FastAPI(docs_url=None, redoc_url=None)` (and `openapi_url=None` to hide the schema too). Many teams keep `/docs` in development and turn it off, or protect it, on public servers.

---

## 11. Where this appears in TaskDesk

TaskDesk's `create_app()` function (the **app factory**, Lesson 116) builds the application, attaches its pieces, and returns it. The minimal version of that idea, runnable here, already has a health route:

```python
from fastapi import APIRouter, FastAPI
from fastapi.testclient import TestClient

def create_app() -> FastAPI:
    app = FastAPI(title="TaskDesk", version="1.0.0")

    health = APIRouter(tags=["health"])

    @health.get("/health", summary="Liveness: is the process up?")
    async def health_check() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(health)
    return app

app = create_app()                       # what `fastapi dev` / `uvicorn app.main:app` import

client = TestClient(app)
print(client.get("/health").json())
print(sorted(app.openapi()["paths"]))
```

```text
{'status': 'ok'}
['/health']
```

Why a `/health` endpoint? Load balancers, Docker and Kubernetes call it every few seconds to know whether your process is alive. It is the first endpoint of nearly every production API (Lesson 116 adds a second, `/ready`, that also checks the database).

---

## ✅ Takeaways

- An HTTP request has a **method, path (+ query), headers and optional body**; a response has a **status code, headers and body**. `4xx` means the client is wrong, `5xx` means the server failed.
- **FastAPI = Starlette (web toolkit) + Pydantic (validation) + OpenAPI (docs)**, run by an ASGI server such as **Uvicorn**. ASGI is the async successor of WSGI.
- Install with `pip install "fastapi[standard]"` (and `httpx2` for tests). Start with `fastapi dev main.py` (reload, localhost) or `python -m uvicorn main:app --reload`; `main:app` means *module:variable*. Stop with `Ctrl+C`.
- `@app.get("/path")` is a decorator that registers a **path operation function**. Returning a dict, list, model or number gives JSON automatically; even a returned `str` becomes a JSON string.
- Type hints decide where parameters come from: name in the path → **path parameter**; Pydantic model → **JSON body**; other simple types → **query parameters**.
- Invalid input never reaches your function: FastAPI answers `422` with Pydantic's error list, where `loc` starts with `body`, `path` or `query`.
- `/docs` (Swagger UI), `/redoc` and `/openapi.json` are generated from your code. Use `/docs` after every new endpoint.
- In CMD, JSON for `curl` needs `\"` escaping (`-d "{\"name\":\"Pen\"}"`) or `-d @file.json`; single quotes do not work. In PowerShell use `curl.exe`.
- `TestClient(app)` calls the app in-process (no server); use `with TestClient(app) as client:` when you need startup/shutdown code to run.

---

## 🎯 Checkpoint 105

**Q1**

```python
# Q1
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/double/{n}")
def double(n: int):
    return {"result": n * 2}

c = TestClient(app)
print(c.get("/double/21").json())
print(c.get("/double/ten").status_code)
print(c.post("/double/21").status_code)
```

**Q2**

```python
# Q2
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()
seen = []

class Msg(BaseModel):
    text: str

@app.post("/echo")
def echo(msg: Msg):
    seen.append(msg.text)
    return msg

c = TestClient(app)
c.post("/echo", json={"text": "hi"})
c.post("/echo", json={"txt": "typo"})
c.post("/echo", json={"text": 123})
print(seen)
```

**Q3**

```python
# Q3
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/greeting")
def greeting():
    return "hello"

r = TestClient(app).get("/greeting")
print(r.text, r.json())
```

**Q4 — explain in words:** What does `main:app` mean in `fastapi dev main.py` and `python -m uvicorn main:app`? Which of the two parts would you change if your file were `server.py` and your variable `application`?

**Q5 — explain in words:** A colleague's POST request returns `422`, and the log shows no output from the `print` statement inside the handler. Why is that, and where do you look to find out what was wrong?

**Q6 — explain in words:** In CMD, `curl -X POST ... -d '{"name":"Pen"}'` fails but `-d "{\"name\":\"Pen\"}"` works. Why? What is a way to avoid the escaping?

**Q7 — explain in words:** What is the difference between `fastapi dev` and `fastapi run`? Which one would you put in a Docker image, and why?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{'result': 42}
422
405
```

`/double/ten`: `"ten"` cannot become an `int`, so FastAPI answers `422`. `POST` on a path registered only for `GET`: `405 Method Not Allowed`.

**Q2**

```text
['hi']
```

The second request is missing `text` (the key `txt` is ignored by default), and the third has `123`, which is a number, not a string (Pydantic v2 does not convert numbers to `str`). Both get `422` and never reach the handler, so only the first request's text was recorded.

**Q3**

```text
"hello" hello
```

`r.text` is the raw body: the string including the JSON quotes (`"hello"` with quote characters). `r.json()` parses it back to the Python string `hello`.

**Q4**

`main` is the Python module (the file `main.py`) and `app` is the variable inside it that holds the `FastAPI()` object. For `server.py` and `application` it would be `server:application` (and `fastapi dev server.py`, which looks for the variable `app` unless told otherwise).

**Q5**

The request failed validation (step 5 of the request journey), so FastAPI replied `422` without calling the function. The response body lists each problem with `loc`, `type` and `msg`; read it with `/docs`, `curl` or `response.json()`.

**Q6**

CMD does not treat single quotes as quoting characters; it passes them through literally, and it uses double quotes as delimiters, so the inner double quotes must be escaped as `\"`. Avoid the escaping by writing the JSON to a file and using `-d @pen.json` (create it with `echo {...}> pen.json`, no space before `>`), by using the `/docs` page, or by calling the API from Python.

**Q7**

`fastapi dev` turns on auto-reload and listens only on `127.0.0.1`: convenient for development, wasteful and unsafe elsewhere. `fastapi run` is the production-style command: no reload, listens on all interfaces (`0.0.0.0`), so a container's port can be reached. A Docker image should use `fastapi run` (or Uvicorn directly), never reload mode.

</details>

**Next: Lesson 106 — Routing. Path and query parameters with validation, `APIRouter`, route order, status codes, and how to organise many endpoints.**

---

# Lesson 106 — Routing

**Routing** is the part of a web framework that answers one question: *"A request just arrived with method `GET` and path `/projects/7/tasks`. Which of my functions should handle it?"*

In Lesson 105 you registered a few functions with decorators and let FastAPI figure out the rest. This lesson opens that box. You will learn how paths are matched, how parameters are read from the **path**, the **query string**, **headers** and **cookies** (and validated with the Pydantic tools from Lessons 100–101), how status codes are chosen, and how to organise dozens of endpoints into **routers** so a real project stays readable.

---

## 1. A path operation is a triple

Each endpoint is the combination of three things:

```text
   METHOD   +   PATH               +   FUNCTION
   GET          /projects/{id}         read_project
   POST         /projects              create_project
   DELETE       /projects/{id}         delete_project
```

The same path can appear several times with different methods, each mapping to a different function. FastAPI has a decorator for every HTTP method:

| Decorator | Method |
|-----------|--------|
| `@app.get(path)` | `GET` |
| `@app.post(path)` | `POST` |
| `@app.put(path)` | `PUT` |
| `@app.patch(path)` | `PATCH` |
| `@app.delete(path)` | `DELETE` |
| `@app.options(path)`, `@app.head(path)` | `OPTIONS`, `HEAD` (rarely written by hand) |

Remember from Lesson 105 and Phase 3 that a decorator with arguments is just a function call that returns a function. These two spellings do exactly the same thing:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/a")
def read_a():
    return "a"

def read_b():
    return "b"

app.add_api_route("/b", read_b, methods=["GET"])      # what the decorator does for you

@app.api_route("/c", methods=["GET", "HEAD"])         # one function, several methods
def read_c():
    return "c"

client = TestClient(app)
print([client.get(p).json() for p in ("/a", "/b", "/c")])
print(sorted(app.openapi()["paths"]))
```

```text
['a', 'b', 'c']
['/a', '/b', '/c']
```

`add_api_route` is useful when you build routes in a loop or from configuration. In normal code, use the decorators.

---

## 2. Path parameters

Anything in curly braces in the path is a **path parameter**. FastAPI passes it to the function argument with the same name, and converts it using the type hint:

```python
from datetime import date
from uuid import UUID
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/projects/{project_id}/tasks/{task_id}")
def read_task(project_id: int, task_id: int):
    return {"project": project_id, "task": task_id, "sum": project_id + task_id}

@app.get("/reports/{day}")
def report(day: date):
    return {"day": day, "weekday": day.strftime("%A")}

@app.get("/jobs/{job_id}")
def job(job_id: UUID):
    return {"version": job_id.version}

client = TestClient(app)
print(client.get("/projects/3/tasks/4").json())
print(client.get("/reports/2026-10-09").json())
print(client.get("/jobs/12345678-1234-4678-8234-567812345678").json())

for bad in ("/projects/3/tasks/four", "/reports/09-10-2026", "/jobs/not-a-uuid"):
    err = client.get(bad).json()["detail"][0]
    print(bad.ljust(26), err["loc"], err["type"])
```

```text
{'project': 3, 'task': 4, 'sum': 7}
{'day': '2026-10-09', 'weekday': 'Friday'}
{'version': 4}
/projects/3/tasks/four     ['path', 'task_id'] int_parsing
/reports/09-10-2026        ['path', 'day'] date_from_datetime_parsing
/jobs/not-a-uuid           ['path', 'job_id'] uuid_parsing
```

The value is converted **before** your function runs (`"3"` → `3`, `"2026-10-09"` → `date`), and a value that does not fit is a `422` that names the parameter. Path parameters are always **required**: they are part of the URL, so they cannot be omitted.

(The error type for the bad date, `date_from_datetime_parsing`, looks odd. Pydantic first tries to read `09-10-2026` as a full date-and-time and reports that failure. The `loc` is what matters: it tells you *which* parameter was wrong.)

### 2.1 Adding rules with `Path`

To add constraints and documentation, wrap the type in `Annotated` with `Path(...)`. It takes the same keywords as `Field` (Lesson 101):

```python
from typing import Annotated
from fastapi import FastAPI, Path
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/tasks/{task_id}")
def read_task(
    task_id: Annotated[int, Path(ge=1, le=1_000_000, description="The id of the task", examples=[42])],
):
    return {"task_id": task_id}

@app.get("/codes/{code}")
def read_code(code: Annotated[str, Path(pattern=r"^[A-Z]{2}-\d{3}$")]):
    return {"code": code}

client = TestClient(app)
print(client.get("/tasks/5").json())
for url in ("/tasks/0", "/tasks/2000000", "/codes/ab-123"):
    err = client.get(url).json()["detail"][0]
    print(url.ljust(16), err["type"], "|", err["msg"])
print(client.get("/codes/AB-123").json())
```

```text
{'task_id': 5}
/tasks/0         greater_than_equal | Input should be greater than or equal to 1
/tasks/2000000   less_than_equal | Input should be less than or equal to 1000000
/codes/ab-123    string_pattern_mismatch | String should match pattern '^[A-Z]{2}-\d{3}$'
{'code': 'AB-123'}
```

> **`Annotated` vs the old style.** Older tutorials write `task_id: int = Path(ge=1)`. Both work in current FastAPI, but the `Annotated` form is the recommended one, for the same reason as in Lesson 101: it keeps `=` for real Python defaults, and the constrained type can be named and reused.

### 2.2 Fixed choices: `Enum` and `Literal` in the path

```python
from enum import StrEnum
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

class Status(StrEnum):
    todo = "todo"
    in_progress = "in_progress"
    done = "done"

@app.get("/tasks/by-status/{status}")
def tasks_by_status(status: Status):
    return {"status": status, "is_done": status is Status.done}

client = TestClient(app)
print(client.get("/tasks/by-status/done").json())
err = client.get("/tasks/by-status/finished").json()["detail"][0]
print(err["type"], "|", err["msg"])
```

```text
{'status': 'done', 'is_done': True}
enum | Input should be 'todo', 'in_progress' or 'done'
```

The docs page shows a drop-down of the allowed values, and the error message lists them. Inside the function you receive a `Status` member, so you can compare with `is`.

### 2.3 A path that contains slashes

A normal parameter stops at the next `/`. To capture the rest of the path (a file path, for example), add the `:path` converter:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/files/{file_path:path}")
def read_file(file_path: str):
    return {"file_path": file_path}

@app.get("/names/{name}")
def read_name(name: str):
    return {"name": name}

client = TestClient(app)
print(client.get("/files/reports/2026/q3.csv").json())
print(client.get("/names/reports/2026").status_code)
```

```text
{'file_path': 'reports/2026/q3.csv'}
404
```

(If you accept a file path from users, never open it directly. Anyone could send `../../secret`. Validate it, or use an id instead of a path.)

---

## 3. ⚠️ Route order matters

Starlette tries the routes **in the order they were registered** and uses the first one that matches. That produces a classic bug when a fixed path and a parameterised path overlap. Predict what this prints:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/users/{user_id}")
def read_user(user_id: int):
    return {"user_id": user_id}

@app.get("/users/me")
def read_me():
    return {"user": "the current user"}

client = TestClient(app)
r = client.get("/users/me")
print(r.status_code, r.json()["detail"][0]["loc"], r.json()["detail"][0]["type"])
```

```text
422 ['path', 'user_id'] int_parsing
```

`/users/me` matched the **first** route, with `user_id = "me"`, which is not an integer, so you get a `422` and the second route is never tried. The fix is to register the **specific** path first:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/users/me")            # specific routes first
def read_me():
    return {"user": "the current user"}

@app.get("/users/{user_id}")     # general routes after
def read_user(user_id: int):
    return {"user_id": user_id}

client = TestClient(app)
print(client.get("/users/me").json())
print(client.get("/users/7").json())
```

```text
{'user': 'the current user'}
{'user_id': 7}
```

TaskDesk's `app/routers/users.py` follows this rule (`/users/me`, then `""` for the list), and your routers should too.

---

## 4. Query parameters

A function argument that is **not** in the path and is a simple type becomes a **query parameter**: the `?key=value&key2=value2` part of the URL.

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/search")
def search(q: str, limit: int = 10, include_done: bool = False, cursor: str | None = None):
    return {"q": q, "limit": limit, "include_done": include_done, "cursor": cursor}

client = TestClient(app)
print(client.get("/search", params={"q": "invoice"}).json())
print(client.get("/search", params={"q": "invoice", "limit": 5, "include_done": "yes"}).json())
r = client.get("/search")
print(r.status_code, r.json()["detail"][0]["loc"], r.json()["detail"][0]["type"])
```

```text
{'q': 'invoice', 'limit': 10, 'include_done': False, 'cursor': None}
{'q': 'invoice', 'limit': 5, 'include_done': True, 'cursor': None}
422 ['query', 'q'] missing
```

The rules:

| Declaration | Meaning |
|-------------|---------|
| `q: str` | **required** query parameter |
| `limit: int = 10` | optional, default `10`, converted to `int` |
| `cursor: str \| None = None` | optional, may be absent (`None`) |
| `include_done: bool = False` | accepts `true/false`, `1/0`, `yes/no`, `on/off` |

This is the same required / default / nullable logic as Lesson 100, applied to a URL.

### 4.1 Adding rules with `Query`

`Query(...)` is to the query string what `Path(...)` is to the path:

```python
from typing import Annotated
from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/items")
def list_items(
    q: Annotated[str | None, Query(min_length=2, max_length=20, description="Search text")] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
    tags: Annotated[list[str], Query()] = [],
    sort_by: Annotated[str, Query(alias="sort-by", pattern="^(name|price)$")] = "name",
):
    return {"q": q, "limit": limit, "offset": offset, "tags": tags, "sort_by": sort_by}

client = TestClient(app)
print(client.get("/items").json())
print(client.get("/items", params={"q": "pen", "tags": ["red", "blue"], "sort-by": "price"}).json())
for params in ({"q": "x"}, {"limit": 0}, {"limit": 1000}, {"sort-by": "colour"}):
    err = client.get("/items", params=params).json()["detail"][0]
    print(params, "->", err["loc"][1], err["type"])
```

```text
{'q': None, 'limit': 20, 'offset': 0, 'tags': [], 'sort_by': 'name'}
{'q': 'pen', 'limit': 20, 'offset': 0, 'tags': ['red', 'blue'], 'sort_by': 'price'}
{'q': 'x'} -> q string_too_short
{'limit': 0} -> limit greater_than_equal
{'limit': 1000} -> limit less_than_equal
{'sort-by': 'colour'} -> sort-by string_pattern_mismatch
```

Three points to remember:

1. **Lists** need `Query()` explicitly, because without it FastAPI would look for a JSON *body*. The client sends the parameter several times: `?tags=red&tags=blue`.
2. **`alias`** lets the public name differ from the Python name (`sort-by` is not a legal Python identifier).
3. **Unknown query parameters are ignored.** `GET /items?lmit=5` (a typo) silently uses the default limit. For public APIs that is often too forgiving; the next section shows how to forbid it.

### 4.2 One validated object for many query parameters

When an endpoint has many filters, the function signature explodes. Instead, group them in a **Pydantic model** and annotate it with `Query()` (supported by current FastAPI versions). You get all of Lesson 101 (constraints, defaults, `Literal`, `extra="forbid"`) for the whole query string:

```python
from typing import Annotated, Literal
from fastapi import FastAPI, Query
from fastapi.testclient import TestClient
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()

class TaskQuery(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: Literal["todo", "in_progress", "done"] | None = None
    min_priority: Annotated[int, Field(ge=1, le=5)] = 1
    sort: Literal["created_at", "-created_at", "priority", "-priority"] = "-created_at"
    limit: Annotated[int, Field(ge=1, le=100)] = 20
    offset: Annotated[int, Field(ge=0)] = 0

@app.get("/tasks")
def list_tasks(query: Annotated[TaskQuery, Query()]):
    return query

client = TestClient(app)
print(client.get("/tasks").json())
print(client.get("/tasks", params={"status": "done", "limit": 5}).json())
for params in ({"limit": 500}, {"limit": 5, "colour": "red"}, {"sort": "title"}):
    detail = client.get("/tasks", params=params).json()["detail"][0]
    print(params, "->", detail["loc"], detail["type"])
```

```text
{'status': None, 'min_priority': 1, 'sort': '-created_at', 'limit': 20, 'offset': 0}
{'status': 'done', 'min_priority': 1, 'sort': '-created_at', 'limit': 5, 'offset': 0}
{'limit': 500} -> ['query', 'limit'] less_than_equal
{'limit': 5, 'colour': 'red'} -> ['query', 'colour'] extra_forbidden
{'sort': 'title'} -> ['query', 'sort'] literal_error
```

This is exactly how TaskDesk's `GET /projects/{id}/tasks` is built. The typo `colour=red` is now a `422` (`extra_forbidden`), and the model can be reused and unit-tested on its own.

---

## 5. Path + query + body together

A single endpoint can use all three. FastAPI sorts the arguments by the rules you already know:

```python
from typing import Annotated
from fastapi import FastAPI, Path, Query
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()

class TaskUpdate(BaseModel):
    title: str | None = None
    priority: int | None = None

@app.patch("/projects/{project_id}/tasks/{task_id}")
def update_task(
    project_id: Annotated[int, Path(ge=1)],          # from the PATH
    task_id: Annotated[int, Path(ge=1)],             # from the PATH
    changes: TaskUpdate,                              # from the JSON BODY
    notify: bool = False,                             # from the QUERY STRING
):
    return {"project": project_id, "task": task_id, "changes": changes.model_dump(exclude_unset=True), "notify": notify}

client = TestClient(app)
print(client.patch("/projects/1/tasks/9?notify=true", json={"priority": 5}).json())
```

```text
{'project': 1, 'task': 9, 'changes': {'priority': 5}, 'notify': True}
```

| Source | How FastAPI recognises it | Typical use |
|--------|---------------------------|-------------|
| **Path** | name appears in `{...}` | identify **which** resource |
| **Query** | simple type, not in the path | **filter, sort, paginate**, optional flags |
| **Body** | Pydantic model (or `Body(...)`) | the **data** of a create / update |
| **Header** | `Header()` | metadata: auth tokens, request ids, versions |
| **Cookie** | `Cookie()` | browser sessions |

A design rule that will serve you well: **identify with the path, filter with the query, send data in the body.** (Lesson 114 expands on it.)

### 5.1 ⚠️ A silent mistake: a path name that doesn't match the function

What happens if the path says `{id}` but the function argument says `item_id`?

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/items/{id}")
def read_item(item_id: int):                  # name does not match the path
    return {"item_id": item_id}

client = TestClient(app)
r = client.get("/items/5")
print(r.status_code, r.json()["detail"][0]["loc"], r.json()["detail"][0]["type"])
print(client.get("/items/5", params={"item_id": 9}).json())
```

```text
422 ['query', 'item_id'] missing
{'item_id': 9}
```

FastAPI does not complain at start-up. It treats `item_id` as a **required query parameter** (the rule from section 4), and `{id}` as an unused path value. The request `GET /items/5` fails with a puzzling "missing query parameter" error. If you ever see `loc: ["query", ...]` where you expected a path parameter, check that the names match exactly.

---

## 6. Headers and cookies

Headers and cookies are read the same way, with `Header()` and `Cookie()`:

```python
from typing import Annotated
from fastapi import Cookie, FastAPI, Header
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/whoami")
def whoami(
    user_agent: Annotated[str | None, Header()] = None,
    x_request_id: Annotated[str | None, Header()] = None,
    accept_language: Annotated[list[str] | None, Header()] = None,
    session: Annotated[str | None, Cookie()] = None,
):
    return {"user_agent": user_agent, "x_request_id": x_request_id, "accept_language": accept_language, "session": session}

client = TestClient(app)
r = client.get(
    "/whoami",
    headers={"User-Agent": "demo/1.0", "X-Request-ID": "abc-123"},
    cookies={"session": "s3ssion"},
)
print(r.json())
print(client.get("/whoami").json())
```

```text
{'user_agent': 'demo/1.0', 'x_request_id': 'abc-123', 'accept_language': None, 'session': 's3ssion'}
{'user_agent': 'testclient', 'x_request_id': None, 'accept_language': None, 'session': None}
```

Notice that the second call, with no headers at all, still shows `user_agent: 'testclient'`: the test client sends its own `User-Agent`, as a real browser would. Also notice the **name translation**: HTTP header names use hyphens (`X-Request-ID`) and are case-insensitive, while Python names use underscores. FastAPI converts `x_request_id` to `x-request-id` for you. (Use `Header(convert_underscores=False)` to switch it off.) Many real-world headers are read for you by other tools (the `Authorization` header is handled by the security helpers in Lesson 113), but `Header()` is how you read your own custom ones.

---

## 7. Status codes

By default a successful handler returns **200**. Set another status code in the decorator, ideally with the named constants so nobody has to remember numbers:

```python
from fastapi import FastAPI, Response, status
from fastapi.testclient import TestClient

app = FastAPI()
store: dict[int, str] = {}

@app.post("/notes/{note_id}", status_code=status.HTTP_201_CREATED)
def create(note_id: int, text: str):
    store[note_id] = text
    return {"id": note_id}

@app.delete("/notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(note_id: int) -> Response:
    store.pop(note_id, None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@app.post("/notes/{note_id}/archive", status_code=status.HTTP_202_ACCEPTED)
def archive(note_id: int):
    return {"queued": True}

client = TestClient(app)
r = client.post("/notes/1", params={"text": "hi"})
print(r.status_code, r.json())
r = client.delete("/notes/1")
print(r.status_code, repr(r.content))
print(client.post("/notes/2/archive").status_code)
print(status.HTTP_422_UNPROCESSABLE_CONTENT, status.HTTP_404_NOT_FOUND)
```

```text
201 {'id': 1}
204 b''
202
422 404
```

Which code to use is a design decision. The common ones:

| Code | Name | Use when |
|:----:|------|----------|
| 200 | OK | a read or a successful update that returns something |
| 201 | Created | a `POST` made a new resource |
| 202 | Accepted | work was **queued** and is not finished (Lesson 112) |
| 204 | No Content | success with **no body** (typical for `DELETE`) |
| 400 / 422 | Bad request / Unprocessable content | invalid input (FastAPI uses 422 for validation) |
| 401 | Unauthorized | not logged in / bad token (Lesson 113) |
| 403 | Forbidden | logged in, but not allowed |
| 404 | Not Found | no such resource |
| 409 | Conflict | e.g. duplicate e-mail |
| 5xx | server errors | the server's fault |

> **A `204` must have no body.** The example returns an explicit `Response(status_code=204)`. Returning content with a 204 is a protocol violation. In the constant list, `HTTP_422_UNPROCESSABLE_CONTENT` is the current name; the old `HTTP_422_UNPROCESSABLE_ENTITY` still exists but is deprecated, following the rename in the HTTP standard.

---

## 8. `APIRouter`: organising many endpoints

One file with fifty `@app.get` decorators does not scale. FastAPI's answer is the **`APIRouter`**: a mini-application that holds a group of related endpoints. You build routers in separate modules and plug them into the main app.

```python
from fastapi import APIRouter, FastAPI
from fastapi.testclient import TestClient

projects = APIRouter(prefix="/projects", tags=["projects"])

@projects.get("")
def list_projects():
    return ["Website", "Mobile app"]

@projects.get("/{project_id}")
def read_project(project_id: int):
    return {"id": project_id}

tasks = APIRouter(prefix="/tasks", tags=["tasks"])

@tasks.get("/{task_id}")
def read_task(task_id: int):
    return {"id": task_id}

app = FastAPI()
app.include_router(projects, prefix="/api/v1")
app.include_router(tasks, prefix="/api/v1")

client = TestClient(app)
print(client.get("/api/v1/projects").json())
print(client.get("/api/v1/projects/3").json())
print(client.get("/api/v1/tasks/9").json())
print(client.get("/projects").status_code)
print(sorted(app.openapi()["paths"]))
```

```text
['Website', 'Mobile app']
{'id': 3}
{'id': 9}
404
['/api/v1/projects', '/api/v1/projects/{project_id}', '/api/v1/tasks/{task_id}']
```

How the pieces combine: the final path is **`include_router`'s prefix + the router's `prefix` + the decorator's path**. So `/api/v1` + `/projects` + `/{project_id}` = `/api/v1/projects/{project_id}`. Because the router prefix is `/projects`, the list endpoint is declared with an *empty* path `""`, not `"/"`; that avoids a double-slash problem (next section).

An `APIRouter` accepts the same options as the app for the things that apply to a group, so you declare them once:

| Option | Effect on every route in the router |
|--------|-------------------------------------|
| `prefix="/projects"` | prepended to every path |
| `tags=["projects"]` | grouping in `/docs` |
| `dependencies=[Depends(...)]` | run for every route (Lesson 108): e.g. "must be logged in" |
| `responses={404: {...}}` | documented extra responses (Lesson 107) |

### 8.1 Routers inside routers

Routers can include routers. TaskDesk uses this to put every endpoint under `/api/v1` with one line of wiring:

```python
from fastapi import APIRouter, FastAPI
from fastapi.testclient import TestClient

users = APIRouter(prefix="/users", tags=["users"])
@users.get("/me")
def me(): return {"me": True}

projects = APIRouter(prefix="/projects", tags=["projects"])
@projects.get("")
def list_projects(): return []

api_v1 = APIRouter(prefix="/api/v1")
api_v1.include_router(users)
api_v1.include_router(projects)

app = FastAPI()
app.include_router(api_v1)

print(sorted(app.openapi()["paths"]))
print(TestClient(app).get("/api/v1/users/me").json())
```

```text
['/api/v1/projects', '/api/v1/users/me']
{'me': True}
```

Why a version prefix? Lesson 114 explains: when you must break compatibility, you publish `/api/v2` and keep `/api/v1` running for existing clients.

> **A note on introspection.** If you look at `app.routes` in this version of FastAPI you will find placeholder objects for included routers rather than a flat list of routes, because routers are attached lazily. To list endpoints reliably, read `app.openapi()["paths"]`, as the examples above do.

---

## 9. Trailing slashes

`/projects` and `/projects/` are different URLs to a router. FastAPI is forgiving, but the way it forgives is worth seeing:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/projects")
def projects():
    return ["a"]

client = TestClient(app)
r = client.get("/projects/", follow_redirects=False)
print(r.status_code, r.headers["location"])
r = client.get("/projects/")
print(r.status_code, r.json(), r.url.path)
```

```text
307 http://testserver/projects
200 ['a'] /projects
```

A request for `/projects/` (with a slash) to a route declared as `/projects` answers **`307 Temporary Redirect`** to the correct URL. Browsers and `TestClient` follow it, but some HTTP clients drop the request body or the `Authorization` header when they follow a redirect, which produces confusing bugs. The cure is to pick one style and be consistent: **no trailing slash**, in both the routes and the clients. That is why routers declare their list endpoint as `""` and not `"/"`.

---

## 10. Metadata: summary, description, deprecation, names

Decorators accept documentation options. They have no effect on behaviour, only on `/docs` and the OpenAPI document, but good documentation is part of an API's quality.

```python
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

app = FastAPI()

@app.get(
    "/tasks/{task_id}",
    summary="Read one task",
    description="Return a single task **if** you may see it.",
    response_description="The requested task",
    tags=["tasks"],
    operation_id="readTask",
    name="task_detail",
)
def read_task(task_id: int):
    """This docstring is used when `description=` is not given."""
    return {"id": task_id}

@app.get("/old-endpoint", deprecated=True, tags=["legacy"])
def old():
    return "still works"

@app.get("/internal/metrics", include_in_schema=False)
def metrics():
    return {"secret": "not in the docs"}

@app.get("/links")
def links(request: Request):
    return {"detail_url": str(request.url_for("task_detail", task_id=7))}

spec = app.openapi()["paths"]
print(spec["/tasks/{task_id}"]["get"]["operationId"], "|", spec["/tasks/{task_id}"]["get"]["summary"])
print(spec["/old-endpoint"]["get"]["deprecated"])
print("/internal/metrics" in spec)
print(TestClient(app).get("/links").json())
```

```text
readTask | Read one task
True
False
{'detail_url': 'http://testserver/tasks/7'}
```

| Option | Purpose |
|--------|---------|
| `summary`, `description` | the short title and long text shown in `/docs` (the docstring is the fallback description) |
| `tags` | groups endpoints in the UI |
| `deprecated=True` | strikes the endpoint through in `/docs`, still works |
| `include_in_schema=False` | works, but is **hidden** from the documentation |
| `operation_id` | a stable name used by generated client code (default: built from the function name and path) |
| `name` | an internal route name for `request.url_for(...)` so you never hard-code URLs |

---

## 11. Putting it together: the TaskDesk projects router

Everything above appears in `app/routers/projects.py`. Here is a self-contained slice of it, with an in-memory store instead of the database, so you can run and read it in one piece:

```python
from typing import Annotated, Literal
from fastapi import APIRouter, FastAPI, HTTPException, Path, Query, Response, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, ConfigDict, Field

class TaskCreate(BaseModel):
    title: Annotated[str, Field(min_length=1, max_length=200)]
    priority: Annotated[int, Field(ge=1, le=5)] = 3

class TaskQuery(BaseModel):
    model_config = ConfigDict(extra="forbid")
    min_priority: Annotated[int, Field(ge=1, le=5)] = 1
    sort: Literal["priority", "-priority"] = "-priority"
    limit: Annotated[int, Field(ge=1, le=100)] = 20
    offset: Annotated[int, Field(ge=0)] = 0

router = APIRouter(prefix="/projects", tags=["projects"])
TASKS: dict[int, list[dict]] = {1: []}

ProjectId = Annotated[int, Path(ge=1, description="Project id")]

def project_or_404(project_id: int) -> list[dict]:
    if project_id not in TASKS:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Project {project_id} not found")
    return TASKS[project_id]

@router.post("/{project_id}/tasks", status_code=status.HTTP_201_CREATED)
def create_task(project_id: ProjectId, data: TaskCreate):
    tasks = project_or_404(project_id)
    task = {"id": len(tasks) + 1, **data.model_dump()}
    tasks.append(task)
    return task

@router.get("/{project_id}/tasks")
def list_tasks(project_id: ProjectId, query: Annotated[TaskQuery, Query()]):
    tasks = [t for t in project_or_404(project_id) if t["priority"] >= query.min_priority]
    tasks.sort(key=lambda t: t["priority"], reverse=query.sort.startswith("-"))
    return {"items": tasks[query.offset : query.offset + query.limit], "total": len(tasks)}

@router.delete("/{project_id}/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(project_id: ProjectId, task_id: int) -> Response:
    tasks = project_or_404(project_id)
    tasks[:] = [t for t in tasks if t["id"] != task_id]
    return Response(status_code=status.HTTP_204_NO_CONTENT)

app = FastAPI()
app.include_router(router, prefix="/api/v1")
client = TestClient(app)

for title, priority in (("Design", 2), ("Build", 5), ("Test", 4)):
    client.post("/api/v1/projects/1/tasks", json={"title": title, "priority": priority})

print([t["title"] for t in client.get("/api/v1/projects/1/tasks").json()["items"]])
print(client.get("/api/v1/projects/1/tasks", params={"min_priority": 4, "sort": "priority"}).json()["total"])
print(client.get("/api/v1/projects/9/tasks").json())
print(client.get("/api/v1/projects/1/tasks", params={"colour": "red"}).json()["detail"][0]["type"])
print(client.delete("/api/v1/projects/1/tasks/2").status_code, len(client.get("/api/v1/projects/1/tasks").json()["items"]))
```

```text
['Build', 'Test', 'Design']
2
{'detail': 'Project 9 not found'}
extra_forbidden
204 2
```

Read it with the lesson in mind: a router with a prefix, a reusable `ProjectId` type built with `Path`, a query model with `extra="forbid"`, explicit status codes, a helper that raises `404`, and a `204` that returns an empty `Response`. The real file adds a `response_model` to each route (Lesson 107), a logged-in user and a database session as dependencies (Lesson 108), and calls a service layer instead of touching a dictionary (Lesson 116), but the routing skeleton is the same.

---

## ✅ Takeaways

- An endpoint is **method + path + function**. Decorators `@app.get/post/put/patch/delete` register it; `add_api_route` does the same programmatically.
- **Path parameters** (`{name}`) are required, converted and validated by their type; add rules with `Annotated[int, Path(ge=1)]`; use `Enum`/`Literal` for fixed choices, `{x:path}` to capture slashes.
- **Route order matters**: the first match wins, so declare `/users/me` **before** `/users/{user_id}`.
- **Query parameters** are simple-typed arguments not in the path; a default makes them optional; `Query()` adds rules, `list[str]` needs `Query()`, `alias` renames. Unknown query keys are ignored unless you use a **query model** with `extra="forbid"`: `Annotated[Model, Query()]`.
- **Identify with the path, filter with the query, send data in the body.** Headers and cookies use `Header()` / `Cookie()`; `x_request_id` maps to `X-Request-ID`.
- A path name that doesn't match the function argument silently turns the argument into a required **query** parameter.
- Use `status_code=` with the `status` constants (`201` create, `202` queued, `204` no body, `404`, `409`...). `HTTP_422_UNPROCESSABLE_CONTENT` is the current name.
- `APIRouter(prefix, tags, dependencies, responses)` groups endpoints; final path = `include_router` prefix + router prefix + route path. Declare a router's list route as `""`, avoid trailing slashes (a `/x/` request to `/x` is a `307` redirect).
- Metadata (`summary`, `description`, `tags`, `deprecated`, `include_in_schema`, `operation_id`, `name`) improves the docs; `request.url_for(name)` avoids hard-coded URLs. List endpoints reliably with `app.openapi()["paths"]`.

---

## 🎯 Checkpoint 106

**Q1**

```python
# Q1
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/files/{name}")
def a(name: str): return {"route": "a", "name": name}

@app.get("/files/latest")
def b(): return {"route": "b"}

c = TestClient(app)
print(c.get("/files/latest").json())
print(c.get("/files/x/y").status_code)
```

**Q2**

```python
# Q2
from typing import Annotated
from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/s")
def s(q: str, tags: Annotated[list[str], Query()] = [], n: int = 1):
    return {"q": q, "tags": tags, "n": n}

c = TestClient(app)
print(c.get("/s?q=a&tags=x&tags=y&n=3").json())
print(c.get("/s?tags=x").status_code)
print(c.get("/s?q=a&unknown=1").json())
```

**Q3**

```python
# Q3
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/things/{thing_id}/parts/{part}")
def f(thing_id: int, part: str, verbose: bool = False):
    return [thing_id, part, verbose]

c = TestClient(app)
print(c.get("/things/7/parts/bolt?verbose=on").json())
print(c.get("/things/seven/parts/bolt").status_code)
```

**Q4**

```python
# Q4
from fastapi import APIRouter, FastAPI
from fastapi.testclient import TestClient

r = APIRouter(prefix="/orders")

@r.get("/{order_id}")
def one(order_id: int): return order_id

app = FastAPI()
app.include_router(r, prefix="/v2")

c = TestClient(app)
print(c.get("/v2/orders/5").json(), c.get("/orders/5").status_code)
```

**Q5 — explain in words:** Your endpoint is declared `@app.get("/items/{id}")` with the signature `def read(item_id: int)`. `GET /items/5` returns a `422` that complains about a missing **query** parameter. Explain what happened and the fix.

**Q6 — explain in words:** Why should a router declare its list endpoint as `@router.get("")` rather than `@router.get("/")`? What happens to a client that calls `/projects/` when only `/projects` exists?

**Q7 — explain in words:** Give the HTTP method and status code you would choose for: (a) creating a task, (b) deleting a task, (c) starting a long export that will finish later, (d) registering an e-mail that already exists.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{'route': 'a', 'name': 'latest'}
404
```

`/files/latest` matches the first route (`name="latest"`) because it was registered first, so route `b` is unreachable. `/files/x/y` has an extra segment and `{name}` stops at the next slash, so nothing matches: `404`. Declare `/files/latest` first.

**Q2**

```text
{'q': 'a', 'tags': ['x', 'y'], 'n': 3}
422
{'q': 'a', 'tags': [], 'n': 1}
```

Repeating `tags` fills the list; `n` is converted to an int. Without the required `q` the request is a `422`. The unknown parameter is ignored.

**Q3**

```text
[7, 'bolt', True]
422
```

`verbose=on` is accepted as `True`. `"seven"` is not an integer, so the request is rejected with `422`.

**Q4**

```text
5 404
```

The final path is the `include_router` prefix plus the router prefix plus the route path: `/v2/orders/5`. The path without `/v2` does not exist.

**Q5**

The path contains `{id}` but the function argument is called `item_id`, so FastAPI finds no path parameter with that name and treats `item_id` as a required **query** parameter (`?item_id=...`). Fix: make the names identical (`{item_id}` in the path, or `id` in the signature).

**Q6**

With a `prefix="/projects"`, a route declared as `"/"` becomes `/projects/`, and one declared as `""` becomes `/projects`. Using `""` gives the clean, slash-less URL. A client that calls `/projects/` against a route declared as `/projects` receives a `307` redirect; some HTTP clients lose the body or the `Authorization` header on redirect, so be consistent and avoid trailing slashes everywhere.

**Q7**

(a) `POST`, `201 Created`. (b) `DELETE`, `204 No Content`. (c) `POST`, `202 Accepted` (plus a status resource to poll). (d) `POST` (the registration), `409 Conflict`.

</details>

**Next: Lesson 107 — Request and response models. Separate input and output models, `response_model` filtering, partial updates with `PATCH`, forms and file uploads, and custom responses.**

---

# Lesson 107 — Request and Response Models

Every endpoint has two "doors": data comes **in** (the request) and data goes **out** (the response). A beginner's instinct is to use **one** model for both. That works in a tutorial and fails in a real product, because *what a client may send* and *what a client may see* are different things:

| | Creating a user | Reading a user |
|---|---|---|
| `password` | ✅ client sends it | ❌ must **never** come back |
| `id`, `created_at` | ❌ server decides | ✅ client sees it |
| `is_admin` | ❌ client must not choose | ✅ maybe visible |

This lesson is about designing those two doors separately, and about the tools FastAPI gives you to keep them safe: `response_model`, partial updates with `PATCH`, forms and file uploads, and the different kinds of responses.

---

## 1. The leak: what happens with one model

Predict what the client receives:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class User(BaseModel):
    id: int
    email: str
    password_hash: str          # internal secret

DB = {1: User(id=1, email="ada@example.com", password_hash="$argon2id$v=19$...")}

app = FastAPI()

@app.get("/users/{user_id}")
def read_user(user_id: int):
    return DB[user_id]          # returns the whole stored object

print(TestClient(app).get("/users/1").json())
```

```text
{'id': 1, 'email': 'ada@example.com', 'password_hash': '$argon2id$v=19$...'}
```

The hash went straight to the client. FastAPI did exactly what you told it: *return this object*. Nothing in the language stops you from handing out a field you forgot about. This is one of the most common real-world API bugs, and it is the reason for the next idea.

---

## 2. `response_model`: a filter on the way out

Declare the **shape of the response** separately. FastAPI takes whatever your function returns, **validates it against that shape and keeps only the declared fields**:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class UserRead(BaseModel):                 # what clients may see
    id: int
    email: str

class UserInDB(UserRead):                  # what we store (a subclass adds the secret)
    password_hash: str

DB = {1: UserInDB(id=1, email="ada@example.com", password_hash="$argon2id$v=19$...")}
app = FastAPI()

@app.get("/users/{user_id}", response_model=UserRead)     # style 1: in the decorator
def read_user(user_id: int):
    return DB[user_id]

@app.get("/v2/users/{user_id}")                            # style 2: the return annotation
def read_user_v2(user_id: int) -> UserRead:
    return DB[user_id]

@app.get("/v3/users/{user_id}", response_model=UserRead)   # works for dicts too
def read_user_v3(user_id: int):
    return {"id": 1, "email": "ada@example.com", "password_hash": "x", "debug": "also dropped"}

client = TestClient(app)
for url in ("/users/1", "/v2/users/1", "/v3/users/1"):
    print(url.ljust(14), client.get(url).json())
print(sorted(app.openapi()["components"]["schemas"]))
```

```text
/users/1       {'id': 1, 'email': 'ada@example.com'}
/v2/users/1    {'id': 1, 'email': 'ada@example.com'}
/v3/users/1    {'id': 1, 'email': 'ada@example.com'}
['HTTPValidationError', 'UserRead', 'ValidationError']
```

Three things happened:

1. The function returned a `UserInDB` (with the hash) and the client received only `id` and `email`.
2. The **return annotation** `-> UserRead` does the same job as `response_model=UserRead`. Use whichever you prefer; many teams use the annotation because the function is then also type-checked. (If both are given, `response_model` wins.)
3. The OpenAPI schema lists `UserRead` (next to FastAPI's two built-in validation-error schemas) and nothing else: the hash is not even *documented*, so generated client code cannot depend on it.

> **Why does a subclass work?** `UserInDB` *is-a* `UserRead` (Phase 3, inheritance), so it satisfies the declared type, and the extra field is stripped when the response is built. This "base → Read / InDB" family is a very common layout.

### 2.1 The response is *validated*, not just filtered

`response_model` also checks the data you return. If your code returns something that does not fit, FastAPI refuses to send it. That is a **server bug**, so the status is `500`, not `422`:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class ItemRead(BaseModel):
    id: int
    price: float

app = FastAPI()

@app.get("/items/ok", response_model=ItemRead)
def ok():
    return {"id": "7", "price": "9.5"}         # strings are coerced, like any Pydantic input

@app.get("/items/broken", response_model=ItemRead)
def broken():
    return {"id": 7}                             # price is missing: a bug in OUR code

client = TestClient(app, raise_server_exceptions=False)   # return the 500 instead of re-raising it
print(client.get("/items/ok").json())
r = client.get("/items/broken")
print(r.status_code, r.text)
```

```text
{'id': 7, 'price': 9.5}
500 Internal Server Error
```

The client only sees a generic `Internal Server Error` (never your internals). In a real app Lesson 110 shows how to log it and format the error. Treat this as a feature: it is a safety net that catches a half-built response *before* it reaches a customer.

### 2.2 Returning database objects: `from_attributes`

SQLAlchemy rows (Lesson 116) are normal Python objects with attributes, not dictionaries. Lesson 103 introduced `from_attributes=True`; this is where it earns its keep, because FastAPI builds the response model from the returned object's attributes:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, ConfigDict

class UserRow:                                   # imagine this is an ORM object
    def __init__(self, id, email, password_hash):
        self.id, self.email, self.password_hash = id, email, password_hash

class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: str

app = FastAPI()

@app.get("/users/1", response_model=UserRead)
def read_user():
    return UserRow(1, "ada@example.com", "secret-hash")

print(TestClient(app).get("/users/1").json())
```

```text
{'id': 1, 'email': 'ada@example.com'}
```

That is why TaskDesk has an `ORMModel` base class with `from_attributes=True`, and every `...Read` schema inherits from it.

---

## 3. The model family: Create / Read / Update

A resource usually needs **three** shapes. Learn this pattern; you will write it for every resource:

| Model | Direction | Contains | TaskDesk example |
|-------|-----------|----------|------------------|
| `XCreate` | in (`POST`) | only what the client chooses; required fields required | `TaskCreate` |
| `XUpdate` | in (`PATCH`) | every field **optional** | `TaskUpdate` |
| `XRead` | out | what the client may see, including server-made fields | `TaskRead` |

```python
from datetime import datetime, UTC
from typing import Annotated
from fastapi import FastAPI, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

class NoteCreate(BaseModel):
    title: Annotated[str, Field(min_length=1, max_length=80)]
    body: str = ""

class NoteRead(BaseModel):
    id: int
    title: str
    body: str
    created_at: datetime

app = FastAPI()
NOTES: list[dict] = []

@app.post("/notes", response_model=NoteRead, status_code=status.HTTP_201_CREATED)
def create_note(data: NoteCreate):
    note = {"id": len(NOTES) + 1, **data.model_dump(), "created_at": datetime.now(UTC)}
    NOTES.append(note)
    return note

client = TestClient(app)
r = client.post("/notes", json={"title": "Buy milk", "id": 999, "created_at": "2000-01-01T00:00:00Z"})
body = r.json()
print(r.status_code, body["id"], body["title"], body["created_at"].startswith("2000"))
```

```text
201 1 Buy milk False
```

The client tried to choose its own `id` and `created_at` (the last value printed is `False`: the stored timestamp is **not** the year-2000 one the client sent). They were **ignored**, because `NoteCreate` has no such fields and Pydantic skips unknown input by default (Lesson 101's `extra="ignore"`). Two design choices here, both valid:

- **Ignore** unknown input (the default): forgiving; the example above.
- **Reject** it with `model_config = ConfigDict(extra="forbid")`: strict; the client learns immediately that `id` is not accepted. Public APIs often prefer this for catching typos (`"tilte": "..."`).

---

## 4. Partial updates: `PUT` vs `PATCH`, and the `exclude_unset` rule

- **`PUT`** means *replace the whole resource*; the client sends every field.
- **`PATCH`** means *change just these fields*; the client sends only what changes.

`PATCH` is what front-ends usually want, and it hides one subtle problem. In an update model all fields are optional (`= None`), so when the client sends `{"priority": 5}` the other fields are `None`. But `None` could mean two different things:

| Client sent | Meaning | Model sees |
|-------------|---------|------------|
| (field absent) | "leave it alone" | `None` (default) |
| `"due_date": null` | "clear it" | `None` (explicit) |

They look identical unless you ask Pydantic which fields were actually **provided**. That is `model_fields_set`, and `model_dump(exclude_unset=True)` uses it (Lesson 103). Predict the output of the wrong and the right way:

```python
from datetime import date
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class TaskUpdate(BaseModel):
    title: str | None = None
    priority: int | None = None
    due_date: date | None = None

TASK = {"title": "Write docs", "priority": 3, "due_date": "2026-11-01"}
app = FastAPI()

@app.patch("/wrong")
def wrong(changes: TaskUpdate):
    task = dict(TASK)
    task.update(changes.model_dump())                     # includes the defaults!
    return task

@app.patch("/right")
def right(changes: TaskUpdate):
    task = dict(TASK)
    task.update(changes.model_dump(exclude_unset=True))   # only what the client sent
    return task

client = TestClient(app)
print("wrong      ", client.patch("/wrong", json={"priority": 5}).json())
print("right      ", client.patch("/right", json={"priority": 5}).json())
print("right+clear", client.patch("/right", json={"due_date": None}).json())
```

```text
wrong       {'title': None, 'priority': 5, 'due_date': None}
right       {'title': 'Write docs', 'priority': 5, 'due_date': '2026-11-01'}
right+clear {'title': 'Write docs', 'priority': 3, 'due_date': None}
```

The "wrong" version wiped `title` and `due_date`, because the unsent fields were filled with `None` and then written. The "right" version changes only `priority`, and still allows an explicit `null` to clear `due_date`. **Always use `exclude_unset=True` for `PATCH`.** (Not `exclude_none=True`: that would make it impossible to clear a field.)

### 4.1 ⚠️ A trap that TaskDesk really had: `null` for a required field

`title: str | None = None` says "`title` may be omitted *and* may be explicitly `null`". But a task **must** have a title. With the "right" code above, `{"title": null}` is accepted and would try to write `NULL` into a `NOT NULL` database column. While building TaskDesk this surfaced as a `500` from the database layer (`IntegrityError`). The input model must say "you may omit this, but you may not null it". A small base class does that:

```python
from typing import ClassVar, Self
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, model_validator

class PatchModel(BaseModel):
    """Every field may be omitted, but the listed ones may never be set to null."""
    non_nullable: ClassVar[frozenset[str]] = frozenset()

    @model_validator(mode="after")
    def _reject_explicit_null(self) -> Self:
        for name in sorted(self.model_fields_set & self.non_nullable):
            if getattr(self, name) is None:
                raise ValueError(f"{name} cannot be null (omit it to leave it unchanged)")
        return self

class TaskUpdate(PatchModel):
    non_nullable = frozenset({"title", "priority"})
    title: str | None = None
    priority: int | None = None
    description: str | None = None            # this one MAY be cleared

app = FastAPI()

@app.patch("/tasks/1")
def patch(changes: TaskUpdate):
    return changes.model_dump(exclude_unset=True)

client = TestClient(app)
print(client.patch("/tasks/1", json={"description": None}).json())
print(client.patch("/tasks/1", json={"priority": 5}).json())
r = client.patch("/tasks/1", json={"title": None})
print(r.status_code, r.json()["detail"][0]["msg"])
```

```text
{'description': None}
{'priority': 5}
422 Value error, title cannot be null (omit it to leave it unchanged)
```

How it works: `model_fields_set` is the set of field names the client actually sent; intersecting it with `non_nullable` finds "sent, and forbidden to be null", and the check only fires for those. `ClassVar` tells Pydantic that `non_nullable` is a plain class attribute, not a model field (Lesson 102). TaskDesk's `TaskUpdate` and `ProjectUpdate` use exactly this class, and the test-suite has a test for each rule.

> **A bug this lesson found.** The first version of TaskDesk had no `PatchModel`, and sending `{"status": null}` gave a `500`. A real project's tests are only as good as the cases someone thought of; "send `null` for every field" belongs in the checklist for every `PATCH` endpoint.

---

## 5. Body details

### 5.1 One model = the whole body; several = nested by name

With one Pydantic model, the JSON body **is** that model. With two or more, FastAPI expects the JSON to hold each one under its parameter name:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Item(BaseModel):
    name: str

class Buyer(BaseModel):
    email: str

app = FastAPI()

@app.post("/one")
def one(item: Item):
    return item

@app.post("/two")
def two(item: Item, buyer: Buyer):
    return {"item": item, "buyer": buyer}

client = TestClient(app)
print(client.post("/one", json={"name": "pen"}).json())
print(client.post("/two", json={"item": {"name": "pen"}, "buyer": {"email": "a@b.c"}}).json())
print(client.post("/two", json={"name": "pen"}).json()["detail"][0]["loc"])
```

```text
{'name': 'pen'}
{'item': {'name': 'pen'}, 'buyer': {'email': 'a@b.c'}}
['body', 'item']
```

(The third call reports the *first* missing piece, `['body', 'item']`: with two models, FastAPI looks for `item` first.)

### 5.2 `Body(embed=True)`: wrap a single model too

If you want a single model nested under its name as well (so adding a second parameter later does not change the JSON shape), use `embed`:

```python
from typing import Annotated
from fastapi import Body, FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Item(BaseModel):
    name: str

app = FastAPI()

@app.post("/items")
def create(item: Annotated[Item, Body(embed=True)]):
    return item

client = TestClient(app)
print(client.post("/items", json={"item": {"name": "pen"}}).json())
print(client.post("/items", json={"name": "pen"}).status_code)
```

```text
{'name': 'pen'}
422
```

### 5.3 Lists, scalars and bulk bodies

The body may be a JSON array. A single scalar in the body needs `Body()` (otherwise FastAPI would read it from the query string):

```python
from typing import Annotated
from fastapi import Body, FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Tag(BaseModel):
    name: str

app = FastAPI()

@app.post("/tags/bulk")
def bulk(tags: list[Tag]):
    return {"count": len(tags), "names": [t.name for t in tags]}

@app.post("/vote")
def vote(item_id: int, score: Annotated[int, Body(ge=1, le=5)]):
    return {"item_id": item_id, "score": score}

client = TestClient(app)
print(client.post("/tags/bulk", json=[{"name": "a"}, {"name": "b"}]).json())
print(client.post("/vote?item_id=3", json=5).json())
bad = client.post("/tags/bulk", json=[{"name": "a"}, {"nom": "b"}]).json()["detail"][0]
print(bad["loc"], bad["type"])
```

```text
{'count': 2, 'names': ['a', 'b']}
{'item_id': 3, 'score': 5}
['body', 1, 'name'] missing
```

Notice `loc` `['body', 1, 'name']`: the index `1` pinpoints the second element of the list. This is the nested-model path logic from Lesson 101.

### 5.4 Examples in the documentation

Good docs show a realistic example. Put it on the model, and it appears in `/docs` as the pre-filled request:

```python
from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field

class TaskCreate(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={"examples": [{"title": "Prepare release notes", "priority": 4}]}
    )
    title: Annotated[str, Field(min_length=1, max_length=200, examples=["Fix login bug"])]
    priority: Annotated[int, Field(ge=1, le=5, description="1 = lowest, 5 = highest")] = 3

schema = TaskCreate.model_json_schema()
print(schema["examples"])
print(schema["properties"]["title"]["examples"], schema["properties"]["priority"]["description"])
```

```text
[{'priority': 4, 'title': 'Prepare release notes'}]
['Fix login bug'] 1 = lowest, 5 = highest
```

---

## 6. The shape of a list response: `list[X]` and `Page[X]`

For collections, the response model is just a type:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Page[T](BaseModel):                      # the generic model from Lesson 102
    items: list[T]
    total: int
    limit: int
    offset: int

class TagRead(BaseModel):
    name: str

app = FastAPI()
TAGS = [{"name": n, "internal": True} for n in "abcde"]

@app.get("/tags", response_model=list[TagRead])
def plain_list():
    return TAGS

@app.get("/tags/paged", response_model=Page[TagRead])
def paged(limit: int = 2, offset: int = 0):
    return {"items": TAGS[offset : offset + limit], "total": len(TAGS), "limit": limit, "offset": offset}

client = TestClient(app)
print(client.get("/tags").json()[:2])
print(client.get("/tags/paged", params={"limit": 2, "offset": 2}).json())
print(sorted(app.openapi()["components"]["schemas"]))
```

```text
[{'name': 'a'}, {'name': 'b'}]
{'items': [{'name': 'c'}, {'name': 'd'}], 'total': 5, 'limit': 2, 'offset': 2}
['HTTPValidationError', 'Page_TagRead_', 'TagRead', 'ValidationError']
```

A bare list is simple but cannot grow: later you cannot add a `total` without breaking every client that expects an array. A **wrapper object** (`Page[T]`) leaves room to add fields (a `next` link, a count) without breaking anyone. TaskDesk's task listing returns `Page[TaskRead]`. Notice that the OpenAPI document registers a concrete schema called `Page_TagRead_` for the generic page: the generic is turned into a real documented type.

---

## 7. `response_model` options: leaving out defaults and nulls

Sometimes you want a smaller response. These decorator options mirror the `model_dump` flags from Lesson 103:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Profile(BaseModel):
    name: str
    bio: str | None = None
    theme: str = "light"
    nickname: str | None = None

app = FastAPI()
ADA = Profile(name="Ada", bio="Mathematician")

@app.get("/full", response_model=Profile)
def full(): return ADA

@app.get("/no-none", response_model=Profile, response_model_exclude_none=True)
def no_none(): return ADA

@app.get("/unset", response_model=Profile, response_model_exclude_unset=True)
def unset(): return ADA

@app.get("/some", response_model=Profile, response_model_include={"name", "theme"})
def some(): return ADA

client = TestClient(app)
for path in ("/full", "/no-none", "/unset", "/some"):
    print(path.ljust(9), client.get(path).json())
```

```text
/full     {'name': 'Ada', 'bio': 'Mathematician', 'theme': 'light', 'nickname': None}
/no-none  {'name': 'Ada', 'bio': 'Mathematician', 'theme': 'light'}
/unset    {'name': 'Ada', 'bio': 'Mathematician'}
/some     {'name': 'Ada', 'theme': 'light'}
```

| Option | Effect |
|--------|--------|
| `response_model_exclude_none=True` | drop fields whose value is `None` |
| `response_model_exclude_unset=True` | drop fields never set (defaults that were not provided) |
| `response_model_exclude_defaults=True` | drop fields equal to their default |
| `response_model_include={...}` / `response_model_exclude={...}` | pick or remove named fields |

Use these sparingly. A **stable shape** (the same keys every time) is easier for clients to consume than one that changes with the data; prefer designing a separate, smaller model over trimming a big one with flags.

---

## 8. Telling the docs about other responses

A route can return different things: a success body, or an error such as `404`. The `responses=` option adds the extras to the documentation (it does not change behaviour):

```python
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

class ItemRead(BaseModel):
    id: int

class ErrorOut(BaseModel):
    detail: str

app = FastAPI()

@app.get(
    "/items/{item_id}",
    response_model=ItemRead,
    responses={404: {"model": ErrorOut, "description": "No such item"}},
)
def read_item(item_id: int):
    if item_id != 1:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": 1}

client = TestClient(app)
print(client.get("/items/1").json(), client.get("/items/2").json())
docs = app.openapi()["paths"]["/items/{item_id}"]["get"]["responses"]
print(sorted(docs), docs["404"]["description"])
```

```text
{'id': 1} {'detail': 'Item not found'}
['200', '404', '422'] No such item
```

Now a client developer reading `/docs` sees both the `200` shape and the `404` shape. In TaskDesk the shared error envelope (Lesson 110) is documented this way, once, on the router.

---

## 9. Controlling status, headers and cookies from inside the function

Add a parameter annotated `Response` and FastAPI gives you the *outgoing* response object to modify. The returned data still goes through `response_model`:

```python
from fastapi import FastAPI, Response, status
from fastapi.testclient import TestClient
from pydantic import BaseModel

class NoteRead(BaseModel):
    id: int
    text: str

app = FastAPI()
NOTES: dict[int, str] = {}

@app.put("/notes/{note_id}", response_model=NoteRead)
def put_note(note_id: int, text: str, response: Response):
    created = note_id not in NOTES
    NOTES[note_id] = text
    response.status_code = status.HTTP_201_CREATED if created else status.HTTP_200_OK
    response.headers["Location"] = f"/notes/{note_id}"
    response.headers["X-Created"] = str(created).lower()
    response.set_cookie("last_note", str(note_id), httponly=True, samesite="lax")
    return {"id": note_id, "text": text, "ignored": "filtered out"}

client = TestClient(app)
r1 = client.put("/notes/5", params={"text": "first"})
r2 = client.put("/notes/5", params={"text": "second"})
print(r1.status_code, r1.headers["location"], r1.headers["x-created"], r1.json())
print(r2.status_code, r2.headers["x-created"])
print(r1.headers["set-cookie"])
```

```text
201 /notes/5 true {'id': 5, 'text': 'first'}
200 false
last_note=5; HttpOnly; Path=/; SameSite=lax
```

This is how TaskDesk's export endpoint sets `Location: /api/v1/jobs/<id>` on its `202 Accepted` response. The cookie flags matter in real life: `httponly` hides it from JavaScript, `samesite` limits cross-site sending.

---

## 10. Other kinds of response

By default FastAPI turns what you return into **JSON**. For anything else, return a response class directly (it bypasses `response_model`) or set the default with `response_class=`:

```python
from fastapi import FastAPI
from fastapi.responses import (
    HTMLResponse, JSONResponse, PlainTextResponse, RedirectResponse, StreamingResponse,
)
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/json")
def j():
    return JSONResponse({"a": 1}, status_code=202, headers={"X-Demo": "yes"})

@app.get("/text", response_class=PlainTextResponse)
def text():
    return "plain words"

@app.get("/html", response_class=HTMLResponse)
def html():
    return "<h1>Hello</h1>"

@app.post("/old-place")
def moved():
    return RedirectResponse("/text", status_code=303)       # 303: "now GET the other URL"

def rows():
    yield "id,title\n"
    for i in range(1, 4):
        yield f"{i},Task {i}\n"

@app.get("/export.csv")
def export():
    return StreamingResponse(rows(), media_type="text/csv",
                             headers={"Content-Disposition": 'attachment; filename="tasks.csv"'})

client = TestClient(app)
r = client.get("/json");         print(r.status_code, r.headers["x-demo"], r.json())
r = client.get("/text");         print(r.headers["content-type"], r.text)
r = client.get("/html");         print(r.headers["content-type"], r.text)
r = client.post("/old-place", follow_redirects=False); print(r.status_code, r.headers["location"])
r = client.get("/export.csv");   print(r.headers["content-type"], repr(r.text))
```

```text
202 yes {'a': 1}
text/plain; charset=utf-8 plain words
text/html; charset=utf-8 <h1>Hello</h1>
303 /text
text/csv; charset=utf-8 'id,title\n1,Task 1\n2,Task 2\n3,Task 3\n'
```

| Class | Use for |
|-------|---------|
| `JSONResponse` | JSON with a custom status/headers |
| `PlainTextResponse`, `HTMLResponse` | text and web pages |
| `RedirectResponse` | send the client elsewhere (`307` default, `303` after a `POST`) |
| `FileResponse` | send a file from disk efficiently |
| `StreamingResponse` | large or generated data, sent piece by piece (a generator) |

`StreamingResponse` takes any iterator. The CSV above is produced row by row, so even a million-row export would not need to sit in memory. Lesson 111 uses the async version for live event streams.

> **Rule of thumb.** If you return a response object yourself, `response_model` is **not applied**; you are now responsible for what is in it. Prefer returning plain data and letting FastAPI build the response, and reach for response classes only when you need something JSON cannot express.

---

## 11. Forms

Browsers' HTML forms and OAuth2 token requests (Lesson 113) send `application/x-www-form-urlencoded` data, not JSON. Declare the fields with `Form()`:

```python
from typing import Annotated
from fastapi import FastAPI, Form
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()

@app.post("/login")
def login(username: Annotated[str, Form()], password: Annotated[str, Form(min_length=8)]):
    return {"username": username, "password_length": len(password)}

class Feedback(BaseModel):                     # a whole form as one model
    email: str
    rating: int

@app.post("/feedback")
def feedback(data: Annotated[Feedback, Form()]):
    return data

client = TestClient(app)
print(client.post("/login", data={"username": "ada", "password": "correct-horse"}).json())
err = client.post("/login", json={"username": "ada", "password": "correct-horse"}).json()["detail"][0]
print(err["loc"], err["type"])
print(client.post("/feedback", data={"email": "a@b.c", "rating": "5"}).json())
```

```text
{'username': 'ada', 'password_length': 13}
['body', 'username'] missing
{'email': 'a@b.c', 'rating': 5}
```

A JSON body cannot be read as a form: the second call fails with `missing`, because FastAPI looks for the fields in the form data (reported under `body`) and finds none. (Forms need the `python-multipart` package, which `fastapi[standard]` installs.) A single endpoint cannot accept both a JSON body and form fields; HTTP does not allow mixing the two encodings.

---

## 12. File uploads

Uploads use `multipart/form-data`. There are two ways to receive a file:

```python
from typing import Annotated
from fastapi import FastAPI, File, UploadFile
from fastapi.testclient import TestClient

app = FastAPI()

@app.post("/upload/bytes")
def upload_bytes(data: Annotated[bytes, File()]):
    return {"size": len(data)}                                  # whole file in memory

@app.post("/upload")
async def upload(file: UploadFile, note: str = ""):
    content = await file.read()                                 # async API
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size": len(content),
        "first_line": content.decode().splitlines()[0],
        "note": note,
    }

@app.post("/upload/many")
async def upload_many(files: list[UploadFile]):
    return [f.filename for f in files]

client = TestClient(app)
print(client.post("/upload/bytes", files={"data": ("a.bin", b"12345")}).json())
r = client.post("/upload", files={"file": ("tasks.csv", b"id,title\n1,Task 1\n", "text/csv")}, data={"note": "monthly"})
print(r.json())
print(client.post("/upload/many", files=[("files", ("a.txt", b"a")), ("files", ("b.txt", b"b"))]).json())
```

```text
{'size': 5}
{'filename': 'tasks.csv', 'content_type': 'text/csv', 'size': 18, 'first_line': 'id,title', 'note': ''}
['a.txt', 'b.txt']
```

| | `bytes = File()` | `UploadFile` |
|---|---|---|
| Whole file in memory? | **yes** | no: large files spill to a temp file on disk |
| Metadata (name, type) | no | `filename`, `content_type` |
| Best for | tiny files | almost everything |

Upload hygiene for a real service (not shown in code, but write it down): **limit the size**, **check the content type and the real contents** (the client-supplied `filename` and `content_type` can lie), and **never use the client's filename as a path** (see the `../../` warning in Lesson 106). Store uploads under names you generate.

---

## 13. Where this appears in TaskDesk

| Idea | Where |
|------|-------|
| Separate Create / Read / Update | `app/schemas.py`: `TaskCreate`, `TaskRead`, `TaskUpdate`, `UserCreate`, `UserRead` |
| Passwords never leave the server | `UserRead` has no password field; `User.hashed_password` exists only on the ORM model |
| `from_attributes` | `ORMModel`, base of every `...Read` schema |
| `response_model` on every route | `response_model=TaskRead`, `list[ProjectRead]`, `Page[TaskRead]` |
| `PATCH` with `exclude_unset` | `update_task` in `app/services/tasks.py` |
| Null-protection for required fields | `PatchModel` in `app/schemas.py`, tested in `tests/test_projects_and_tasks.py` |
| Status codes and a `204` without body | `create_*` → 201, `delete_*` → 204, `export` → 202 + `Location` header |
| Forms | `POST /auth/token` takes `OAuth2PasswordRequestForm` (Lesson 113) |

Open `app/schemas.py` and read it top to bottom; every model in it is one you now understand.

---

## ✅ Takeaways

- Use **different models for input and output**. What a client may send is not what it may see. A `Create` / `Read` / `Update` trio per resource is the standard layout.
- `response_model=X` (or the return annotation `-> X`) **filters** the response to `X`'s fields and **validates** it. Extra fields (such as a password hash) are dropped and not documented; a return value that does not fit is a `500`, because it is the server's bug.
- Returning ORM objects needs `from_attributes=True` on the response model.
- `PATCH` must use `model_dump(exclude_unset=True)` so "absent" (leave alone) and `null` (clear it) are told apart. Add a rule for fields that may be omitted but **not** nulled; test `null` for every field.
- One body model is the whole JSON body; several are nested under their parameter names; `Body(embed=True)` forces nesting; `list[Model]` accepts an array; a single scalar in the body needs `Body()`.
- For collections, prefer a wrapper such as `Page[T]` over a bare list so you can add fields without breaking clients.
- `response_model_exclude_none/unset/defaults/include/exclude` trim output; a **stable shape** is usually better.
- `responses={404: {"model": ErrorOut}}` documents extra responses. A `Response` parameter lets you set status, headers and cookies.
- Return `JSONResponse`, `PlainTextResponse`, `HTMLResponse`, `RedirectResponse`, `FileResponse` or `StreamingResponse` for non-default output; `response_model` is **not** applied to them.
- Forms need `Form()`, uploads need `UploadFile` / `File()`; both need `python-multipart`. Never trust the client's filename or content type.

---

## 🎯 Checkpoint 107

**Q1**

```python
# Q1
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Public(BaseModel):
    name: str

class Private(Public):
    token: str

app = FastAPI()

@app.get("/me", response_model=Public)
def me():
    return Private(name="Ada", token="abc")

print(TestClient(app).get("/me").json())
```

**Q2**

```python
# Q2
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Settings(BaseModel):
    theme: str | None = None
    page_size: int | None = None

STATE = {"theme": "dark", "page_size": 20}
app = FastAPI()

@app.patch("/settings")
def patch(changes: Settings):
    STATE.update(changes.model_dump(exclude_unset=True))
    return STATE

c = TestClient(app)
print(c.patch("/settings", json={"page_size": 50}).json())
print(c.patch("/settings", json={"theme": None}).json())
print(c.patch("/settings", json={}).json())
```

**Q3**

```python
# Q3
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Out(BaseModel):
    id: int
    label: str | None = None

app = FastAPI()

@app.get("/a", response_model=Out)
def a(): return {"id": 1}

@app.get("/b", response_model=Out, response_model_exclude_unset=True)
def b(): return {"id": 1}

@app.get("/c", response_model=Out)
def c(): return {"label": "x"}

client = TestClient(app, raise_server_exceptions=False)
print(client.get("/a").json())
print(client.get("/b").json())
print(client.get("/c").status_code)
```

**Q4**

```python
# Q4
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class A(BaseModel):
    x: int

class B(BaseModel):
    y: int

app = FastAPI()

@app.post("/one")
def one(a: A): return a

@app.post("/two")
def two(a: A, b: B): return [a, b]

c = TestClient(app)
print(c.post("/one", json={"x": 1}).status_code)
print(c.post("/two", json={"x": 1, "y": 2}).status_code)
print(c.post("/two", json={"a": {"x": 1}, "b": {"y": 2}}).json())
```

**Q5 — explain in words:** Why is it a mistake to use the same Pydantic model for creating a user and for returning a user? Name two fields that cause trouble.

**Q6 — explain in words:** A client sends `PATCH /tasks/1` with `{"due_date": null}`. Your handler uses `model_dump(exclude_unset=True)`. What happens to `due_date`, and how is that different from the client sending `{}`?

**Q7 — explain in words:** When would you choose `StreamingResponse` over returning a list, and why does returning `StreamingResponse` bypass `response_model`?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{'name': 'Ada'}
```

`Private` is-a `Public`, so it satisfies the declared model, and `response_model` drops the extra `token` field.

**Q2**

```text
{'theme': 'dark', 'page_size': 50}
{'theme': None, 'page_size': 50}
{'theme': None, 'page_size': 50}
```

The first call changes only `page_size`. The second sets `theme` to `None` (an explicit `null` counts as "provided", so it is applied). The empty object changes nothing, because no field was set.

**Q3**

```text
{'id': 1, 'label': None}
{'id': 1}
500
```

`/a` returns the default `label: null`; `/b` leaves the unset `label` out; `/c` returns data that does not fit (`id` missing), which is the server's mistake, so the status is `500`.

**Q4**

```text
200
422
[{'x': 1}, {'y': 2}]
```

One model: the JSON is the model itself. With two models the JSON must be nested under `a` and `b`, so the flat form fails with `422`.

**Q5**

The two directions need different fields. On create the client supplies `password` (which must never be returned); on read the server supplies `id` and `created_at` (which the client must not choose). A single model either leaks the password or lets clients set server-controlled fields (or makes you mark everything optional). Use `UserCreate` and `UserRead`.

**Q6**

`due_date` was provided as `null`, so it is in the set of provided fields and the handler sets it to `None`: the due date is **cleared**. With `{}` nothing was provided, so nothing changes. `exclude_unset=True` is what separates the two.

**Q7**

When the data is large or produced gradually (a big CSV export, a log tail, a live event stream), so it should be sent piece by piece instead of being built in memory first. A response object is already the final HTTP response, so FastAPI sends it as is and there is nothing for `response_model` to filter or validate; you must make sure it contains nothing private.

</details>

**Next: Lesson 108 — Dependency injection. `Depends`, reusable dependencies, `yield` for set-up and clean-up, sub-dependencies, class dependencies, and overriding them in tests.**

---

# Lesson 108 — Dependency Injection

**Dependency injection** (DI) is the feature that turns FastAPI from "a way to write endpoints" into "a way to build a *system*". Almost everything that makes a real API real is a dependency: the database session, the logged-in user, the settings object, permission checks, pagination parameters, rate limits.

The name sounds heavy, so start with the idea in plain words.

> **Analogy: ordering at a restaurant.** You do not walk into the kitchen, find the ingredients and cook. You tell the waiter *what you need* ("a table for two, the soup") and it **arrives**. Your endpoint is the diner: it **declares what it needs** in its parameter list, and FastAPI is the waiter that **prepares and delivers** each item before the function starts.

Two words to learn:

- A **dependency** is anything your endpoint needs that is *not* the raw request data: a session, a user, a settings object.
- **Injection** means you do not create it yourself; it is *handed to you* as an argument.

In FastAPI a dependency is just a **callable** (a function or a class, Phase 3) that you name with `Depends(...)`.

---

## 1. The problem: the same code in every endpoint

Imagine fifty endpoints that each need pagination, a database session and the logged-in user. Without DI every one starts with the same dozen lines:

```text
def list_orders(skip, limit, authorization, ...):
    token = parse_header(authorization)        # copied into 50 places
    user  = find_user(token)                   # copied into 50 places
    if user is None: raise ...                 # copied into 50 places
    session = open_session()                   # copied, and easy to forget to close
    ...
```

Copy-paste means bugs get fixed in 49 of 50 places. DI lets you write each piece **once** and *declare* it where needed.

---

## 2. Your first dependency

A dependency is a function. Its **parameters** are declared exactly like an endpoint's (path, query, header...), and FastAPI reads and validates them for you. What it **returns** is what your endpoint receives:

```python
from typing import Annotated
from fastapi import Depends, FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()

def paging(
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> dict:
    return {"skip": skip, "limit": limit}

@app.get("/users")
def users(p: Annotated[dict, Depends(paging)]):
    return {"route": "users", **p}

@app.get("/orders")
def orders(p: Annotated[dict, Depends(paging)]):
    return {"route": "orders", **p}

client = TestClient(app)
print(client.get("/users").json())
print(client.get("/orders?skip=20&limit=5").json())
err = client.get("/orders?limit=0").json()["detail"][0]
print(err["loc"], err["type"])
print(sorted(p["name"] for p in app.openapi()["paths"]["/users"]["get"]["parameters"]))
```

```text
{'route': 'users', 'skip': 0, 'limit': 10}
{'route': 'orders', 'skip': 20, 'limit': 5}
['query', 'limit'] greater_than_equal
['limit', 'skip']
```

What to notice:

1. Neither endpoint declares `skip` or `limit`, yet both accept and **validate** them: the rules live in one place.
2. The dependency's parameters appear in the **documentation** of every endpoint that uses it.
3. A validation failure inside a dependency is the same kind of `422` you already know.
4. You pass the function **itself** to `Depends`, never a call: `Depends(paging)`, not `Depends(paging())`. FastAPI calls it for you, once per request.

### 2.1 Name the pair once: an `Annotated` alias

`Annotated[dict, Depends(paging)]` is long, and you would repeat it everywhere. Give it a name (Lesson 101's reusable-type trick). This is exactly what TaskDesk does:

```python
from typing import Annotated
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

def get_greeting() -> str:
    return "hello"

GreetingDep = Annotated[str, Depends(get_greeting)]      # the reusable name

app = FastAPI()

@app.get("/a")
def a(greeting: GreetingDep): return {"a": greeting}

@app.get("/b")
def b(greeting: GreetingDep): return {"b": greeting}

client = TestClient(app)
print(client.get("/a").json(), client.get("/b").json())
```

```text
{'a': 'hello'} {'b': 'hello'}
```

`SessionDep`, `SettingsDep`, `CurrentUser`, `AdminUser` in `app/deps.py` are all aliases of this kind. The endpoint signature then reads like a sentence: *"I need a session and the current user"*.

---

## 3. Classes as dependencies

Any callable works, and a **class is callable** (calling it builds an object). FastAPI reads the `__init__` parameters the same way it reads a function's:

```python
from typing import Annotated
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

class Pager:
    def __init__(self, skip: int = 0, limit: int = 10):
        self.skip = skip
        self.limit = limit

    def slice(self, items: list) -> list:
        return items[self.skip : self.skip + self.limit]

app = FastAPI()

@app.get("/numbers")
def numbers(pager: Annotated[Pager, Depends()]):         # Depends() with no argument:
    return pager.slice(list(range(100)))                  # "build the annotated class"

client = TestClient(app)
print(client.get("/numbers?skip=3&limit=4").json())
```

```text
[3, 4, 5, 6]
```

`Depends()` with no argument means "use the annotated type itself as the dependency". A class is a good fit when the dependency has *behaviour* as well as data (here `slice`).

---

## 4. Sub-dependencies: dependencies that need dependencies

A dependency can declare its own dependencies, which can declare theirs. FastAPI resolves the whole **tree** from the leaves upward. This is how "who is the current user?" is built:

```text
   get_token   ← reads the Authorization header
       ↑
   get_user    ← finds the user for that token
       ↑
   admin_only  ← checks the user is an admin
       ↑
   your endpoint
```

```python
from typing import Annotated
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient

USERS = {"tok-ada": {"name": "Ada", "role": "admin"}, "tok-bob": {"name": "Bob", "role": "member"}}
trace: list[str] = []

def get_token(authorization: Annotated[str | None, Header()] = None) -> str:
    trace.append("get_token")
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, "Not authenticated", headers={"WWW-Authenticate": "Bearer"})
    return authorization.removeprefix("Bearer ")

def get_user(token: Annotated[str, Depends(get_token)]) -> dict:
    trace.append("get_user")
    user = USERS.get(token)
    if user is None:
        raise HTTPException(401, "Invalid token")
    return user

CurrentUser = Annotated[dict, Depends(get_user)]

def admin_only(user: CurrentUser) -> dict:
    trace.append("admin_only")
    if user["role"] != "admin":
        raise HTTPException(403, "Admins only")
    return user

app = FastAPI()

@app.get("/me")
def me(user: CurrentUser):
    trace.append("handler")
    return user

@app.get("/admin/report")
def report(user: Annotated[dict, Depends(admin_only)]):
    trace.append("handler")
    return {"report": "secret numbers", "for": user["name"]}

client = TestClient(app)
cases = [
    ("/me", {}),
    ("/me", {"Authorization": "Bearer nope"}),
    ("/admin/report", {"Authorization": "Bearer tok-bob"}),
    ("/admin/report", {"Authorization": "Bearer tok-ada"}),
]
for path, headers in cases:
    trace.clear()
    r = client.get(path, headers=headers)
    print(r.status_code, r.json(), trace)
```

```text
401 {'detail': 'Not authenticated'} ['get_token']
401 {'detail': 'Invalid token'} ['get_token', 'get_user']
403 {'detail': 'Admins only'} ['get_token', 'get_user', 'admin_only']
200 {'report': 'secret numbers', 'for': 'Ada'} ['get_token', 'get_user', 'admin_only', 'handler']
```

Read the `trace` column; it shows the execution order:

- With no header, `get_token` raised, so `get_user`, `admin_only` and the **handler never ran**. A dependency that raises *stops the request* right there. This is how authentication and permission checks protect endpoints without any `if` inside the endpoint.
- For Ada the chain ran bottom-up: `get_token` → `get_user` → `admin_only` → `handler`.
- The `401` carries a `WWW-Authenticate` header, which HTTP requires for that status (Lesson 113 returns to this).

> **The endpoint function stays tiny and honest.** `report` contains only the business code. "Who may call this?" is answered by its signature: `Depends(admin_only)`.

### 4.1 Each dependency runs once per request (the cache)

If two parts of the tree need the same dependency, FastAPI calls it **once** and shares the result for that request. Predict the numbers in both lists:

```python
from typing import Annotated
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

calls: list[int] = []

def expensive() -> int:                  # imagine: a database query
    calls.append(1)
    return len(calls)

def part_a(x: Annotated[int, Depends(expensive)]) -> int: return x
def part_b(x: Annotated[int, Depends(expensive)]) -> int: return x

app = FastAPI()

@app.get("/shared")
def shared(a: Annotated[int, Depends(part_a)], b: Annotated[int, Depends(part_b)]):
    return {"a": a, "b": b, "times_called": len(calls)}

@app.get("/fresh")
def fresh(
    a: Annotated[int, Depends(expensive)],
    b: Annotated[int, Depends(expensive, use_cache=False)],
):
    return {"a": a, "b": b, "times_called": len(calls)}

client = TestClient(app)
calls.clear(); print(client.get("/shared").json())
calls.clear(); print(client.get("/fresh").json())
```

```text
{'a': 1, 'b': 1, 'times_called': 1}
{'a': 1, 'b': 2, 'times_called': 2}
```

In `/shared`, both `part_a` and `part_b` depend on `expensive`, but it ran **once** and both got the same `1`. That is why `CurrentUser` can be used by the endpoint *and* by three of its other dependencies without hitting the database four times. Write `Depends(x, use_cache=False)` only when you really want a fresh call each time, as in `/fresh`.

The cache lives for **one request**; the next request starts empty.

---

## 5. Dependencies with `yield`: set-up and clean-up

Some dependencies hold a **resource** that must be released: a database session, a file, a lock. For that, write the dependency as a generator with one `yield`. The code **before** `yield` is the set-up, the yielded value is what the endpoint receives, and the code **after** it is the clean-up (the same shape as a context manager from Phase 3).

```python
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient

trace: list[str] = []

def resource(name: str):
    def dep():
        trace.append(f"open {name}")
        try:
            yield name
        finally:
            trace.append(f"close {name}")
    return dep

app = FastAPI()

@app.get("/ok")
def ok(a: Annotated[str, Depends(resource("A"))], b: Annotated[str, Depends(resource("B"))]):
    trace.append("handler")
    return a + b

@app.get("/missing")
def missing(a: Annotated[str, Depends(resource("A"))]):
    trace.append("handler")
    raise HTTPException(404, "not found")

@app.get("/bug")
def bug(a: Annotated[str, Depends(resource("A"))]):
    trace.append("handler")
    raise RuntimeError("a genuine bug")

client = TestClient(app, raise_server_exceptions=False)
for path in ("/ok", "/missing", "/bug"):
    trace.clear()
    r = client.get(path)
    print(path.ljust(9), r.status_code, trace)
```

```text
/ok       200 ['open A', 'open B', 'handler', 'close B', 'close A']
/missing  404 ['open A', 'handler', 'close A']
/bug      500 ['open A', 'handler', 'close A']
```

Three facts to carry:

1. **Order**: resources open in declaration order and close in **reverse** order (`close B` before `close A`), like nested `with` blocks.
2. **The clean-up runs even when the endpoint fails**, with a handled `HTTPException` or an unexpected bug. That is the guarantee you want from a database session: it is always closed. Put clean-up inside `try/finally` so it holds.
3. The `404` and the `500` still happen normally; the dependency's `finally` just runs on the way out.

### 5.1 Real shape: a session per request

This is the pattern behind `get_session` in `app/database.py`. Here with a fake session so you can see the calls:

```python
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient

class FakeSession:
    instances: list["FakeSession"] = []
    def __init__(self):
        self.log: list[str] = ["opened"]
        FakeSession.instances.append(self)
    def add(self, item): self.log.append(f"add {item}")
    def commit(self): self.log.append("commit")
    def rollback(self): self.log.append("rollback")
    def close(self): self.log.append("closed")

def get_session():
    session = FakeSession()
    try:
        yield session
    except Exception:
        session.rollback()          # something failed: undo the half-done work
        raise                       # ...and let the error continue to the client
    finally:
        session.close()

SessionDep = Annotated[FakeSession, Depends(get_session)]
app = FastAPI()

@app.post("/items/{name}")
def create(name: str, session: SessionDep):
    if name == "bad":
        raise HTTPException(409, "duplicate")
    session.add(name)
    session.commit()
    return {"created": name}

client = TestClient(app)
client.post("/items/pen")
client.post("/items/bad")
for s in FakeSession.instances:
    print(s.log)
print(FakeSession.instances[0] is FakeSession.instances[1])
```

```text
['opened', 'add pen', 'commit', 'closed']
['opened', 'rollback', 'closed']
False
```

Each request got its **own** session (the last line is `False`), used by the endpoint and then closed. The failed request was rolled back first. TaskDesk's real version is only a few lines (`async with factory() as session: yield session`) because the SQLAlchemy `async with` already closes the session.

### 5.2 ⚠️ When does the clean-up run? `scope`

"After the endpoint" has two possible meanings: right after your **function** returns, or after the **response has been fully sent**. For a normal JSON response the difference is invisible. It matters when the response is *produced later*, for example a streamed one. Predict which of these two sees the resource still open:

```python
from typing import Annotated
from fastapi import Depends, FastAPI
from fastapi.responses import StreamingResponse
from fastapi.testclient import TestClient

app = FastAPI()

def connection():
    state = {"open": True}
    yield state
    state["open"] = False                     # clean-up

def make_route(scope):
    def route(res: Annotated[dict, Depends(connection, scope=scope)]):
        def stream():
            yield f"open while streaming: {res['open']}"
        return StreamingResponse(stream())
    return route

app.get("/request-scope")(make_route("request"))      # the default for yield dependencies
app.get("/function-scope")(make_route("function"))

client = TestClient(app)
print(client.get("/request-scope").text)
print(client.get("/function-scope").text)
```

```text
open while streaming: True
open while streaming: False
```

| `scope=` | Clean-up runs... | Good for |
|----------|------------------|----------|
| `"request"` (default) | **after the response is sent** | resources a streamed response still needs (a DB session while streaming rows) |
| `"function"` | right after the endpoint function returns, **before** the response is sent | releasing something early, e.g. a lock, when the response no longer needs it |

If a streaming endpoint ever reports "session closed" or "connection already released", suspect the scope.

---

## 6. Dependencies you don't need the value of

Sometimes a dependency is just a **gate** or a **side effect**: "must be logged in", "write an audit line". You do not need its return value, so you attach it to the decorator (or a router, or the whole app) with `dependencies=[...]`. The return value is thrown away:

```python
from typing import Annotated
from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException, Request
from fastapi.testclient import TestClient

audit: list[str] = []

def record(request: Request) -> None:
    audit.append(f"{request.method} {request.url.path}")

def must_be_staff(x_role: Annotated[str | None, Header()] = None) -> None:
    if x_role != "staff":
        raise HTTPException(403, "Staff only")

app = FastAPI(dependencies=[Depends(record)])                       # EVERY route in the app

admin = APIRouter(prefix="/admin", dependencies=[Depends(must_be_staff)])   # every route in the router

@admin.get("/stats")
def stats(): return {"users": 42}

@app.get("/public")
def public(): return "hello"

@app.get("/health", dependencies=[Depends(lambda: audit.append("health-check!"))])   # one route
def health(): return "ok"

app.include_router(admin)

client = TestClient(app)
print(client.get("/public").status_code, client.get("/admin/stats").status_code,
      client.get("/admin/stats", headers={"X-Role": "staff"}).json())
client.get("/health")
print(audit)
```

```text
200 403 {'users': 42}
['GET /public', 'GET /admin/stats', 'GET /admin/stats', 'GET /health', 'health-check!']
```

Three levels, from broad to narrow: **app** (`FastAPI(dependencies=[...])`), **router** (`APIRouter(dependencies=[...])`), **one route** (the decorator). The audit list shows the app-level `record` ran for every request, including the rejected one, because it ran before the router's check.

TaskDesk uses this idea for its permission gates: `AdminUser` is used as an *argument* when the endpoint also wants the user object, and the same check could be attached with `dependencies=[Depends(require_role(Role.admin))]` when it does not.

---

## 7. Configurable dependencies: factories and callable objects

What if the dependency needs a **setting**, such as "which roles are allowed?" You cannot add that argument to a function FastAPI calls. The answer: write a function that **builds** the dependency (a closure from Phase 3) or a class with `__call__`.

```python
from typing import Annotated
from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.testclient import TestClient

def get_role(x_role: Annotated[str, Header()] = "guest") -> str:
    return x_role

def require_role(*allowed: str):                       # factory: returns a NEW dependency
    def checker(role: Annotated[str, Depends(get_role)]) -> str:
        if role not in allowed:
            raise HTTPException(403, f"Requires one of: {', '.join(allowed)}")
        return role
    return checker

class RateLimit:                                       # callable object: remembers its settings AND state
    def __init__(self, max_calls: int):
        self.max_calls = max_calls
        self.seen: dict[str, int] = {}

    def __call__(self, request: Request) -> None:
        client = request.client.host if request.client else "unknown"
        self.seen[client] = self.seen.get(client, 0) + 1
        if self.seen[client] > self.max_calls:
            raise HTTPException(429, "Too many requests")

app = FastAPI()

@app.get("/billing")
def billing(role: Annotated[str, Depends(require_role("admin", "finance"))]):
    return {"billing_for": role}

@app.get("/ping", dependencies=[Depends(RateLimit(max_calls=2))])
def ping(): return "pong"

client = TestClient(app)
print(client.get("/billing").status_code, client.get("/billing", headers={"X-Role": "finance"}).json())
print([client.get("/ping").status_code for _ in range(4)])
```

```text
403 {'billing_for': 'finance'}
[200, 200, 429, 429]
```

`require_role("admin", "finance")` is *called at start-up* and returns the `checker` function that FastAPI will call per request. This is the same trick as TaskDesk's `require_role(Role.admin)`. `RateLimit(max_calls=2)` is an object created once, which is also why it can remember counts between requests (in a real service you would store counters in Redis so every server process shares them).

---

## 8. Shared resources: the app's "state"

Some things must be created **once** when the application starts and shared by all requests: a database engine, an HTTP client, the settings. Store them on `app.state` during start-up (Lesson 111 shows the `lifespan` hook), then expose them through a tiny dependency that reads `request.app.state`:

```python
from typing import Annotated
from fastapi import Depends, FastAPI, Request
from fastapi.testclient import TestClient

class Notifier:
    def __init__(self): self.sent: list[str] = []
    def send(self, to: str): self.sent.append(to)

def get_notifier(request: Request) -> Notifier:        # TaskDesk's deps.py does exactly this
    return request.app.state.notifier

NotifierDep = Annotated[Notifier, Depends(get_notifier)]

app = FastAPI()
app.state.notifier = Notifier()                        # created once, at start-up

@app.post("/invite/{email}")
def invite(email: str, notifier: NotifierDep):
    notifier.send(email)
    return {"sent_to": email, "total": len(notifier.sent)}

client = TestClient(app)
print(client.post("/invite/a@x.com").json())
print(client.post("/invite/b@x.com").json())
```

```text
{'sent_to': 'a@x.com', 'total': 1}
{'sent_to': 'b@x.com', 'total': 2}
```

Why not just a module-level global (`notifier = Notifier()` at the top of the file)? Because a dependency can be **replaced in a test** (next section), while a global that you import directly cannot. DI makes "where does this come from?" something you can change without editing the endpoint.

---

## 9. Overriding dependencies in tests

This is the payoff. Because endpoints get their needs from `Depends(...)`, a test can swap any dependency for a fake **without changing the endpoint**:

```python
from typing import Annotated
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient

REAL_DB = {"1": "Real task"}

def get_db() -> dict:
    return REAL_DB

def get_user(authorization: Annotated[str | None, Header()] = None) -> dict:
    if authorization != "Bearer real-token":
        raise HTTPException(401, "Not authenticated")
    return {"name": "Ada"}

app = FastAPI()

@app.get("/tasks/{task_id}")
def read(task_id: str, db: Annotated[dict, Depends(get_db)], user: Annotated[dict, Depends(get_user)]):
    return {"task": db.get(task_id, "?"), "user": user["name"]}

client = TestClient(app)
print(client.get("/tasks/1").status_code)                                # real auth: rejected

app.dependency_overrides[get_user] = lambda: {"name": "Test User"}       # no login needed
app.dependency_overrides[get_db] = lambda: {"1": "Fake task"}            # no real database
print(client.get("/tasks/1").json())

app.dependency_overrides.clear()                                          # ALWAYS undo overrides
print(client.get("/tasks/1").status_code)
```

```text
401
{'task': 'Fake task', 'user': 'Test User'}
401
```

`app.dependency_overrides` is a plain dictionary: **key = the original dependency function, value = the replacement**. Rules to remember:

- The key is the very function object you passed to `Depends`. That is one more reason to define dependencies once and reuse them.
- Always `.clear()` afterwards (a pytest fixture with `yield` does this tidily, Lesson 115). A forgotten override leaks into the next test.
- The replacement can itself declare parameters, and they are resolved normally.

TaskDesk's own tests prefer the **real** dependency chain with a throw-away in-memory database, because it tests more. Overrides shine when the real thing is slow, costs money, or lives elsewhere: an SAP system, a payment API, an LLM call. In Lesson 115 you will override `get_rfc_client` with a fake.

---

## 10. Sync or async dependencies

A dependency can be a normal `def` or an `async def`. FastAPI runs a plain `def` in a worker thread so it cannot freeze the server, and awaits an `async def` on the event loop. Lesson 111 explains the consequences in depth; for now: **use `async def` when the dependency awaits something (an async DB call), and plain `def` for ordinary quick work.** Both can be mixed freely in one tree.

---

## 11. Common mistakes

| Mistake | Symptom | Fix |
|---------|---------|-----|
| `Depends(get_user())` | the function runs *at import time*, or a confusing error | pass the function, not its result: `Depends(get_user)` |
| A dependency parameter without a type hint or default | it silently becomes a query parameter | annotate everything (`Header()`, `Depends(...)`...) |
| A global instead of a dependency | cannot be faked in tests | put it on `app.state` and read it through a dependency |
| Clean-up code after `yield` without `try/finally` | resource leaks when the endpoint raises | wrap the `yield` in `try/finally` |
| Overrides not cleared | later tests behave oddly | `app.dependency_overrides.clear()` in a fixture |
| Heavy work inside a dependency used by every route | slow everything | keep global dependencies cheap |

---

## 12. Where this appears in TaskDesk

`app/deps.py` is a short file because DI does the heavy lifting. Here is the chain behind every protected route:

```text
oauth2_scheme          reads "Authorization: Bearer <token>"            (Lesson 113)
   └─ TokenDep
get_session            yields one AsyncSession, closes it afterwards
   └─ SessionDep
get_settings_dep       request.app.state.settings
   └─ SettingsDep
get_current_user(token, session, settings)    decodes the JWT, loads the user, 401 if invalid
   └─ CurrentUser
require_role(Role.admin) → checker(user: CurrentUser)    403 if the role is wrong
   └─ AdminUser
```

An endpoint such as `create_task(project_id, data, user: CurrentUser, session: SessionDep, notifier: NotifierDep, background: BackgroundTasks)` receives a validated body, a **logged-in, verified user**, a **live session** and the shared notifier, and its body contains only business code. Delete the word `CurrentUser` from the signature and the endpoint becomes public; add `AdminUser` and it becomes admin-only. Security by signature.

---

## ✅ Takeaways

- A **dependency** is a callable that FastAPI runs *for* your endpoint; declare it with `Annotated[T, Depends(func)]` and receive its return value as an argument. Pass the **function**, never its result.
- A dependency's own parameters (query, header, other dependencies) are read and validated like an endpoint's, appear in the docs, and a failure is a normal `422`/`401`/`403`.
- Dependencies form a **tree**, resolved bottom-up. If one raises, the request stops and the endpoint never runs; this is how auth and permissions work.
- Within one request a dependency runs **once** and is shared (`use_cache=False` to opt out).
- `yield` dependencies give **set-up and clean-up**: clean-up runs in reverse order, even when the endpoint fails; use `try/finally`. `scope="request"` (default) cleans up after the response is sent, `scope="function"` before.
- `dependencies=[Depends(...)]` on a route, router or app runs gates and side effects without using the value.
- **Factories** (closures) and **callable classes** make configurable dependencies (`require_role("admin")`, `RateLimit(5)`).
- Create shared resources once on `app.state`, expose them through a small dependency.
- `app.dependency_overrides[original] = fake` swaps a dependency in tests; always clear it afterwards.

---

## 🎯 Checkpoint 108

**Q1**

```python
# Q1
from typing import Annotated
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

calls = []

def make_id():
    calls.append("make_id")
    return len(calls)

def a(x: Annotated[int, Depends(make_id)]): return x
def b(x: Annotated[int, Depends(make_id)]): return x

app = FastAPI()

@app.get("/")
def root(p: Annotated[int, Depends(a)], q: Annotated[int, Depends(b)]):
    return [p, q, len(calls)]

print(TestClient(app).get("/").json())
```

**Q2**

```python
# Q2
from typing import Annotated
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

log = []

def first():
    log.append("first open")
    yield 1
    log.append("first close")

def second():
    log.append("second open")
    yield 2
    log.append("second close")

app = FastAPI()

@app.get("/")
def root(x: Annotated[int, Depends(first)], y: Annotated[int, Depends(second)]):
    log.append("handler")
    return x + y

print(TestClient(app).get("/").json())
print(log)
```

**Q3**

```python
# Q3
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient

ran = []

def gate():
    ran.append("gate")
    raise HTTPException(403, "closed")

app = FastAPI()

@app.get("/secret", dependencies=[Depends(gate)])
def secret():
    ran.append("handler")
    return "treasure"

r = TestClient(app).get("/secret")
print(r.status_code, r.json(), ran)
```

**Q4**

```python
# Q4
from typing import Annotated
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

def get_mode() -> str:
    return "production"

app = FastAPI()

@app.get("/mode")
def mode(m: Annotated[str, Depends(get_mode)]):
    return m

c = TestClient(app)
print(c.get("/mode").json())
app.dependency_overrides[get_mode] = lambda: "test"
print(c.get("/mode").json())
app.dependency_overrides.clear()
print(c.get("/mode").json())
```

**Q5 — explain in words:** Why does `Depends(get_user)` take the function and not `get_user()`? What would calling it yourself lose?

**Q6 — explain in words:** A `yield` dependency opens a database session. The endpoint raises an `HTTPException(404)`. Does the code after `yield` still run? Why does that matter?

**Q7 — explain in words:** You want every route under `/admin` to require an admin, but most of those endpoints never use the user object. Which feature fits, and at which level would you put it?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
[1, 1, 1]
```

Both `a` and `b` need `make_id`, but within a single request it runs only once and the result is shared, so the list shows `1, 1` and one call.

**Q2**

```text
3
['first open', 'second open', 'handler', 'second close', 'first close']
```

Dependencies open in the order they are declared and close in reverse, after the handler has run.

**Q3**

```text
403 {'detail': 'closed'} ['gate']
```

The route-level dependency raised before the endpoint ran, so the handler never executed: `ran` contains only `gate`.

**Q4**

```text
production
test
production
```

The override replaces `get_mode` while it is registered; clearing it restores the real dependency.

**Q5**

`Depends` needs the *callable itself* so that FastAPI can call it **per request**, supply its parameters (headers, other dependencies), cache the result, support `yield` clean-up and allow tests to override it. Calling `get_user()` yourself runs it once at import time (or with missing arguments), freezes one result for every request, and bypasses validation, caching, clean-up and overriding.

**Q6**

Yes. Clean-up after `yield` runs even when the endpoint raises (put it in `try/finally`). It matters because the session must always be closed (and rolled back on failure), otherwise connections leak and the database eventually refuses new ones.

**Q7**

`dependencies=[Depends(require_admin)]` on the **router**: `APIRouter(prefix="/admin", dependencies=[Depends(...)])`. It runs for every route in the router and discards the return value. Endpoints that do need the user can still declare it as a normal parameter (it is cached, so it is not computed twice).

</details>

**Next: Lesson 109 — Middleware. Code that wraps every request: request ids, timing, logging, CORS, and the order in which middleware runs.**

---

# Lesson 109 — Middleware

Lesson 108 gave you dependencies: code that runs **for a particular endpoint**. Some jobs are different. They must happen for **every** request, whatever the endpoint is, and they care about the request and response as a whole rather than about any one route:

- give each request an **id** and add it to the logs,
- measure how long each request took,
- write one **access-log** line per request,
- answer the browser's **CORS** questions,
- **compress** big responses.

That is what **middleware** is for.

> **Analogy: the security desk of an office building.** Every visitor passes the desk on the way **in** (name taken, badge printed) and again on the way **out** (badge collected). The desk doesn't know which meeting you are attending; it treats everyone the same. Several desks can be stacked: lobby, floor, department. A visitor goes through all of them inward, then back through all of them outward, in reverse.

```text
 request ─►  [ Middleware A ]  ─►  [ Middleware B ]  ─►  [ Router → dependencies → endpoint ]
 response ◄─ [ Middleware A ]  ◄─  [ Middleware B ]  ◄─  [                                   ]
```

Each middleware gets a chance to act **before** the inner part runs (to inspect or change the request), and **after** it (to inspect or change the response).

---

## 1. Your first middleware

The simplest form is a function with the decorator `@app.middleware("http")`. It receives the `request` and a function called `call_next` that runs *everything inside*:

```python
import time
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

app = FastAPI()

@app.middleware("http")
async def add_timing(request: Request, call_next):
    started = time.perf_counter()                       # BEFORE the endpoint
    response = await call_next(request)                 # run the rest of the app
    elapsed_ms = (time.perf_counter() - started) * 1000 # AFTER the endpoint
    response.headers["X-Process-Time-ms"] = f"{elapsed_ms:.1f}"
    return response

@app.get("/hello")
def hello():
    return {"hello": "world"}

client = TestClient(app)
r = client.get("/hello")
print(r.json())
print("has timing header:", "x-process-time-ms" in r.headers, "| parses as a number:", float(r.headers["x-process-time-ms"]) >= 0)
r = client.get("/no-such-page")
print(r.status_code, "x-process-time-ms" in r.headers)
```

```text
{'hello': 'world'}
has timing header: True | parses as a number: True
404 True
```

Notice that even the `404` for a page that doesn't exist got the header: middleware wraps the **whole application**, including routing failures, so it sees every request. (The exact number of milliseconds changes on every run, so the example prints only whether it is a valid number.)

The shape is always the same:

1. code **before** `await call_next(request)`: the request is on its way in;
2. `call_next` runs the rest of the app and gives you back the `response`;
3. code **after**: the response is on its way out; change it or just observe it;
4. `return response`.

---

## 2. Order: the last one added is the outermost

With several middlewares the order matters. Predict the list before running it. (Careful: which one is "first"?)

```python
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

trace: list[str] = []
app = FastAPI()

@app.middleware("http")
async def added_first(request: Request, call_next):
    trace.append("added_first: before")
    response = await call_next(request)
    trace.append("added_first: after")
    return response

@app.middleware("http")
async def added_second(request: Request, call_next):
    trace.append("added_second: before")
    response = await call_next(request)
    trace.append("added_second: after")
    return response

@app.get("/x")
def x():
    trace.append("endpoint")
    return "ok"

TestClient(app).get("/x")
print(trace)
```

```text
['added_second: before', 'added_first: before', 'endpoint', 'added_first: after', 'added_second: after']
```

The one registered **last** is the **outermost**: it sees the request first and the response last, like wrapping a present: the last wrapping paper you add is the first the recipient tears off. This matters in practice: the request-id middleware should be outermost so *every* other layer (and every log line) already has an id.

---

## 3. Short-circuiting: answer without running the app

A middleware may decide not to call `call_next` at all and return its own response. Typical uses: a maintenance switch, blocking a banned client, a very cheap check.

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

app = FastAPI()
MAINTENANCE = {"on": False}
ran: list[str] = []

@app.middleware("http")
async def maintenance_mode(request: Request, call_next):
    if MAINTENANCE["on"] and request.url.path != "/health":
        return JSONResponse({"detail": "Down for maintenance"}, status_code=503, headers={"Retry-After": "120"})
    return await call_next(request)

@app.get("/health")
def health(): return "ok"

@app.get("/tasks")
def tasks():
    ran.append("tasks endpoint")
    return []

client = TestClient(app)
print(client.get("/tasks").status_code)
MAINTENANCE["on"] = True
r = client.get("/tasks")
print(r.status_code, r.headers["retry-after"], r.json(), "| endpoint ran:", ran)
print(client.get("/health").status_code)
```

```text
200
503 120 {'detail': 'Down for maintenance'} | endpoint ran: ['tasks endpoint']
200
```

With the switch on, `/tasks` was answered by the middleware and the endpoint never ran (`ran` still has its single entry from before), while `/health` was let through so a monitoring tool can still tell the service is alive.

---

## 4. What does middleware see when something goes wrong?

Errors are handled in layers, and middleware sits **outside** the layer that turns an `HTTPException` into a response. So the two kinds of failure look different from a middleware's point of view:

```python
from fastapi import FastAPI, HTTPException, Request
from fastapi.testclient import TestClient

seen: list[tuple] = []
app = FastAPI()

@app.middleware("http")
async def watch(request: Request, call_next):
    try:
        response = await call_next(request)
        seen.append(("got a response", response.status_code))
        return response
    except Exception as exc:
        seen.append(("got an exception", type(exc).__name__))
        raise

@app.get("/missing")
def missing():
    raise HTTPException(404, "no such thing")

@app.get("/bug")
def bug():
    raise RuntimeError("a real bug")

client = TestClient(app, raise_server_exceptions=False)
print(client.get("/missing").status_code, client.get("/bug").status_code)
print(seen)
```

```text
404 500
[('got a response', 404), ('got an exception', 'RuntimeError')]
```

- An `HTTPException` (and validation errors) have already been converted to an ordinary `404`/`422` **response** by the time `call_next` returns, so middleware just sees a response with a status code.
- A genuine bug (`RuntimeError`) comes out of `call_next` as an **exception**. If you log in middleware, wrap the call in `try/except` as above (and re-raise) so crashes are recorded too.

Lesson 110 designs the error handling properly; the point here is to know *where* middleware sits.

---

## 5. Request ids and logs: `contextvars`

When a service handles dozens of requests at once, its log file interleaves them:

```text
INFO  loading project 7
INFO  loading project 3
ERROR payment failed          ← which request was that?
```

The fix is a **request id**: a short unique string attached to every log line of one request, and also sent back to the client in a header so a user can say "my request `a1b2c3` failed" and you can find it.

To attach the id to every log line **without passing it through every function argument**, Python has `contextvars`. A `ContextVar` is a variable whose value is **private to the current request** even though many requests run concurrently (Phase 5's async tasks each get their own copy of the context):

```python
import logging
from contextvars import ContextVar
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

request_id_var: ContextVar[str] = ContextVar("request_id", default="-")

class RequestIdFilter(logging.Filter):
    """Copy the current request id onto every log record that passes through."""
    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = request_id_var.get()
        return True

lines: list[str] = []

class ListHandler(logging.Handler):                      # collects log lines so we can print them
    def emit(self, record: logging.LogRecord) -> None:
        lines.append(f"[{record.request_id}] {record.levelname} {record.getMessage()}")

log = logging.getLogger("demo.requestid")
log.setLevel(logging.INFO)
log.propagate = False
handler = ListHandler()
handler.addFilter(RequestIdFilter())
log.addHandler(handler)

app = FastAPI()

@app.middleware("http")
async def request_id(request: Request, call_next):
    rid = request.headers.get("x-request-id") or "generated-id"
    token = request_id_var.set(rid)                       # visible to everything inside
    try:
        response = await call_next(request)
        response.headers["X-Request-ID"] = rid
        return response
    finally:
        request_id_var.reset(token)

@app.get("/work")
async def work():
    log.info("async endpoint working")
    return "done"

@app.get("/sync-work")
def sync_work():
    log.info("sync endpoint working")          # runs in a worker thread, and still sees the id
    return "done"

log.info("outside any request")
client = TestClient(app)
r = client.get("/work", headers={"X-Request-ID": "abc123"})
client.get("/sync-work", headers={"X-Request-ID": "def456"})
client.get("/work")
print(r.headers["x-request-id"])
print("\n".join(lines))
```

```text
abc123
[-] INFO outside any request
[abc123] INFO async endpoint working
[def456] INFO sync endpoint working
[generated-id] INFO async endpoint working
```

Read the log lines: the line written before any request shows the default `-`; each request's lines carry that request's own id; a request without an `X-Request-ID` header got a generated one; and the **sync endpoint, which runs in a worker thread, still sees the right id**, because FastAPI copies the context into the thread.

This is exactly the pattern in TaskDesk's `app/middleware.py` (it also passes the client's id through, so a gateway in front of your API can pass one id along a whole chain of services).

---

## 6. Two ways to write middleware, and why TaskDesk uses the second

FastAPI is built on Starlette, which offers two styles.

### Style 1: the decorator / `BaseHTTPMiddleware`

What you have used so far. Easy to read; `@app.middleware("http")` is a shortcut for a `BaseHTTPMiddleware` subclass:

```python
from fastapi import FastAPI
from starlette.middleware.base import BaseHTTPMiddleware

class AddHeader(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)
        response.headers["X-Served-By"] = "taskdesk"
        return response

app = FastAPI()
app.add_middleware(AddHeader)           # the same idea as @app.middleware("http")
```

### Style 2: pure ASGI middleware

ASGI is the interface between the **server** (Uvicorn) and the **application** (Lesson 105). An ASGI application is any async callable taking three things:

- `scope`: a dict describing the connection (`type`, `path`, `method`, `headers`...),
- `receive`: an awaitable that yields the incoming messages (the request body),
- `send`: an awaitable you call to emit the outgoing messages (the response).

A **pure ASGI middleware** is a class that wraps another ASGI app and passes those three along. See the messages for yourself:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

class Tracer:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":                 # also called for "lifespan" and "websocket"
            await self.app(scope, receive, send)
            return
        print("request :", scope["method"], scope["path"])

        async def traced_send(message):
            kind = message["type"]
            extra = f" status={message['status']}" if kind == "http.response.start" else ""
            print("  send  :", kind + extra)
            await send(message)

        await self.app(scope, receive, traced_send)

app = FastAPI()
app.add_middleware(Tracer)

@app.get("/ping")
def ping(): return "pong"

TestClient(app).get("/ping")
```

```text
request : GET /ping
  send  : http.response.start status=200
  send  : http.response.body
```

A response is two messages: `http.response.start` (status and headers) and then `http.response.body` (the content, possibly many of these when streaming). A pure middleware can edit the headers inside the `start` message, which is how TaskDesk adds `X-Request-ID` and `X-Process-Time-ms`.

### Why prefer pure ASGI for important middleware?

| | `BaseHTTPMiddleware` / `@app.middleware` | pure ASGI |
|---|---|---|
| Readability | ✅ very easy | needs the three-argument pattern |
| Streaming responses | puts an extra layer around the body | passes messages straight through |
| `contextvars` set **inside** the endpoint, read **after** | ❌ not visible | ✅ visible |

That last row deserves a demonstration, because it explains a mysterious class of bugs:

```python
from contextvars import ContextVar
from fastapi import FastAPI
from fastapi.testclient import TestClient
from starlette.middleware.base import BaseHTTPMiddleware

cv: ContextVar[str] = ContextVar("cv", default="unset")

class ViaBase(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        cv.set("set-by-middleware")
        response = await call_next(request)
        response.headers["X-After"] = cv.get()          # what do we see after the endpoint ran?
        return response

class ViaAsgi:
    def __init__(self, app): self.app = app
    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        cv.set("set-by-middleware")
        async def send_wrapper(message):
            if message["type"] == "http.response.start":
                message.setdefault("headers", []).append((b"x-after", cv.get().encode()))
            await send(message)
        await self.app(scope, receive, send_wrapper)

for kind in (ViaBase, ViaAsgi):
    app = FastAPI()
    app.add_middleware(kind)

    @app.get("/")
    async def endpoint():
        before = cv.get()                  # did the middleware's value reach the endpoint?
        cv.set("set-by-endpoint")          # the endpoint changes it
        return {"endpoint_saw": before}

    r = TestClient(app).get("/")
    print(kind.__name__.ljust(8), r.json(), "| middleware saw afterwards:", r.headers["x-after"])
```

```text
ViaBase  {'endpoint_saw': 'set-by-middleware'} | middleware saw afterwards: set-by-middleware
ViaAsgi  {'endpoint_saw': 'set-by-middleware'} | middleware saw afterwards: set-by-endpoint
```

Both styles pass the middleware's value **in** to the endpoint. Only the pure ASGI version sees the endpoint's change on the way **out**, because `BaseHTTPMiddleware` runs the inner app in a separate task whose context changes do not travel back. For plain request ids this rarely matters, but the day you store "the current user" in a context variable and read it in the access log, it does. That is why TaskDesk's `RequestContextMiddleware` is a pure ASGI class.

> **Rule of thumb.** `@app.middleware("http")` is fine for quick, simple jobs. For code that is on every request in production (request ids, access logs, metrics), write a pure ASGI middleware once and keep it in its own module.

---

## 7. CORS: letting browsers call your API

Open a web page at `https://app.example.com` that tries to `fetch("https://api.example.com/tasks")`. The browser blocks the *reading* of that response unless the API says the page is allowed. This browser protection is the **same-origin policy**; the opt-out is **CORS** (Cross-Origin Resource Sharing). The "origin" is scheme + host + port, so `http://localhost:3000` and `http://localhost:8000` are different origins; that is why a front-end dev server calling your local API hits CORS on day one.

Important facts before the code:

- **CORS is enforced by the browser.** `curl`, Python scripts and server-to-server calls ignore it completely. It protects *users' browsers*, not your API.
- For "risky" requests (JSON `POST`, an `Authorization` header...) the browser first sends a **preflight**: an `OPTIONS` request asking "may I?". Only if the answer is yes does it send the real request.

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.testclient import TestClient

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://app.example.com"],          # a list of EXACT origins
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
    allow_credentials=True,
    expose_headers=["X-Request-ID"],
    max_age=600,
)

@app.get("/data")
def data():
    return {"ok": True}

client = TestClient(app)
KEYS = ["access-control-allow-origin", "access-control-allow-methods", "access-control-max-age"]

def show(label, r):
    print(label.ljust(22), r.status_code, {k.removeprefix("access-control-"): r.headers[k] for k in KEYS if k in r.headers})

show("allowed origin", client.get("/data", headers={"Origin": "https://app.example.com"}))
show("other origin", client.get("/data", headers={"Origin": "https://evil.example"}))
show("no origin (curl)", client.get("/data"))
show("preflight POST", client.options("/data", headers={
    "Origin": "https://app.example.com",
    "Access-Control-Request-Method": "POST",
    "Access-Control-Request-Headers": "authorization",
}))
show("preflight DELETE", client.options("/data", headers={
    "Origin": "https://app.example.com",
    "Access-Control-Request-Method": "DELETE",
}))
```

```text
allowed origin         200 {'allow-origin': 'https://app.example.com'}
other origin           200 {}
no origin (curl)       200 {}
preflight POST         200 {'allow-origin': 'https://app.example.com', 'allow-methods': 'GET, POST', 'max-age': '600'}
preflight DELETE       400 {'allow-origin': 'https://app.example.com', 'allow-methods': 'GET, POST', 'max-age': '600'}
```

How to read it:

- For the allowed origin the response carries `access-control-allow-origin: https://app.example.com`, the "yes" the browser looks for.
- For another origin the request **still succeeded (`200`)**, but without that header, so the browser refuses to let *that page's JavaScript* read it. The server did the work; CORS decides who may read the answer.
- The preflight for `POST` is approved and states what is allowed (and how long the browser may cache that answer: `max-age`); the preflight for `DELETE`, which we did not allow, is a `400`.

The settings to know:

| Setting | Meaning | Advice |
|---------|---------|--------|
| `allow_origins` | exact origins allowed | list your real front-end URLs; `["*"]` means "any site", which is fine for a public read-only API but not for one that uses cookies or credentials |
| `allow_methods`, `allow_headers` | what the browser may send | list what you use |
| `allow_credentials` | allow cookies / auth to be sent cross-origin | `True` requires **specific** origins, not `*` |
| `expose_headers` | extra response headers JavaScript may read | add the ones your front end needs (`X-Request-ID`) |

TaskDesk reads the allowed origins from its settings (`TASKDESK_CORS_ORIGINS`), and adds `CORSMiddleware` only when some are configured. A common development mistake is "fixing" CORS errors with `allow_origins=["*"]` and then shipping it. Put the real origin in the environment variable instead.

---

## 8. Other built-in middleware

Starlette ships several useful ones. Two you will actually use:

```python
from fastapi import FastAPI
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.testclient import TestClient

# 1) compress big responses
zipped = FastAPI()
zipped.add_middleware(GZipMiddleware, minimum_size=500)    # only bodies of 500 bytes or more

@zipped.get("/big")
def big(): return {"data": "x" * 5000}

@zipped.get("/small")
def small(): return {"data": "x"}

c = TestClient(zipped)
r = c.get("/big", headers={"Accept-Encoding": "gzip"})
print("big  :", r.headers.get("content-encoding"), "| bytes on the wire:", r.headers["content-length"], "| after decoding:", len(r.text))
print("small:", c.get("/small", headers={"Accept-Encoding": "gzip"}).headers.get("content-encoding"))
print("client that does not ask:", c.get("/big", headers={"Accept-Encoding": "identity"}).headers.get("content-encoding"))

# 2) only answer to your own host names
guarded = FastAPI()
guarded.add_middleware(TrustedHostMiddleware, allowed_hosts=["api.example.com"])

@guarded.get("/")
def root(): return "hi"

good = TestClient(guarded, base_url="http://api.example.com").get("/")
bad = TestClient(guarded, base_url="http://evil.test").get("/")
print(good.status_code, bad.status_code, bad.text)
```

```text
big  : gzip | bytes on the wire: 55 | after decoding: 5011
small: None
client that does not ask: None
200 400 Invalid host header
```

- **`GZipMiddleware`** compresses responses for clients that send `Accept-Encoding: gzip`, but only above `minimum_size`: here the 5 011-character body travelled as 55 bytes. Often your reverse proxy (Lesson 116) does this instead; do it in one place, not both.
- **`TrustedHostMiddleware`** rejects requests whose `Host` header is not on your list, defending against host-header attacks. Set it to your real domain names in production.
- There is also `HTTPSRedirectMiddleware` (redirects `http` to `https`), usually handled by the proxy too.

---

## 9. Middleware, dependency, or decorator?

A beginner's question that deserves a clear answer:

| You want to... | Use | Why |
|----------------|-----|-----|
| add an id / timing / access log to **every** request | **middleware** | cross-cutting, no knowledge of the endpoint |
| compress, CORS, host checks, HTTPS redirect | **middleware** | transport-level concerns |
| check the logged-in user, a role, a quota | **dependency** | needs route-level control, validated inputs and appears in the docs |
| give an endpoint a database session | **dependency** | has set-up and clean-up, can be overridden in tests |
| do something only for some routes | **dependency** (router/route level) | middleware cannot easily skip by route |
| need the parsed body or path parameters | **dependency** | middleware runs before FastAPI parses them |
| reshape every error into one JSON format | **exception handler** | Lesson 110 |

Middleware sees only raw requests and responses. The moment you need FastAPI's parsing, validation or per-route options, you want a dependency.

---

## 10. Pitfalls

- **Middleware runs for everything**, including `/docs`, `/openapi.json`, 404s and health checks. Keep it cheap, and make exceptions explicit (like `/health` in section 3).
- **Don't read the request body in middleware** unless you must; large uploads and streaming make it expensive and error-prone.
- **Order matters**: add the request-id middleware last so it is outermost.
- **Don't swallow exceptions**: if you wrap `call_next` in `try/except`, re-raise (or return a deliberate error response).
- **`BaseHTTPMiddleware` and `contextvars`**: see section 6; prefer pure ASGI for anything that stores context.
- Never put business rules in middleware. If removing it would change *what the API means* (not just how it is operated), it belongs in a service or a dependency.

---

## 11. Where this appears in TaskDesk

| Idea | Where |
|------|-------|
| Pure ASGI middleware: id, timing, one access-log line | `app/middleware.py`: `RequestContextMiddleware` |
| Accept the caller's `X-Request-ID`, else generate one | same class; the value is also put on `scope["state"]` so `request.state.request_id` works |
| `contextvars` + logging filter | `request_id_var`, `RequestIdFilter`; the log format has `[%(request_id)s]` |
| Request id inside the error body | `app/errors.py` (Lesson 110) reads `request.state.request_id` |
| CORS from settings, only when configured | `create_app` in `app/main.py` |
| Order | the request-context middleware is added **first**, CORS after, so CORS is the outermost: a preflight is answered before the rest runs |
| Tests | `tests/test_health_and_middleware.py` |

---

## ✅ Takeaways

- **Middleware** wraps the whole application: code before `call_next` sees the request, code after sees the response. Use it for cross-cutting, route-independent jobs.
- `@app.middleware("http")` is the easy form; `app.add_middleware(Class)` adds a class. The **last added is the outermost**.
- A middleware can **short-circuit** by returning its own response without calling `call_next`.
- An `HTTPException` or a validation error has already become a **response** when the middleware sees it; a genuine bug arrives as an **exception**.
- Use a `ContextVar` + `logging.Filter` to put a **request id** on every log line, even from sync endpoints in worker threads; return the id in an `X-Request-ID` header.
- A **pure ASGI** middleware (`__call__(scope, receive, send)`) is the robust choice for always-on middleware; `BaseHTTPMiddleware` is simpler but context changes made inside the endpoint do not travel back.
- **CORS is enforced by browsers**, not by the server. List exact origins; `allow_credentials=True` needs specific origins; a disallowed origin still gets the response but the browser hides it.
- `GZipMiddleware` and `TrustedHostMiddleware` are one-liners worth knowing. Auth, permissions and per-route logic belong in **dependencies**, not middleware.

---

## 🎯 Checkpoint 109

**Q1**

```python
# Q1
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

order = []
app = FastAPI()

@app.middleware("http")
async def a(request: Request, call_next):
    order.append("a in"); response = await call_next(request); order.append("a out"); return response

@app.middleware("http")
async def b(request: Request, call_next):
    order.append("b in"); response = await call_next(request); order.append("b out"); return response

@app.get("/")
def root():
    order.append("endpoint"); return "x"

TestClient(app).get("/")
print(order)
```

**Q2**

```python
# Q2
from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
from fastapi.testclient import TestClient

app = FastAPI()
hits = []

@app.middleware("http")
async def block_bots(request: Request, call_next):
    if "bot" in request.headers.get("user-agent", ""):
        return PlainTextResponse("no bots", status_code=403)
    return await call_next(request)

@app.get("/")
def root():
    hits.append("endpoint"); return "hello"

c = TestClient(app)
print(c.get("/", headers={"User-Agent": "friendly-bot"}).status_code, hits)
print(c.get("/", headers={"User-Agent": "firefox"}).status_code, hits)
```

**Q3**

```python
# Q3
from contextvars import ContextVar
from fastapi import FastAPI, Request
from fastapi.testclient import TestClient

who: ContextVar[str] = ContextVar("who", default="nobody")
app = FastAPI()

@app.middleware("http")
async def tag(request: Request, call_next):
    token = who.set(request.headers.get("x-who", "anonymous"))
    try:
        return await call_next(request)
    finally:
        who.reset(token)

@app.get("/me")
def me():
    return {"who": who.get()}

c = TestClient(app)
print(c.get("/me", headers={"X-Who": "ada"}).json())
print(c.get("/me").json())
```

**Q4**

```python
# Q4
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.testclient import TestClient

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["https://good.example"])

@app.get("/")
def root(): return "ok"

c = TestClient(app)
for origin in ("https://good.example", "https://other.example"):
    r = c.get("/", headers={"Origin": origin})
    print(r.status_code, r.headers.get("access-control-allow-origin"))
```

**Q5 — explain in words:** Your colleague says "we turned on CORS, so now only our front end can call the API." What is wrong with that statement?

**Q6 — explain in words:** You need to reject users who are not logged in on 40 of your 50 endpoints. Would you use middleware or a dependency? Give two reasons.

**Q7 — explain in words:** Two middlewares are added with `add_middleware`: `Logging` first, then `RequestId`. In which order do they see an incoming request, and which should be added last if the log lines need the request id?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
['b in', 'a in', 'endpoint', 'a out', 'b out']
```

`b` was added last, so it is the outermost: it sees the request first and the response last.

**Q2**

```text
403 []
200 ['endpoint']
```

The bot is answered by the middleware (`403`) and the endpoint never runs (`hits` stays empty); the second request goes through.

**Q3**

```text
{'who': 'ada'}
{'who': 'anonymous'}
```

The value set in the middleware is visible inside the endpoint (even though it is a plain `def`, run in a worker thread); each request has its own value.

**Q4**

```text
200 https://good.example
200 None
```

Both requests succeed (`200`); only the allowed origin receives the `access-control-allow-origin` header that lets a browser page read the response.

**Q5**

CORS is enforced by **browsers** for web pages; it says nothing to `curl`, scripts, mobile apps or other servers, which can call the API freely. It controls which sites' JavaScript may *read* responses in a user's browser; it is not authentication or an access list. Protect the API with real authentication (Lesson 113).

**Q6**

A **dependency** (on a router: `APIRouter(dependencies=[Depends(current_user)])`). Reasons: it can read validated headers and appear in the OpenAPI docs (so `/docs` shows the lock icon and the Authorize button), it can be applied to just the 40 routes, it can return the user object to the endpoints that need it, and tests can override it. Middleware can only look at raw requests and cannot skip routes cleanly.

**Q7**

`RequestId` was added last, so it is the outermost: it sees the request **first**, then `Logging`, then the app. Adding the request-id middleware last guarantees the id is already set when `Logging` writes its lines.

</details>

**Next: Lesson 110 — Exception handlers. Raising errors on purpose, custom exception classes, one consistent JSON error format for the whole API, and logging unexpected failures.**

---

# Lesson 110 — Exception Handlers

Everything works on the happy path. What separates a toy from a product is what happens when something goes **wrong**: the client sends nonsense, asks for something that doesn't exist, isn't allowed, or your own code hits a bug.

> **Analogy: the hospital triage desk.** Patients arrive with all sorts of problems. A good hospital doesn't improvise; it has a **fixed intake form** (what happened? how serious? who is asking?), and every problem, from a sprained ankle to a cardiac arrest, is recorded the same way so the next person can act. An API's error handling is that intake form. Clients write code that *reads* your errors, so errors are part of your API's contract, just like the success responses.

Good error handling has three audiences:

| Audience | Needs |
|----------|-------|
| The **client developer** | a stable, machine-readable shape; which field was wrong; a code to branch on |
| The **end user** | a message a human can understand (that the front end can show) |
| **You** (operations) | the full technical story *in the logs*, tied to the request by an id |

The golden rule: **the client gets a safe, consistent summary; the logs get the whole truth.**

---

## 1. `HTTPException`: raise an error on purpose

You have used it already. `raise HTTPException(...)` stops the endpoint immediately and sends an error response:

```python
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
TASKS = {1: "Write the report"}

@app.get("/tasks/{task_id}")
def read_task(task_id: int):
    if task_id not in TASKS:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"id": task_id, "title": TASKS[task_id]}

@app.get("/locked")
def locked():
    raise HTTPException(
        status_code=401,
        detail={"reason": "token_expired", "hint": "log in again"},      # detail can be any JSON
        headers={"WWW-Authenticate": "Bearer"},
    )

client = TestClient(app)
print(client.get("/tasks/1").json())
r = client.get("/tasks/9")
print(r.status_code, r.json())
r = client.get("/locked")
print(r.status_code, r.json(), r.headers["www-authenticate"])
```

```text
{'id': 1, 'title': 'Write the report'}
404 {'detail': 'Task not found'}
401 {'detail': {'reason': 'token_expired', 'hint': 'log in again'}} Bearer
```

`raise` (not `return`) is the important part: because it is an **exception**, it unwinds out of any nested helper functions and dependencies (Lesson 108) in one go, straight to the error handling machinery. That is why you can raise it from deep inside a service function.

By default the body is `{"detail": ...}`. That is a fine start, but note that three *different* sources of errors in FastAPI produce **three different shapes** unless you unify them:

```python
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/items/{item_id}")
def item(item_id: int):
    if item_id == 0:
        raise HTTPException(404, "no such item")
    return item_id

@app.post("/only-post")
def only_post(): return "ok"

client = TestClient(app, raise_server_exceptions=False)
print("raised     :", client.get("/items/0").json())
print("validation :", client.get("/items/abc").json()["detail"][0]["msg"])
print("no route   :", client.get("/nowhere").json())
print("wrong verb :", client.get("/only-post").status_code, client.get("/only-post").json())
```

```text
raised     : {'detail': 'no such item'}
validation : Input should be a valid integer, unable to parse string as an integer
no route   : {'detail': 'Not Found'}
wrong verb : 405 {'detail': 'Method Not Allowed'}
```

A front-end developer must now handle: `detail` as a string, `detail` as a *list* of objects, and (if your code is careless) a plain-text `Internal Server Error`. Section 4 fixes this with one envelope.

---

## 2. A hidden danger in the default `422`

The built-in validation error echoes back the **offending input**. Usually harmless, but not when the value is a password:

```python
from typing import Annotated
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

class Register(BaseModel):
    email: str
    password: Annotated[str, Field(min_length=12)]

app = FastAPI()

@app.post("/register")
def register(data: Register): return {"ok": True}

r = TestClient(app).post("/register", json={"email": "a@x.com", "password": "hunter2"})
print(r.status_code)
print(r.json()["detail"][0])
```

```text
422
{'type': 'string_too_short', 'loc': ['body', 'password'], 'msg': 'String should have at least 12 characters', 'input': 'hunter2', 'ctx': {'min_length': 12}}
```

Look at the `input` field: the too-short password came straight back in the response. That text can also end up in a browser's network tab, a proxy log, or an error-tracking service. A well-designed handler reports **where** and **what** is wrong, without repeating the value. We will do exactly that.

---

## 3. Custom exceptions: keep your business code free of HTTP

In a small file, `raise HTTPException(404)` inside the endpoint is fine. In a real project, the code that knows a task doesn't exist is often a **service function** that has nothing to do with HTTP (it might also be called from a background job or a command-line script). It shouldn't import FastAPI or know that "not found" means `404`.

The cleaner design: the service raises a **domain exception** (a plain Python class, Phase 3), and **one handler** translates it to HTTP:

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

# ---- domain layer: no FastAPI imports ----
class AppError(Exception):
    status_code = 400
    code = "app_error"
    def __init__(self, message: str = ""):
        super().__init__(message or self.code)
        self.message = message or self.code

class NotFoundError(AppError):
    status_code = 404
    code = "not_found"

class ConflictError(AppError):
    status_code = 409
    code = "conflict"

TASKS = {1: "Write the report"}

def get_task(task_id: int) -> str:                      # a "service" function
    try:
        return TASKS[task_id]
    except KeyError:
        raise NotFoundError(f"Task {task_id} does not exist") from None

def create_task(task_id: int, title: str) -> None:
    if task_id in TASKS:
        raise ConflictError(f"Task {task_id} already exists")
    TASKS[task_id] = title

# ---- web layer: one handler for the whole family ----
app = FastAPI()

@app.exception_handler(AppError)
async def handle_app_error(request: Request, exc: AppError):
    return JSONResponse({"code": exc.code, "message": exc.message}, status_code=exc.status_code)

@app.get("/tasks/{task_id}")
def read(task_id: int):
    return {"title": get_task(task_id)}

@app.post("/tasks/{task_id}")
def create(task_id: int, title: str):
    create_task(task_id, title)
    return {"created": task_id}

client = TestClient(app)
print(client.get("/tasks/1").json())
r = client.get("/tasks/5");              print(r.status_code, r.json())
r = client.post("/tasks/1?title=x");     print(r.status_code, r.json())
```

```text
{'title': 'Write the report'}
404 {'code': 'not_found', 'message': 'Task 5 does not exist'}
409 {'code': 'conflict', 'message': 'Task 1 already exists'}
```

`@app.exception_handler(AppError)` registers a function that runs whenever that exception type (**or any subclass**) escapes an endpoint. Because `NotFoundError` and `ConflictError` inherit from `AppError`, one handler serves them all, and the status code comes from a class attribute (Phase 3: class attributes and inheritance doing real work).

Benefits: the services are testable without a web server; the HTTP mapping lives in one place; and a new error type is three lines.

---

## 4. One envelope for every error

Now unify everything. The shape TaskDesk uses:

```json
{
  "error": {
    "code": "not_found",
    "message": "Task 5 does not exist",
    "request_id": "9f3c2a1b7d4e",
    "details": [ ... ]            ← only for validation errors
  }
}
```

- `code`: short, stable, **machine-readable** (`not_found`, `validation_error`). Clients `switch` on this. Never change one once published.
- `message`: human-readable; may be reworded freely.
- `request_id`: ties the response to the log lines (Lesson 109). A user quoting it lets you find the exact request.
- `details`: a list for field-level problems.

You need four handlers to cover every route to an error:

| Exception | Raised when | Default response |
|-----------|-------------|------------------|
| your `AppError` family | your code decides | (none: you wrote it) |
| `RequestValidationError` | request fails Pydantic validation | `422` + `detail` list |
| `StarletteHTTPException` | `HTTPException`, unknown route (404), wrong method (405) | `{"detail": ...}` |
| any other `Exception` | a bug | plain `500` text |

Here is the whole mechanism, the same one that runs in TaskDesk's `app/errors.py`. Read it once through and then run it:

```python
import logging
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from starlette.exceptions import HTTPException as StarletteHTTPException

logger = logging.getLogger("demo.errors")

class AppError(Exception):
    status_code = 400
    code = "app_error"
    def __init__(self, message: str = ""):
        super().__init__(message or self.code)
        self.message = message or self.code

class NotFoundError(AppError):
    status_code = 404
    code = "not_found"

class AuthenticationError(AppError):
    status_code = 401
    code = "unauthenticated"

def _body(request: Request, code: str, message: str, details: list | None = None) -> dict:
    error = {"code": code, "message": message, "request_id": getattr(request.state, "request_id", None)}
    if details is not None:
        error["details"] = details
    return {"error": error}

def install_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def handle_app_error(request: Request, exc: AppError):
        headers = {"WWW-Authenticate": "Bearer"} if exc.status_code == 401 else None
        return JSONResponse(_body(request, exc.code, exc.message), status_code=exc.status_code, headers=headers)

    @app.exception_handler(RequestValidationError)
    async def handle_validation(request: Request, exc: RequestValidationError):
        details = [
            {"where": ".".join(str(p) for p in err["loc"]), "problem": err["msg"], "type": err["type"]}
            for err in exc.errors()                      # NOTE: we do not copy err["input"]
        ]
        return JSONResponse(_body(request, "validation_error", "Request is not valid", details), status_code=422)

    @app.exception_handler(StarletteHTTPException)
    async def handle_http(request: Request, exc: StarletteHTTPException):
        return JSONResponse(
            _body(request, f"http_{exc.status_code}", str(exc.detail)),
            status_code=exc.status_code,
            headers=getattr(exc, "headers", None),
        )

    @app.exception_handler(Exception)
    async def handle_unexpected(request: Request, exc: Exception):
        logger.exception("unhandled error on %s %s", request.method, request.url.path)
        return JSONResponse(_body(request, "internal_error", "Something went wrong"), status_code=500)

# ------------------------------------------------------------------ try it
app = FastAPI()
install_error_handlers(app)

@app.middleware("http")
async def fake_request_id(request: Request, call_next):     # Lesson 109 does this properly
    request.state.request_id = "req-0001"
    return await call_next(request)

@app.get("/tasks/{task_id}")
def read(task_id: int):
    if task_id == 404:
        raise NotFoundError("Task 404 does not exist")
    if task_id == 401:
        raise AuthenticationError("Token expired")
    if task_id == 500:
        raise RuntimeError("database password is hunter2")        # a bug with a secret in it
    return {"id": task_id}

@app.post("/register")
def register(email: str, age: int): return "ok"

client = TestClient(app, raise_server_exceptions=False)
def show(label, r):
    print(label.ljust(11), r.status_code, r.json())

show("app error", client.get("/tasks/404"))
r = client.get("/tasks/401"); show("auth error", r); print("            WWW-Authenticate:", r.headers["www-authenticate"])
show("validation", client.post("/register?age=old"))
show("no route", client.get("/nowhere"))
r = client.put("/register"); show("wrong verb", r); print("            allow:", r.headers["allow"])
show("bug", client.get("/tasks/500"))
```

```text
app error   404 {'error': {'code': 'not_found', 'message': 'Task 404 does not exist', 'request_id': 'req-0001'}}
auth error  401 {'error': {'code': 'unauthenticated', 'message': 'Token expired', 'request_id': 'req-0001'}}
            WWW-Authenticate: Bearer
validation  422 {'error': {'code': 'validation_error', 'message': 'Request is not valid', 'request_id': 'req-0001', 'details': [{'where': 'query.email', 'problem': 'Field required', 'type': 'missing'}, {'where': 'query.age', 'problem': 'Input should be a valid integer, unable to parse string as an integer', 'type': 'int_parsing'}]}}
no route    404 {'error': {'code': 'http_404', 'message': 'Not Found', 'request_id': 'req-0001'}}
wrong verb  405 {'error': {'code': 'http_405', 'message': 'Method Not Allowed', 'request_id': 'req-0001'}}
            allow: POST
bug         500 {'error': {'code': 'internal_error', 'message': 'Something went wrong', 'request_id': 'req-0001'}}
```

Go through the six outputs:

1. **App error**, **auth error**: the envelope with the code the exception class carries. The `401` also includes the `WWW-Authenticate` header that HTTP requires.
2. **Validation**: one envelope; each problem in `details` has `where`, `problem` and `type`, and **no copy of the input**.
3. **No route** and **wrong verb** (which were plain `{"detail": ...}` before) now use the same envelope, and the `allow` header on the `405` was preserved (the `headers=` argument).
4. **The bug**: the client sees only "Something went wrong"; the sentence containing `hunter2` is nowhere in the response. The secret detail stays on the server, in the log.

---

## 5. ⚠️ Which `HTTPException` do you register?

FastAPI has its own `HTTPException` (in `fastapi`), but it is a **subclass** of Starlette's. Errors that Starlette raises itself, such as 404 for an unknown route and 405 for a wrong method, use Starlette's class. A handler registered for FastAPI's subclass misses them:

```python
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from starlette.exceptions import HTTPException as StarletteHTTPException

def build(register_for):
    app = FastAPI()

    @app.exception_handler(register_for)
    async def handler(request, exc):
        return JSONResponse({"custom": exc.detail}, status_code=exc.status_code)

    @app.get("/raise")
    def raise_it():
        raise HTTPException(418, "teapot")

    return TestClient(app)

for cls in (HTTPException, StarletteHTTPException):
    client = build(cls)
    print(f"{cls.__module__:20}", client.get("/raise").json(), client.get("/nowhere").json())
```

```text
fastapi.exceptions   {'custom': 'teapot'} {'detail': 'Not Found'}
starlette.exceptions {'custom': 'teapot'} {'custom': 'Not Found'}
```

With the FastAPI class, your own `raise` is formatted but the unknown route (`/nowhere`) still returns the default shape. **Register `StarletteHTTPException`** (as the full example above does) and everything is covered.

---

## 6. The catch-all handler and the `TestClient` surprise

`@app.exception_handler(Exception)` is the last line of defence for bugs. Two things to know:

1. It is a **safety net, not a fix**. The handler's job is to log the traceback and return a safe `500`; the bug still has to be repaired.
2. The server **still reports the exception** after your handler has sent the response (so that your logging and monitoring see it). In tests, `TestClient` therefore **re-raises** the exception by default, which surprises people:

```python
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

app = FastAPI()

@app.exception_handler(Exception)
async def safe(request, exc):
    return JSONResponse({"error": "oops"}, status_code=500)

@app.get("/bug")
def bug():
    raise RuntimeError("secret internals")

try:
    TestClient(app).get("/bug")
except RuntimeError as exc:
    print("default client re-raised:", exc)

r = TestClient(app, raise_server_exceptions=False).get("/bug")
print("what a real client gets :", r.status_code, r.json())
```

```text
default client re-raised: secret internals
what a real client gets : 500 {'error': 'oops'}
```

In tests of the `500` path, use `raise_server_exceptions=False` to see the response a real client would receive.

### 6.1 Logging with the traceback

`logger.exception(...)` (inside an `except`-like context, which an exception handler is) records the message **and the full traceback**. Check that for yourself, together with the request id from Lesson 109:

```python
import logging
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

records: list[logging.LogRecord] = []

class Collect(logging.Handler):
    def emit(self, record): records.append(record)

logger = logging.getLogger("demo.unhandled")
logger.addHandler(Collect())
logger.propagate = False

app = FastAPI()

@app.exception_handler(Exception)
async def unexpected(request, exc):
    logger.exception("unhandled error on %s %s", request.method, request.url.path)
    return JSONResponse({"error": {"code": "internal_error", "message": "Something went wrong"}}, status_code=500)

@app.get("/divide/{n}")
def divide(n: int):
    return 100 // n

client = TestClient(app, raise_server_exceptions=False)
print(client.get("/divide/4").json())
r = client.get("/divide/0")
print(r.status_code, r.json())

rec = records[0]
print(rec.levelname, "|", rec.getMessage())
print("traceback captured:", rec.exc_info is not None, "|", rec.exc_info[0].__name__, "-", rec.exc_info[1])
```

```text
25
500 {'error': {'code': 'internal_error', 'message': 'Something went wrong'}}
ERROR | unhandled error on GET /divide/0
traceback captured: True | ZeroDivisionError - integer division or modulo by zero
```

The client learned nothing about the division by zero; the log has the exception type, the message and the traceback. That is the golden rule from the top of the lesson in action.

---

## 7. Handling failed *responses* and customising the defaults

Two more exceptions are worth a handler:

- **`ResponseValidationError`**: your endpoint returned data that doesn't fit its `response_model` (Lesson 107). It is a server bug; log the details, return a generic `500`.
- You can reuse FastAPI's **default handlers** inside your own to add behaviour (logging, metrics) without rewriting them.

```python
from fastapi import FastAPI
from fastapi.exception_handlers import http_exception_handler
from fastapi.exceptions import ResponseValidationError
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI()
seen: list[str] = []

@app.exception_handler(StarletteHTTPException)
async def counted(request, exc):
    seen.append(f"http {exc.status_code}")
    return await http_exception_handler(request, exc)             # then behave like the default

@app.exception_handler(ResponseValidationError)
async def bad_response(request, exc):
    first = exc.errors()[0]
    seen.append(f"response invalid at {first['loc']}: {first['type']}")
    return JSONResponse({"error": "bad server data"}, status_code=500)

class Out(BaseModel):
    id: int

@app.get("/out", response_model=Out)
def out():
    return {"oops": 1}                                            # our bug: no `id`

client = TestClient(app)
print(client.get("/nowhere").json())
print(client.get("/out").json())
print(seen)
```

```text
{'detail': 'Not Found'}
{'error': 'bad server data'}
['http 404', "response invalid at ('response', 'id'): missing"]
```

---

## 8. Choosing the right status code

Pick the code that tells the client **what to do next**:

| Situation | Code | Notes |
|-----------|:----:|-------|
| Body/query/path fails validation | **422** | automatic in FastAPI |
| Well-formed input, but a rule is violated ("end date before start date") | **422** (or 400) | pick one and stay consistent |
| Not logged in / bad or expired token | **401** | include `WWW-Authenticate` |
| Logged in, but not allowed | **403** | |
| Resource doesn't exist | **404** | |
| Resource exists but belongs to someone else | **404** | hiding it avoids revealing that it exists (TaskDesk does this) |
| Duplicate / state conflict (e-mail taken, already completed) | **409** | |
| Rate limit exceeded | **429** | add `Retry-After` |
| Our bug | **500** | never include internals |
| A dependency is down (the SAP system is unreachable) | **502 / 503 / 504** | 504 when it timed out (Lesson 111) |

Two professional habits: **don't use `200` for errors** ("success: false" inside a 200 breaks every HTTP tool), and **don't use `500` for client mistakes** (it triggers your alerts).

> *An industry alternative.* RFC 9457 defines a standard error format ("problem details", content type `application/problem+json`) with fields `type`, `title`, `status`, `detail`, `instance`. Our envelope is similar in spirit; if you build an API that many outside teams consume, consider adopting the standard shape. What matters most is picking **one** format and applying it everywhere.

---

## 9. What exception handlers cannot do

- They handle errors raised **while producing the response**. If something fails in a `BackgroundTask` after the response has been sent (Lesson 112), there is no response left to change; you can only **log** it.
- They don't catch errors in the **middleware** itself, nor errors raised during **start-up** (`lifespan`).
- `HTTPException` is for *HTTP-layer* code (endpoints, dependencies). In services, raise your domain exceptions (section 3).

---

## 10. Where this appears in TaskDesk

| Idea | Where |
|------|-------|
| Domain exceptions with a `status_code` and `code` | `app/errors.py`: `AppError`, `NotFoundError`, `ConflictError`, `PermissionDeniedError`, `AuthenticationError` |
| Services raise domain errors, no HTTP knowledge | `app/services/*.py`, e.g. `raise NotFoundError(f"Project {project_id} not found")` |
| One envelope; four handlers | `install_error_handlers` in `app/errors.py` (the code of section 4 *is* that file) |
| `request_id` in the error body | `request.state.request_id`, set by `RequestContextMiddleware` (Lesson 109) |
| Validation errors without echoing input | `handle_validation` copies only `loc`, `msg`, `type` |
| 404 instead of 403 for other people's data | `project_service.get_project` |
| Tests of the 500 path | `tests/test_integrations_and_errors.py` |

---

## ✅ Takeaways

- Error responses are part of the API **contract**. Give the client a safe, consistent, machine-readable summary; keep the technical truth in the **logs**, tied together by a request id.
- `raise HTTPException(status_code, detail, headers)` stops the endpoint at once; it works from deep inside helpers and dependencies. Use `raise`, never `return`.
- The default `422` echoes the invalid **input**, which may be a password: replace the handler and report only `where`, `problem`, `type`.
- Keep business code free of HTTP: raise **domain exceptions** (`NotFoundError(AppError)`) and translate them in **one** handler. A handler for a base class also covers all its subclasses.
- Register handlers for `AppError`, `RequestValidationError`, **Starlette's** `HTTPException` (it also catches unknown routes and wrong methods) and `Exception` to get one envelope everywhere.
- The catch-all handler logs with `logger.exception` (message + traceback), returns a bland `500`, and **never** reveals `str(exc)`. In tests use `TestClient(app, raise_server_exceptions=False)` to see what a real client gets.
- `ResponseValidationError` signals a server bug (bad data against the `response_model`); you can wrap FastAPI's default handlers to add logging.
- Choose codes by what the client should do next: 401 vs 403 vs 404 vs 409 vs 422; never `200` for errors, never `500` for client mistakes.

---

## 🎯 Checkpoint 110

**Q1**

```python
# Q1
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()

def find(n):
    if n > 3:
        raise HTTPException(404, f"{n} not found")
    return n

@app.get("/n/{n}")
def read(n: int):
    value = find(n)
    return {"value": value}

c = TestClient(app)
print(c.get("/n/2").json())
r = c.get("/n/9")
print(r.status_code, r.json())
```

**Q2**

```python
# Q2
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

class AppError(Exception):
    status_code = 400
class OutOfStock(AppError):
    status_code = 409

app = FastAPI()

@app.exception_handler(AppError)
async def handle(request, exc: AppError):
    return JSONResponse({"error": type(exc).__name__}, status_code=exc.status_code)

@app.get("/buy")
def buy():
    raise OutOfStock()

r = TestClient(app).get("/buy")
print(r.status_code, r.json())
```

**Q3**

```python
# Q3
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient

app = FastAPI()

@app.exception_handler(Exception)
async def safe(request, exc):
    return JSONResponse({"error": "internal"}, status_code=500)

@app.get("/bug")
def bug():
    return 1 / 0

try:
    TestClient(app).get("/bug")
    print("no exception reached the test")
except ZeroDivisionError:
    print("the test saw ZeroDivisionError")

r = TestClient(app, raise_server_exceptions=False).get("/bug")
print(r.status_code, r.json())
```

**Q4**

```python
# Q4
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI()

@app.exception_handler(StarletteHTTPException)
async def fmt(request, exc):
    return JSONResponse({"code": f"http_{exc.status_code}"}, status_code=exc.status_code)

c = TestClient(app)
print(c.get("/nowhere").json())
print(c.post("/nowhere").status_code)
```

**Q5 — explain in words:** A colleague writes `return HTTPException(404, "not found")` instead of `raise`. What happens, and why is `raise` the right tool?

**Q6 — explain in words:** Why should the service layer raise `NotFoundError` rather than `HTTPException`? Name two benefits.

**Q7 — explain in words:** A client reports "I got a 500 at 14:03". What two things in TaskDesk's design let you find the cause quickly, and what does the client's response deliberately *not* contain?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
{'value': 2}
404 {'detail': '9 not found'}
```

The exception is raised inside `find`, but it unwinds out through `read` all the way to FastAPI, which turns it into the `404`. The line `return {"value": value}` never runs for 9.

**Q2**

```text
409 {'error': 'OutOfStock'}
```

The handler is registered for the base class `AppError`, so it also handles the subclass `OutOfStock`, and picks up its own `status_code`.

**Q3**

```text
the test saw ZeroDivisionError
500 {'error': 'internal'}
```

The handler sent a safe `500`, but the server still re-raises the original exception after sending, so by default `TestClient` raises it into your test. With `raise_server_exceptions=False` you see the response a real client gets.

**Q4**

```text
{'code': 'http_404'}
404
```

Because the handler is registered for Starlette's `HTTPException`, it also formats errors that FastAPI creates internally. No route matches `/nowhere`, so both the `GET` and the `POST` are `404`s, and both go through the handler.

**Q5**

`return` just sends the exception object back as if it were data; FastAPI cannot turn it into JSON, so you get a confusing `500` (or serialization error) instead of a `404`. `raise` interrupts the function immediately, unwinds through every nested call (helpers, dependencies), and hands the exception to FastAPI's error machinery, which builds the right response.

**Q6**

(1) The service stays independent of the web framework, so it can be called from a background job, a script or a unit test without importing FastAPI. (2) The mapping from "kind of error" to HTTP status lives in **one** handler instead of being repeated in every endpoint, so changing the format or the codes is a one-place change. (Also: adding a new error type is a three-line class.)

**Q7**

The **request id** in the error body (the client quotes it, you search the logs for it) and the **logged traceback** written by the catch-all handler with `logger.exception` (each log line carries the request id). The response deliberately contains no exception message, no traceback and no internal data: just `internal_error` and a generic message.

</details>

**Next: Lesson 111 — Async endpoints. `async def` vs `def`, the event loop, blocking calls, `to_thread`, timeouts, lifespan, streaming and WebSockets.**

---

# Lesson 111 — Async Endpoints

In Phase 5 you learned `async`/`await`: one thread, many tasks, each task politely giving up the floor while it waits. This lesson answers the practical question every FastAPI developer faces dozens of times:

> **Should this endpoint be `def` or `async def`?**

Getting this wrong does not cause an error. It causes a server that works perfectly in testing and then **freezes under load**. The good news: the rules are short, and you can *see* them with a few experiments.

> **Analogy: a restaurant with one waiter and a kitchen crew.**
> The **waiter** is the *event loop*: one person, serving every table. A good waiter never stands still: he takes an order, hands it to the kitchen, and while the food cooks he serves other tables.
> `await` means "this will take a while, I'll come back to it, go serve others meanwhile".
> The **kitchen crew** is a pool of *worker threads*. Slow jobs that cannot be "paused politely" are given to the crew.
> If the waiter personally stands at the stove watching a pot (a **blocking call**), *every other table waits*, even though the waiter is the only one who can take orders.

---

## 1. What FastAPI does with `def` and `async def`

FastAPI looks at how you declared each endpoint (and dependency) and treats it accordingly:

| You write | FastAPI runs it | In terms of the restaurant |
|-----------|-----------------|----------------------------|
| `async def endpoint(...)` | **directly on the event loop** | the waiter does it himself |
| `def endpoint(...)` | **in a worker thread** (a thread pool) | handed to the kitchen crew |

Prove it. A running event loop exists in the first case, and not in the second:

```python
import asyncio
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/async-endpoint")
async def a():
    return {"event_loop_here": asyncio.get_running_loop() is not None}

@app.get("/sync-endpoint")
def s():
    try:
        asyncio.get_running_loop()
        return {"event_loop_here": True}
    except RuntimeError:                       # "no running event loop" in this thread
        return {"event_loop_here": False}

client = TestClient(app)
print(client.get("/async-endpoint").json())
print(client.get("/sync-endpoint").json())
```

```text
{'event_loop_here': True}
{'event_loop_here': False}
```

The `def` endpoint ran in a **different thread, where no event loop exists**. That is not a bug; it is the design that lets plain, blocking code coexist safely with an async server.

The thread pool is not unlimited. The default is 40 threads, so 41 simultaneous slow `def` requests would make the 41st wait:

```python
import asyncio
import anyio.to_thread

async def main():
    print("worker threads available by default:", anyio.to_thread.current_default_thread_limiter().total_tokens)

asyncio.run(main())
```

```text
worker threads available by default: 40
```

(`anyio` is the library FastAPI/Starlette use for this. The number can be changed, but if you need more than a few dozen, the real fix is usually to use async code.)

---

## 2. ⚠️ The cardinal sin: blocking inside `async def`

`async def` makes **you** responsible for never blocking. A call like `time.sleep(5)`, `requests.get(...)`, a blocking database driver or a big CPU loop inside an `async def` endpoint stops the **entire event loop**: no other request can be served until it finishes, because the single waiter is stuck at the stove.

Here is a test you can read like a movie script. Four slow endpoints, each takes 0.4 seconds in a different way. While each is running, a client sends a tiny `/ping` request 0.1 seconds later. We log the order in which things finish. Predict all four lines before running:

```python
import asyncio
import time
import httpx2 as httpx
from fastapi import FastAPI

app = FastAPI()
log: list[str] = []

@app.get("/blocking")
async def blocking():                       # async def + a BLOCKING call
    time.sleep(0.4)
    log.append("slow endpoint finished")
    return "b"

@app.get("/awaiting")
async def awaiting():                       # async def + a proper await
    await asyncio.sleep(0.4)
    log.append("slow endpoint finished")
    return "a"

@app.get("/plain-def")
def plain_def():                            # plain def: runs in the thread pool
    time.sleep(0.4)
    log.append("slow endpoint finished")
    return "p"

@app.get("/to-thread")
async def to_thread():                      # async def, blocking work handed to a thread
    await asyncio.to_thread(time.sleep, 0.4)
    log.append("slow endpoint finished")
    return "t"

@app.get("/ping")
async def ping():
    log.append("ping answered")
    return "pong"

async def scenario(slow_path: str) -> list[str]:
    log.clear()
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
        slow = asyncio.create_task(client.get(slow_path))     # start the slow request...
        await asyncio.sleep(0.1)                              # ...let it get going...
        await client.get("/ping")                             # ...then send a quick one
        await slow
    return list(log)

async def main():
    for path in ("/blocking", "/awaiting", "/plain-def", "/to-thread"):
        print(path.ljust(11), await scenario(path))

asyncio.run(main())
```

```text
/blocking   ['slow endpoint finished', 'ping answered']
/awaiting   ['ping answered', 'slow endpoint finished']
/plain-def  ['ping answered', 'slow endpoint finished']
/to-thread  ['ping answered', 'slow endpoint finished']
```

Read the four lines:

- `/blocking`: the `ping` had to wait until the slow endpoint finished, even though `ping` is instant. **The whole server was frozen for 0.4 s.** Multiply by a hundred users and your API appears dead.
- `/awaiting`, `/plain-def`, `/to-thread`: the ping was answered **while** the slow work was in progress. The server stayed responsive.

(This script talks to the app directly in memory with an async HTTP client, `httpx2.AsyncClient` + `ASGITransport`, which is also how Lesson 115 tests async code. The sleeps are 0.4 s and 0.1 s, far enough apart that the order is the same on every machine.)

The first line is the one to burn into memory. It is also the *silent* mistake: the code is correct, the tests pass, and it only shows under concurrent load.

### 2.1 What counts as "blocking"?

Anything that makes the thread wait without handing control back:

| Blocking (don't call directly in `async def`) | Non-blocking alternative |
|-----------------------------------------------|--------------------------|
| `time.sleep(n)` | `await asyncio.sleep(n)` |
| the `requests` library | `httpx.AsyncClient` (`await client.get(...)`) |
| a blocking DB driver (`psycopg2`, `pymssql`, plain `sqlite3`) | an async driver (`asyncpg`, `aiosqlite`) with SQLAlchemy's async engine (Lesson 116) |
| **`pyrfc`**, the SAP RFC connector (it is a blocking C library) | run it with `asyncio.to_thread` (below) |
| `subprocess.run`, `open(...).read()` of big files | `asyncio.create_subprocess_exec`, `aiofiles`, or `to_thread` |
| a long CPU loop (parsing, hashing, image work) | a thread **does not help much** (the GIL); use a process pool or a worker service |

> **For SAP developers.** An RFC call to an SAP system is a network round trip on a synchronous library. Called directly inside `async def`, one slow SAP system stops your whole API. Called from a plain `def` endpoint or via `asyncio.to_thread`, only that one request waits. OData and other HTTP-based SAP APIs, called through `httpx.AsyncClient`, are naturally async.

---

## 3. The decision table

```text
Does the endpoint (or a dependency) do I/O, i.e. wait for something outside the program?
│
├─ NO (pure, quick computation)
│     └─ either works; plain `def` is simplest.
│
└─ YES
      ├─ Do you have an ASYNC library for it (httpx, asyncpg/aiosqlite, redis.asyncio...)?
      │       └─ YES → `async def` and `await` it.   ← best throughput
      │
      └─ Only a BLOCKING library (pyrfc, requests, psycopg2, ...)?
              ├─ whole endpoint is blocking code      → plain `def`  (FastAPI uses a thread)
              └─ blocking call inside async code      → `await asyncio.to_thread(func, *args)`
```

Practical rules:

1. **When in doubt, use plain `def`.** FastAPI handles it correctly, and a slow `def` only ties up one thread. A wrongly blocking `async def` ties up everything.
2. **Never mix**: don't call a blocking function from `async def`, and don't `await` inside `def` (that is a syntax error).
3. **Be consistent in a call chain.** If an `async def` endpoint calls a service function that uses an async DB session, the service function must be `async def` too, and be `await`ed. Forgetting `await` is the most common async bug, and Python warns you: `coroutine ... was never awaited`.

---

## 4. `asyncio.to_thread` for blocking calls inside async code

`await asyncio.to_thread(func, *args, **kwargs)` runs an ordinary function in a worker thread and gives you its result without blocking the loop (Phase 5, Lesson 94). TaskDesk uses it for its simulated SAP RFC client:

```python
import asyncio
import time
from fastapi import FastAPI
from fastapi.testclient import TestClient

class RfcClient:
    """Stand-in for a blocking SAP library such as pyrfc."""
    def call(self, function: str, **params) -> dict:
        time.sleep(0.05)                                   # the network round trip to SAP
        return {"function": function, "ECHOTEXT": params.get("REQUTEXT", "")}

rfc = RfcClient()
app = FastAPI()

@app.get("/sap/ping")
async def ping_sap(text: str = "hello"):
    return await asyncio.to_thread(rfc.call, "STFC_CONNECTION", REQUTEXT=text)

print(TestClient(app).get("/sap/ping", params={"text": "hi SAP"}).json())
```

```text
{'function': 'STFC_CONNECTION', 'ECHOTEXT': 'hi SAP'}
```

Always pass the **function and its arguments separately** (`to_thread(rfc.call, "STFC_CONNECTION", REQUTEXT=text)`), not a call result: `to_thread(rfc.call("..."))` would perform the blocking call right there on the loop, which defeats the purpose.

---

## 5. Timeouts: never wait forever on another system

Any call to something outside your control (SAP, a payment API, an LLM) can hang. Without a timeout, the request, and the client waiting on it, hangs with it. Wrap the wait in `asyncio.wait_for` and turn the failure into a clear HTTP error: **`504 Gateway Timeout`**, meaning "an upstream system didn't answer in time".

```python
import asyncio
import time
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

events: list[str] = []

def slow_rfc_call() -> str:
    time.sleep(0.3)                                       # SAP is having a bad day
    events.append("worker thread finished")
    return "late answer"

app = FastAPI()

@app.get("/sap/ping")
async def ping_sap():
    try:
        return await asyncio.wait_for(asyncio.to_thread(slow_rfc_call), timeout=0.1)
    except TimeoutError:
        events.append("endpoint gave up")
        raise HTTPException(status_code=504, detail="SAP system did not answer in time") from None

r = TestClient(app).get("/sap/ping")
print(r.status_code, r.json())
print(events)
```

```text
504 {'detail': 'SAP system did not answer in time'}
['endpoint gave up', 'worker thread finished']
```

The client got a quick, honest `504`. (The test client waits for leftover threads before it returns, which is why the second entry is already in the list; on a running server the thread would simply finish a moment later in the background.) But look at `events`: **the worker thread was not stopped**; it ran to completion (`worker thread finished`) *after* the endpoint had already given up. Python has no safe way to kill a thread. So a timeout protects **your caller**, not the resource behind it. Remember this when the "slow call" has side effects (a booking, a posting): a timed-out call may still succeed later. With an *async* library (`httpx`), the timeout truly cancels the request.

---

## 6. Many things at once in a single request: `asyncio.gather`

A dashboard endpoint might need data from three systems. Awaiting them one after another adds their latencies; starting them together costs only the slowest. `asyncio.gather` (or `asyncio.TaskGroup`, Phase 5) does this:

```python
import asyncio
from fastapi import FastAPI
from fastapi.testclient import TestClient

async def fetch(source: str, delay: float, log: list[str]) -> str:
    log.append(f"start {source}")
    await asyncio.sleep(delay)                      # pretend: an HTTP call
    log.append(f"end {source}")
    return source.upper()

app = FastAPI()

@app.get("/dashboard")
async def dashboard():
    log: list[str] = []
    sales, stock, tickets = await asyncio.gather(
        fetch("sales", 0.20, log),
        fetch("stock", 0.10, log),
        fetch("tickets", 0.05, log),
    )
    return {"data": [sales, stock, tickets], "log": log}

print(TestClient(app).get("/dashboard").json())
```

```text
{'data': ['SALES', 'STOCK', 'TICKETS'], 'log': ['start sales', 'start stock', 'start tickets', 'end tickets', 'end stock', 'end sales']}
```

All three *started* before any finished, results arrive in the order you listed them (not the order they completed), and the total time is about that of the slowest call (0.2 s), not the sum (0.35 s). This is the real payoff of `async`: **waiting in parallel**.

---

## 7. Lifespan: start-up and shut-down code

Some resources must be created **once** when the server starts and released when it stops: the database engine, an HTTP client, a background worker. FastAPI's tool is the **lifespan**, an async context manager (Phase 3 and 5) passed to the app:

```python
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.testclient import TestClient

trace: list[str] = []

@asynccontextmanager
async def lifespan(app: FastAPI):
    # ---------- startup: runs once, before the first request ----------
    trace.append("startup")
    app.state.queue = asyncio.Queue()
    app.state.done = []

    async def worker():
        while True:
            word = await app.state.queue.get()
            app.state.done.append(word.upper())
            app.state.queue.task_done()

    task = asyncio.create_task(worker())
    yield                                           # <-- the application runs here
    # ---------- shutdown: runs once, when the server stops ----------
    task.cancel()
    trace.append(f"shutdown (processed {app.state.done})")

app = FastAPI(lifespan=lifespan)

@app.post("/submit/{word}")
async def submit(word: str):
    app.state.queue.put_nowait(word)
    return {"queued": word}

@app.post("/flush")
async def flush():
    await app.state.queue.join()                    # wait until the worker caught up
    return app.state.done

print("before the server starts:", trace)
with TestClient(app) as client:                     # `with` runs startup and shutdown
    client.post("/submit/apple")
    client.post("/submit/pear")
    print(client.post("/flush").json(), "| during:", trace)
print("after the server stops:", trace)
```

```text
before the server starts: []
['APPLE', 'PEAR'] | during: ['startup']
after the server stops: ['startup', "shutdown (processed ['APPLE', 'PEAR'])"]
```

Everything before `yield` is start-up; everything after is shut-down; the app serves requests in between. This is the structure of TaskDesk's `create_app` (`app/main.py`): it builds the engine, creates tables, starts the `JobManager` worker, puts them on `app.state`, and on shutdown stops the worker and disposes the engine. The details to remember:

- A worker started with `asyncio.create_task` must be **cancelled** at shutdown, otherwise it is left dangling.
- Tests need `with TestClient(app) as client:` to trigger the lifespan (Lesson 105 told you; here is the reason).
- Older tutorials use `@app.on_event("startup")`. That still works but is deprecated: use `lifespan`.

---

## 8. Streaming: sending data as it is produced

Some responses can't be built at once: a long export, a progress report, tokens arriving from an LLM. **Server-Sent Events (SSE)** is a simple web standard for this: the server keeps the connection open and sends a series of small text events that browsers read with `EventSource`. Current FastAPI supports it directly: make the endpoint an **async generator** (an `async def` with `yield`) and set `response_class=EventSourceResponse`:

```python
from collections.abc import AsyncIterable
from fastapi import FastAPI
from fastapi.sse import EventSourceResponse, ServerSentEvent
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()

class Progress(BaseModel):
    step: int
    percent: int

@app.get("/export/progress", response_class=EventSourceResponse)
async def progress() -> AsyncIterable[Progress]:
    for step in range(1, 4):
        yield Progress(step=step, percent=step * 33)           # each yield = one event

@app.get("/export/events", response_class=EventSourceResponse)
async def events() -> AsyncIterable[ServerSentEvent]:
    yield ServerSentEvent(data={"msg": "started"}, event="status", id="1")
    yield ServerSentEvent(raw_data="free text line", event="note")

client = TestClient(app)
r = client.get("/export/progress")
print(r.headers["content-type"])
print(repr(r.text))
print(repr(client.get("/export/events").text))
```

```text
text/event-stream; charset=utf-8
'data: {"step":1,"percent":33}\n\ndata: {"step":2,"percent":66}\n\ndata: {"step":3,"percent":99}\n\n'
'event: status\ndata: {"msg": "started"}\nid: 1\n\nevent: note\ndata: free text line\n\n'
```

The text on the wire is the SSE format: lines such as `event:`, `data:` and `id:`, with a **blank line ending each event**. A browser handles it with three lines of JavaScript (`new EventSource(url).onmessage = ...`), and the connection reconnects automatically. It is one-way (server → client), which is exactly right for progress bars and LLM token streams.

If your FastAPI version predates `fastapi.sse`, the same result comes from returning a `StreamingResponse` (Lesson 107) with `media_type="text/event-stream"` and an async generator that yields strings like `"data: ...\n\n"`.

> **Streaming and dependencies.** An endpoint that streams while holding a database session needs the session to stay open until the last event is sent. That is why `yield` dependencies default to `scope="request"` (Lesson 108, section 5.2).

---

## 9. WebSockets: two-way conversations

SSE is one-way. When both sides talk freely (chat, collaborative editing, live dashboards with controls) use a **WebSocket**: one long-lived connection, messages in both directions.

```python
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.testclient import TestClient

app = FastAPI()
trace: list[str] = []

@app.websocket("/ws")
async def chat(websocket: WebSocket):
    await websocket.accept()                          # complete the handshake
    try:
        while True:
            message = await websocket.receive_text()  # wait for the client
            await websocket.send_text(f"echo: {message}")
    except WebSocketDisconnect:
        trace.append("client left")                   # clean up here

client = TestClient(app)
with client.websocket_connect("/ws") as ws:
    ws.send_text("hello")
    print(ws.receive_text())
    ws.send_text("again")
    print(ws.receive_text())
print(trace)
```

```text
echo: hello
echo: again
['client left']
```

The shape: `accept()`, then a loop of `receive_*` / `send_*`, and a `try/except WebSocketDisconnect` because the client can leave at any moment. A WebSocket handler is always `async def`: the connection is idle most of the time, which is just what the event loop is good at.

To send one message to **many** clients (a chat room), keep a set of connected sockets in a small manager class and loop over it. State like that lives in one process; with several server processes you need a shared broker (for example Redis pub/sub), as with all in-memory state in Lesson 112.

Authenticating a WebSocket is different from HTTP, since browsers can't set an `Authorization` header on it; Lesson 113 notes the common patterns (a short-lived token in the query string, or a first message).

---

## 10. Shared state and "race conditions" in async code

Because there is one thread, async code is only interrupted at `await` points. That makes it safer than threads, but not safe from every race:

```python
import asyncio

balance = 100

async def withdraw(amount: int) -> str:
    global balance
    if balance >= amount:             # 1. check
        await asyncio.sleep(0)        # 2. ...any await here lets another task run!
        balance -= amount             # 3. act on a check that is no longer true
        return "ok"
    return "refused"

async def main():
    results = await asyncio.gather(withdraw(80), withdraw(80))
    print(results, "balance:", balance)

asyncio.run(main())
```

```text
['ok', 'ok'] balance: -60
```

Both tasks passed the check before either subtracted, so 160 was withdrawn from 100: the balance went negative. The cure is the same as in Phase 5: do the check and the update **without an `await` in between**, use an `asyncio.Lock`, or (for data that matters) let the **database** enforce it with a transaction or a constraint. Plain `def` endpoints running in several threads at once have the same problem, and worse, since they can be interrupted anywhere.

---

## 11. Where this appears in TaskDesk

| Idea | Where |
|------|-------|
| Endpoints are `async def` and `await` async DB calls | every router; `AsyncSession` (Lesson 116) |
| Blocking SAP library hidden behind `to_thread` + timeout + `504` | `app/routers/integrations.py` (`ping_sap`) and `app/sap.py` |
| Lifespan: engine, tables, job worker, `app.state` | `create_app` in `app/main.py` |
| A background `asyncio` worker with a queue | `app/jobs.py` (`JobManager`), started and cancelled by the lifespan |
| Tests that exercise lifespan | `client` fixture in `tests/conftest.py` (`with TestClient(app)`) |
| `504` test with a deliberately slow fake | `tests/test_integrations_and_errors.py` |

---

## ✅ Takeaways

- `async def` endpoints run **on the event loop**; plain `def` endpoints run **in a thread pool** (40 threads by default). Both are fine, if you respect the one rule below.
- **Never block inside `async def`.** `time.sleep`, `requests`, blocking DB drivers, **`pyrfc`**, `subprocess.run` and heavy CPU loops freeze every request until they finish.
- Fixes for blocking code: make the endpoint a plain `def`; call `await asyncio.to_thread(func, *args)`; or switch to an async library (`httpx`, `asyncpg`, `aiosqlite`). Pass `to_thread` the function and arguments separately.
- When in doubt, use plain `def`: the worst case is one tied-up thread, not a frozen server.
- Wrap external calls in `asyncio.wait_for(..., timeout)` and return `504`. A timed-out **thread** still finishes in the background, so beware of side effects.
- `asyncio.gather` / `TaskGroup` waits for several things at once: total time ≈ the slowest, not the sum.
- Use a `lifespan` (async context manager) for start-up and shut-down; keep shared resources on `app.state`; use `with TestClient(app)` in tests to run it. `on_event` is deprecated.
- Stream with `EventSourceResponse` (SSE, one-way) or `StreamingResponse`; use WebSockets for two-way chat-like traffic.
- A single thread is not immune to races: any `await` between a check and an update lets another task in.

---

## 🎯 Checkpoint 111

**Q1**

```python
# Q1
import asyncio
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/a")
async def a():
    try:
        asyncio.get_running_loop()
        return "loop"
    except RuntimeError:
        return "no loop"

@app.get("/b")
def b():
    try:
        asyncio.get_running_loop()
        return "loop"
    except RuntimeError:
        return "no loop"

c = TestClient(app)
print(c.get("/a").json(), c.get("/b").json())
```

**Q2**

```python
# Q2
import asyncio

async def job(name, delay, log):
    log.append(f"start {name}")
    await asyncio.sleep(delay)
    log.append(f"end {name}")
    return name

async def main():
    log = []
    results = await asyncio.gather(job("x", 0.03, log), job("y", 0.01, log))
    print(results)
    print(log)

asyncio.run(main())
```

**Q3**

```python
# Q3
import asyncio
import time
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/slow")
async def slow():
    try:
        return await asyncio.wait_for(asyncio.to_thread(time.sleep, 0.2), timeout=0.05)
    except TimeoutError:
        raise HTTPException(504, "upstream timeout") from None

r = TestClient(app).get("/slow")
print(r.status_code, r.json())
```

**Q4**

```python
# Q4
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.testclient import TestClient

trace = []

@asynccontextmanager
async def lifespan(app):
    trace.append("start")
    yield
    trace.append("stop")

app = FastAPI(lifespan=lifespan)

@app.get("/")
def root():
    trace.append("request")
    return "ok"

TestClient(app).get("/")
print(trace)
with TestClient(app) as c:
    c.get("/")
print(trace)
```

**Q5 — explain in words:** An `async def` endpoint calls `requests.get(url)` (a blocking call that takes 2 seconds). Describe what happens to the other users while it runs, and give two ways to fix it.

**Q6 — explain in words:** You wrap a SAP RFC call in `asyncio.wait_for(asyncio.to_thread(...), timeout=3)` and it times out. The user sees a `504`. Why might the SAP document still have been created, and what does that mean for how you design the call?

**Q7 — explain in words:** When would you pick a WebSocket over Server-Sent Events, and when is SSE the better choice?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
loop no loop
```

The `async def` endpoint runs on the event loop; the plain `def` runs in a worker thread that has no event loop.

**Q2**

```text
['x', 'y']
['start x', 'start y', 'end y', 'end x']
```

Both jobs start before either finishes; `gather` returns results in the order the awaitables were passed, although `y` finished first.

**Q3**

```text
504 {'detail': 'upstream timeout'}
```

`wait_for` gave up after 0.05 s and raised `TimeoutError`, which the endpoint translated to a `504`.

**Q4**

```text
['request']
['request', 'start', 'request', 'stop']
```

Without `with`, the lifespan never runs (no `start`, no `stop`). With `with`, startup runs first and shutdown last.

**Q5**

While the blocking call runs, the event loop is stuck, so **no other request is processed** (every other user waits up to 2 s, and quick endpoints like `/health` stall too). Fixes: (1) make the endpoint a plain `def` so FastAPI runs it in the thread pool; (2) `await asyncio.to_thread(requests.get, url)`; (3) best: switch to an async client, `await httpx.AsyncClient().get(url)`.

**Q6**

A thread cannot be cancelled: `wait_for` only stops *waiting*. The thread (and the SAP call) keeps running and may complete after the user already got the `504`, so the document can exist even though the client was told it failed. Design the operation to be **idempotent** (a client-supplied key so a retry doesn't create a second document), or return `202 Accepted` and let a background job do it and report status (Lesson 112), and make the client able to check the outcome rather than guessing.

**Q7**

Choose a **WebSocket** when both sides send messages freely over time: chat, collaborative editing, interactive dashboards where the client sends commands. Choose **SSE** when only the server pushes updates (progress bars, notifications, LLM token streams): it is simpler, works over plain HTTP, reconnects automatically in browsers and is easier to authenticate and proxy.

</details>

**Next: Lesson 112 — Background tasks. `BackgroundTasks` for work after the response, when it is the wrong tool, and a proper job queue with status polling.**

---

# Lesson 112 — Background Tasks

Some work doesn't belong *inside* the request. When someone assigns you a task in TaskDesk, the response should say "done" immediately; sending the notification e-mail, which may take a second or two, is something the user doesn't need to wait for.

> **Analogy: the coat check vs the tailor.**
> At a coat check, you hand over your coat, get a ticket, and walk away; the work is over in seconds. At a tailor, you leave a suit, they say *"come back Thursday"*, and you check later whether it's ready.
> - **`BackgroundTasks`** is the coat check: small work done **right after** your response, in the same process, with no ticket.
> - A **job queue** is the tailor: you get a **ticket (job id)**, the work happens elsewhere, and you can **ask for its status** whenever you like.
>
> Choosing between them is the main skill of this lesson.

---

## 1. `BackgroundTasks`: run something after the response

Declare a `BackgroundTasks` parameter (FastAPI supplies it, like `Request` or a dependency), call `add_task(function, *args, **kwargs)`, and FastAPI runs the function **after the response has been sent**:

```python
from fastapi import BackgroundTasks, FastAPI
from fastapi.testclient import TestClient

trace: list[str] = []

class Watch:                                   # a pure ASGI middleware (Lesson 109) that notes when the response is out
    def __init__(self, app):
        self.app = app
    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        async def send_wrapper(message):
            if message["type"] == "http.response.body" and not message.get("more_body"):
                trace.append("--- response fully sent ---")
            await send(message)
        await self.app(scope, receive, send_wrapper)

app = FastAPI()
app.add_middleware(Watch)

def send_welcome_email(to: str) -> None:
    trace.append(f"email sent to {to}")

def write_audit(action: str) -> None:
    trace.append(f"audit: {action}")

@app.post("/signup")
def signup(background: BackgroundTasks):
    trace.append("handler running")
    background.add_task(send_welcome_email, "ada@example.com")     # function, then its arguments
    background.add_task(write_audit, "signup")
    trace.append("handler returning")
    return {"status": "welcome!"}

response = TestClient(app).post("/signup")
print(response.json())
print("\n".join(trace))
```

```text
{'status': 'welcome!'}
handler running
handler returning
--- response fully sent ---
email sent to ada@example.com
audit: signup
```

Read the trace: the handler finishes and returns its data, **the response is completely sent**, and only then do the two tasks run, **in the order they were added**. The user's request did not wait for the e-mail.

Rules of the road:

- Pass the **function and its arguments separately**: `add_task(send_welcome_email, "ada@example.com")`, never `add_task(send_welcome_email("ada@example.com"))` (that would run it right now and pass `None`).
- The task may be a plain `def` (run in a thread, like an endpoint) or an `async def` (run on the event loop). The same blocking rules apply as in Lesson 111: don't block the loop inside an `async def` task.
- Tasks added by **dependencies** and by the endpoint all go onto the same list. FastAPI gives every one of them the same `BackgroundTasks` object for that request:

```python
from typing import Annotated
from fastapi import BackgroundTasks, Depends, FastAPI
from fastapi.testclient import TestClient

log: list[str] = []
app = FastAPI()

def audit_everything(background: BackgroundTasks) -> None:           # a dependency adds a task too
    background.add_task(log.append, "audit: request seen by the dependency")

@app.post("/orders", dependencies=[Depends(audit_everything)])
def create_order(background: BackgroundTasks):
    background.add_task(log.append, "email: order confirmation")
    return {"order": 1}

TestClient(app).post("/orders")
print(log)
```

```text
['audit: request seen by the dependency', 'email: order confirmation']
```

---

## 2. What if the task fails?

The client has *already* received `200 OK`. There is nobody left to tell. Look at what happens:

```python
from fastapi import BackgroundTasks, FastAPI
from fastapi.testclient import TestClient

ran: list[str] = []
app = FastAPI()

def flaky_email() -> None:
    ran.append("trying to send...")
    raise ConnectionError("SMTP server is down")

@app.post("/signup")
def signup(background: BackgroundTasks):
    background.add_task(flaky_email)
    return {"status": "welcome!"}

real_client = TestClient(app, raise_server_exceptions=False)         # behaves like a real client
r = real_client.post("/signup")
print(r.status_code, r.json(), ran)

try:
    TestClient(app).post("/signup")                                  # default test client
except ConnectionError as exc:
    print("the default test client re-raised:", exc)
```

```text
200 {'status': 'welcome!'} ['trying to send...']
the default test client re-raised: SMTP server is down
```

The real client sees a perfect `200`; the failure exists only in the server's logs. Test clients re-raise to make sure *you* notice. So a production background task must **look after its own errors**. The standard pattern is a small wrapper that logs and decides what to do (retry, record the failure):

```python
import logging

logger = logging.getLogger("myapp.tasks")

def safe(task):
    """Run a background task and make sure a failure is logged, never lost."""
    def wrapper(*args, **kwargs):
        try:
            task(*args, **kwargs)
        except Exception:
            logger.exception("background task %s failed", task.__name__)
    return wrapper

# background.add_task(safe(send_welcome_email), "ada@example.com")
```

Treat this as a **minimum**. For work that really matters, a failure should be *recorded and retried*, which is what a job queue gives you (section 4).

---

## 3. The limits of `BackgroundTasks`

`BackgroundTasks` is wonderfully simple, and that simplicity is also its limit. Be clear about what it does **not** give you:

| Question | `BackgroundTasks` |
|----------|-------------------|
| Survives a crash or a deploy? | ❌ **No.** The list lives in memory; if the process dies, the tasks vanish silently. |
| Retries on failure? | ❌ No. |
| Can the client ask "is it done?" | ❌ No ticket, no status. |
| Handles heavy or long work? | ❌ Runs on the web server's own threads/event loop, competing with live requests. |
| Runs on a schedule (every night)? | ❌ It only runs after a request. |
| Same result with several server processes? | each process runs only the tasks of its own requests |

A good rule: **use `BackgroundTasks` for small, quick, "nice to have" work where losing one occasionally is acceptable**: a notification, an audit-log write, clearing a cache, a metrics counter. If losing it would be a *problem* (an invoice, a payment, an SAP posting), or the work takes more than a few seconds, you want the next tool.

Two practical tips for any background function:

1. **Pass small, plain values** (ids, strings), not live objects. A request's database session is tied to that request; open what you need inside the task instead of borrowing the request's.
2. **Make it idempotent**: running it twice must be harmless (send-once flags, unique keys), because real systems retry and sometimes duplicate.

---

## 4. The ticket system: jobs with status

For work that is long-running, important, or whose result the user wants, use the **job pattern**. The client's experience is always the same:

```text
1.  POST /reports/…                  →  202 Accepted
                                        Location: /jobs/7f3a…
                                        {"id": "7f3a…", "status": "queued"}

2.  GET  /jobs/7f3a…                 →  {"status": "running"}      (poll)
3.  GET  /jobs/7f3a…                 →  {"status": "done", "result": "…"}
```

`202 Accepted` means "I've received your request and will deal with it; it isn't finished". The `Location` header tells the client where to ask. This is the pattern behind export buttons, report generators and long SAP extractions.

You need three parts: a **queue** of pending jobs, a **worker** that processes them one by one, and a **status store** the endpoint can read. Here is a complete, runnable miniature, the same design as TaskDesk's `app/jobs.py`:

```python
import asyncio
import time
from contextlib import asynccontextmanager
from dataclasses import dataclass
from fastapi import FastAPI, HTTPException, Response, status
from fastapi.testclient import TestClient

@dataclass
class Job:
    id: str
    kind: str
    payload: dict
    status: str = "queued"             # queued -> running -> done | failed
    result: str | None = None
    error: str | None = None

async def build_report(payload: dict) -> str:
    await asyncio.sleep(0.05)                                   # pretend: a slow query
    if payload["rows"] < 0:
        raise ValueError("rows must not be negative")
    return f"report with {payload['rows']} rows"

HANDLERS = {"report": build_report}

class JobManager:
    def __init__(self) -> None:
        self.jobs: dict[str, Job] = {}
        self.queue: asyncio.Queue[Job] = asyncio.Queue()
        self.worker: asyncio.Task | None = None

    def submit(self, kind: str, payload: dict) -> Job:
        job = Job(id=f"job-{len(self.jobs) + 1}", kind=kind, payload=payload)   # TaskDesk uses uuid4: ids must be unguessable
        self.jobs[job.id] = job
        self.queue.put_nowait(job)                              # returns immediately
        return job

    async def start(self) -> None:
        self.worker = asyncio.create_task(self._run())

    async def stop(self) -> None:
        self.worker.cancel()

    async def _run(self) -> None:
        while True:
            job = await self.queue.get()
            try:
                job.status = "running"
                job.result = await HANDLERS[job.kind](job.payload)
                job.status = "done"
            except Exception as exc:                             # a bad job must not kill the worker
                job.status, job.error = "failed", f"{type(exc).__name__}: {exc}"
            finally:
                self.queue.task_done()

@asynccontextmanager
async def lifespan(app: FastAPI):
    manager = JobManager()
    await manager.start()
    app.state.jobs = manager
    yield
    await manager.stop()

app = FastAPI(lifespan=lifespan)

@app.post("/reports/{rows}", status_code=status.HTTP_202_ACCEPTED)
async def request_report(rows: int, response: Response):
    job = app.state.jobs.submit("report", {"rows": rows})
    response.headers["Location"] = f"/jobs/{job.id}"
    return {"id": job.id, "status": job.status}

@app.get("/jobs/{job_id}")
async def read_job(job_id: str):
    job = app.state.jobs.jobs.get(job_id)
    if job is None:
        raise HTTPException(404, "No such job")
    return {"id": job.id, "status": job.status, "result": job.result, "error": job.error}

def wait_until_finished(client: TestClient, location: str) -> dict:
    for _ in range(200):                                         # poll, like a real client
        job = client.get(location).json()
        if job["status"] in ("done", "failed"):
            return job
        time.sleep(0.01)
    raise AssertionError("job never finished")

with TestClient(app) as client:
    accepted = client.post("/reports/1000")
    print(accepted.status_code, accepted.json()["status"], "| Location:", accepted.headers["location"].startswith("/jobs/"))
    print(wait_until_finished(client, accepted.headers["location"]))

    bad = client.post("/reports/-5")                             # this job will raise
    print(wait_until_finished(client, bad.headers["location"]))

    again = client.post("/reports/10")                           # is the worker still alive?
    print(wait_until_finished(client, again.headers["location"])["status"])
    print(client.get("/jobs/nope").status_code)
```

```text
202 queued | Location: True
{'id': 'job-1', 'status': 'done', 'result': 'report with 1000 rows', 'error': None}
{'id': 'job-2', 'status': 'failed', 'result': None, 'error': 'ValueError: rows must not be negative'}
done
404
```

Walk through what you just saw:

1. The `POST` returned **immediately** with `202` and `"queued"`; the real work had not started (a worker needs the event loop, which the endpoint still held).
2. The client then **polled** the `Location` URL until the status became `done` and received the result.
3. The second job **failed**. Its error was recorded in the job (`failed`, with the reason), instead of vanishing like a failed `BackgroundTask`.
4. The third job worked: the `try/except` inside the worker means **one bad job never kills the worker**.
5. An unknown id is a `404`.

Where does the worker live? It was started in the **lifespan** (Lesson 111) and cancelled at shutdown. TaskDesk's version adds an owner check (a user can only read their own jobs, the same "hide it with 404" idea as Lesson 110) and runs a real CSV export against the database.

> **Polling vs pushing.** Polling is the simplest and works everywhere. When latency matters you can also *push* the completion to the client with Server-Sent Events or a WebSocket (Lesson 111) or a webhook (the server calls a URL the client supplied).

---

## 5. This miniature is still in-process, and that has limits too

TaskDesk's `JobManager` keeps jobs in **memory** inside the web process. That is a fine teaching design and OK for a single small server, but, honestly:

- Restart the server and **all queued/finished jobs are lost**.
- Run **two server processes** and each has its own queue and job list; a status request may reach the process that has never heard of the job.
- A heavy job competes for CPU with the API.

For production the pieces move out of the web process:

```text
   Web API  ──(1) enqueue job──►  Broker (Redis / RabbitMQ / a cloud queue)
      ▲                                      │ (2) job delivered
      │ (4) status read from                 ▼
   Database  ◄────(3) result written──  Worker process(es)  (separate from the API)
```

| Piece | Typical choices |
|-------|-----------------|
| Job library | Celery, RQ, Arq, Dramatiq (all Python) |
| Broker | Redis, RabbitMQ, or a managed cloud queue |
| Status/results | a database table or the library's result backend |
| What you gain | survives restarts, retries with back-off, multiple workers, scheduling, monitoring |

The **API code looks almost identical** to the miniature (`submit` → `202` + `Location` → a status endpoint); only what's behind `submit` changes. That is the reason to learn the pattern here with the simple version.

### Choosing the right tool

| The work... | Use |
|-------------|-----|
| is tiny and fine to lose (notification, audit line, cache clear) | `BackgroundTasks` |
| takes seconds to minutes, user wants the result, single small deployment | in-process queue + status endpoint (TaskDesk's `JobManager`) |
| is business-critical, long, must retry, or must survive deploys | external job queue + worker processes |
| must run on a clock ("every night at 2am") | a scheduler: cron, the platform's scheduler, or a queue library's periodic tasks, **not** the request path |
| is a CPU-heavy computation | a separate worker (process or machine), never the web process |

---

## 6. Where this appears in TaskDesk

| Idea | Where |
|------|-------|
| `BackgroundTasks` sends the assignee notification after the response | `create_task` in `app/routers/projects.py` (`background.add_task(notifier.send, ...)`) |
| The notifier is swappable and inspectable | `app/notifier.py`: `Notifier.sent` is what tests look at |
| `202 Accepted` + `Location` header | `export_tasks` in `app/routers/projects.py` |
| Queue, worker, status, failed jobs | `app/jobs.py` (`JobManager`) |
| Owner-only job status; `404` for others' jobs | `app/routers/jobs.py` |
| Worker started/stopped by the lifespan | `create_app` in `app/main.py` |
| Tests | `tests/test_background_and_jobs.py`, including a helper that polls like a client |

One detail from those tests: `TestClient` **waits for background tasks before it returns**, so a test can check the notification immediately after the `POST`. The tests of the job pattern, on the other hand, must *poll*, exactly like a real client.

---

## ✅ Takeaways

- **`BackgroundTasks`**: `background.add_task(func, *args, **kwargs)` runs `func` **after the response is fully sent**, in the order added; dependencies and the endpoint share one list. Pass the function and its arguments separately.
- A failing task cannot change the response the client already got; it must handle and log its own errors.
- `BackgroundTasks` is **not durable** (lost on crash/deploy), has **no retries, no status, no scheduling**, and shares the web server's resources. Use it for small, loss-tolerable work.
- For longer or important work use the **job pattern**: `202 Accepted` + `Location` header, a worker consuming a queue, and a status endpoint (`queued → running → done | failed`) that the client **polls**.
- A worker must catch exceptions per job so one failure never kills it; record the error on the job.
- An in-process queue is fine for learning and small apps; for production use an external broker and worker processes (Celery, RQ, Arq, Dramatiq). The API shape stays the same.
- Pass **ids, not live objects**, to background work; make it **idempotent**; never put CPU-heavy work in the web process.

---

## 🎯 Checkpoint 112

**Q1**

```python
# Q1
from fastapi import BackgroundTasks, FastAPI
from fastapi.testclient import TestClient

log = []
app = FastAPI()

def note(text):
    log.append(text)

@app.get("/")
def root(bg: BackgroundTasks):
    log.append("handler")
    bg.add_task(note, "task 1")
    bg.add_task(note, "task 2")
    log.append("returning")
    return "done"

TestClient(app).get("/")
print(log)
```

**Q2**

```python
# Q2
from fastapi import BackgroundTasks, FastAPI
from fastapi.testclient import TestClient

log = []
app = FastAPI()

def risky():
    log.append("risky started")
    raise RuntimeError("boom")

@app.get("/")
def root(bg: BackgroundTasks):
    bg.add_task(risky)
    return {"ok": True}

r = TestClient(app, raise_server_exceptions=False).get("/")
print(r.status_code, r.json(), log)
```

**Q3**

```python
# Q3
import asyncio
from fastapi import FastAPI, Response, status
from fastapi.testclient import TestClient

app = FastAPI()

@app.post("/jobs", status_code=status.HTTP_202_ACCEPTED)
async def start(response: Response):
    response.headers["Location"] = "/jobs/42"
    return {"id": 42, "status": "queued"}

r = TestClient(app).post("/jobs")
print(r.status_code, r.headers["location"], r.json())
```

**Q4**

```python
# Q4
import asyncio

async def worker(queue, results):
    while True:
        job = await queue.get()
        try:
            if job == "bad":
                raise ValueError("bad job")
            results.append(f"ok:{job}")
        except Exception as exc:
            results.append(f"failed:{job}")
        finally:
            queue.task_done()

async def main():
    queue, results = asyncio.Queue(), []
    task = asyncio.create_task(worker(queue, results))
    for job in ("a", "bad", "c"):
        queue.put_nowait(job)
    await queue.join()
    task.cancel()
    print(results)

asyncio.run(main())
```

**Q5 — explain in words:** A colleague uses `BackgroundTasks` to post invoices to SAP "after the response". What can go wrong, and what would you use instead?

**Q6 — explain in words:** Why does the job pattern return `202` and a `Location` header rather than `200` and the result? What does the client do next?

**Q7 — explain in words:** TaskDesk's `JobManager` keeps jobs in memory. Name two problems that appear in production, and describe the architecture that fixes them.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
['handler', 'returning', 'task 1', 'task 2']
```

Both tasks run after the handler has returned, in the order they were added.

**Q2**

```text
200 {'ok': True} ['risky started']
```

The client got a normal `200` because the response was already sent; the task started and failed afterwards. The failure is visible only in the server's logs.

**Q3**

```text
202 /jobs/42 {'id': 42, 'status': 'queued'}
```

`202` means "accepted for processing"; the `Location` header tells the client which URL to poll for the outcome.

**Q4**

```text
['ok:a', 'failed:bad', 'ok:c']
```

The bad job is recorded as failed and the worker carries on with the next one, because the `try/except` is *inside* the loop.

**Q5**

An invoice is business-critical, but `BackgroundTasks` is not durable: a crash or deploy loses it silently; there are no retries if SAP is down or slow, no record that it failed, and the user was already told "OK". Duplicates are also a risk if a retry is added naively. Use a job queue with a persisted job record (status, error, attempts), retries with back-off, and an **idempotency key** so that retrying never posts the invoice twice, and let the client check the status.

**Q6**

The work isn't finished when the request returns, so `200` with a result would be a lie and the client would have to wait. `202 Accepted` says "received, being processed" and returns immediately; `Location` points at the status resource. The client **polls** that URL (or is notified by SSE, a WebSocket or a webhook) until the status is `done` or `failed`, then reads the result or the error.

**Q7**

(1) Jobs and results are **lost on restart/deploy**. (2) With **several server processes**, each has its own queue and job list, so a status request can reach a process that doesn't know the job. (Also: heavy jobs compete with the API for CPU.) The fix: put a **broker** (Redis, RabbitMQ or a cloud queue) between the API and **separate worker processes**, store job status/results in a database, and keep the same API shape (`202` + `Location` + status endpoint).

</details>

**Next: Lesson 113 — Authentication concepts. Passwords and hashing, JWT tokens, the OAuth2 password flow in FastAPI, roles, and where SAP identity providers fit in.**

---

# Lesson 113 — Authentication Concepts

Almost every real API must answer two questions about every request:

1. **Who are you?** → **authentication** ("authn")
2. **Are you allowed to do this?** → **authorization** ("authz")

> **Analogy: an airport.** At the check-in desk an officer compares your **passport** with your face: *who are you?* That is authentication. Then at the gate your **boarding pass** decides which plane you may board and which lounge you may enter: *what may you do?* That is authorization. Having a valid passport doesn't let you board someone else's flight, and a boarding pass is worthless without proof of who holds it.

HTTP has two status codes that map exactly onto this:

| Code | Meaning | Airport equivalent |
|:----:|---------|--------------------|
| **401 Unauthorized** | "I don't know who you are" (no credentials, or bad/expired ones). Despite the name, it is about *authentication*. | no passport / invalid passport |
| **403 Forbidden** | "I know who you are, and you may not do this." | valid passport, wrong boarding pass |

This lesson builds the whole chain used by TaskDesk: **passwords → hashes → tokens → protected endpoints → roles**. Security is the one area where "it seems to work" is not enough, so each piece is explained *and* demonstrated, including how it fails.

---

## 1. Passwords: never store them, store a *slow, salted hash*

The golden rule: **your database must never contain a user's password**. If it leaks (and databases do leak), every account is exposed, and people reuse passwords on other sites.

Instead you store a **hash**: the output of a one-way function. You can compute `hash(password)` but cannot go backwards. At login you hash what the user typed and compare.

But not any hash will do. A general-purpose hash like SHA-256 is designed to be *fast*, and fast is exactly what an attacker with a stolen database wants: billions of guesses per second. Two further problems:

```python
import hashlib

print(hashlib.sha256(b"password").hexdigest()[:16])
print(hashlib.sha256(b"password").hexdigest()[:16])
```

```text
5e884898da280471
5e884898da280471
```

The same input always gives the same output. So an attacker can pre-compute a table of hashes for common passwords ("rainbow tables") and find every user who chose `password` at once, and can see which users share a password.

A proper password hash fixes both problems:

- a random **salt** is mixed in for every password, so identical passwords give different hashes;
- it is deliberately **slow and memory-hungry** (tunable), so each guess costs the attacker real time and RAM.

The current recommendation is **Argon2id**. In Python the `pwdlib` package gives a safe-by-default wrapper:

```python
from pwdlib import PasswordHash

hasher = PasswordHash.recommended()          # Argon2id with sensible parameters

first = hasher.hash("correct-horse-battery")
second = hasher.hash("correct-horse-battery")

print(first.startswith("$argon2id$"))
print(first.split("$")[3])                    # the cost parameters are stored inside the hash
print("same password, different hashes:", first != second)
print("right password :", hasher.verify("correct-horse-battery", first))
print("wrong password :", hasher.verify("Correct-horse-battery", first))
```

```text
True
m=65536,t=3,p=4
same password, different hashes: True
right password : True
wrong password : False
```

What you see: the stored string carries its own algorithm name and parameters (`m` = memory in KiB, `t` = passes, `p` = parallelism) *and* the salt, so `verify` needs nothing else. Two hashes of the same password differ, yet both verify. Because the parameters travel with the hash, you can raise the cost later and old hashes still work.

> **Never invent your own scheme** (a hand-rolled salt, repeated SHA-256, "encrypting" passwords). Use a maintained library with a recommended algorithm. And never use `==` to compare secrets yourself; the library's `verify` does it correctly.

### 1.1 Small details that matter at login

TaskDesk's `app/security.py` and `app/services/users.py` contain two defensive details worth understanding:

1. **Same error for "no such user" and "wrong password".** If the API said "unknown e-mail" for one and "wrong password" for the other, an attacker could test which e-mails are registered (**user enumeration**). Both cases answer `401 Incorrect e-mail or password`.
2. **Same time for both.** Hashing is slow; if the "no such user" path returned instantly, the *timing* would reveal the difference. So when the user doesn't exist, TaskDesk still verifies the password against a **dummy hash**, and only then answers.

Also put an **upper limit** on password length (TaskDesk: 128 characters). Hashing a 10-million-character "password" would otherwise be a cheap way to burn your CPU.

---

## 2. Tokens: how a client proves "I already logged in"

HTTP is stateless: each request stands alone. After a successful login the server hands the client something to present on every later request. There are two classic designs:

| | **Server-side session** | **Token (e.g. JWT)** |
|---|---|---|
| What the client holds | a random session id (usually in a cookie) | a signed token containing the claims |
| Where the truth lives | in the server's session store | **in the token itself**, verified by signature |
| Server must look something up per request? | yes (session store) | no, only check the signature (TaskDesk still loads the user from the database to see the current role and active flag) |
| Revoke a login immediately | easy (delete the session) | hard until the token expires |
| Fits APIs consumed by mobile apps, other services, SPAs | possible | very natural |

APIs usually use **bearer tokens**: "whoever *bears* (holds) this token is treated as the user". They travel in a header:

```text
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI3Iiw...
```

### 2.1 What a JWT is: three parts, readable, but tamper-proof

A **JSON Web Token** is three base64url-encoded pieces joined by dots: `header.payload.signature`.

```python
import base64
import json
import jwt                                           # the PyJWT package
from datetime import UTC, datetime, timedelta

SECRET = "a-long-random-secret-from-the-environment"

token = jwt.encode(
    {"sub": "7", "role": "member", "exp": datetime.now(UTC) + timedelta(minutes=30)},
    SECRET,
    algorithm="HS256",
)

header, payload, signature = token.split(".")
def decode_part(part: str) -> dict:
    return json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4)))

print("three parts:", token.count(".") + 1)
print("header :", decode_part(header))
print("payload:", sorted(decode_part(payload)))
print("anyone can read the payload without the secret:", decode_part(payload)["role"])
```

```text
three parts: 3
header : {'alg': 'HS256', 'typ': 'JWT'}
payload: ['exp', 'role', 'sub']
anyone can read the payload without the secret: member
```

Two things to engrave in memory:

1. **A JWT is *signed*, not *encrypted*.** Anyone holding the token can read the payload (as the code just did). So **never put secrets or sensitive personal data in it**: ids and roles are fine, passwords or national ids are not.
2. The **signature** is what makes it trustworthy: it is computed from the header, the payload and the server's **secret key**. Change one character of the payload and the signature no longer matches.

The payload contains **claims**. The standard ones:

| Claim | Meaning |
|-------|---------|
| `sub` | *subject*: who the token is about (the user id; must be a **string**) |
| `exp` | *expiry*: after this moment the token is invalid |
| `iat` | *issued at* |
| `iss` | *issuer*: who created the token |
| `aud` | *audience*: which API the token is meant for |

Now watch the checks that `jwt.decode` performs. This is what protects you:

```python
import base64
import json
import time
import jwt

SECRET = "a-long-random-secret-from-the-environment"
good = jwt.encode({"sub": "7", "role": "member", "exp": int(time.time()) + 1800}, SECRET, algorithm="HS256")

def attempt(label: str, token: str, key: str = SECRET, **options) -> None:
    try:
        claims = jwt.decode(token, key, algorithms=["HS256"], **options)
        print(label.ljust(22), "ACCEPTED", claims["sub"], claims.get("role"))
    except jwt.InvalidTokenError as exc:
        print(label.ljust(22), "rejected:", type(exc).__name__, "-", exc)

attempt("valid token", good)

# 1. an attacker edits the payload to say role=admin, keeping the old signature
head, _, sig = good.split(".")
evil_payload = base64.urlsafe_b64encode(json.dumps({"sub": "7", "role": "admin", "exp": 9999999999}).encode()).rstrip(b"=").decode()
attempt("tampered payload", f"{head}.{evil_payload}.{sig}")

# 2. a token signed with some other key
attempt("wrong signing key", good, key="another-secret-another-secret-123")

# 3. expired
attempt("expired", jwt.encode({"sub": "7", "exp": int(time.time()) - 5}, SECRET, algorithm="HS256"))

# 4. missing a claim we insist on
attempt("no subject", jwt.encode({"exp": int(time.time()) + 60}, SECRET, algorithm="HS256"), options={"require": ["exp", "sub"]})

# 5. the "alg: none" trick: a token that claims to need no signature
unsigned = jwt.encode({"sub": "7"}, None, algorithm="none")
attempt("alg=none", unsigned)
```

```text
valid token            ACCEPTED 7 member
tampered payload       rejected: InvalidSignatureError - Signature verification failed
wrong signing key      rejected: InvalidSignatureError - Signature verification failed
expired                rejected: ExpiredSignatureError - Signature has expired
no subject             rejected: MissingRequiredClaimError - Token is missing the "sub" claim
alg=none               rejected: InvalidAlgorithmError - The specified alg value is not allowed
```

Notice the argument `algorithms=["HS256"]`: **you must always say which algorithm you accept**. A famous family of attacks sends a token whose header claims `alg: none` (no signature) or a different algorithm and hopes the server believes the header. By pinning the list on the server, the last attempt is rejected. TaskDesk's `decode_access_token` pins `["HS256"]`, requires `exp` and `sub`, and turns every failure into one clean `401`.

### 2.2 Lifetime, refresh and revocation

A JWT is valid until it expires, even if the user is deleted or the token is stolen. Consequences:

- Keep **access tokens short-lived** (TaskDesk's default is 30 minutes, configurable in the settings from Lesson 104).
- Long sessions use a second, longer-lived **refresh token**, exchanged for new access tokens (and which *can* be stored server-side and revoked). TaskDesk keeps the course simple and issues only access tokens; the pattern is described, not built.
- To cut off a user immediately you need server-side state anyway: a "disabled" flag checked on each request (TaskDesk's `get_current_user` loads the user and rejects inactive ones) or a token deny-list.
- Treat the **signing secret** like a master key. Anyone who has it can forge a token for any user. It comes from the environment, and TaskDesk refuses to start in production with the default one (Lesson 104).

---

## 3. FastAPI's security tools: `OAuth2PasswordBearer`

FastAPI doesn't implement security for you, but it supplies the pieces that connect to your own logic **and to the documentation**:

- `OAuth2PasswordBearer(tokenUrl="...")` is a **dependency** (Lesson 108) that reads the `Authorization: Bearer <token>` header and hands you the raw token string. If the header is missing it answers `401` itself.
- `OAuth2PasswordRequestForm` is a dependency that reads the **form fields** `username` and `password` (the OAuth2 standard says form-encoded, not JSON; see Lesson 107).
- Because the scheme is declared, `/docs` shows an **Authorize** button and lock icons; you can log in right in the browser.

Here is the complete chain in one runnable file: register-less in-memory users, login, a "who am I" endpoint, a role-protected endpoint, and an ownership-protected endpoint. This is a miniature of TaskDesk's `security.py` + `deps.py` + `routers/auth.py`.

```python
import time
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.testclient import TestClient
from pwdlib import PasswordHash

SECRET = "demo-secret-demo-secret-demo-secret-123"
ALGORITHM = "HS256"
hasher = PasswordHash.recommended()
DUMMY_HASH = hasher.hash("not-a-real-password")

USERS = {
    "ada@example.com": {"id": 1, "hashed": hasher.hash("correct-horse-battery"), "role": "admin"},
    "bob@example.com": {"id": 2, "hashed": hasher.hash("tr0ub4dor-and-friends"), "role": "member"},
}
DOCUMENTS = {10: {"owner_id": 1, "text": "Ada's private notes"}, 11: {"owner_id": 2, "text": "Bob's notes"}}

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")

def unauthorized(message: str) -> HTTPException:
    return HTTPException(status.HTTP_401_UNAUTHORIZED, message, headers={"WWW-Authenticate": "Bearer"})

# ---------------------------------------------------------------- login
@app.post("/token")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = USERS.get(form.username.lower())
    ok = hasher.verify(form.password, user["hashed"] if user else DUMMY_HASH)     # same work either way
    if not user or not ok:
        raise unauthorized("Incorrect e-mail or password")                         # same message either way
    claims = {"sub": str(user["id"]), "role": user["role"], "exp": int(time.time()) + 1800}
    return {"access_token": jwt.encode(claims, SECRET, algorithm=ALGORITHM), "token_type": "bearer", "expires_in": 1800}

# ---------------------------------------------------------------- who is calling?
def current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> dict:
    try:
        claims = jwt.decode(token, SECRET, algorithms=[ALGORITHM], options={"require": ["exp", "sub"]})
    except jwt.ExpiredSignatureError:
        raise unauthorized("Token has expired") from None
    except jwt.InvalidTokenError:
        raise unauthorized("Invalid token") from None
    email = next((e for e, u in USERS.items() if u["id"] == int(claims["sub"])), None)
    if email is None:
        raise unauthorized("User not found")
    return {"email": email, **USERS[email]}

CurrentUser = Annotated[dict, Depends(current_user)]

def require_role(*roles: str):
    def checker(user: CurrentUser) -> dict:
        if user["role"] not in roles:
            raise HTTPException(status.HTTP_403_FORBIDDEN, f"Requires role: {', '.join(roles)}")
        return user
    return checker

# ---------------------------------------------------------------- protected endpoints
@app.get("/me")
def me(user: CurrentUser):
    return {"email": user["email"], "role": user["role"]}

@app.get("/admin/stats")
def stats(user: Annotated[dict, Depends(require_role("admin"))]):
    return {"users": len(USERS)}

@app.get("/documents/{doc_id}")
def read_document(doc_id: int, user: CurrentUser):
    doc = DOCUMENTS.get(doc_id)
    if doc is None or doc["owner_id"] != user["id"]:           # not yours? "does not exist"
        raise HTTPException(404, "Document not found")
    return doc

# ================================================================ walk through it
client = TestClient(app)

def token_for(email: str, password: str) -> dict:
    r = client.post("/token", data={"username": email, "password": password})     # FORM data, not JSON
    return r

def bearer(token: str) -> dict:
    return {"Authorization": f"Bearer {token}"}

r = client.get("/me")
print("no token        :", r.status_code, r.json(), r.headers["www-authenticate"])
print("wrong password  :", token_for("ada@example.com", "nope").status_code, token_for("ada@example.com", "nope").json())
print("unknown e-mail  :", token_for("ghost@example.com", "nope").status_code, token_for("ghost@example.com", "nope").json())

login_ok = token_for("bob@example.com", "tr0ub4dor-and-friends")
bob = login_ok.json()["access_token"]
print("bob logs in     :", login_ok.status_code, login_ok.json()["token_type"], login_ok.json()["expires_in"])
print("bob /me         :", client.get("/me", headers=bearer(bob)).json())
r = client.get("/admin/stats", headers=bearer(bob))
print("bob /admin      :", r.status_code, r.json())
ada = token_for("ada@example.com", "correct-horse-battery").json()["access_token"]
print("ada /admin      :", client.get("/admin/stats", headers=bearer(ada)).json())

r = client.get("/documents/10", headers=bearer(bob))
print("bob reads Ada's :", r.status_code, r.json())
print("ada reads hers  :", client.get("/documents/10", headers=bearer(ada)).json())

print("tampered token  :", client.get("/me", headers=bearer(bob + "x")).json())
expired = jwt.encode({"sub": "2", "exp": int(time.time()) - 10}, SECRET, algorithm=ALGORITHM)
print("expired token   :", client.get("/me", headers=bearer(expired)).json())

scheme = app.openapi()["components"]["securitySchemes"]["OAuth2PasswordBearer"]
print("docs security   :", scheme["type"], scheme["flows"]["password"]["tokenUrl"])
```

```text
no token        : 401 {'detail': 'Not authenticated'} Bearer
wrong password  : 401 {'detail': 'Incorrect e-mail or password'}
unknown e-mail  : 401 {'detail': 'Incorrect e-mail or password'}
bob logs in     : 200 bearer 1800
bob /me         : {'email': 'bob@example.com', 'role': 'member'}
bob /admin      : 403 {'detail': 'Requires role: admin'}
ada /admin      : {'users': 2}
bob reads Ada's : 404 {'detail': 'Document not found'}
ada reads hers  : {'owner_id': 1, 'text': "Ada's private notes"}
tampered token  : {'detail': 'Invalid token'}
expired token   : {'detail': 'Token has expired'}
docs security   : oauth2 /token
```

This one output deserves a slow read:

- **No token** → `401` with `WWW-Authenticate: Bearer` (set by `OAuth2PasswordBearer`).
- **Wrong password** and **unknown e-mail** → identical `401` and message: no enumeration.
- **Login** returns the token in the standard shape `{access_token, token_type: "bearer"}`.
- **Bob on the admin endpoint** → `403`: authenticated but not allowed (authorization failed, authentication passed).
- **Bob reading Ada's document** → `404`, not `403`. Saying "forbidden" would confirm to Bob that document 10 exists. This ownership check is called **object-level authorization** and missing it is the most common serious API vulnerability (it has the name *BOLA* or *IDOR*): the endpoint checks "is the user logged in?" but forgets "is *this* record *theirs*?". Make the check part of the lookup, as TaskDesk's services do (`get_project(session, user, id)`).
- The edited and the expired tokens both end as `401` with different messages, so a client knows whether to re-login.
- The OpenAPI document now has the `OAuth2PasswordBearer` scheme, which is why `/docs` offers **Authorize**.

---

## 4. Authorization: roles and permissions

You saw the simplest model, **RBAC** (role-based access control): a user has a role; endpoints demand roles. The `require_role("admin")` factory is exactly the dependency-factory idea from Lesson 108 (`Role.admin` in TaskDesk).

Three questions to ask for every endpoint:

| Question | Check |
|----------|-------|
| Is a user logged in at all? | `CurrentUser` dependency → 401 |
| Is their *role* enough for this kind of action? | `require_role(...)` → 403 |
| Is *this particular record* theirs (or shared with them)? | ownership check in the query/service → 404 |

Where does the role come from? Two designs:

- Read it from the **token's claim** (fast, but a role change takes effect only when the token is renewed).
- Load the user from the **database** on each request and use the current role (TaskDesk: one extra query, but demotions and disabled accounts apply immediately). For security-sensitive roles, prefer this.

Roles are coarse. When you need "can edit tasks in *this* project but only view *that* one", you graduate to per-resource permissions (a membership table) or **scopes** (`tasks:read`, `tasks:write`) which OAuth2 supports directly; FastAPI has `Security(..., scopes=[...])` for it.

---

## 5. API keys for machine-to-machine calls

Not every caller is a person. A script or another service often authenticates with a long random **API key** in a header. FastAPI has a helper (`APIKeyHeader`) that also shows up in `/docs`:

```python
import hashlib
import secrets
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException, Security
from fastapi.security import APIKeyHeader
from fastapi.testclient import TestClient

# Store only a HASH of each key (a key is a password for a machine). A fast hash is
# acceptable here because API keys are long and random, unlike human passwords.
KEY_HASHES = {hashlib.sha256(b"sk_live_9f2c4a1b7d3e").hexdigest(): "billing-service"}

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

def calling_service(key: Annotated[str | None, Security(api_key_header)]) -> str:
    if key:
        digest = hashlib.sha256(key.encode()).hexdigest()
        for known, name in KEY_HASHES.items():
            if secrets.compare_digest(digest, known):            # constant-time comparison
                return name
    raise HTTPException(401, "Invalid or missing API key")

app = FastAPI()

@app.get("/internal/sync")
def sync(service: Annotated[str, Depends(calling_service)]):
    return {"hello": service}

client = TestClient(app)
print(client.get("/internal/sync").status_code)
print(client.get("/internal/sync", headers={"X-API-Key": "guess"}).status_code)
print(client.get("/internal/sync", headers={"X-API-Key": "sk_live_9f2c4a1b7d3e"}).json())
```

```text
401
401
{'hello': 'billing-service'}
```

`secrets.compare_digest` compares in constant time, so an attacker cannot learn how many leading characters were right from response timing. Use it whenever you compare secrets or tokens yourself.

---

## 6. Where SAP fits: your API as a *resource server*

In an SAP landscape you rarely want your own username/password table. Users already log in through a corporate **identity provider (IdP)** such as SAP Cloud Identity Services (IAS) or an Azure AD / Okta tenant, using **OpenID Connect** (OIDC), a layer on OAuth2. In that design your API doesn't issue tokens at all; it **validates** tokens issued by the IdP. That role is called a **resource server**.

The key difference: the IdP signs tokens with a **private key** it never shares, using an **asymmetric** algorithm like **RS256**. Your API only holds the matching **public key** (published by the IdP as a JWKS document), so it can *verify* tokens but could never *forge* one. Try it with a locally generated key pair:

```python
import time
import jwt
from cryptography.hazmat.primitives.asymmetric import rsa    # pip install "pyjwt[crypto]"

private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)    # lives at the IdP only
public_key = private_key.public_key()                                            # published to everybody

claims = {
    "sub": "user-1",
    "iss": "https://idp.example.com",
    "aud": "taskdesk-api",
    "scope": "tasks.read",
    "exp": int(time.time()) + 300,
}
token = jwt.encode(claims, private_key, algorithm="RS256", headers={"kid": "key-1"})
print("header says which key signed it:", jwt.get_unverified_header(token))

good = jwt.decode(token, public_key, algorithms=["RS256"], audience="taskdesk-api", issuer="https://idp.example.com")
print("accepted:", good["sub"], good["scope"])

for label, kwargs in (
    ("wrong audience", {"audience": "some-other-api", "issuer": "https://idp.example.com"}),
    ("wrong issuer", {"audience": "taskdesk-api", "issuer": "https://evil.example"}),
    ("no audience given", {"issuer": "https://idp.example.com"}),
):
    try:
        jwt.decode(token, public_key, algorithms=["RS256"], **kwargs)
    except jwt.InvalidTokenError as exc:
        print(label.ljust(22), "rejected:", type(exc).__name__, "-", exc)

try:
    jwt.encode(claims, public_key, algorithm="RS256")
except Exception:
    print("the public key cannot be used to sign a token")
```

```text
header says which key signed it: {'alg': 'RS256', 'kid': 'key-1', 'typ': 'JWT'}
accepted: user-1 tasks.read
wrong audience         rejected: InvalidAudienceError - Audience doesn't match
wrong issuer           rejected: InvalidIssuerError - Invalid issuer
no audience given      rejected: InvalidAudienceError - Invalid audience
the public key cannot be used to sign a token
```

(The last rejection is a useful safety net: when a token carries an `aud` claim and you forget to say which audience you expect, PyJWT refuses it instead of silently skipping the check. Never switch audience verification off to make an error go away.)

In production the code around it looks like this (not runnable here; it needs your IdP's real URL):

```python
import jwt
from jwt import PyJWKClient

JWKS_URL = "https://<your-tenant>.accounts.ondemand.com/oauth2/certs"      # example shape; take the real one from the IdP's discovery document
jwks_client = PyJWKClient(JWKS_URL)                                          # downloads and caches the public keys

def validate(token: str) -> dict:
    signing_key = jwks_client.get_signing_key_from_jwt(token)               # picks the key by the token's "kid"
    return jwt.decode(
        token,
        signing_key.key,
        algorithms=["RS256"],
        audience="<your-api-client-id>",
        issuer="https://<your-tenant>.accounts.ondemand.com",
    )
```

The FastAPI side is unchanged from section 3: `OAuth2PasswordBearer` (or an `OAuth2AuthorizationCodeBearer` that points at the IdP) extracts the token; your `current_user` dependency calls a `validate` function like this one; roles come from the token's claims (`scope` / `groups`). Everything you learned about dependencies, `401` vs `403`, and ownership checks still applies. Always verify **signature, `exp`, `iss` and `aud`**. The audience check is the one beginners forget: without it a token issued for a *different* API of the same IdP would be accepted by yours.

> Check your platform's documentation for the exact token endpoints, claim names and role mapping (SAP BTP's XSUAA and IAS differ in details). The structure above is the standard OIDC/OAuth2 shape.

For logging users in from a browser to a web front end the right OAuth2 flow is the **authorization code flow with PKCE** against the IdP; the front end gets the token and sends it to your API as a `Bearer` header. The "password flow" TaskDesk uses is a good learning tool and fine for a first-party app that owns its users; it isn't the right choice when an IdP exists.

---

## 7. Where do tokens live in the browser?

If a front end calls your API, it must keep the token somewhere:

| Storage | Risk | Notes |
|---------|------|-------|
| JavaScript memory / `localStorage` | any script injected into the page (XSS) can read it | simple; mitigate with a strict Content Security Policy |
| `HttpOnly` cookie | JavaScript cannot read it, but the browser sends it automatically, so **CSRF** is possible | use `SameSite=Lax/Strict`, `Secure`, and CSRF protection |

There is no storage that is perfect; know the trade-off and choose deliberately. (Section 9 of Lesson 107 showed how to set a cookie with `httponly` and `samesite`.)

---

## 8. A security checklist

- **HTTPS only.** Tokens and passwords sent over plain HTTP can be read by anyone on the path.
- Passwords: **Argon2id**, salted automatically, minimum length (TaskDesk: 8) and a maximum (128); no hand-made crypto.
- Same error and same timing for "unknown user" and "wrong password".
- JWT: short `exp`, pinned `algorithms`, required `exp`/`sub`, a strong **secret from the environment**; never secrets or personal data in the payload.
- Check **ownership on every object**, not only login: return `404` for other people's records.
- **Rate-limit** logins (Lesson 108's `RateLimit` idea, backed by shared storage in production) and consider lock-outs.
- **Never log** passwords, tokens or `Authorization` headers. (In Lesson 101 the password field uses `repr=False` for exactly this reason.)
- **CORS** is not security (Lesson 109); validation errors must not echo secrets (Lesson 110).
- Keep dependencies updated; security libraries get fixes.

---

## 9. Where this appears in TaskDesk

| Idea | Where |
|------|-------|
| Argon2id hashing with a dummy hash against enumeration/timing | `app/security.py`: `hash_password`, `verify_password` |
| JWT create/decode, pinned algorithm, required claims | `create_access_token`, `decode_access_token` |
| One generic login error; inactive users rejected | `authenticate` in `app/services/users.py` |
| Register (409 on duplicate e-mail), login (`OAuth2PasswordRequestForm`) | `app/routers/auth.py` |
| `OAuth2PasswordBearer`, `CurrentUser`, `require_role`, `AdminUser` | `app/deps.py` |
| Password never in responses or logs | `UserRead` has no password; `UserCreate.password` uses `repr=False` |
| Ownership via `404` | `get_project`, `get_task` in `app/services` |
| Token lifetime and secret from settings; refuse default secret in production | `app/config.py` (Lesson 104) |
| Tests: bad credentials look identical, garbage/expired/foreign-key tokens → 401 | `tests/test_auth.py` |

---

## ✅ Takeaways

- **Authentication** = who you are (failure → `401`, with `WWW-Authenticate`). **Authorization** = what you may do (failure → `403`; or `404` to hide that a record exists).
- **Never store passwords.** Store a salted, slow **Argon2id** hash (`pwdlib`). Don't write your own scheme; compare with the library's `verify`.
- Treat "unknown user" and "wrong password" identically in message **and** timing; cap password length.
- A **JWT** is `header.payload.signature`: **signed, not encrypted**. Keep sensitive data out of it. Always pin `algorithms=[...]`, require `exp`/`sub`, make `sub` a string, keep tokens short-lived, load the secret from the environment.
- JWTs can't be revoked before expiry; use short lifetimes, refresh tokens, and a database check (active flag, current role) when you need immediate control.
- FastAPI: `OAuth2PasswordBearer` reads the bearer token and lights up **Authorize** in `/docs`; `OAuth2PasswordRequestForm` reads the **form-encoded** login; your `get_current_user` dependency does the verification; `require_role(...)` factories do role checks.
- **Object-level authorization** (is *this record* yours?) is the check most often forgotten. Do it inside the lookup and answer `404`.
- API keys: store hashes, compare with `secrets.compare_digest`.
- With an enterprise IdP (SAP IAS, Azure AD, Okta) your API is a **resource server**: validate RS256 tokens against the IdP's public keys (JWKS), checking signature, `exp`, `iss` **and** `aud`.

---

## 🎯 Checkpoint 113

**Q1**

```python
# Q1
from pwdlib import PasswordHash

h = PasswordHash.recommended()
a, b = h.hash("secret-password"), h.hash("secret-password")
print(a == b, h.verify("secret-password", a), h.verify("secret-password", b), h.verify("Secret-password", a))
```

**Q2**

```python
# Q2
import time
import jwt

KEY = "q2-secret-q2-secret-q2-secret-q2-secret"
token = jwt.encode({"sub": "5", "exp": int(time.time()) + 60}, KEY, algorithm="HS256")

for label, key in (("same key", KEY), ("other key", "different-different-different-key!")):
    try:
        print(label, "->", jwt.decode(token, key, algorithms=["HS256"])["sub"])
    except jwt.InvalidTokenError as exc:
        print(label, "->", type(exc).__name__)
```

**Q3**

```python
# Q3
from typing import Annotated
from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordBearer
from fastapi.testclient import TestClient

app = FastAPI()
scheme = OAuth2PasswordBearer(tokenUrl="/token")

@app.get("/private")
def private(token: Annotated[str, Depends(scheme)]):
    return {"token_seen": token}

c = TestClient(app)
r = c.get("/private")
print(r.status_code, r.headers["www-authenticate"])
print(c.get("/private", headers={"Authorization": "Bearer abc"}).json())
print(c.get("/private", headers={"Authorization": "Basic abc"}).status_code)
```

**Q4**

```python
# Q4
import jwt

unsigned = jwt.encode({"sub": "1"}, None, algorithm="none")
try:
    jwt.decode(unsigned, "any-secret-any-secret-any-secret-12", algorithms=["HS256"])
    print("accepted")
except jwt.InvalidTokenError as exc:
    print("rejected:", type(exc).__name__)
```

**Q5 — explain in words:** Bob is logged in and requests Ada's private document by id. Should the API answer `401`, `403` or `404`? Defend your choice, and name the vulnerability class that appears when the check is forgotten.

**Q6 — explain in words:** Why can't you "decrypt" a stored password hash to send a forgotten password back to the user, and what should a "forgot password" feature do instead?

**Q7 — explain in words:** Your API validates tokens issued by a corporate IdP using RS256. Which key does your API hold, why can't an attacker who steals it forge tokens, and which four things must the validation check?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
False True True False
```

Each hash includes a random salt, so the two strings differ, but both verify the right password; a different capitalisation is a different password.

**Q2**

```text
same key -> 5
other key -> InvalidSignatureError
```

Verification only succeeds with the key that signed the token.

**Q3**

```text
401 Bearer
{'token_seen': 'abc'}
401
```

A missing header → `401` with `WWW-Authenticate: Bearer`; the dependency hands the endpoint the token string; a non-Bearer scheme (`Basic`) is treated as "not authenticated".

**Q4**

```text
rejected: InvalidAlgorithmError
```

Pinning `algorithms=["HS256"]` rejects a token whose header claims it needs no signature.

**Q5**

`404` is the safer answer: Bob is authenticated (so not `401`), and `403` would confirm that document exists and belongs to somebody else. Make the ownership condition part of the lookup so a record the user doesn't own is simply "not found". Forgetting the per-object check is called **BOLA/IDOR** (broken object-level authorization / insecure direct object reference) and is among the most common API vulnerabilities.

**Q6**

A password hash is a **one-way** function, so there is nothing to decrypt: the server never knows the password (that's the whole point; a database leak must not reveal passwords). A forgotten-password feature should send a **single-use, short-lived reset link/token** (stored hashed, tied to the account, expiring quickly) that lets the user choose a **new** password, which is then hashed. Never e-mail a password.

**Q7**

Your API holds only the IdP's **public** key (usually fetched from its JWKS URL). A public key can only *verify* signatures, not create them, so stealing it lets an attacker check tokens but not forge them (the private key never leaves the IdP). The validation must check the **signature**, the **expiry** (`exp`), the **issuer** (`iss`) and the **audience** (`aud`), while pinning the accepted algorithm (`RS256`).

</details>

**Next: Lesson 114 — API design. Resource-oriented URLs, pagination, filtering, versioning, idempotency and the conventions that make an API a pleasure to use.**

---

# Lesson 114 — API Design

You can now build endpoints that work. This lesson is about building endpoints that are **a pleasure to use**, and that you won't regret in two years.

> **Analogy: road signs.** Drive in a new country and you rely on conventions: a red octagon means stop, a number in a circle is a speed limit. You don't read a manual. A well-designed API is like that: a developer who has used `GET /projects` can guess `GET /tasks`, can guess how to page through it, and can guess what an error looks like. **Surprise is the enemy.** Every surprise is a bug report, a support ticket, or a wrong guess that ships to production.

Design matters more for APIs than for most code because of one brutal fact: **once clients depend on your API, you cannot change it freely.** A badly named field becomes permanent. So a little care now saves a great deal later.

---

## 1. Think in resources, not actions

The core idea of REST-style design: the API is a set of **resources** (things: projects, tasks, users), each with a URL, manipulated by the standard HTTP **methods** (the verbs). You don't invent verbs in the URL; the method *is* the verb.

| ❌ Verb-style (RPC) | ✅ Resource-style |
|--------------------|-------------------|
| `POST /createTask` | `POST /projects/7/tasks` |
| `GET /getTask?id=5` | `GET /tasks/5` |
| `POST /deleteTask` | `DELETE /tasks/5` |
| `GET /getAllTasksForProject?id=7` | `GET /projects/7/tasks` |
| `POST /updateTaskTitle` | `PATCH /tasks/5` |

The standard mapping for a collection (`/tasks`) and an item (`/tasks/5`):

| Method + URL | Meaning | Success code |
|--------------|---------|:------------:|
| `GET /tasks` | list (filtered, paged) | 200 |
| `POST /tasks` | create one | **201** (+ the new resource) |
| `GET /tasks/5` | read one | 200 |
| `PUT /tasks/5` | **replace** it entirely | 200 |
| `PATCH /tasks/5` | change **some** fields | 200 |
| `DELETE /tasks/5` | remove it | **204** (no body) |

### 1.1 URL conventions

- **Nouns, plural, lowercase**: `/projects`, not `/getProject` or `/Project`. Several words: `/audit-logs` (hyphens).
- **Hierarchy shows ownership, but stay shallow.** `/projects/7/tasks` is natural. `/companies/1/departments/2/projects/7/tasks/5/comments` is not: a task also has its own address `/tasks/5`, so offer both: nest to *create/list within a parent*, use the flat URL to *address one thing*. TaskDesk does exactly this.
- **IDs identify, query strings refine.** `GET /tasks?status=done` filters; `/tasks/done` would be mistaken for a task whose id is "done".
- **Actions that are not CRUD** get a *sub-resource verb* under the thing they act on: `POST /tasks/5/complete`, `POST /projects/7/export`. It is a pragmatic exception, reserved for real actions (a state transition, a job), not for plain updates.

### 1.2 Methods have promises: *safe* and *idempotent*

HTTP defines properties that clients, proxies and browsers rely on:

| Method | Safe (no side effects)? | **Idempotent** (repeating = same effect as once)? |
|--------|:---:|:---:|
| `GET` | ✅ | ✅ |
| `PUT` | ❌ | ✅ |
| `DELETE` | ❌ | ✅ |
| `PATCH` | ❌ | not guaranteed |
| `POST` | ❌ | ❌ |

Idempotency matters because networks fail: a client that never got a reply doesn't know if the request happened, so it **retries**. Retrying a `PUT` is harmless. Retrying a `POST` may create a duplicate. See it:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
TAGS: dict[str, dict] = {}      # keyed by name
POSTED: list[dict] = []         # a plain list

@app.put("/tags/{name}", status_code=200)
def put_tag(name: str, color: str):
    TAGS[name] = {"name": name, "color": color}          # "make it be this", no matter how often
    return TAGS[name]

@app.post("/posted", status_code=201)
def post_tag(name: str, color: str):
    POSTED.append({"id": len(POSTED) + 1, "name": name, "color": color})   # "add another one"
    return POSTED[-1]

client = TestClient(app)
for _ in range(2):
    client.put("/tags/urgent", params={"color": "red"})
    client.post("/posted", params={"name": "urgent", "color": "red"})

print("PUT sent twice  -> tags stored :", len(TAGS))
print("POST sent twice -> items stored:", len(POSTED))
```

```text
PUT sent twice  -> tags stored : 1
POST sent twice -> items stored: 2
```

A well-designed API keeps these promises: never make a `GET` change data (a crawler or a browser pre-fetch would trigger it!) and never make `PUT`/`DELETE` behave differently the second time (a repeated `DELETE` may answer `404` the second time, but the *state* is the same). Section 7 shows how to make `POST` safe to retry too.

---

## 2. Be consistent in the data you send

Choose conventions once, document them, and apply them everywhere. The ones that bite most:

| Topic | Recommendation | Why |
|-------|----------------|-----|
| Field names | one style, everywhere: `snake_case` (Python-native) **or** `camelCase` (JavaScript-friendly, via `alias_generator=to_camel` from Lesson 103) | mixed styles force clients to guess |
| Dates and times | **ISO 8601 in UTC**: `2026-10-09T08:30:00Z`; dates as `2026-10-09` | unambiguous, sortable, no time-zone guessing |
| Money | a **string or integer minor units**, never a float | `0.1 + 0.2 != 0.3` |
| Large ids | consider **strings** for ids above 2⁵³ | JavaScript numbers lose precision |
| Enums | lower-case strings (`"in_progress"`), documented | stable and readable |
| Missing vs `null` | decide: omit the key *or* send `null`, consistently | clients branch on it |
| Booleans | real `true/false`, never `"yes"`/`1` | |

Pydantic already does the right thing for most of these. Check:

```python
from datetime import UTC, datetime
from decimal import Decimal
from enum import StrEnum
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Status(StrEnum):
    open = "open"
    paid = "paid"

class Invoice(BaseModel):
    id: int
    amount: Decimal
    created_at: datetime
    status: Status

app = FastAPI()

@app.get("/invoices/1", response_model=Invoice)
def invoice():
    return Invoice(id=2**53 + 1, amount=Decimal("19.99"), created_at=datetime(2026, 10, 9, 8, 30, tzinfo=UTC), status=Status.open)

print(TestClient(app).get("/invoices/1").text)
print("what a JavaScript client would make of that id:", float(2**53 + 1))
```

```text
{"id":9007199254740993,"amount":"19.99","created_at":"2026-10-09T08:30:00Z","status":"open"}
what a JavaScript client would make of that id: 9007199254740992.0
```

Money arrives as the **string** `"19.99"` (safe), the datetime ends in `Z` (UTC), the enum is its plain value. The big integer id is correct on the wire, but a JavaScript `JSON.parse` would round it to `9007199254740992`: this is why ids that may grow huge (snowflake ids, SAP document numbers with many digits) are best sent as strings.

> **SAP note.** Many SAP keys are numeric-looking *strings* with leading zeros (`"0000012345"`). Never model those as `int`: you will silently destroy the zeros. Keep them `str`.

---

## 3. Pagination: never return an unbounded list

If `GET /tasks` returns everything, it works in testing (20 rows) and falls over in production (2 million). **Every collection endpoint needs a limit**, with a sensible default and a hard maximum (TaskDesk: default 20, max 100, enforced by `Field(le=100)`).

Two styles:

| | **Offset / limit** | **Cursor (keyset)** |
|---|---|---|
| Request | `?limit=20&offset=40` | `?limit=20&before=8` ("items after the last one you saw") |
| Jump to page N | ✅ easy | ❌ only forward/back |
| Total count | easy to add | costly |
| Stable while data changes | ❌ can duplicate or skip items | ✅ |
| Speed on huge tables | slows down (the DB still walks past `offset` rows) | stays fast with an index |
| Good for | admin tables, small data | feeds, timelines, big data, exports |

The "unstable" row is easiest to understand by watching it happen. Newest items first; between the client's two requests, a new item arrives:

```python
from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()
ITEMS = list(range(1, 11))                         # ids 1..10; newest = highest id

def newest_first() -> list[int]:
    return sorted(ITEMS, reverse=True)

@app.get("/offset")
def by_offset(limit: int = Query(3, ge=1, le=100), offset: int = Query(0, ge=0)):
    return newest_first()[offset : offset + limit]

@app.get("/cursor")
def by_cursor(limit: int = Query(3, ge=1, le=100), before: int | None = None):
    rows = [i for i in newest_first() if before is None or i < before]
    page = rows[:limit]
    return {"items": page, "next_before": page[-1] if len(rows) > limit else None}

client = TestClient(app)

print("OFFSET")
print(" page 1:", client.get("/offset", params={"limit": 3, "offset": 0}).json())
ITEMS.append(11)                                   # a new item arrives between the requests
print(" page 2:", client.get("/offset", params={"limit": 3, "offset": 3}).json(), " <- 8 appears AGAIN")

ITEMS.remove(11)                                   # reset
print("CURSOR")
first = client.get("/cursor", params={"limit": 3}).json()
print(" page 1:", first)
ITEMS.append(11)                                   # the same new item arrives
print(" page 2:", client.get("/cursor", params={"limit": 3, "before": first["next_before"]}).json(), " <- no duplicate")
```

```text
OFFSET
 page 1: [10, 9, 8]
 page 2: [8, 7, 6]  <- 8 appears AGAIN
CURSOR
 page 1: {'items': [10, 9, 8], 'next_before': 8}
 page 2: {'items': [7, 6, 5], 'next_before': 5}  <- no duplicate
```

With offset paging, the new item pushed everything down by one, so page 2 repeated item `8`; delete an item instead and one would be *skipped*. The cursor says "give me what comes after id 8", an anchor that doesn't move. (In a database the cursor is a `WHERE id < :before ORDER BY id DESC LIMIT n`, which also uses the index, so it stays fast on huge tables.)

Practical details for either style:

- **Always add a deterministic tie-breaker to the sort.** If you sort by `priority` and many rows share a value, their relative order is arbitrary and can differ between requests, which breaks paging. TaskDesk sorts `ORDER BY <chosen column>, id`.
- **Return paging metadata in a wrapper object**: `{"items": [...], "total": 57, "limit": 20, "offset": 40}` (TaskDesk's `Page[T]`). A wrapper can grow (`next` links, cursors); a bare array cannot.
- **Cap the maximum page size** so one client can't ask for `limit=10000000`.
- A `COUNT(*)` on a big table is itself costly; for huge data prefer cursors without totals.

---

## 4. Filtering, sorting, searching

Keep them as **query parameters on the collection**, with predictable names:

```text
GET /projects/7/tasks?status=done&min_priority=3&q=invoice&sort=-priority&limit=20&offset=0
```

- Filters are plain fields (`status=done`); for ranges use a clear pair (`due_before`, `due_after`, or `min_priority`).
- `q` is free-text search; say what it searches.
- `sort=-priority` means descending (a leading minus is a widely used convention); allow **only a fixed list** of sortable fields. TaskDesk's `SortField` is a `Literal[...]`. This is a security feature as well as a design choice: a client must never be able to make you sort by an arbitrary, unindexed column, or splice text into SQL.
- **Reject unknown parameters** (`extra="forbid"` on the query model, Lesson 106) so a typo isn't silently ignored and returns the wrong data.

---

## 5. Versioning and change

The first time you must change a response in a way that breaks existing clients (rename a field, change a type, drop an endpoint), you need two versions living side by side. Decide the strategy **before** you need it. The most common: a version in the URL (`/api/v1/...`), exactly what TaskDesk does. Watch two versions coexist, with the old one announcing its retirement using the standard `Deprecation` (since when) and `Sunset` (when it will stop working) headers:

```python
from fastapi import APIRouter, Depends, FastAPI, Response
from fastapi.testclient import TestClient

def announce_retirement(response: Response) -> None:                 # a dependency runs for the whole router
    response.headers["Deprecation"] = "@1767225600"                      # when it became deprecated (1 Jan 2026), as a Unix timestamp
    response.headers["Sunset"] = "Thu, 01 Jul 2027 00:00:00 GMT"

v1 = APIRouter(prefix="/api/v1", tags=["v1"], dependencies=[Depends(announce_retirement)])
v2 = APIRouter(prefix="/api/v2", tags=["v2"])

@v1.get("/users/{user_id}")
def user_v1(user_id: int):
    return {"id": user_id, "name": "Ada Lovelace"}                    # one name field

@v2.get("/users/{user_id}")
def user_v2(user_id: int):
    return {"id": user_id, "first_name": "Ada", "last_name": "Lovelace"}   # a breaking change

app = FastAPI()
app.include_router(v1)
app.include_router(v2)

client = TestClient(app)
old = client.get("/api/v1/users/1")
print(old.json(), "| Sunset:", old.headers["sunset"])
new = client.get("/api/v2/users/1")
print(new.json(), "| Sunset header:", new.headers.get("sunset"))
```

```text
{'id': 1, 'name': 'Ada Lovelace'} | Sunset: Thu, 01 Jul 2027 00:00:00 GMT
{'id': 1, 'first_name': 'Ada', 'last_name': 'Lovelace'} | Sunset header: None
```

What counts as a **breaking** change?

| Safe (no new version needed) | Breaking (new version) |
|------------------------------|------------------------|
| adding a new endpoint | removing or renaming an endpoint or field |
| adding an **optional** request field | making an optional field **required** |
| adding a new field to responses | changing a field's type or meaning |
| adding a new enum value **if clients were told to expect that** | removing an enum value, changing a status code or error code |

This is another reason to return an **object** instead of a bare array and to ignore unknown fields on the *client* side: both keep "adding" safe. The rule for providers is the mirror image: **be conservative in what you send, tolerant in what you accept.**

---

## 6. Don't lose updates: ETag and `If-Match`

Two users open the same task. Ada changes the title and saves. Bob, who loaded the old version, changes the priority and saves; if the server blindly writes Bob's whole object, **Ada's change is lost**. HTTP has a standard fix: the server sends an **`ETag`** (a version fingerprint) with the resource, and the client must send it back in **`If-Match`** when updating. If the resource changed in between, the server refuses with **`412 Precondition Failed`**:

```python
from typing import Annotated
from fastapi import FastAPI, Header, HTTPException, Response
from fastapi.testclient import TestClient

app = FastAPI()
TASK = {"title": "Draft report", "priority": 3, "version": 1}

def etag() -> str:
    return f'"{TASK["version"]}"'                         # ETags are quoted strings

@app.get("/tasks/1")
def read(response: Response):
    response.headers["ETag"] = etag()
    return {k: v for k, v in TASK.items() if k != "version"}

@app.patch("/tasks/1")
def patch(changes: dict, response: Response, if_match: Annotated[str | None, Header()] = None):
    if if_match is None:
        raise HTTPException(428, "Send If-Match with the ETag you read")       # 428 Precondition Required
    if if_match != etag():
        raise HTTPException(412, "The task changed since you loaded it")      # 412 Precondition Failed
    TASK.update(changes)
    TASK["version"] += 1
    response.headers["ETag"] = etag()
    return {k: v for k, v in TASK.items() if k != "version"}

client = TestClient(app)
ada_tag = client.get("/tasks/1").headers["etag"]
bob_tag = client.get("/tasks/1").headers["etag"]          # both loaded version "1"

r = client.patch("/tasks/1", json={"title": "Final report"}, headers={"If-Match": ada_tag})
print("Ada saves :", r.status_code, r.json(), "new ETag", r.headers["etag"])
r = client.patch("/tasks/1", json={"priority": 5}, headers={"If-Match": bob_tag})
print("Bob saves :", r.status_code, r.json())
print("no header :", client.patch("/tasks/1", json={"priority": 5}).status_code)
fresh = client.get("/tasks/1").headers["etag"]
print("Bob retries after re-reading:", client.patch("/tasks/1", json={"priority": 5}, headers={"If-Match": fresh}).json())
```

```text
Ada saves : 200 {'title': 'Final report', 'priority': 3} new ETag "2"
Bob saves : 412 {'detail': 'The task changed since you loaded it'}
no header : 428
Bob retries after re-reading: {'title': 'Final report', 'priority': 5}
```

Bob's stale update is rejected instead of silently overwriting; he re-reads, sees Ada's title, and applies his change on top. This is **optimistic concurrency control**. In a database you typically implement it with a `version` column (`UPDATE ... WHERE id = :id AND version = :v`), which is also how you guard SAP-style documents against concurrent edits. (TaskDesk leaves it out to keep the project focused; it is one of the capstone challenges.)

---

## 7. Making `POST` safe to retry: idempotency keys

`POST` creates things, so a retry after a network timeout can create a duplicate: two payments, two orders, two SAP postings. The industry pattern is an **idempotency key**: the client generates a unique value (a UUID) for each *intended* operation and sends it in a header; the server remembers the key and, if it sees it again, **returns the original result instead of doing the work twice**.

```python
from typing import Annotated
from fastapi import FastAPI, Header, Response
from fastapi.testclient import TestClient

app = FastAPI()
PAYMENTS: list[dict] = []
SEEN: dict[str, dict] = {}            # key -> the response we gave the first time (a database table in real life)

@app.post("/payments", status_code=201)
def pay(amount: int, response: Response, idempotency_key: Annotated[str, Header()]):
    if idempotency_key in SEEN:
        response.status_code = 200                         # replayed: not newly created
        response.headers["Idempotent-Replay"] = "true"
        return SEEN[idempotency_key]
    payment = {"id": len(PAYMENTS) + 1, "amount": amount}
    PAYMENTS.append(payment)
    SEEN[idempotency_key] = payment
    return payment

client = TestClient(app)
key = {"Idempotency-Key": "7d1c-order-42"}
first = client.post("/payments", params={"amount": 500}, headers=key)
retry = client.post("/payments", params={"amount": 500}, headers=key)        # the network hiccuped; client retried
other = client.post("/payments", params={"amount": 500}, headers={"Idempotency-Key": "9a2e-order-43"})

print(first.status_code, first.json())
print(retry.status_code, retry.json(), retry.headers["idempotent-replay"])
print(other.status_code, other.json())
print("payments really made:", len(PAYMENTS))
```

```text
201 {'id': 1, 'amount': 500}
200 {'id': 1, 'amount': 500} true
201 {'id': 2, 'amount': 500}
payments really made: 2
```

Three requests, but only **two** payments: the retry was recognised. A production version stores keys in the database with a **unique constraint** (so two simultaneous retries can't both pass), keeps them for a limited time, and also checks that a reused key comes with the *same* request body. This is the answer to Lesson 112's question about posting an SAP document exactly once.

---

## 8. Make the OpenAPI document pleasant: names clients can use

FastAPI writes the OpenAPI document for you, and many teams generate client SDKs from it. The generated method names come from each route's **`operation_id`**, and the default ones are ugly because they must be unique:

```python
from fastapi import APIRouter, FastAPI
from fastapi.routing import APIRoute

def short_id(route: APIRoute) -> str:
    return f"{route.tags[0]}_{route.name}"                  # e.g. tasks_read_task

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("/{task_id}")
def read_task(task_id: int): ...

default_app = FastAPI()
default_app.include_router(router)

custom_app = FastAPI(generate_unique_id_function=short_id)
custom_app.include_router(router)

def operation_id(app: FastAPI) -> str:
    return app.openapi()["paths"]["/tasks/{task_id}"]["get"]["operationId"]

print("default:", operation_id(default_app))
print("custom :", operation_id(custom_app))
```

```text
default: read_task_tasks__task_id__get
custom : tasks_read_task
```

A client generator turns `tasks_read_task` into `tasks.readTask(...)`, much nicer than `read_task_tasks__task_id__get`. The rules: give every router **tags**, every function a **clear name**, and set `generate_unique_id_function` once for the app. Names are part of your contract too; changing them breaks generated clients.

Also fill in `title`, `version`, `summary` on `FastAPI(...)` (TaskDesk does), write `summary=`/docstrings on endpoints, and add `examples` to models (Lesson 107): `/docs` is the first thing a new developer sees.

---

## 9. A design checklist

Before shipping an endpoint, ask:

1. **Resource or action?** Is the URL a plural noun (or a justified sub-resource action)?
2. **Right method and status code?** `201` for create, `204` for delete, `409` for conflict, `202` for async work.
3. **Safe to retry?** `GET`/`PUT`/`DELETE` yes; `POST` needs an idempotency key if it has real-world effects.
4. **Bounded?** Every list has a default and a maximum page size and a stable sort.
5. **Strict input?** Validation, `extra="forbid"` for query models, enumerated sort fields.
6. **Minimal output?** A `Read` model that excludes internals (Lesson 107), consistent date/money formats.
7. **Consistent errors?** The same envelope everywhere (Lesson 110).
8. **Secure by default?** Authentication, role check, ownership check (Lesson 113).
9. **Documented?** Tags, summary, examples, stable operation ids.
10. **Changeable?** Versioned, additive changes only within a version.

---

## 10. Where this appears in TaskDesk

| Idea | Where |
|------|-------|
| Resource URLs, flat + nested | `/projects`, `/projects/{id}/tasks` (create/list), `/tasks/{id}` (address one) |
| Non-CRUD actions as sub-resources | `POST /tasks/{id}/complete`, `POST /projects/{id}/export` |
| Status codes | 201 create, 204 delete, 202 export job + `Location`, 409 duplicate e-mail, 404 hides foreign data |
| Bounded, wrapped lists; filters; whitelisted sort; tie-breaker | `TaskQuery`, `Page[T]` in `app/schemas.py`; `list_tasks` in `app/services/tasks.py` (`ORDER BY …, Task.id`) |
| Strict query parameters | `TaskQuery` has `extra="forbid"` |
| Versioned URL prefix | `api_v1 = APIRouter(prefix="/api/v1")` in `app/main.py` |
| Liveness and readiness | `GET /health` (process up) and `GET /ready` (database reachable) in `app/routers/health.py` |
| Consistent formats | Pydantic output: UTC datetimes, enums as strings |
| Not built (left as challenges) | `ETag`/`If-Match`, idempotency keys, cursor pagination |

On health endpoints: **liveness** ("is the process running? restart me if not") and **readiness** ("can I serve traffic? e.g. can I reach my database?") are separate on purpose; container platforms such as Kubernetes probe them independently (Lesson 116).

---

## ✅ Takeaways

- Design for **least surprise**. Clients depend on your API; you can't change it freely afterwards.
- **Resources are nouns, methods are verbs.** `POST /projects/7/tasks`, not `/createTask`. Plural, lower-case, shallow hierarchy; nest to create/list, flat URL to address one item; sub-resource verbs only for real actions.
- Know the method promises: `GET` is safe; `GET`/`PUT`/`DELETE` are **idempotent**; `POST` is not, so make risky `POST`s retry-safe with an **`Idempotency-Key`**.
- Be consistent: one naming style, ISO 8601 UTC datetimes, money as strings/integers, big or zero-padded ids as **strings**, one convention for missing vs `null`.
- **Always paginate**: default + maximum page size, wrapper object, deterministic tie-breaker in the sort. Offset paging is simple but unstable under change; **cursor (keyset)** paging is stable and fast on big data.
- Filter, sort and search with query parameters; **whitelist** sort fields; reject unknown parameters.
- Version from day one (`/api/v1`); additive changes are safe, removals/renames/type changes are breaking; announce retirement with `Deprecation`/`Sunset`.
- Prevent lost updates with **`ETag` + `If-Match`** (`412` on mismatch, `428` if missing).
- Treat the **OpenAPI document** as the product's front door: tags, summaries, examples, stable operation ids.

---

## 🎯 Checkpoint 114

**Q1**

```python
# Q1
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
store = {}

@app.put("/colors/{name}")
def put(name: str, hex: str):
    store[name] = hex
    return store[name]

c = TestClient(app)
c.put("/colors/sky", params={"hex": "#87ceeb"})
c.put("/colors/sky", params={"hex": "#87ceeb"})
c.put("/colors/sky", params={"hex": "#87ceeb"})
print(len(store), store)
```

**Q2**

```python
# Q2
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()
ROWS = [5, 4, 3, 2, 1]               # newest first

@app.get("/page")
def page(limit: int = 2, offset: int = 0):
    return ROWS[offset : offset + limit]

c = TestClient(app)
print(c.get("/page", params={"offset": 0}).json())
ROWS.insert(0, 6)                    # a new row arrives
print(c.get("/page", params={"offset": 2}).json())
```

**Q3**

```python
# Q3
from decimal import Decimal
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

class Price(BaseModel):
    amount: Decimal
    currency: str

app = FastAPI()

@app.get("/price", response_model=Price)
def price():
    return Price(amount=Decimal("0.10") + Decimal("0.20"), currency="EUR")

print(TestClient(app).get("/price").text)
```

**Q4**

```python
# Q4
from typing import Annotated
from fastapi import FastAPI, Header, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
version = {"v": 1}

@app.patch("/doc")
def patch(if_match: Annotated[str, Header()]):
    if if_match != f'"{version["v"]}"':
        raise HTTPException(412, "stale")
    version["v"] += 1
    return {"ok": True}

c = TestClient(app)
print(c.patch("/doc", headers={"If-Match": '"1"'}).status_code)
print(c.patch("/doc", headers={"If-Match": '"1"'}).status_code)
print(c.patch("/doc").status_code)
```

**Q5 — explain in words:** A teammate proposes `GET /tasks/5/delete` because "it's easier to test in the browser". List two concrete things that can go wrong, and give the correct design.

**Q6 — explain in words:** Why is offset pagination a poor fit for an activity feed that changes constantly, and what does cursor pagination do differently? Why must the sort order have a tie-breaker?

**Q7 — explain in words:** Name three changes to a response that are safe to ship within `v1`, and three that require `v2`.

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
1 {'sky': '#87ceeb'}
```

`PUT` is idempotent: sending it three times leaves exactly one stored entry with the same value.

**Q2**

```text
[5, 4]
[4, 3]
```

After a new row is inserted at the front, offset 2 now points at what was previously the second row of page 1, so `4` is returned again: a duplicate.

**Q3**

```text
{"amount":"0.30","currency":"EUR"}
```

Money is exact (`Decimal`) and serialised as a string, so no floating-point error appears.

**Q4**

```text
200
412
422
```

The first update uses the current version and succeeds; the second still presents the old version and is refused with `412`; omitting the required header entirely is a validation error (`422`).

**Q5**

(1) A `GET` is supposed to be **safe**: browsers pre-fetch links, crawlers follow them, caches and proxies may repeat them, so merely loading a page (or a search-engine bot visiting it) could delete tasks. (2) It breaks caching/idempotency assumptions and cannot be protected with the usual CSRF defences (an `<img src="/tasks/5/delete">` on any web page would delete the task). Correct design: `DELETE /tasks/5` returning `204`.

**Q6**

With offset paging the position `offset=N` is a *count from the top*, so inserts/deletes shift all later rows: items are repeated or skipped between page requests, and large offsets are slow because the database still walks past them. A cursor uses a stable anchor ("items before id 8"), so changes elsewhere don't affect the next page, and with an index it stays fast. The tie-breaker (e.g. `, id`) is needed because rows with equal sort values have no defined relative order; without it the same row may appear on two pages or none.

**Q7**

Safe: add a new endpoint; add a new optional request field; add a new field to a response; (also: add a new optional query parameter). Breaking: rename or remove a field/endpoint; change a field's type or meaning (e.g. number → string); make an optional input required; remove an enum value or change a status/error code.

</details>

**Next: Lesson 115 — Testing Python and FastAPI. pytest fixtures, `TestClient`, async tests, dependency overrides, and how to test the awkward parts.**

---

# Lesson 115 — Testing Python and FastAPI

Up to now you have been checking your work the same way: write the code, run it, look at the output. That doesn't scale. A project like TaskDesk has dozens of behaviours (a duplicate e-mail gives `409`, another user's task gives `404`, a bad sort field gives `422`...). You cannot re-check them by hand after every change.

**Automated tests** are small programs that check your program. You write each check once; from then on the computer repeats it in seconds, every time.

> **Analogy: a smoke detector and a seat belt.** Nobody installs a smoke detector because they expect a fire today, but because the one day it matters, you won't be there checking. Tests are the same: they sit quietly until the day a change breaks something, and then they tell you *immediately*, *precisely*, and *before your users do*. They are also what lets you change code boldly (refactor, upgrade a library) without fear.

This lesson teaches `pytest` from scratch, then applies it to FastAPI: the `TestClient`, fixtures, isolating state, faking external systems (SAP!), async tests, and measuring what your tests don't cover.

> **Commands on Windows.** Every command in this lesson is shown for the **Windows Command Prompt (cmd)**. The test code itself is identical on every operating system. (The transcripts in this lesson were produced by really running the code; the command lines are the documented Windows equivalents.)

---

## 1. Setting up

In the TaskDesk folder, with your virtual environment active:

```text
venv\Scripts\activate.bat
pip install -r requirements-dev.txt
python -m pytest
```

Why `python -m pytest` rather than just `pytest`? It runs pytest *as a module of the active Python*, so it always uses the packages from your virtual environment and adds the current folder to the import path, which avoids the classic "ModuleNotFoundError: No module named 'app'". Make it a habit.

`requirements-dev.txt` holds the tools you need only for development:

```text
-r requirements.txt
pytest
pytest-asyncio
pytest-cov
httpx2
```

(`-r requirements.txt` means "everything the app needs, too". `httpx2` is the HTTP client library that FastAPI's `TestClient` is built on. `pytest-asyncio` runs `async def` tests; `pytest-cov` measures coverage, section 7.)

---

## 2. pytest in ten minutes

### 2.1 A test is a function that asserts

pytest finds files named `test_*.py`, and inside them functions named `test_*`. A test passes if it finishes without an exception; `assert` raises one when its condition is false. Here is a small function to test (from TaskDesk's `?sort=-priority` convention):

**`sorting.py`**

```python
def parse_sort(value: str) -> tuple[str, bool]:
    """'-priority' -> ('priority', True); 'priority' -> ('priority', False)."""
    field = value.lstrip("+-")
    if not field:
        raise ValueError("sort must name a field")
    return field, value.startswith("-")
```

and its tests:

**`test_sorting.py`**

```python
import pytest

from sorting import parse_sort


def test_plain_field_is_ascending():
    assert parse_sort("priority") == ("priority", False)


def test_minus_means_descending():
    assert parse_sort("-priority") == ("priority", True)


@pytest.mark.parametrize("bad", ["", "-", "+"])
def test_empty_names_are_rejected(bad):
    with pytest.raises(ValueError, match="must name a field"):
        parse_sort(bad)
```

Three techniques are in those ten lines:

- **Plain `assert`**: no `assertEqual` family to learn. pytest rewrites the assert so failures explain themselves (section 2.3).
- **`pytest.raises`**: asserts that an exception *is* raised (and with `match=` that its message fits a pattern). Testing the unhappy path is half the job.
- **`@pytest.mark.parametrize`**: run one test with many inputs. Three values for `bad` produce three separate tests, each reported on its own.

### 2.2 Running them

```text
python -m pytest -v
```

Real output (together with a second file you will meet in section 2.4):

```text
============================= test session starts ==============================
collecting ... collected 9 items

test_sorting.py::test_plain_field_is_ascending PASSED                    [ 11%]
test_sorting.py::test_minus_means_descending PASSED                      [ 22%]
test_sorting.py::test_empty_names_are_rejected[] PASSED                  [ 33%]
test_sorting.py::test_empty_names_are_rejected[-] PASSED                 [ 44%]
test_sorting.py::test_empty_names_are_rejected[+] PASSED                 [ 55%]
test_flags.py::test_load_flags_from_a_temporary_file PASSED              [ 66%]
test_flags.py::test_environment_variable_can_be_faked PASSED             [ 77%]
test_flags.py::test_default_environment PASSED                           [ 88%]
test_flags.py::test_printed_output_can_be_captured PASSED                [100%]

============================== 9 passed in 0.02s ===============================
```

Useful switches, all of which you will use daily:

| Command | What it does |
|---------|--------------|
| `python -m pytest -q` | quiet: one dot per passing test |
| `python -m pytest -v` | verbose: one line per test, with its name |
| `python -m pytest tests\test_auth.py` | one file |
| `python -m pytest -k "login or token"` | only tests whose name matches |
| `python -m pytest -x` | stop at the first failure |
| `python -m pytest --lf` | re-run only the tests that failed last time |
| `python -m pytest -s` | show `print` output (normally captured) |

### 2.3 What a failure looks like

Make a test deliberately wrong and watch what pytest tells you:

**`test_fail_demo.py`**

```python
from sorting import parse_sort


def test_a_wrong_expectation():
    assert parse_sort("-priority") == ("priority", False)
```

```text
============================= test session starts ==============================
collected 1 item

test_fail_demo.py F                                                      [100%]

=================================== FAILURES ===================================
___________________________ test_a_wrong_expectation ___________________________

    def test_a_wrong_expectation():
>       assert parse_sort("-priority") == ("priority", False)
E       AssertionError: assert ('priority', True) == ('priority', False)
E
E         At index 1 diff: True != False
E         Use -v to get more diff

test_fail_demo.py:5: AssertionError
=========================== short test summary info ============================
FAILED test_fail_demo.py::test_a_wrong_expectation - AssertionError: assert (...
============================== 1 failed in 0.01s ===============================
```

Read it from the bottom up: the summary line names the failing test; above it, the `>` arrow points at the failing line; and the `E` lines say *exactly* what differed (`At index 1 diff: True != False`). You never have to add `print` statements to find out what the values were. (If it's the test that's wrong, as here, fix the test; if the code is wrong, fix the code. Deciding which is the real engineering.)

### 2.4 Fixtures: reusable set-up and tear-down

Most tests need something prepared first: a database, a client, a temporary folder. In pytest you write that preparation once as a **fixture** (a function decorated with `@pytest.fixture`) and a test *asks for it by naming a parameter*. Sound familiar? It is dependency injection (Lesson 108) for tests.

A fixture that uses `yield` splits into set-up (before) and tear-down (after), exactly like a `yield` dependency:

**`test_fixtures_demo.py`**

```python
import pytest


@pytest.fixture(scope="module")
def database():
    print("\n  [setup]    open database (once per module)")
    yield "db"
    print("\n  [teardown] close database")


@pytest.fixture
def numbers():
    print("\n  [setup]    build numbers")
    yield [3, 1, 2]
    print("\n  [teardown] discard numbers")


def test_sorting(database, numbers):
    print("  running test_sorting")
    assert sorted(numbers) == [1, 2, 3]


def test_length(database, numbers):
    print("  running test_length")
    assert len(numbers) == 3
```

```text
============================= test session starts ==============================
collecting ... collected 2 items

test_fixtures_demo.py::test_sorting
  [setup]    open database (once per module)

  [setup]    build numbers
  running test_sorting
PASSED
  [teardown] discard numbers

test_fixtures_demo.py::test_length
  [setup]    build numbers
  running test_length
PASSED
  [teardown] discard numbers

  [teardown] close database


============================== 2 passed in 0.01s ===============================
```

Follow the order: `database` has `scope="module"`, so it is created **once** for the whole file and closed after the last test; `numbers` (the default `function` scope) is built **fresh for every test** and discarded right after it. Tear-down always runs, even when the test fails.

Scopes, from fine to coarse: `function` (default) → `class` → `module` → `package` → `session`. **Default to `function`**: a fresh start for each test is what keeps tests independent. Widen the scope only for something truly expensive *and* read-only.

Fixtures can use other fixtures (like `client` using `app` in section 4), and shared fixtures live in a file called **`conftest.py`**, which pytest loads automatically for every test in that folder.

### 2.5 Built-in fixtures worth knowing

pytest ships helpers for the awkward bits of testing. Here is a function that reads files, environment variables and prints:

**`flags.py`**

```python
import os
from pathlib import Path


def current_env() -> str:
    return os.environ.get("APP_ENV", "dev")


def load_flags(path: Path) -> dict[str, bool]:
    flags = {}
    for line in path.read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            name, _, value = line.partition("=")
            flags[name.strip()] = value.strip().lower() == "true"
    return flags


def announce(flags: dict[str, bool]) -> None:
    enabled = sorted(name for name, on in flags.items() if on)
    print("enabled: " + ", ".join(enabled))
```

**`test_flags.py`**

```python
from flags import announce, current_env, load_flags


def test_load_flags_from_a_temporary_file(tmp_path):
    file = tmp_path / "flags.txt"                       # tmp_path: a fresh empty folder per test
    file.write_text("# comment\nbeta = true\nlegacy = false\n")
    assert load_flags(file) == {"beta": True, "legacy": False}


def test_environment_variable_can_be_faked(monkeypatch):
    monkeypatch.setenv("APP_ENV", "test")               # undone automatically after the test
    assert current_env() == "test"


def test_default_environment(monkeypatch):
    monkeypatch.delenv("APP_ENV", raising=False)
    assert current_env() == "dev"


def test_printed_output_can_be_captured(capsys):
    announce({"beta": True, "legacy": False, "alpha": True})
    assert capsys.readouterr().out == "enabled: alpha, beta\n"
```

- `tmp_path`: a brand-new empty temporary folder for the test (no real files touched, no clean-up needed).
- `monkeypatch`: temporarily changes an environment variable, an attribute or a function, and **restores it automatically** after the test. This is how you fake the current time, a settings value, or a network call.
- `capsys` (and `caplog` for log records): capture what the code printed or logged, so you can assert on it.

All nine tests above ran green in the first transcript.

---

## 3. What makes a good test

- **One behaviour per test, named as a sentence**: `test_unknown_todo_is_404` tells you what broke without opening the file.
- **Arrange, Act, Assert**: prepare the data; do the one thing; check the result. Keep the three visibly separate.
- **Independent**: no test may depend on another having run first, nor leave data behind. Random order must work.
- **Fast**: a suite that takes minutes stops being run. Avoid real sleeps, real networks, real SAP systems.
- **Deterministic**: the same result every time. Control time, randomness and external systems (see 6.2).
- **Test behaviour, not implementation**: assert on what the API returns (status, JSON), not on private helper calls. Then you can refactor freely.
- **Test the unhappy paths**: invalid input, missing auth, wrong role, someone else's record, duplicates, boundaries (`limit=0`, `limit=100`, `limit=101`). Bugs live at the edges.

A useful classification (the "test pyramid"):

| Level | Tests... | Speed | How many |
|-------|----------|:-----:|:--------:|
| **Unit** | one function/class in isolation (`parse_sort`, password hashing, a Pydantic model) | very fast | many |
| **Integration** | several parts together: the API + database through HTTP | fast | a good number |
| **End-to-end** | the deployed system, real network, real dependencies | slow | few |

TaskDesk's 47 tests are mostly integration tests through the HTTP interface: that's where FastAPI apps give the best return, because one request exercises routing, validation, dependencies, services, the database, and error handling together.

---

## 4. Testing a FastAPI app

### 4.1 The `TestClient`

`fastapi.testclient.TestClient` calls your app **in memory**: no server, no port, no network. You use it like `requests`: `client.get(...)`, `client.post(..., json=...)`, and inspect `.status_code`, `.json()`, `.headers`. (You have used it throughout this phase.)

One rule from Lesson 105 and Lesson 111 bears repeating: use `with TestClient(app) as client:` when your app has a **lifespan** (creating tables, starting a worker); without `with`, start-up never runs.

Here is a complete miniature project to practise on: a to-do API with a repository kept on `app.state`, and an SAP-style client that must never be called for real in tests.

**`todo_app.py`**

```python
from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request
from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    title: Annotated[str, Field(min_length=1, max_length=100)]


class Repo:
    """In-memory store; a fresh one is created every time the app starts."""

    def __init__(self) -> None:
        self.items: dict[int, dict] = {}

    def add(self, title: str) -> dict:
        item = {"id": len(self.items) + 1, "title": title, "done": False}
        self.items[item["id"]] = item
        return item


class SapClient:
    """The real one would call an SAP system, which tests must never do."""

    def material_stock(self, material: str) -> int:
        raise RuntimeError("the real SAP system is not reachable from tests")


def get_repo(request: Request) -> Repo:
    return request.app.state.repo


def get_sap() -> SapClient:
    return SapClient()


def create_app() -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.repo = Repo()
        yield

    app = FastAPI(lifespan=lifespan)

    @app.post("/todos", status_code=201)
    def create(data: TodoCreate, repo: Annotated[Repo, Depends(get_repo)]):
        return repo.add(data.title)

    @app.get("/todos/{todo_id}")
    def read(todo_id: int, repo: Annotated[Repo, Depends(get_repo)]):
        if todo_id not in repo.items:
            raise HTTPException(404, "Todo not found")
        return repo.items[todo_id]

    @app.get("/stock/{material}")
    def stock(material: str, sap: Annotated[SapClient, Depends(get_sap)]):
        return {"material": material, "stock": sap.material_stock(material)}

    return app
```

`create_app()` is an **app factory**: a function that builds a fresh `FastAPI` object. This is the single most useful structure for testing, because each test can have its *own* app with its *own* empty `Repo`. Lesson 116 returns to the factory.

### 4.2 `conftest.py`: the shared fixtures

**`conftest.py`**

```python
from collections.abc import Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from todo_app import create_app, get_sap


class FakeSap:
    def material_stock(self, material: str) -> int:
        return {"M-100": 42}.get(material, 0)


@pytest.fixture
def app() -> FastAPI:
    return create_app()                        # a brand-new app, and so a brand-new Repo, per test


@pytest.fixture
def client(app: FastAPI) -> Iterator[TestClient]:
    with TestClient(app) as c:                 # `with` runs the lifespan
        yield c


@pytest.fixture
def fake_sap(app: FastAPI) -> Iterator[None]:
    app.dependency_overrides[get_sap] = lambda: FakeSap()
    yield
    app.dependency_overrides.clear()           # always undo
```

- `app` builds a new application per test → a new empty `Repo` per test → **test isolation**.
- `client` wraps it in `with TestClient(app)` (so the lifespan runs) and yields.
- `fake_sap` swaps the real `get_sap` dependency for a fake (Lesson 108's `dependency_overrides`) and **clears the override afterwards**, whatever happens.

### 4.3 The tests

**`test_todo_api.py`**

```python
import pytest
from fastapi.testclient import TestClient


def test_create_returns_201_and_the_new_todo(client: TestClient):
    response = client.post("/todos", json={"title": "Write tests"})
    assert response.status_code == 201
    assert response.json() == {"id": 1, "title": "Write tests", "done": False}


def test_read_back_what_was_created(client: TestClient):
    created = client.post("/todos", json={"title": "Read me"}).json()
    assert client.get(f"/todos/{created['id']}").json() == created


def test_unknown_todo_is_404(client: TestClient):
    response = client.get("/todos/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}


@pytest.mark.parametrize(
    ("payload", "where"),
    [
        ({}, "title"),
        ({"title": ""}, "title"),
        ({"title": "x" * 101}, "title"),
    ],
)
def test_invalid_titles_are_422(client: TestClient, payload, where):
    response = client.post("/todos", json=payload)
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["body", where]


def test_each_test_starts_with_an_empty_store_first(client: TestClient):
    assert client.post("/todos", json={"title": "one"}).json()["id"] == 1


def test_each_test_starts_with_an_empty_store_second(client: TestClient):
    # If state leaked from the test above, this id would be 2.
    assert client.post("/todos", json={"title": "one"}).json()["id"] == 1


def test_stock_uses_the_fake_sap(client: TestClient, fake_sap):
    assert client.get("/stock/M-100").json() == {"material": "M-100", "stock": 42}
    assert client.get("/stock/UNKNOWN").json()["stock"] == 0


def test_without_the_fake_the_real_client_would_be_called(client: TestClient):
    with pytest.raises(RuntimeError, match="not reachable from tests"):
        client.get("/stock/M-100")
```

Points to notice:

- Each test reads like a sentence about behaviour, using only HTTP (`client.post`, `client.get`).
- The **two `each_test_starts_with_an_empty_store` tests** prove isolation: both create "the first todo" and both expect id `1`. If state leaked between tests, the second would see `2`. (Run in any order.)
- The parametrized validation test checks the **location** of the error (`["body", "title"]`) as well as the status: a precise assertion that fails if the wrong field is blamed.
- `test_stock_uses_the_fake_sap` asks for `fake_sap`, so the override is active; the last test deliberately does **not**, and proves that the real client would have been invoked (it raises). That's a safety net: if someone forgets the fake in a future test, it fails loudly instead of silently calling SAP.

### 4.4 Async tests

Some things you can only test in `async` code (an async service, a queue worker). With `pytest-asyncio` and `asyncio_mode = auto` in `pytest.ini`, you simply write `async def test_...` and use an async HTTP client:

**`test_async_api.py`**

```python
import httpx2 as httpx
from fastapi import FastAPI


async def test_create_and_read_with_an_async_client(app: FastAPI):
    async with app.router.lifespan_context(app):                  # ASGITransport does NOT run the lifespan itself
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
            created = await ac.post("/todos", json={"title": "async"})
            assert created.status_code == 201
            fetched = await ac.get(f"/todos/{created.json()['id']}")
            assert fetched.json()["title"] == "async"
```

**`pytest.ini`**

```text
[pytest]
asyncio_mode = auto
filterwarnings = error
```

Two details here:

1. `httpx2.AsyncClient(transport=httpx2.ASGITransport(app=app))` calls the app directly, in the same event loop as the test, just like `TestClient` does synchronously.
2. **`ASGITransport` does not run the lifespan.** That's why the test wraps everything in `async with app.router.lifespan_context(app):` (otherwise `app.state.repo` would not exist and you'd get an `AttributeError`). With `TestClient` the `with` takes care of it.

`filterwarnings = error` in `pytest.ini` turns every warning into a test failure. It feels strict, but it is how you catch deprecated usage *when you introduce it* instead of on the day a library upgrade removes it (TaskDesk uses it).

When do you actually need `async def` tests? Rarely, if you test through HTTP with the synchronous `TestClient`; it handles async endpoints fine. Reach for async tests when you test an `async` function **directly**, or need to interleave several concurrent requests.

### 4.5 Run them

```text
============================= test session starts ==============================
collecting ... collected 11 items

test_async_api.py::test_create_and_read_with_an_async_client PASSED      [  9%]
test_todo_api.py::test_create_returns_201_and_the_new_todo PASSED        [ 18%]
test_todo_api.py::test_read_back_what_was_created PASSED                 [ 27%]
test_todo_api.py::test_unknown_todo_is_404 PASSED                        [ 36%]
test_todo_api.py::test_invalid_titles_are_422[payload0-title] PASSED     [ 45%]
test_todo_api.py::test_invalid_titles_are_422[payload1-title] PASSED     [ 54%]
test_todo_api.py::test_invalid_titles_are_422[payload2-title] PASSED     [ 63%]
test_todo_api.py::test_each_test_starts_with_an_empty_store_first PASSED [ 72%]
test_todo_api.py::test_each_test_starts_with_an_empty_store_second PASSED [ 81%]
test_todo_api.py::test_stock_uses_the_fake_sap PASSED                    [ 90%]
test_todo_api.py::test_without_the_fake_the_real_client_would_be_called PASSED [100%]

============================== 11 passed in 0.16s ==============================
```

Eleven tests, including the parametrized ones, one async test, and the isolation pair.

---

## 5. Testing authentication and permissions

Protected endpoints need a logged-in user. Don't repeat the login steps in every test; build them into fixtures. This is how TaskDesk's `tests/conftest.py` does it (shown in Lesson 116's tour):

```python
PASSWORD = "correct-horse-battery"

def register(client, email, name="Test User"):
    response = client.post("/api/v1/auth/register", json={"email": email, "full_name": name, "password": PASSWORD})
    assert response.status_code == 201, response.text      # fail loudly if the set-up itself breaks
    return response.json()

def login(client, email):
    response = client.post("/api/v1/auth/token", data={"username": email, "password": PASSWORD})
    return {"Authorization": f"Bearer {response.json()['access_token']}"}

@pytest.fixture
def alice(client):                    # a ready-to-use header dict for a logged-in user
    register(client, "alice@example.com", "Alice")
    return login(client, "alice@example.com")

@pytest.fixture
def bob(client):
    register(client, "bob@example.com", "Bob")
    return login(client, "bob@example.com")
```

A test then states only what it is about:

```python
def test_cannot_touch_other_users_tasks(client, alice, bob, project):
    task = make_task(client, alice, project["id"])           # Alice's data
    response = client.get(f"/api/v1/tasks/{task['id']}", headers=bob)
    assert response.status_code == 404                        # Bob must not even see it exists
```

The permission tests worth always writing for every protected resource: *no token* → 401; *bad/expired token* → 401; *wrong role* → 403; *someone else's record* → 404; *the owner* → 200. TaskDesk's `test_auth.py` crafts an expired token directly with `jwt.encode({"sub": "1", "exp": 1}, secret)` instead of waiting 30 minutes: **make time irrelevant by constructing the situation**, don't wait for it.

---

## 6. Isolation, fakes and speed

### 6.1 A fresh world per test

TaskDesk's database is SQLite **in memory** (`sqlite+aiosqlite:///:memory:`), created inside the app's lifespan. A new app per test therefore means a new empty database per test: no clean-up code, no leftover rows, tests can run in any order, and the whole suite takes a few seconds. (An in-memory SQLite database lives inside one connection, which is why `create_engine` uses `StaticPool` for it: every session must share that one connection.)

Testing against SQLite while production runs PostgreSQL is a trade-off: it's fast and simple, but SQL dialects differ. Many teams run the same tests against a throw-away PostgreSQL in a container (CI) for the final word.

### 6.2 Fake the outside world

Anything slow, costly, flaky, or not yours should be replaced in tests:

| External thing | In production | In tests |
|----------------|---------------|----------|
| SAP RFC / OData | the real client | a fake object with canned answers, or a slow fake to test the timeout |
| e-mail | SMTP provider | `Notifier` that appends to a list (`Notifier.sent`) |
| payment, LLM APIs | real HTTP calls | a fake client; never real money, never real tokens |
| the clock | `datetime.now()` | craft values (expired token) or `monkeypatch` |

You have seen two replacement techniques: `app.dependency_overrides[get_sap] = ...` and, in TaskDesk's timeout test, simply assigning a slower fake to `app.state.rfc_client`:

```python
def test_sap_ping_times_out_with_504(client, app, alice):
    app.state.rfc_client = RfcClient(latency_seconds=1.0)     # slower than the 0.5 s timeout setting
    response = client.get("/api/v1/integrations/sap/ping", headers=alice)
    assert response.status_code == 504
```

The test controls the "SAP system" completely, so the timeout path, which is nearly impossible to trigger against a real system on demand, is tested in half a second.

### 6.3 Background work

`TestClient` waits for `BackgroundTasks` to finish before returning, so a test can assert on the notification immediately after the `POST`. Job queues work on their own, so those tests **poll** with a deadline, like a real client (TaskDesk's `wait_for_job` helper). Never use a fixed `time.sleep(2)`: it is slow when it should be fast and flaky when the machine is busy.

### 6.4 Testing the 500 path

To check that unexpected failures don't leak internals, add a route that raises, and use a client that behaves like a real one (Lesson 110):

```python
def test_unexpected_errors_become_500_without_leaking_details(settings):
    app = create_app(settings)

    @app.get("/boom")
    async def boom():
        raise RuntimeError("secret internal detail")

    with TestClient(app, raise_server_exceptions=False) as c:
        response = c.get("/boom")
    assert response.status_code == 500
    assert "secret" not in response.text
```

---

## 7. How much is tested? Coverage

**Code coverage** measures which lines of your code ran during the tests. It cannot tell you the tests are *good*, but a line that **never ran** is certainly untested, so it shows you where to look.

```text
python -m pytest --cov=app --cov-report=term-missing
```

(`pytest-cov` came with `requirements-dev.txt`.)

Run on TaskDesk, the first result was a surprise. Here are the rows for the routers and services:

```text
app/routers/auth.py              16      2    88%
app/routers/projects.py          43     12    72%
app/services/tasks.py            60     20    67%
app/services/users.py            24      9    62%
TOTAL                           725     79    89%
```

89 % overall, and the login handler (`routers/auth.py`) showing two uncovered lines even though the login tests obviously exercise it. What's going on? The database layer runs through **greenlets** (SQLAlchemy's async machinery) and the app in worker threads, and coverage's default tracer loses track of code that runs that way. One small configuration file fixes it:

**`.coveragerc`**

```text
[run]
source = app
concurrency = greenlet,thread
```

Run again:

```text
Name                          Stmts   Miss  Cover   Missing
-----------------------------------------------------------
app/deps.py                      41      2    95%   48, 61
app/routers/auth.py              16      0   100%
app/routers/projects.py          43      0   100%
app/routers/tasks.py             21      2    90%   30-31
app/routers/users.py             11      1    91%   17
app/services/tasks.py            60      3    95%   64, 80-81
app/services/users.py            24      1    96%   36
-----------------------------------------------------------
TOTAL                           725     27    96%
```

Now the picture is honest: 96 % overall, and the lines left uncovered are *real* gaps. Read the `Missing` column against the code and you can name what no test checks:

| Missing | What it is |
|---------|-----------|
| `deps.py` 48 | rejecting a **disabled** user who still holds a valid token |
| `deps.py` 61, `routers/users.py` 17, `services/users.py` 36 | an **admin** successfully passing the role check and listing all users (the `403` for a member *is* tested; the allowed path is not) |
| `routers/tasks.py` 30-31, `services/tasks.py` 80-81 | **deleting a task** as its owner (only the "someone else's task" case is tested) |
| `services/tasks.py` 64 | patching a task with a valid new assignee |

Those are exactly the capstone challenges at the end of this phase: you will write the missing tests.

> **Use coverage as a flashlight, not a score.** 100 % coverage with weak assertions proves little; 85 % coverage focused on the risky parts (money, permissions, data loss) is far better. Chasing the last percent produces tests that exist only to touch lines. Notice also that coverage said *nothing* wrong about the first run: tools can mislead, so keep asking whether the numbers match what you know.

---

## 8. The TaskDesk test-suite at a glance

| File | Tests | What it protects |
|------|:-----:|------------------|
| `tests/conftest.py` | (fixtures) | settings, fresh `app`, `client` (with lifespan), `alice`, `bob`, `project`, `register`/`login` helpers |
| `tests/test_auth.py` | 11 | registration normalisation, duplicate e-mail → 409, weak password → 422, login, identical bad-credential errors, missing/garbage/expired/foreign-key tokens |
| `tests/test_projects_and_tasks.py` | 21 | CRUD, ownership (`404`), defaults, validation boundaries, complete/reopen, `PATCH` null rules, filter/sort/pagination, bad list parameters, cascade delete |
| `tests/test_background_and_jobs.py` | 4 | notification after the response, no notification without assignee, the export-job lifecycle, job privacy |
| `tests/test_integrations_and_errors.py` | 4 | SAP ping off the loop, `504` on timeout, `500` without leaks, production refuses the default secret |
| `tests/test_health_and_middleware.py` | 5 | `/health`, `/ready`, request-id and timing headers, id reuse, 404 envelope |
| `tests/test_migrations.py` | 2 | `alembic upgrade head` / `downgrade base` on a scratch database; **the migrations match the models** (fails when someone edits `models.py` without writing a migration) |

`pytest.ini` in TaskDesk:

```text
[pytest]
asyncio_mode = auto
testpaths = tests
filterwarnings = error
```

---

## ✅ Takeaways

- A test is a function that **asserts**. pytest discovers `test_*.py` / `test_*` automatically; run with `python -m pytest` (`-q`, `-v`, `-k`, `-x`, `--lf`, `-s`).
- Plain `assert` gives self-explaining failures; `pytest.raises` tests the error path; `@pytest.mark.parametrize` runs one test over many inputs.
- **Fixtures** provide set-up and tear-down (`yield`), are requested by parameter name, and live in `conftest.py`. Default to `function` scope for isolation. Built-ins: `tmp_path`, `monkeypatch`, `capsys`/`caplog`.
- Good tests are small, independent, fast, deterministic, named as sentences, and focus on **behaviour**; test unhappy paths and boundaries.
- FastAPI: `with TestClient(app) as client` (runs the lifespan); build the app with a **factory** so each test gets a fresh app and in-memory database.
- **Fake the outside world** (SAP, e-mail, payments): `app.dependency_overrides` (clear it after) or replace objects on `app.state`. Make time irrelevant by constructing expired tokens instead of waiting.
- Async tests: `pytest-asyncio` (`asyncio_mode = auto`) + `httpx2.AsyncClient(transport=ASGITransport(app))`; `ASGITransport` does not run the lifespan.
- Poll with a deadline for background jobs; never rely on fixed sleeps. Use `raise_server_exceptions=False` to test the `500` path.
- **Coverage** points at untested code: configure `concurrency = greenlet,thread` for async SQLAlchemy apps, and treat the number as a flashlight, not a goal.

---

## 🎯 Checkpoint 115

**Q1**

```python
# Q1
import pathlib, subprocess, sys, tempfile, textwrap

TESTS = textwrap.dedent("""
    import pytest

    @pytest.fixture(scope="module")
    def shared():
        return []

    def test_one(shared):
        shared.append(1)
        assert shared == [1]

    def test_two(shared):
        assert shared == [1]
""")

def run_pytest(*extra):
    with tempfile.TemporaryDirectory() as folder:
        file = pathlib.Path(folder, "test_demo.py")
        file.write_text(TESTS)
        done = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "--no-header", "-p", "no:cacheprovider", str(file), *extra],
            capture_output=True, text=True,
        )
    return done.stdout.strip().splitlines()[-1].split(" in ")[0]

print("whole file :", run_pytest())
print("only test_two:", run_pytest("-k", "test_two"))
```

**Q2**

```python
# Q2
import pathlib, subprocess, sys, tempfile, textwrap

TESTS = textwrap.dedent("""
    import pytest

    @pytest.mark.parametrize(("text", "expected"), [("5", 5), (" 7 ", 7), ("x", 1)])
    def test_parse(text, expected):
        assert int(text) == expected

    def test_bad_input_raises():
        with pytest.raises(ValueError, match="invalid literal"):
            int("abc")
""")

with tempfile.TemporaryDirectory() as folder:
    file = pathlib.Path(folder, "test_demo.py")
    file.write_text(TESTS)
    done = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--no-header", "-p", "no:cacheprovider", str(file)],
        capture_output=True, text=True,
    )
print(done.stdout.strip().splitlines()[-1].split(" in ")[0])
```

**Q3**

```python
# Q3
from fastapi import FastAPI
from fastapi.testclient import TestClient

def make_app():
    app = FastAPI()
    app.state.count = 0

    @app.post("/hit")
    def hit():
        app.state.count += 1
        return app.state.count
    return app

a, b = make_app(), make_app()
ca, cb = TestClient(a), TestClient(b)
print(ca.post("/hit").json(), ca.post("/hit").json(), cb.post("/hit").json())
```

**Q4**

```python
# Q4
from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

def real_clock() -> str:
    return "now"

app = FastAPI()

@app.get("/time")
def get_time(t: str = Depends(real_clock)):
    return t

c = TestClient(app)
print(c.get("/time").json())
app.dependency_overrides[real_clock] = lambda: "frozen"
print(c.get("/time").json())
app.dependency_overrides.clear()
print(c.get("/time").json())
```

**Q5 — explain in words:** Two tests only pass when run in a certain order. What is the most likely cause, and how do you fix it structurally (not by ordering them)?

**Q6 — explain in words:** Why use `with TestClient(app) as client:` rather than `TestClient(app)` for TaskDesk? Name something that would break otherwise.

**Q7 — explain in words:** Your coverage report says 95 %. A colleague says "so we are 95 % safe." What is wrong with that claim, and how would you use the report instead?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
whole file : 2 passed
only test_two: 1 failed, 1 deselected
```

Run together, `test_two` passes only because `test_one` ran first and left `1` in the module-scoped list. Run alone, it fails. That is hidden coupling through shared state: the fix is a narrower scope (the default `function` scope gives each test its own list) or building the data inside the test.

**Q2**

```text
1 failed, 3 passed
```

`parametrize` creates three separate tests (the last, `("x", 1)`, fails because `int("x")` raises), plus the `pytest.raises` test, which passes because the expected exception occurs. The summary counts every case individually.

**Q3**

```text
1 2 1
```

Each factory call builds an independent app with its own `app.state`, so the second app starts again at 1. This is exactly why a factory gives per-test isolation.

**Q4**

```text
now
frozen
now
```

The override replaces the dependency while it's registered; clearing it restores the original. A fixture should always clear it in its teardown.

**Q5**

The tests share **state**: an earlier test leaves data behind (a row in a shared database, a module-level list, an environment variable, a file) that a later test relies on or trips over. Structural fix: give every test a fresh world (new app/in-memory database via a factory fixture, `tmp_path`, `monkeypatch` for environment changes), build each test's own data in the test or its fixtures, and never rely on another test having run. Then tests pass in any order (and can be run in random or parallel order).

**Q6**

`with` triggers the app's **lifespan**: TaskDesk creates its database tables, the job worker, the notifier and the SAP client on `app.state` there. Without `with`, none of that exists, so most requests would fail (no tables, no `app.state.session_factory`, no job worker).

**Q7**

Coverage only says which lines **ran**, not whether anything was **checked**; a test that calls a function and asserts nothing "covers" it. 95 % also says nothing about whether the missing 5 % is the risky part (permissions, money), nor about logic paths and inputs not exercised. Use the report as a **flashlight**: read the `Missing` lines, ask what behaviour each represents, and write tests for the important ones, as with TaskDesk's disabled-user and admin-role gaps.

</details>

**Next: Lesson 116 — Production project structure. Layers and folders, the app factory, a real database with async SQLAlchemy and migrations, Docker, and running on a server.**

---

# Lesson 116 — Production Project Structure

You can now write endpoints, models, dependencies, auth and tests. This last lesson of the phase is about the step that separates a **working demo** from a **product someone can run, change and trust**:

1. **Structure**: where does each piece of code live, and who may call whom?
2. **A real database**: async SQLAlchemy 2.x, done correctly.
3. **Migrations**: changing the database schema without losing data.
4. **Running it**: configuration, an ASGI server, processes, a proxy.
5. **Packaging**: Docker, a compose file, CI.

> **Analogy: a restaurant kitchen.** A shed with a camping stove can feed four friends. A restaurant that feeds four hundred people a night has **stations**: a reception that takes orders (the routers), a kitchen that knows the recipes (the services), a pantry with the ingredients (the database), strict rules about who walks where, and a delivery process for new equipment (migrations, deployments). Nothing in a restaurant is more complicated than home cooking, but everything has a *place* and a *rule*. That is all "architecture" means here.

---

## 1. Layers: who is allowed to know what

TaskDesk is organised in **layers**. Each layer has one job, and calls flow in **one direction only**:

```text
   HTTP request
        │
        ▼
┌──────────────────┐   knows HTTP: paths, status codes, headers, Depends(...)
│  routers/        │   does NOT contain business rules or SQL
└────────┬─────────┘
         │ calls
         ▼
┌──────────────────┐   knows the business: "a member may only see their own projects",
│  services/       │   "completing a task sets completed_at". Talks to the database.
└────────┬─────────┘   does NOT know about HTTP / FastAPI (raises domain errors instead)
         │ uses
         ▼
┌──────────────────┐   models.py: the tables.   database.py: engine + sessions.
│  models / db     │   know nothing about HTTP or services
└──────────────────┘

 Alongside:  schemas.py (Pydantic shapes at the edges) · deps.py (wiring) · errors.py · security.py · config.py · middleware.py
```

Why bother? Three payoffs you will feel within a month:

- **Testability.** A service function can be tested without HTTP, and a router can be tested with a fake service.
- **Changeability.** Replace SQLite with PostgreSQL → only the database layer changes. Add a command-line import tool → it calls the same services as the API.
- **Readability.** A new teammate asks "where is the rule for completing a task?" and the answer is one obvious place.

### 1.1 A request, layer by layer

Follow `POST /api/v1/projects/{id}/tasks` (create a task) through TaskDesk. First the **router**: it is only about HTTP.

```python
# app/routers/projects.py (excerpt)
@router.post("/{project_id}/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    project_id: int,
    data: TaskCreate,
    user: CurrentUser,
    session: SessionDep,
    notifier: NotifierDep,
    background: BackgroundTasks,
):
    project = await project_service.get_project(session, user, project_id)
    task, assignee = await task_service.create_task(session, project, data)
    if assignee is not None:
        # Runs AFTER the response has been sent, so the client does not wait for e-mail.
        background.add_task(
            notifier.send,
            to=assignee.email,
            subject=f"New task: {task.title}",
            body=f"{user.full_name} assigned you a task in '{project.name}'.",
        )
    return task
```

It declares what it needs (validated body, current user, a session...), calls two services, schedules the notification and returns. No SQL, no rules. Next the **service**: the business, no HTTP.

```python
# app/services/tasks.py (excerpt)
async def create_task(session: AsyncSession, project: Project, data: TaskCreate) -> tuple[Task, User | None]:
    assignee = await _ensure_assignee_exists(session, data.assignee_id)
    task = Task(project_id=project.id, **data.model_dump())
    session.add(task)
    await session.commit()
    return task, assignee
```

and the helper it uses:

```python
# app/services/tasks.py (excerpt)
async def _ensure_assignee_exists(session: AsyncSession, assignee_id: int | None) -> User | None:
    if assignee_id is None:
        return None
    user = await session.get(User, assignee_id)
    if user is None:
        raise NotFoundError(f"Assignee {assignee_id} not found")
    return user
```

The service raises `NotFoundError`, a plain Python exception; the global handler from Lesson 110 turns it into a `404` envelope. The service never imports `fastapi`. That last sentence is a rule you can **enforce with a test**, so it doesn't rot over time:

```python
import ast
import pathlib

import app.services

folder = pathlib.Path(app.services.__file__).parent
forbidden = {"fastapi", "starlette"}
checked = []

for file in sorted(folder.glob("*.py")):
    tree = ast.parse(file.read_text())
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    assert not (imported & forbidden), f"{file.name} imports the web framework: {imported & forbidden}"
    checked.append(file.name)

print("services checked:", checked)
print("none of them imports fastapi or starlette")
```

```text
services checked: ['__init__.py', 'projects.py', 'tasks.py', 'users.py']
none of them imports fastapi or starlette
```

This is an *architecture test*: a few lines that fail the build when somebody lets HTTP leak into the business layer. (Capstone challenge: add it to TaskDesk's `tests/`.)

> **An honest imperfection.** TaskDesk's `app/errors.py` holds both the domain exceptions (needed by services) *and* the FastAPI handler installation (needs `fastapi`). In a larger project you would split it into `exceptions.py` (no framework imports) and `error_handlers.py`. Real architecture is a series of such small compromises; the skill is knowing where you made one.

### 1.2 Where does this code go? A cheat-sheet

| The code... | Lives in |
|-------------|----------|
| declares a URL, a status code, `Depends(...)`, response model | `routers/` |
| decides what is allowed / how state changes / talks to the DB | `services/` |
| describes a table or relationship | `models.py` |
| describes the JSON shape of a request or response | `schemas.py` |
| "who is the current user?", "give me a session" | `deps.py` |
| reads settings from the environment | `config.py` |
| applies to every request (ids, timing, CORS) | `middleware.py` |
| calls an external system (SAP, e-mail) | its own small module (`sap.py`, `notifier.py`), injected through a dependency |
| password hashing, tokens | `security.py` |

### 1.3 By layer or by feature?

TaskDesk groups by **layer** (all routers together, all services together). Larger systems often group by **feature** (domain) instead:

```text
by layer (TaskDesk)                  by feature (bigger teams)
app/routers/tasks.py                 app/tasks/router.py
app/services/tasks.py                app/tasks/service.py
app/schemas.py                       app/tasks/schemas.py
app/models.py                        app/tasks/models.py
                                     app/projects/…   app/users/…
```

By layer is easiest to learn and fine up to roughly a dozen resources. By feature keeps everything about "tasks" in one folder, which scales better for teams. Both follow the same dependency direction. Pick one, write it down, be consistent.

Rules that apply to both:

- **No circular imports.** If `a.py` imports `b.py` and `b.py` imports `a.py`, your layering is wrong; move the shared piece down a layer.
- **Absolute imports** (`from app.services import tasks`), not long chains of `..`.
- **No giant `utils.py`.** A grab-bag file grows forever; name modules after what they do (`security.py`, `notifier.py`).

---

## 2. The application factory

You met `create_app()` in Lessons 105 and 115. Here is why it is the backbone of the structure:

```text
create_app(settings)  →  builds a new FastAPI object:
                          1. lifespan (engine, tables, worker, shared objects on app.state)
                          2. middleware (request context, CORS)
                          3. error handlers
                          4. routers under /api/v1
```

Because it takes the settings as an argument, tests, scripts and the production server can each create an app with **different configuration**. Try the real TaskDesk factory:

```python
from app.config import Settings
from app.main import create_app

dev = create_app(Settings(app_name="TaskDesk (dev)", environment="dev", database_url="sqlite+aiosqlite:///:memory:"))
test = create_app(Settings(app_name="TaskDesk (test)", environment="test", database_url="sqlite+aiosqlite:///:memory:"))

print(dev.title, "|", test.title, "|", dev is test)
paths = sorted(dev.openapi()["paths"])
print(len(paths), "paths; a few:", paths[:4])

try:
    create_app(Settings(environment="prod"))          # no secret supplied
except ValueError as exc:
    print("prod without a secret key ->", exc.errors()[0]["msg"])
```

```text
TaskDesk (dev) | TaskDesk (test) | False
14 paths; a few: ['/api/v1/auth/register', '/api/v1/auth/token', '/api/v1/integrations/sap/ping', '/api/v1/jobs/{job_id}']
prod without a secret key -> Value error, TASKDESK_SECRET_KEY must be set in production
```

Two independent apps from one codebase, and a production app that **refuses to be created** with the insecure default secret (Lesson 104's validator). At the bottom of `main.py` sits one line, `app = create_app()`, so that `uvicorn app.main:app` and `fastapi run` have a ready-made object to import.

---

## 3. A real database: async SQLAlchemy 2.x

TaskDesk stores data with **SQLAlchemy**, the standard Python database toolkit, in its async form. Three objects to keep apart:

| Object | Role | Lifetime |
|--------|------|----------|
| **Engine** | the connection pool; knows the database URL | one per process, created at start-up |
| **Session factory** | makes sessions | one per process |
| **Session** | a unit of work: tracks objects, runs queries, commits | **one per request** (Lesson 108) |

The URL decides the database and the driver:

| Database | URL | Driver package |
|----------|-----|----------------|
| SQLite (dev, tests) | `sqlite+aiosqlite:///./taskdesk.db` or `:memory:` | `aiosqlite` |
| PostgreSQL (production) | `postgresql+asyncpg://user:password@host:5432/dbname` | `asyncpg` |

Only the URL changes between them: TaskDesk reads it from `TASKDESK_DATABASE_URL`. (If a password contains characters like `@` or `/`, it must be URL-encoded in the URL.)

> **For SAP developers.** SAP HANA's Python driver (`hdbcli`) is a blocking driver, so there is no true async path to HANA through SQLAlchemy. Treat it like `pyrfc` (Lesson 111): call it from plain `def` endpoints or through `asyncio.to_thread`, and keep it behind a service function. Check the current dialect documentation for the options available.

### 3.1 Tables as classes, and a session

The models in `app/models.py` use the modern typed style (`Mapped[...]`, `mapped_column`). Here is the real thing at work: create the tables, insert a project with two tasks through the relationship, and query with filters.

```python
import asyncio
from sqlalchemy import func, select

from app.database import Base, create_engine, create_session_factory
from app.models import Project, Task, TaskStatus, User


async def main() -> None:
    engine = create_engine("sqlite+aiosqlite:///:memory:")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    Session = create_session_factory(engine)

    async with Session() as session:
        owner = User(email="ada@example.com", full_name="Ada", hashed_password="not-a-real-hash")
        project = Project(name="Website", owner=owner, tasks=[Task(title="Design", priority=2), Task(title="Build", priority=5)])
        session.add(project)                     # cascades: the owner and both tasks are saved too
        await session.commit()
        print("project id:", project.id, "| task ids:", [t.id for t in project.tasks])

    async with Session() as session:
        urgent = (await session.scalars(select(Task).where(Task.priority >= 4).order_by(Task.priority.desc()))).all()
        print("urgent:", [(t.title, t.status.value) for t in urgent])
        total = await session.scalar(select(func.count()).select_from(Task))
        print("tasks in total:", total)
        print("one by primary key:", (await session.get(Task, 1)).title)

    await engine.dispose()


asyncio.run(main())
```

```text
project id: 1 | task ids: [1, 2]
urgent: [('Build', 'todo')]
tasks in total: 2
one by primary key: Design
```

Everything database-related is `await`ed: `commit()`, `scalars()`, `scalar()`, `get()`. Forgetting one gives a "coroutine was never awaited" warning or a confusing result.

### 3.2 ⚠️ The async trap: lazy loading, and the N+1 problem

In ordinary (sync) SQLAlchemy, touching `project.tasks` quietly runs a query behind the scenes (*lazy loading*). In async code that hidden query would need an `await`, which an attribute access can't do, so SQLAlchemy raises an error instead. Predict what happens, and what each fix costs in SQL statements:

```python
import asyncio
import warnings

from sqlalchemy import event, select
from sqlalchemy.orm import joinedload, selectinload

from app.database import Base, create_engine, create_session_factory
from app.models import Project, Task, User

warnings.simplefilter("ignore", RuntimeWarning)       # the failed lazy load leaves an un-awaited coroutine behind; hide that noise


async def main() -> None:
    engine = create_engine("sqlite+aiosqlite:///:memory:")
    statements: list[str] = []

    @event.listens_for(engine.sync_engine, "before_cursor_execute")
    def count_sql(conn, cursor, statement, parameters, context, executemany):
        statements.append(statement.split()[0])

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    Session = create_session_factory(engine)

    async with Session() as session:                  # seed: 3 projects, 2 tasks each
        owner = User(email="ada@example.com", full_name="Ada", hashed_password="x")
        session.add_all([
            Project(name=f"P{i}", owner=owner, tasks=[Task(title=f"P{i}-a"), Task(title=f"P{i}-b")]) for i in range(1, 4)
        ])
        await session.commit()

    # 1. touching a relationship that was not loaded
    async with Session() as session:
        project = await session.scalar(select(Project).order_by(Project.id))
        try:
            project.tasks
        except Exception as exc:
            print("1. lazy load ->", type(exc).__name__, "caused by", type(exc.orig).__name__)

    # 2. the "N+1" way: one query for the projects, then one more per project
    statements.clear()
    async with Session() as session:
        projects = (await session.scalars(select(Project))).all()
        for p in projects:
            tasks = (await session.scalars(select(Task).where(Task.project_id == p.id))).all()
    print("2. loop of queries       :", len(statements), "SQL statements for", len(projects), "projects")

    # 3. ask for the relationship up front: selectinload = one extra query for ALL projects
    statements.clear()
    async with Session() as session:
        projects = (await session.scalars(select(Project).options(selectinload(Project.tasks)))).all()
        names = {p.name: [t.title for t in p.tasks] for p in projects}
    print("3. selectinload          :", len(statements), "SQL statements ->", names["P1"])

    # 4. joinedload = a single JOIN query
    statements.clear()
    async with Session() as session:
        tasks = (await session.scalars(select(Task).options(joinedload(Task.project)))).all()
        owners = {t.title: t.project.name for t in tasks}
    print("4. joinedload            :", len(statements), "SQL statement  ->", owners["P2-b"])

    await engine.dispose()


asyncio.run(main())
```

```text
1. lazy load -> StatementError caused by MissingGreenlet
2. loop of queries       : 4 SQL statements for 3 projects
3. selectinload          : 2 SQL statements -> ['P1-a', 'P1-b']
4. joinedload            : 1 SQL statement  -> P2
```

Read the four lines:

1. The lazy load fails loudly (`MissingGreenlet`, wrapped in a `StatementError`). In async code you **must say in the query** which relationships you want.
2. The "natural" loop is the **N+1 problem**: 1 query for the list plus 1 per row. With 3 projects it is 4 statements; with 3,000 it is 3,001 round trips to the database, and your API crawls.
3. `selectinload` loads all the related rows in **one extra query** regardless of N.
4. `joinedload` fetches everything in a **single** JOIN, good for "many to one" (task → project).

The rule of thumb: **decide what a response needs, load exactly that in the query** (`selectinload` for collections, `joinedload` for a single parent), and check the statement count of busy endpoints. TaskDesk's list endpoint avoids the issue differently: it never touches relationships; it selects tasks directly with `WHERE project_id = :id`, a `COUNT(*)`, `ORDER BY ... LIMIT ... OFFSET`.

### 3.3 ⚠️ A second trap: `expire_on_commit`

By default a session marks every object as *expired* after `commit()`, so the next attribute access reloads it with a hidden query, which, again, is illegal in async code. Compare the default with the setting TaskDesk uses:

```python
import asyncio
import warnings

from sqlalchemy.ext.asyncio import async_sessionmaker

from app.database import Base, create_engine, create_session_factory
from app.models import User

warnings.simplefilter("ignore", RuntimeWarning)


async def main() -> None:
    engine = create_engine("sqlite+aiosqlite:///:memory:")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    factories = {
        "default (expire_on_commit=True) ": async_sessionmaker(engine),
        "TaskDesk (expire_on_commit=False)": create_session_factory(engine),
    }
    for index, (label, factory) in enumerate(factories.items()):
        async with factory() as session:
            user = User(email=f"user{index}@example.com", full_name="Test", hashed_password="x")
            session.add(user)
            await session.commit()
            try:
                print(label, "->", user.email)
            except Exception as exc:
                print(label, "->", type(exc.orig).__name__)
    await engine.dispose()


asyncio.run(main())
```

```text
default (expire_on_commit=True)  -> MissingGreenlet
TaskDesk (expire_on_commit=False) -> user1@example.com
```

With `expire_on_commit=False` the objects stay readable after the commit, which is exactly what a router needs when it returns `task` right after the service committed it. (The trade-off: the object's data could be slightly stale if someone else changed the row meanwhile. Inside one short request, that is normally fine.)

### 3.4 Transactions: commit, rollback, and domain errors

A session wraps a **transaction**: everything is saved together on `commit()`, or nothing is. When the database refuses something (a unique constraint), SQLAlchemy raises `IntegrityError`, the session must be **rolled back**, and the service should translate the low-level error into a domain error the API understands. TaskDesk's registration does exactly that:

```python
import asyncio

from app.database import Base, create_engine, create_session_factory
from app.errors import ConflictError
from app.schemas import UserCreate
from app.services.users import list_users, register_user


async def main() -> None:
    engine = create_engine("sqlite+aiosqlite:///:memory:")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    Session = create_session_factory(engine)

    data = UserCreate(email="Ada@Example.com", full_name="Ada Lovelace", password="correct-horse-battery")
    async with Session() as session:
        first = await register_user(session, data)
        print("registered:", first.email, "| password stored as:", first.hashed_password[:10] + "…")
        try:
            await register_user(session, data)
        except ConflictError as exc:
            print("second attempt ->", type(exc).__name__ + ":", exc.message)
        print("the session still works; users in the database:", len(await list_users(session)))

    await engine.dispose()


asyncio.run(main())
```

```text
registered: ada@example.com | password stored as: $argon2id$…
second attempt -> ConflictError: That e-mail is already registered
the session still works; users in the database: 1
```

The service caught `IntegrityError`, called `session.rollback()` (so the session is usable again), and raised `ConflictError`, which the global handler maps to `409`. This is the "services raise domain errors" rule from section 1 doing real work. Also note the **unique index on `email`** in the model: relying only on a check-then-insert in Python would let two simultaneous registrations both pass; the database constraint is the last line of defence.

---

## 4. Migrations with Alembic

`Base.metadata.create_all()` creates missing tables, and that is all it does. It **cannot change a table that already exists**. The moment you add a column to a model, `create_all` ignores it, and your production database (which has real data you can't throw away) no longer matches your code.

**Alembic** is the tool for that. A **migration** is a small versioned script that moves the schema from one state to the next (`upgrade`) and back (`downgrade`). Migrations form a chain, and the database remembers where it is in a table named `alembic_version`:

```text
   (empty) ──► e83dd7de4979 ──► d8e28d2a8490 ──► …
              create tables     add task estimate
                     ▲
        alembic_version table holds the id the database is currently at
```

> **Analogy: the changelog of a building.** You don't demolish the building to add a room; you follow numbered work orders. Anyone can read the orders and know exactly what state the building is in, and in which order the work was done.

### 4.1 The setup in TaskDesk

The project already contains `alembic.ini` and a `migrations/` folder (created with `alembic init -t async migrations`, the template for async engines). Two edits matter, both in `migrations/env.py`:

```python
# migrations/env.py (excerpt)
from app import models  # noqa: F401  (importing registers every table on Base.metadata)
from app.config import get_settings
from app.database import Base
from app.models import UTCDateTime

config = context.config
...
# URL priority: set programmatically (tests) > TASKDESK_DATABASE_URL / .env (the app's settings).
if not config.get_main_option("sqlalchemy.url"):
    config.set_main_option("sqlalchemy.url", get_settings().database_url)

target_metadata = Base.metadata
```

1. `target_metadata = Base.metadata` tells Alembic what the models *should* look like, so it can compare with the actual database and write the migration for you (`--autogenerate`).
2. The database URL is **not** in `alembic.ini`; it comes from the same settings the app uses, so dev, CI and production can never disagree.

A third addition keeps migrations independent of your application code. Autogenerate would write our custom column type as `app.models.UTCDateTime(...)`, making old migrations break whenever that class changes. A `render_item` hook spells it as a plain `sa.DateTime(timezone=True)` instead:

```python
# migrations/env.py (excerpt)
def render_item(type_: str, obj, autogen_context):
    if type_ == "type" and isinstance(obj, UTCDateTime):
        return "sa.DateTime(timezone=True)"
    return False
```

Also `render_as_batch=True`: SQLite can't `ALTER TABLE` freely, so Alembic's *batch mode* rebuilds the table behind the scenes. On PostgreSQL it is harmless.

### 4.2 The workflow, with real output

**1. Create the first migration** (Alembic compared the models with an empty database and wrote `create tables`). **2. Apply it:** the commands, in the Windows Command Prompt:

```text
set TASKDESK_DATABASE_URL=sqlite+aiosqlite:///./demo.db
alembic upgrade head
alembic current
```

Output from an actual run (on Linux, with `export` instead of `set`):

```text
$ alembic upgrade head
INFO  [alembic.runtime.migration] Context impl SQLiteImpl.
INFO  [alembic.runtime.migration] Will assume non-transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade  -> e83dd7de4979, create tables
$ alembic current
e83dd7de4979 (head)
```

**3. The model changes.** Say a task needs an estimate. Edit the model:

```python
# app/models.py: one new line in class Task
estimate_hours: Mapped[int | None] = mapped_column(default=None)
```

and ask Alembic to write the migration by comparing the model with the database:

```text
alembic revision --autogenerate -m "add task estimate"
```

```text
INFO  [alembic.autogenerate.compare.tables] Detected added column 'tasks.estimate_hours'
Generating migrations/versions/20261009_d8e28d2a8490_add_task_estimate.py ...  done
```

The generated file:

```python
# migrations/versions/20261009_d8e28d2a8490_add_task_estimate.py (the useful part)
def upgrade() -> None:
    with op.batch_alter_table('tasks', schema=None) as batch_op:
        batch_op.add_column(sa.Column('estimate_hours', sa.Integer(), nullable=True))


def downgrade() -> None:
    with op.batch_alter_table('tasks', schema=None) as batch_op:
        batch_op.drop_column('estimate_hours')
```

**4. Apply, inspect, roll back:**

```text
$ alembic upgrade head
INFO  [alembic.runtime.migration] Running upgrade e83dd7de4979 -> d8e28d2a8490, add task estimate
$ alembic history
e83dd7de4979 -> d8e28d2a8490 (head), add task estimate
<base> -> e83dd7de4979, create tables
$ alembic downgrade -1
INFO  [alembic.runtime.migration] Running downgrade d8e28d2a8490 -> e83dd7de4979, add task estimate
$ alembic current
e83dd7de4979
```

You can also ask for the SQL without running it (`alembic upgrade head --sql`), which is how teams hand a script to a database administrator for review.

### 4.3 Rules for safe migrations

1. **Autogenerate writes a draft. Read it.** It can't see renames (it sees "drop column + add column", which would *destroy data*), nor data conversions. Edit the file when needed.
2. **Never edit a migration that has already been applied elsewhere.** Add a new one. History is append-only.
3. **One head.** Two developers creating migrations from the same parent create a fork; merge it with `alembic merge`.
4. **Adding a `NOT NULL` column to a table that has rows** needs a default (`server_default=...`) or a three-step change (add nullable → fill → make required). A new nullable column (like above) is the easy case.
5. **Deploy order**: run `alembic upgrade head` *before* starting the new application version, once, not from every instance. (The compose file below has a one-off `migrate` service for exactly this.)
6. **Back up before migrating production**, and think about the downgrade: some changes (dropping a column) cannot be undone.
7. **Keep dev convenience out of production.** TaskDesk's lifespan calls `create_all` only when `environment != "prod"`; in production *only* Alembic changes the schema.

### 4.4 Test that migrations and models agree

The classic accident: a developer edits `models.py`, tests pass (they use `create_all`), and nobody writes the migration; production breaks on deploy. TaskDesk has a test that makes this impossible. It applies every migration to a scratch database and asks Alembic whether the result still differs from the models:

```python
# tests/test_migrations.py (excerpt)
def test_migrations_match_the_models(tmp_path):
    """If someone edits models.py but forgets `alembic revision --autogenerate`, this fails."""
    db_file = tmp_path / "drift.db"
    command.upgrade(alembic_config(db_file), "head")

    engine = create_engine(f"sqlite:///{db_file}")
    try:
        with engine.connect() as connection:
            context = MigrationContext.configure(connection, opts={"compare_type": True})
            assert compare_metadata(context, Base.metadata) == []
    finally:
        engine.dispose()
```

While writing this lesson I proved the test works by adding `estimate_hours` to the model *without* a migration: the test failed, listing `add_column ... estimate_hours` as the missing difference. A test you have never seen fail is a test you cannot fully trust, so make a habit of checking that your safety nets can actually catch something.

---

## 5. Configuration for real environments

You built the mechanism in Lesson 104. The production practices that go with it:

- **Everything environment-specific comes from environment variables**: URLs, secrets, origins. The same built image runs in dev, staging and production; only the environment differs (the "twelve-factor app" idea).
- **Never commit secrets.** `.env` is in `.gitignore`; a template `.env.example` (committed) lists the variables with dummy values. A new developer copies it:

```text
copy .env.example .env
```

- In production, secrets come from the platform's secret store (your cloud provider's secret manager, Kubernetes secrets, a CI/CD vault), injected as environment variables.
- **Fail fast.** TaskDesk's validator refuses `environment="prod"` with the default secret, so a misconfigured deploy fails at start-up, loudly, instead of running insecurely.
- **Logs go to standard output**, one line per event, with the request id (Lesson 109). The platform collects them. Don't write log files inside a container.
- **Docs in production?** Many teams hide the interactive docs on public production APIs. FastAPI lets you switch them off:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

public = FastAPI()
hidden = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

for label, app in (("default", public), ("docs switched off", hidden)):
    c = TestClient(app)
    print(label.ljust(18), [c.get(path).status_code for path in ("/docs", "/redoc", "/openapi.json")])
```

```text
default            [200, 200, 200]
docs switched off  [404, 404, 404]
```

---

## 6. Running the application for real

### 6.1 The ASGI server

During development you used `fastapi dev` (auto-reload, local only). For real use you run an **ASGI server** in production mode. The two common commands (both are Uvicorn underneath):

```text
fastapi run app/main.py --port 8000 --proxy-headers
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 2
```

`fastapi run` is `fastapi dev` without reload, listening on all addresses. A real start-up, verified:

```text
 ⚡️ Starting FastAPI in production mode
 🐍 Using import string: app.main:app
 🌐 Server started at http://0.0.0.0:8098
INFO:     Started server process [19306]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8098 (Press CTRL+C to quit)
```

(On **Windows**, `uvicorn`, including `--workers`, works, while the Linux process manager `gunicorn` does not run on Windows at all. For production most teams use Linux containers anyway; see section 7.)

### 6.2 Processes and workers: where in-memory state breaks

One Python process uses one CPU core for Python code. To use more cores you run **several worker processes** (`--workers N`, often about the number of cores). They are completely separate programs: **no shared memory.** That has a consequence for TaskDesk, which keeps its job queue in memory (Lesson 112). Real output from running the production app with two workers: submit an export job, then ask for its status six times:

```text
job 1 polls: 404 200 404 404 200 404
job 2 polls: 404 404 404 200 404 200
job 3 polls: 404 404 200 404 200 404
job 4 polls: 404 200 404 200 404 200
```

Whichever worker happened to receive the status request either knew the job (`200`) or did not (`404`). Anything held in a Python variable (job lists, caches, rate-limit counters, WebSocket rooms, "the current count") is **per worker**. The cure is the architecture of Lesson 112: state lives in a shared system (database, Redis), jobs run in a separate worker service. With a single worker TaskDesk is correct; with several it needs that change. Knowing *why* is the point of this transcript.

### 6.3 Behind a reverse proxy

You never expose Uvicorn directly to the internet. A **reverse proxy** (Nginx, Traefik, a cloud load balancer, SAP BTP's router) sits in front and handles:

- **HTTPS/TLS certificates**, HTTP→HTTPS redirects, HTTP/2,
- compression, request-size limits, rate limiting, static files,
- routing to several instances and health checks.

```text
 Internet ──HTTPS──► [ reverse proxy ] ──HTTP──► [ uvicorn  :8000 ]  (×N instances)
```

Because the proxy talks to your app, the app sees the *proxy's* address, not the user's. The proxy puts the real client in `X-Forwarded-For` and the original scheme in `X-Forwarded-Proto`. The `--proxy-headers` flag makes Uvicorn trust them **from addresses listed in `--forwarded-allow-ips`** (by default only localhost). Check it in the real log: a request from the local machine carrying `X-Forwarded-For: 203.0.113.9` is logged as coming from that address:

```text
INFO:     127.0.0.1:44988 - "GET /health HTTP/1.1" 200 OK
INFO:     203.0.113.9:0   - "GET /health HTTP/1.1" 200 OK        ← the second request had the header
```

Set `--forwarded-allow-ips` to your proxy's address(es) (never `*` on an exposed server): otherwise anyone can forge the header and pretend to be someone else, defeating logging and any IP-based rate limit.

### 6.4 Start-up, shutdown, health

- **Graceful shutdown**: when the platform stops a container it sends a termination signal; Uvicorn stops accepting requests, finishes the running ones, and runs your `lifespan` shutdown code (stopping the job worker, closing the engine). Keep that shutdown code short.
- **`/health` (liveness)**: "is the process alive?" A failing liveness check makes the platform restart the container. It must not depend on the database.
- **`/ready` (readiness)**: "can I serve traffic?" TaskDesk's runs `SELECT 1`. A failing readiness check takes the instance out of rotation without restarting it.

---

## 7. Docker: one recipe that runs anywhere

A **container image** packages your application, its dependencies and the Python version into one unit that runs identically on your laptop, in CI and in the cloud. You describe it in a `Dockerfile`:

```text
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /srv

# 1) dependencies first: this layer is rebuilt only when requirements.txt changes
COPY requirements.txt .
RUN pip install -r requirements.txt asyncpg

# 2) then the code (changes often, so it comes last)
COPY alembic.ini .
COPY migrations ./migrations
COPY app ./app

# never run as root inside the container
RUN useradd --create-home --uid 10001 appuser
USER appuser

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2)"

# `fastapi run` = production mode: no reload, listens on 0.0.0.0
CMD ["fastapi", "run", "app/main.py", "--port", "8000", "--proxy-headers"]
```

Reading it as a recipe:

- **`FROM python:3.13-slim`**: start from a small official Python image.
- **Dependencies before code.** Docker caches each step ("layer"). Because `requirements.txt` changes rarely and your code changes constantly, copying the requirements and installing first means a code change rebuilds only the last layers. (Reverse the order and every tiny edit reinstalls every package.)
- **`asyncpg`** is added here because production uses PostgreSQL.
- **A non-root user.** If the app is ever compromised, the attacker is not `root` in the container.
- **`HEALTHCHECK`** lets Docker mark the container unhealthy if `/health` stops answering.
- **`CMD`** starts the server in production mode.
- A `.dockerignore` keeps `.git`, `tests`, local databases and your `.env` out of the image.

Then a `docker-compose.yml` describes the whole stack: PostgreSQL, a **one-off migration job**, and the API.

```text
x-taskdesk-env: &taskdesk-env
  TASKDESK_ENVIRONMENT: prod
  TASKDESK_DATABASE_URL: postgresql+asyncpg://taskdesk:${DB_PASSWORD:?set DB_PASSWORD in .env}@db:5432/taskdesk
  TASKDESK_SECRET_KEY: ${SECRET_KEY:?set SECRET_KEY in .env}

services:
  db:
    image: postgres:17
    environment:
      POSTGRES_USER: taskdesk
      POSTGRES_PASSWORD: ${DB_PASSWORD:?set DB_PASSWORD in .env}
      POSTGRES_DB: taskdesk
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U taskdesk -d taskdesk"]
      interval: 5s
      timeout: 3s
      retries: 10

  migrate:                                   # runs once, applies migrations, exits
    build: .
    command: ["alembic", "upgrade", "head"]
    environment: *taskdesk-env
    depends_on:
      db:
        condition: service_healthy

  api:
    build: .
    ports:
      - "8000:8000"
    environment: *taskdesk-env
    depends_on:
      migrate:
        condition: service_completed_successfully
    restart: unless-stopped

volumes:
  pgdata:
```

The order is enforced: the database must be **healthy**, then `migrate` runs and **completes successfully**, then the API starts. Passwords come from your `.env` (compose refuses to start with a clear message if they're missing: the `:?` syntax). To run it (Command Prompt, Docker Desktop on Windows):

```text
copy .env.example .env
docker compose up --build
```

then open `http://localhost:8000/docs`.

> **What was and was not verified.** The Python code, the Alembic migrations (applied and rolled back on SQLite), the multi-worker behaviour and the `fastapi run` start-up were all run for real while writing this lesson, and `docker compose config` accepted the compose file. The sandbox had no Docker engine, so the image itself was **not built** and the PostgreSQL stack was **not started**. Treat the Dockerfile and compose file as carefully written, standard recipes, and expect to fix small things the first time you build them. Likewise the Windows (`cmd`) commands are the documented equivalents and were not run on Windows.

### 7.1 Continuous integration

The last piece of professional structure: run the tests **automatically** on every push, so a broken change is caught before anyone merges it. A minimal GitHub Actions file (`.github/workflows/ci.yml`):

```text
name: tests
on: [push, pull_request]

jobs:
  pytest:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
          cache: pip
      - run: pip install -r requirements-dev.txt
      - run: python -m pytest -q --cov=app --cov-report=term-missing
```

Because TaskDesk's tests need no external services (in-memory SQLite, fakes for SAP and e-mail), this pipeline needs no setup beyond installing packages. CI is also where you might add a second job that runs the same tests against PostgreSQL, builds the Docker image, and scans dependencies for known vulnerabilities (`pip-audit`).

---

## 8. Operating it: what to watch

Shipping is the beginning. A production service needs, at minimum:

| Need | TaskDesk gives you | Add in production |
|------|--------------------|-------------------|
| Is it up? | `/health`, `/ready` | an external uptime check |
| What happened? | one access-log line per request with request id; errors logged with traceback | central log search (ELK, Loki, your cloud's logging) |
| What failed? | `500` handler logs `logger.exception` | an error tracker (Sentry or similar) that groups and alerts |
| How is it doing? | `X-Process-Time-ms` header | metrics (request rate, error rate, latency percentiles) scraped by Prometheus/Grafana or your cloud monitor |
| Who did it? | request ids, authenticated user | audit logging for sensitive actions |

The pattern to remember for incidents: a customer reports a failure → ask for the **request id** from the response header → search the logs for that id → read the traceback. Every piece of that chain was built in this phase.

### 8.1 A deployment checklist

- [ ] `TASKDESK_ENVIRONMENT=prod`, a real random `TASKDESK_SECRET_KEY` (the app refuses to start otherwise)
- [ ] a real database (PostgreSQL), credentials from a secret store, backups configured
- [ ] `alembic upgrade head` run **before** the new version starts
- [ ] HTTPS terminated at a reverse proxy; `--proxy-headers` with a restricted `--forwarded-allow-ips`
- [ ] `TASKDESK_CORS_ORIGINS` lists the real front-end origins, not `*`
- [ ] docs disabled or protected if the API is public
- [ ] the in-memory job queue replaced by a real queue **if** you run more than one worker (Lesson 112)
- [ ] logs shipped somewhere searchable; alert on the error rate
- [ ] CI green on the commit being deployed

> **On SAP BTP and similar platforms.** The container image you built can run on any container platform (for SAP, e.g. the Kyma runtime), and Cloud Foundry-style platforms can run Python apps from source with their own packaging files. The details (routing, service bindings that inject database credentials, identity via IAS/XSUAA as in Lesson 113) differ per platform, so read your platform's documentation; the application structure above does not change.

---

## 9. Where this appears in TaskDesk

This is the finished layout, generated from the real folder:

```text
taskdesk/
├── app/
│   ├── main.py            create_app(), lifespan, router wiring, module-level `app`
│   ├── config.py          Settings (pydantic-settings), get_settings()
│   ├── database.py        Base, create_engine, create_session_factory, get_session
│   ├── models.py          User, Project, Task (+ UTCDateTime, Role, TaskStatus)
│   ├── schemas.py         Pydantic request/response models, Page[T], TaskQuery
│   ├── security.py        Argon2 hashing, JWT create/decode
│   ├── deps.py            SessionDep, CurrentUser, require_role, AdminUser ...
│   ├── errors.py          domain exceptions + install_error_handlers
│   ├── middleware.py      RequestContextMiddleware (pure ASGI), RequestIdFilter
│   ├── jobs.py            JobManager: in-process queue + worker
│   ├── notifier.py        pretend e-mail
│   ├── sap.py             pretend blocking RFC client
│   ├── routers/           auth, users, projects, tasks, jobs, integrations, health
│   └── services/          users, projects, tasks
├── migrations/
│   ├── env.py             Alembic environment (settings URL, models metadata, render_item)
│   ├── script.py.mako     template for new migration files
│   └── versions/          the numbered migration scripts
├── tests/                 conftest.py + 6 test modules, 47 tests
├── alembic.ini
├── requirements.txt       what the app needs
├── requirements-dev.txt   + pytest, pytest-asyncio, pytest-cov, httpx2
├── pytest.ini             asyncio_mode = auto, testpaths, filterwarnings = error
├── .coveragerc            concurrency = greenlet,thread
├── Dockerfile
├── docker-compose.yml     PostgreSQL + migrate job + API
├── .dockerignore
├── .env.example           template for local configuration (never commit .env)
├── .gitignore
└── .github/workflows/ci.yml
```

---

## ✅ Takeaways

- Organise in **layers** with one-way calls: routers (HTTP) → services (business rules, domain errors, no FastAPI) → models/database. Enforce rules like "services never import fastapi" with a tiny **architecture test**.
- Group **by layer** to start; **by feature** when a team grows. Absolute imports, no circular imports, no `utils.py` dumping ground.
- Build the app with a **factory** `create_app(settings)`; keep one module-level `app` for servers to import.
- Async SQLAlchemy: engine (once), session factory (once), **session per request**. Everything is `await`ed. Lazy loading does **not** work in async: choose `selectinload` / `joinedload` in the query, and watch for the **N+1** problem. Use `expire_on_commit=False`. Translate `IntegrityError` into domain errors after a **rollback**; let unique indexes be the real guard.
- **Alembic** versions the schema: `alembic revision --autogenerate`, **review it**, `alembic upgrade head` (before the new code starts), `downgrade`, `history`, `current`. Never edit applied migrations. In prod, only Alembic changes the schema. Test that migrations and models agree.
- Configuration lives in the **environment**; secrets never in Git; fail fast on bad production config; logs to stdout with request ids.
- Run with `fastapi run` / `uvicorn` behind a **reverse proxy** (`--proxy-headers` + restricted `--forwarded-allow-ips`). **Workers are separate processes**: in-memory state (job queue, caches, counters) is per worker, so multi-worker deployments need shared state (database, Redis, a real queue).
- **Docker**: dependencies before code (layer cache), non-root user, healthcheck, `CMD fastapi run`. **Compose** orders `db → migrate → api`. **CI** runs the tests on every push.
- Operate it: liveness vs readiness, request ids from header to log to traceback, an error tracker, metrics.

---

## 🎯 Checkpoint 116

**Q1**

```python
# Q1
import asyncio

from sqlalchemy import event, select
from sqlalchemy.orm import selectinload

from app.database import Base, create_engine, create_session_factory
from app.models import Project, Task, User


async def main() -> None:
    engine = create_engine("sqlite+aiosqlite:///:memory:")
    count = []

    @event.listens_for(engine.sync_engine, "before_cursor_execute")
    def tally(conn, cursor, statement, parameters, context, executemany):
        count.append(statement)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    Session = create_session_factory(engine)
    async with Session() as session:
        owner = User(email="o@example.com", full_name="O", hashed_password="x")
        session.add_all([Project(name=f"P{i}", owner=owner, tasks=[Task(title=f"t{i}")]) for i in range(5)])
        await session.commit()

    count.clear()
    async with Session() as session:
        projects = (await session.scalars(select(Project).options(selectinload(Project.tasks)))).all()
        total_tasks = sum(len(p.tasks) for p in projects)
    print(len(projects), "projects,", total_tasks, "tasks loaded with", len(count), "queries")
    await engine.dispose()


asyncio.run(main())
```

**Q2**

```python
# Q2
import ast
import pathlib

import app.routers

folder = pathlib.Path(app.routers.__file__).parent
uses_session_execute = []
for file in sorted(folder.glob("*.py")):
    tree = ast.parse(file.read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and node.attr in {"scalars", "scalar", "execute"} and isinstance(node.value, ast.Name) and node.value.id == "session":
            uses_session_execute.append(file.name)
print(sorted(set(uses_session_execute)))
```

**Q3**

```python
# Q3
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI(docs_url=None)

@app.get("/ping")
def ping():
    return "pong"

c = TestClient(app)
print(c.get("/docs").status_code, c.get("/openapi.json").status_code, c.get("/ping").json())
```

**Q4**

```python
# Q4
from app.config import Settings

for env in ("dev", "test"):
    print(env, "->", Settings(environment=env).environment)
try:
    Settings(environment="staging")
except ValueError as exc:
    print("staging ->", exc.errors()[0]["type"])
```

**Q5 — explain in words:** Your colleague adds a column to `models.py`, the whole test-suite is green, and the deployment to production crashes with "no such column". What happened, which TaskDesk test would have caught it, and what must be committed together with the model change?

**Q6 — explain in words:** You deploy TaskDesk with `--workers 4`, and users report that export-job status "randomly" returns 404. Explain the cause and name two ways to fix it properly.

**Q7 — explain in words:** In the Dockerfile, why are `requirements.txt` and `pip install` placed before `COPY app ./app`? And why is `alembic upgrade head` a separate `migrate` service instead of a command in the API container's start-up?

<details>
<summary><b>Show answers</b></summary>

**Q1**

```text
5 projects, 5 tasks loaded with 2 queries
```

`selectinload` fetches all five projects in one query and all their tasks in a second one, no matter how many projects there are (two queries, not 1+5).

**Q2**

```text
['health.py']
```

Only the `health` router touches the session directly (its readiness check runs `SELECT 1`); all real data access goes through the services, which is the layering rule from section 1.

**Q3**

```text
404 200 pong
```

Passing `docs_url=None` removes the interactive docs page but leaves the OpenAPI JSON and the endpoints.

**Q4**

```text
dev -> dev
test -> test
staging -> literal_error
```

`environment` is a `Literal["dev", "test", "prod"]`, so an unknown value fails validation at start-up instead of silently running in an unknown mode.

**Q5**

The tests build their databases with `Base.metadata.create_all`, which always matches the current models, while the production database was created by migrations and never received the new column. `test_migrations_match_the_models` would have failed (it applies all migrations to a scratch database and compares the result with the models). The model change must be committed together with a new Alembic revision (`alembic revision --autogenerate -m "..."`, reviewed), and `alembic upgrade head` must run before the new code starts.

**Q6**

Each Uvicorn worker is a separate process with its own memory, and TaskDesk's `JobManager` keeps jobs in a Python dictionary. A status request that lands on a different worker than the one that accepted the job doesn't know the job id and returns 404. Proper fixes: store job state in a shared database table (so every worker can read it) and run the work in a separate queue worker; or use a real job system (Celery, RQ, Arq, Dramatiq) with a broker such as Redis. (Running with one worker hides the problem but doesn't solve it.)

**Q7**

Docker caches each layer and re-runs only from the first changed step onward. Dependencies change rarely, code constantly; installing packages before copying the code means a code edit doesn't reinstall everything. As for migrations: with several API instances, running `alembic upgrade head` in every start-up would make them race each other to alter the same database; a one-off `migrate` job runs it once, must complete successfully before the API starts, and keeps the API image's start-up fast and predictable (and can run with different database privileges).

</details>

**Next: the Phase 6 Capstone — the complete TaskDesk listing, ten challenges (with a coverage-driven test-writing exercise), the exit checklist and a quick reference.**

---

# 🏁 Phase 6 Capstone — TaskDesk, Complete

Seventeen lessons, one application. This chapter puts all of it in one place so that you can **build TaskDesk yourself, from an empty folder to a tested, migrated, containerised API**, and then extend it with ten challenges.

> **How to get the most from this chapter.** Do not paste everything at once. Type (or at least read, file by file) in the order given in Part A. Every few files you will run something and see it work, which is how the pieces stay connected in your head. When a file feels magical, the table in Part C tells you which lesson explains it.

---

## Part A — Build it, milestone by milestone

The code lives in Part B. This part is the **order of work** and the **checks** that tell you each step succeeded. Commands are for the **Windows Command Prompt (cmd)**.

### Milestone 0 — an empty project

```text
mkdir taskdesk
cd taskdesk
python -m venv venv
venv\Scripts\activate.bat
mkdir app app\routers app\services tests
type nul > app\__init__.py
type nul > app\routers\__init__.py
type nul > app\services\__init__.py
type nul > tests\__init__.py
```

Create `requirements.txt`, `requirements-dev.txt`, `pytest.ini` (Part B, section 1), then:

```text
pip install -r requirements-dev.txt
```

(`type nul > file` creates an empty file in cmd. `app\__init__.py` contains one line, a docstring, shown in Part B. The other three stay empty.)

### Milestone 1 — the foundation, and a server that answers

Create, in this order: `app/config.py`, `app/database.py`, `app/models.py`, `app/errors.py`, `app/middleware.py`, `app/security.py`, `app/notifier.py`, `app/sap.py`, `app/jobs.py`, `app/deps.py`, `app/routers/health.py`, `app/main.py`, `tests/conftest.py`, `tests/test_health_and_middleware.py`.

Why so many for "just a health check"? Because `main.py`'s start-up builds the shared objects (database, job worker, notifier, SAP client), and `deps.py` imports them. Each file is short. **Edit `main.py`** for now: import only `health` from `app.routers`, and loop over just `(health,)`, or leave the other imports out of the tuple. You will add the rest back, slice by slice.

Check it:

```text
python -c "from app.config import get_settings; print(get_settings().environment)"
python -m pytest -q
fastapi dev app/main.py
```

You should see `dev`, then `5 passed` (the health and middleware tests), and then a server on `http://127.0.0.1:8000`. Open `/health`, `/ready` and `/docs`. Stop the server with `Ctrl+C`.

### Milestone 2 — users and login

Add `app/schemas.py` (the whole file; the project/task schemas are used in the next milestone), `app/services/users.py`, `app/routers/auth.py`, `app/routers/users.py`; put `auth` and `users` back into `main.py`. Add `tests/test_auth.py`.

```text
python -m pytest -q tests\test_auth.py
```

Expect **11 passed**. Then try it by hand: `fastapi dev app/main.py`, open `/docs`, call `POST /api/v1/auth/register`, then click **Authorize** (top right), enter the e-mail as *username* and your password, and call `GET /api/v1/users/me`.

### Milestone 3 — projects and tasks

Add `app/services/projects.py`, `app/services/tasks.py`, `app/routers/projects.py`, `app/routers/tasks.py` (restore both in `main.py`) and `tests/test_projects_and_tasks.py`.

```text
python -m pytest -q tests\test_projects_and_tasks.py
```

Expect **21 passed**: ownership rules, filtering, sorting, pagination, PATCH rules, validation.

### Milestone 4 — jobs, notifications, SAP

Add `app/routers/jobs.py` and `app/routers/integrations.py` (restore them in `main.py`: the router tuple is now complete) and `tests/test_background_and_jobs.py`, `tests/test_integrations_and_errors.py`.

```text
python -m pytest -q
```

Expect **45 passed**, and the full set of paths:

```text
python -c "from app.main import app; [print(p, sorted(m.upper() for m in ops)) for p, ops in sorted(app.openapi()['paths'].items())]"
```

```text
/api/v1/auth/register ['POST']
/api/v1/auth/token ['POST']
/api/v1/integrations/sap/ping ['GET']
/api/v1/jobs/{job_id} ['GET']
/api/v1/projects ['GET', 'POST']
/api/v1/projects/{project_id} ['DELETE', 'GET', 'PATCH']
/api/v1/projects/{project_id}/export ['POST']
/api/v1/projects/{project_id}/tasks ['GET', 'POST']
/api/v1/tasks/{task_id} ['DELETE', 'GET', 'PATCH']
/api/v1/tasks/{task_id}/complete ['POST']
/api/v1/users ['GET']
/api/v1/users/me ['GET']
/health ['GET']
/ready ['GET']
```

### Milestone 5 — the real database workflow

Initialise Alembic with the async template, then apply the four edits from Part B, section 5:

```text
alembic init -t async migrations
```

(This creates the `migrations\` folder, so it must not exist yet.) Replace `migrations/env.py` with the listing, set the four values in `alembic.ini`, then:

```text
alembic revision --autogenerate -m "create tables"
alembic upgrade head
alembic current
```

Add `tests/test_migrations.py` and `.coveragerc`:

```text
python -m pytest -q --cov=app --cov-report=term-missing
```

Expect **47 passed**, about 96 % coverage (the lines still missing are the exercise in Challenge 1).

### Milestone 6 — packaging

Add `.env.example`, `.gitignore`, `.dockerignore`, `Dockerfile`, `docker-compose.yml`, `.github/workflows/ci.yml`.

```text
copy .env.example .env
docker compose up --build
```

> **Reminder about what was verified.** Everything up to Milestone 5 was run for real while this phase was written (47 tests, the migrations, the production server start-up and multi-worker behaviour). The Dockerfile and compose file were validated (`docker compose config`) but the image was **not built** in the writing environment, and the `cmd` commands are the documented Windows equivalents of what was run on Linux. If something small differs on your machine, the troubleshooting table in Part D is the first place to look.

---

## Part B — The complete source

Everything below is copied **mechanically from the working project** (47 tests passing), so there are no typos to chase. Read each file with the lesson it came from in mind (Part C has the map).

### 1. Project and configuration files

**`requirements.txt`**

```text
fastapi[standard]
pydantic-settings
sqlalchemy[asyncio]
aiosqlite
alembic
pyjwt
pwdlib[argon2]
python-multipart
email-validator
```

**`requirements-dev.txt`**

```text
-r requirements.txt
pytest
pytest-asyncio
pytest-cov
httpx2
```

**`pytest.ini`**

```text
[pytest]
asyncio_mode = auto
testpaths = tests
filterwarnings = error
```

**`.coveragerc`**

```text
[run]
source = app
concurrency = greenlet,thread
```

**`.env.example`**

```text
# Copy to ".env" and fill in. NEVER commit the real .env file.
TASKDESK_ENVIRONMENT=dev
TASKDESK_DATABASE_URL=sqlite+aiosqlite:///./taskdesk.db
TASKDESK_SECRET_KEY=change-me-to-a-long-random-string
TASKDESK_CORS_ORIGINS=["http://localhost:3000"]

# Only used by docker-compose.yml:
DB_PASSWORD=change-me-too
SECRET_KEY=change-me-to-a-long-random-string
```

**`.gitignore`**

```text
.env
*.db
__pycache__/
*.pyc
.venv/
venv/
.pytest_cache/
.coverage
```

### 2. The application core

**`app/__init__.py`**

```python
"""TaskDesk: a small but production-shaped task-tracking API."""
```

**`app/config.py`**

```python
from functools import lru_cache
from typing import Literal

from pydantic import SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

INSECURE_DEFAULT_KEY = "dev-only-secret-change-me-dev-only-secret"


class Settings(BaseSettings):
    """Every setting can be overridden with a TASKDESK_* environment variable."""

    model_config = SettingsConfigDict(
        env_prefix="TASKDESK_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "TaskDesk"
    environment: Literal["dev", "test", "prod"] = "dev"
    debug: bool = False

    database_url: str = "sqlite+aiosqlite:///./taskdesk.db"
    secret_key: SecretStr = SecretStr(INSECURE_DEFAULT_KEY)
    access_token_expire_minutes: int = 30

    cors_origins: list[str] = []
    sap_latency_seconds: float = 0.2
    sap_timeout_seconds: float = 2.0

    @model_validator(mode="after")
    def _no_default_secret_in_prod(self) -> "Settings":
        if self.environment == "prod" and self.secret_key.get_secret_value() == INSECURE_DEFAULT_KEY:
            raise ValueError("TASKDESK_SECRET_KEY must be set in production")
        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
```

**`app/database.py`**

```python
from collections.abc import AsyncIterator

from fastapi import Request
from sqlalchemy import event
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.pool import StaticPool


class Base(DeclarativeBase):
    """Parent class of every ORM model."""


def create_engine(url: str, *, echo: bool = False) -> AsyncEngine:
    kwargs: dict = {}
    if ":memory:" in url:
        # An in-memory SQLite database lives inside ONE connection. StaticPool makes
        # every session reuse that single connection, so they all see the same data.
        kwargs["poolclass"] = StaticPool
    engine = create_async_engine(url, echo=echo, **kwargs)

    if url.startswith("sqlite"):
        @event.listens_for(engine.sync_engine, "connect")
        def _enable_foreign_keys(dbapi_connection, _record) -> None:
            cursor = dbapi_connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")  # SQLite ignores FKs unless asked
            cursor.close()

    return engine


def create_session_factory(engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    # expire_on_commit=False: objects stay readable after commit(); in async code a
    # lazy reload would need an implicit await, which is not allowed.
    return async_sessionmaker(engine, expire_on_commit=False)


async def get_session(request: Request) -> AsyncIterator[AsyncSession]:
    """FastAPI dependency: one session per request, always closed afterwards."""
    factory: async_sessionmaker[AsyncSession] = request.app.state.session_factory
    async with factory() as session:
        yield session
```

**`app/models.py`**

```python
from datetime import UTC, date, datetime
from enum import StrEnum

from sqlalchemy import DateTime, Enum, ForeignKey, String, Text
from sqlalchemy.engine import Dialect
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import TypeDecorator

from app.database import Base


def utcnow() -> datetime:
    return datetime.now(UTC)


class UTCDateTime(TypeDecorator):
    """Store UTC, always hand back timezone-aware UTC (SQLite drops the tzinfo)."""

    impl = DateTime(timezone=True)
    cache_ok = True

    def process_bind_param(self, value: datetime | None, dialect: Dialect) -> datetime | None:
        if value is None:
            return None
        if value.tzinfo is None:
            raise ValueError("naive datetime: attach a timezone first")
        return value.astimezone(UTC)

    def process_result_value(self, value: datetime | None, dialect: Dialect) -> datetime | None:
        return None if value is None else value.replace(tzinfo=UTC)


class Role(StrEnum):
    member = "member"
    admin = "admin"


class TaskStatus(StrEnum):
    todo = "todo"
    in_progress = "in_progress"
    done = "done"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    full_name: Mapped[str] = mapped_column(String(100))
    hashed_password: Mapped[str] = mapped_column(String(255))
    role: Mapped[Role] = mapped_column(Enum(Role, native_enum=False, length=20), default=Role.member)
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(UTCDateTime, default=utcnow)

    projects: Mapped[list["Project"]] = relationship(back_populates="owner")


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(Text, default=None)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    created_at: Mapped[datetime] = mapped_column(UTCDateTime, default=utcnow)

    owner: Mapped[User] = relationship(back_populates="projects")
    tasks: Mapped[list["Task"]] = relationship(back_populates="project", cascade="all, delete-orphan")


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str | None] = mapped_column(Text, default=None)
    status: Mapped[TaskStatus] = mapped_column(Enum(TaskStatus, native_enum=False, length=20), default=TaskStatus.todo)
    priority: Mapped[int] = mapped_column(default=3)
    due_date: Mapped[date | None] = mapped_column(default=None)
    assignee_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), default=None)
    created_at: Mapped[datetime] = mapped_column(UTCDateTime, default=utcnow)
    completed_at: Mapped[datetime | None] = mapped_column(UTCDateTime, default=None)

    project: Mapped[Project] = relationship(back_populates="tasks")
```

**`app/schemas.py`**

```python
from datetime import date, datetime
from typing import Annotated, ClassVar, Literal, Self

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator, model_validator

from app.models import Role, TaskStatus


class ORMModel(BaseModel):
    """Response models can be built straight from SQLAlchemy objects."""

    model_config = ConfigDict(from_attributes=True)


class PatchModel(BaseModel):
    """Base for PATCH bodies: every field may be omitted, but some may never be set to null."""

    non_nullable: ClassVar[frozenset[str]] = frozenset()

    @model_validator(mode="after")
    def _reject_explicit_null(self) -> Self:
        for name in sorted(self.model_fields_set & self.non_nullable):
            if getattr(self, name) is None:
                raise ValueError(f"{name} cannot be null (omit it to leave it unchanged)")
        return self


# ---------- users & auth ----------
class UserCreate(BaseModel):
    email: EmailStr
    full_name: Annotated[str, Field(min_length=1, max_length=100)]
    password: Annotated[str, Field(min_length=8, max_length=128, repr=False)]

    @field_validator("email")
    @classmethod
    def _lowercase_email(cls, value: str) -> str:
        return value.lower()

    @field_validator("full_name")
    @classmethod
    def _clean_name(cls, value: str) -> str:
        value = " ".join(value.split())
        if not value:
            raise ValueError("full_name must not be blank")
        return value


class UserRead(ORMModel):
    id: int
    email: EmailStr
    full_name: str
    role: Role
    is_active: bool
    created_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"
    expires_in: int = Field(description="Lifetime in seconds")


# ---------- projects ----------
class ProjectCreate(BaseModel):
    name: Annotated[str, Field(min_length=1, max_length=100)]
    description: Annotated[str | None, Field(max_length=2000)] = None


class ProjectUpdate(PatchModel):
    non_nullable = frozenset({"name"})

    name: Annotated[str | None, Field(min_length=1, max_length=100)] = None
    description: Annotated[str | None, Field(max_length=2000)] = None


class ProjectRead(ORMModel):
    id: int
    name: str
    description: str | None
    owner_id: int
    created_at: datetime


# ---------- tasks ----------
class TaskCreate(BaseModel):
    title: Annotated[str, Field(min_length=1, max_length=200)]
    description: Annotated[str | None, Field(max_length=5000)] = None
    priority: Annotated[int, Field(ge=1, le=5)] = 3
    due_date: date | None = None
    assignee_id: int | None = None


class TaskUpdate(PatchModel):
    non_nullable = frozenset({"title", "status", "priority"})

    title: Annotated[str | None, Field(min_length=1, max_length=200)] = None
    description: Annotated[str | None, Field(max_length=5000)] = None
    status: TaskStatus | None = None
    priority: Annotated[int | None, Field(ge=1, le=5)] = None
    due_date: date | None = None
    assignee_id: int | None = None


class TaskRead(ORMModel):
    id: int
    project_id: int
    title: str
    description: str | None
    status: TaskStatus
    priority: int
    due_date: date | None
    assignee_id: int | None
    created_at: datetime
    completed_at: datetime | None


SortField = Literal["created_at", "-created_at", "due_date", "-due_date", "priority", "-priority"]


class TaskQuery(BaseModel):
    """Query-string parameters for listing tasks (one validated object)."""

    model_config = ConfigDict(extra="forbid")

    status: TaskStatus | None = None
    min_priority: Annotated[int, Field(ge=1, le=5)] = 1
    q: Annotated[str | None, Field(min_length=1, max_length=100)] = None
    sort: SortField = "-created_at"
    limit: Annotated[int, Field(ge=1, le=100)] = 20
    offset: Annotated[int, Field(ge=0)] = 0


class Page[T](BaseModel):
    items: list[T]
    total: int
    limit: int
    offset: int


# ---------- jobs ----------
class JobRead(BaseModel):
    id: str
    kind: str
    status: Literal["queued", "running", "done", "failed"]
    result: str | None = None
    error: str | None = None
```

**`app/security.py`**

```python
from datetime import UTC, datetime, timedelta

import jwt
from pwdlib import PasswordHash

from app.errors import AuthenticationError

ALGORITHM = "HS256"
_hasher = PasswordHash.recommended()  # Argon2id with safe defaults

# Verified against when the e-mail does not exist, so "no such user" and
# "wrong password" cost the same time (prevents user enumeration by timing).
_DUMMY_HASH = _hasher.hash("not-a-real-password")


def hash_password(password: str) -> str:
    return _hasher.hash(password)


def verify_password(password: str, hashed: str | None) -> bool:
    return _hasher.verify(password, hashed or _DUMMY_HASH) and hashed is not None


def create_access_token(*, user_id: int, role: str, secret: str, expires_minutes: int) -> str:
    now = datetime.now(UTC)
    payload = {
        "sub": str(user_id),  # JWT subject must be a string
        "role": role,
        "iat": now,
        "exp": now + timedelta(minutes=expires_minutes),
    }
    return jwt.encode(payload, secret, algorithm=ALGORITHM)


def decode_access_token(token: str, *, secret: str) -> dict:
    try:
        return jwt.decode(token, secret, algorithms=[ALGORITHM], options={"require": ["exp", "sub"]})
    except jwt.ExpiredSignatureError:
        raise AuthenticationError("Token has expired") from None
    except jwt.InvalidTokenError:
        raise AuthenticationError("Invalid token") from None
```

**`app/errors.py`**

```python
import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

logger = logging.getLogger("taskdesk.errors")


class AppError(Exception):
    """Base class for errors the API reports on purpose."""

    status_code = 400
    code = "app_error"

    def __init__(self, message: str = "") -> None:
        super().__init__(message or self.code)
        self.message = message or self.code


class NotFoundError(AppError):
    status_code = 404
    code = "not_found"


class ConflictError(AppError):
    status_code = 409
    code = "conflict"


class PermissionDeniedError(AppError):
    status_code = 403
    code = "forbidden"


class AuthenticationError(AppError):
    status_code = 401
    code = "unauthenticated"


def _body(request: Request, code: str, message: str, details: list | None = None) -> dict:
    error = {"code": code, "message": message, "request_id": getattr(request.state, "request_id", None)}
    if details is not None:
        error["details"] = details
    return {"error": error}


def install_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppError)
    async def handle_app_error(request: Request, exc: AppError) -> JSONResponse:
        headers = {"WWW-Authenticate": "Bearer"} if exc.status_code == 401 else None
        return JSONResponse(_body(request, exc.code, exc.message), status_code=exc.status_code, headers=headers)

    @app.exception_handler(RequestValidationError)
    async def handle_validation(request: Request, exc: RequestValidationError) -> JSONResponse:
        details = [
            {"where": ".".join(str(p) for p in err["loc"]), "problem": err["msg"], "type": err["type"]}
            for err in exc.errors()
        ]
        return JSONResponse(_body(request, "validation_error", "Request is not valid", details), status_code=422)

    @app.exception_handler(StarletteHTTPException)
    async def handle_http(request: Request, exc: StarletteHTTPException) -> JSONResponse:
        return JSONResponse(
            _body(request, f"http_{exc.status_code}", str(exc.detail)),
            status_code=exc.status_code,
            headers=getattr(exc, "headers", None),
        )

    @app.exception_handler(Exception)
    async def handle_unexpected(request: Request, exc: Exception) -> JSONResponse:
        logger.exception("unhandled error on %s %s", request.method, request.url.path)
        return JSONResponse(_body(request, "internal_error", "Something went wrong"), status_code=500)
```

**`app/middleware.py`**

```python
import logging
import time
import uuid
from contextvars import ContextVar

from starlette.datastructures import MutableHeaders
from starlette.types import ASGIApp, Message, Receive, Scope, Send

request_id_var: ContextVar[str] = ContextVar("request_id", default="-")
access_logger = logging.getLogger("taskdesk.access")


class RequestIdFilter(logging.Filter):
    """Copies the current request id onto every log record."""

    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = request_id_var.get()
        return True


class RequestContextMiddleware:
    """Pure ASGI middleware: request id + timing + one access-log line per request."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        headers = dict(scope["headers"])
        request_id = headers.get(b"x-request-id", b"").decode() or uuid.uuid4().hex[:12]
        scope.setdefault("state", {})["request_id"] = request_id
        token = request_id_var.set(request_id)
        started = time.perf_counter()
        status_code = 500

        async def send_wrapper(message: Message) -> None:
            nonlocal status_code
            if message["type"] == "http.response.start":
                status_code = message["status"]
                elapsed_ms = (time.perf_counter() - started) * 1000
                out = MutableHeaders(scope=message)
                out["X-Request-ID"] = request_id
                out["X-Process-Time-ms"] = f"{elapsed_ms:.1f}"
            await send(message)

        try:
            await self.app(scope, receive, send_wrapper)
        finally:
            elapsed_ms = (time.perf_counter() - started) * 1000
            access_logger.info("%s %s -> %s (%.1f ms)", scope["method"], scope["path"], status_code, elapsed_ms)
            request_id_var.reset(token)
```

**`app/deps.py`**

```python
from typing import Annotated

from fastapi import Depends, Request
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import Settings
from app.database import get_session
from app.errors import AuthenticationError, PermissionDeniedError
from app.jobs import JobManager
from app.models import Role, User
from app.notifier import Notifier
from app.sap import RfcClient
from app.security import decode_access_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/token")

SessionDep = Annotated[AsyncSession, Depends(get_session)]
TokenDep = Annotated[str, Depends(oauth2_scheme)]


def get_settings_dep(request: Request) -> Settings:
    return request.app.state.settings


def get_notifier(request: Request) -> Notifier:
    return request.app.state.notifier


def get_jobs(request: Request) -> JobManager:
    return request.app.state.jobs


def get_rfc_client(request: Request) -> RfcClient:
    return request.app.state.rfc_client


SettingsDep = Annotated[Settings, Depends(get_settings_dep)]
NotifierDep = Annotated[Notifier, Depends(get_notifier)]
JobsDep = Annotated[JobManager, Depends(get_jobs)]
RfcDep = Annotated[RfcClient, Depends(get_rfc_client)]


async def get_current_user(token: TokenDep, session: SessionDep, settings: SettingsDep) -> User:
    claims = decode_access_token(token, secret=settings.secret_key.get_secret_value())
    user = await session.get(User, int(claims["sub"]))
    if user is None or not user.is_active:
        raise AuthenticationError("User not found or disabled")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def require_role(*roles: Role):
    """Dependency factory: `Depends(require_role(Role.admin))`."""

    async def checker(user: CurrentUser) -> User:
        if user.role not in roles:
            raise PermissionDeniedError(f"Requires role: {', '.join(r.value for r in roles)}")
        return user

    return checker


AdminUser = Annotated[User, Depends(require_role(Role.admin))]
```

**`app/notifier.py`**

```python
import logging

logger = logging.getLogger("taskdesk.notifier")


class Notifier:
    """Pretend e-mail sender. Swap for a real one in production; tests inspect `sent`."""

    def __init__(self) -> None:
        self.sent: list[dict] = []

    async def send(self, *, to: str, subject: str, body: str) -> None:
        self.sent.append({"to": to, "subject": subject, "body": body})
        logger.info("notification to %s: %s", to, subject)
```

**`app/sap.py`**

```python
import time


class RfcClient:
    """Stand-in for a *blocking* SAP RFC library (such as pyrfc).

    Every call blocks the calling thread, exactly like the real thing."""

    def __init__(self, latency_seconds: float = 0.2) -> None:
        self.latency_seconds = latency_seconds

    def call(self, function: str, **params: str) -> dict[str, str]:
        time.sleep(self.latency_seconds)  # network round trip to the SAP system
        if function == "STFC_CONNECTION":
            text = params.get("REQUTEXT", "")
            return {"ECHOTEXT": text, "RESPTEXT": "SAP simulated system, release 757"}
        raise ValueError(f"function module {function} not found")
```

**`app/jobs.py`**

```python
import asyncio
import csv
import io
import logging
import uuid
from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.models import Task

logger = logging.getLogger("taskdesk.jobs")


@dataclass
class Job:
    id: str
    kind: str
    owner_id: int
    payload: dict
    status: str = "queued"
    result: str | None = None
    error: str | None = None


class JobManager:
    """A tiny in-process job queue: one asyncio worker started and stopped by the app."""

    def __init__(self, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self._session_factory = session_factory
        self._queue: asyncio.Queue[Job] = asyncio.Queue()
        self._jobs: dict[str, Job] = {}
        self._worker: asyncio.Task | None = None

    def submit(self, kind: str, owner_id: int, payload: dict) -> Job:
        job = Job(id=uuid.uuid4().hex, kind=kind, owner_id=owner_id, payload=payload)
        self._jobs[job.id] = job
        self._queue.put_nowait(job)
        return job

    def get(self, job_id: str) -> Job | None:
        return self._jobs.get(job_id)

    async def start(self) -> None:
        self._worker = asyncio.create_task(self._run(), name="job-worker")

    async def stop(self) -> None:
        if self._worker is not None:
            self._worker.cancel()
            try:
                await self._worker
            except asyncio.CancelledError:
                pass
            self._worker = None

    async def join(self) -> None:
        """Wait until every submitted job has been handled (handy in tests)."""
        await self._queue.join()

    async def _run(self) -> None:
        while True:
            job = await self._queue.get()
            try:
                job.status = "running"
                if job.kind == "export_tasks_csv":
                    job.result = await self._export_tasks_csv(job.payload["project_id"])
                else:
                    raise ValueError(f"unknown job kind {job.kind!r}")
                job.status = "done"
            except Exception as exc:  # a failing job must never kill the worker
                logger.exception("job %s failed", job.id)
                job.status, job.error = "failed", f"{type(exc).__name__}: {exc}"
            finally:
                self._queue.task_done()

    async def _export_tasks_csv(self, project_id: int) -> str:
        async with self._session_factory() as session:
            rows = (await session.scalars(select(Task).where(Task.project_id == project_id).order_by(Task.id))).all()
        out = io.StringIO()
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["id", "title", "status", "priority", "due_date"])
        for t in rows:
            writer.writerow([t.id, t.title, t.status.value, t.priority, t.due_date or ""])
        return out.getvalue()
```

**`app/main.py`**

```python
import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import Settings, get_settings
from app.database import Base, create_engine, create_session_factory
from app.errors import install_error_handlers
from app.jobs import JobManager
from app.middleware import RequestContextMiddleware, RequestIdFilter
from app.notifier import Notifier
from app.routers import auth, health, integrations, jobs, projects, tasks, users
from app.sap import RfcClient


def configure_logging(settings: Settings) -> None:
    handler = logging.StreamHandler()
    handler.addFilter(RequestIdFilter())
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s [%(request_id)s] %(name)s: %(message)s"))
    root = logging.getLogger()
    root.handlers = [handler]
    root.setLevel(logging.DEBUG if settings.debug else logging.INFO)


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or get_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        # ---- startup ----
        if settings.environment != "test":
            configure_logging(settings)
        engine = create_engine(settings.database_url, echo=settings.debug)
        if settings.environment != "prod":
            # Dev and tests: create the tables directly. In prod the schema is owned by
            # Alembic (`alembic upgrade head`), never by the application at start-up.
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
        session_factory = create_session_factory(engine)
        job_manager = JobManager(session_factory)
        await job_manager.start()

        app.state.settings = settings
        app.state.engine = engine
        app.state.session_factory = session_factory
        app.state.jobs = job_manager
        app.state.notifier = Notifier()
        app.state.rfc_client = RfcClient(settings.sap_latency_seconds)
        yield
        # ---- shutdown ----
        await job_manager.stop()
        await engine.dispose()

    app = FastAPI(
        title=settings.app_name,
        version="1.0.0",
        summary="Projects and tasks, with auth, background jobs and an SAP-style integration.",
        lifespan=lifespan,
    )

    app.add_middleware(RequestContextMiddleware)
    if settings.cors_origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.cors_origins,
            allow_methods=["*"],
            allow_headers=["*"],
            expose_headers=["X-Request-ID"],
        )

    install_error_handlers(app)

    api_v1 = APIRouter(prefix="/api/v1")
    for module in (auth, users, projects, tasks, jobs, integrations):
        api_v1.include_router(module.router)

    app.include_router(health.router)
    app.include_router(api_v1)
    return app


app = create_app()   # what `uvicorn app.main:app` and `fastapi dev` import
```

### 3. Services (the business layer, no FastAPI inside)

**`app/services/__init__.py`** (an empty file: it only marks the folder as a package)


**`app/services/users.py`**

```python
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.errors import AuthenticationError, ConflictError
from app.models import Role, User
from app.schemas import UserCreate
from app.security import hash_password, verify_password


async def register_user(session: AsyncSession, data: UserCreate, *, role: Role = Role.member) -> User:
    user = User(
        email=data.email,
        full_name=data.full_name,
        hashed_password=hash_password(data.password),
        role=role,
    )
    session.add(user)
    try:
        await session.commit()
    except IntegrityError:
        await session.rollback()
        raise ConflictError("That e-mail is already registered") from None
    return user


async def authenticate(session: AsyncSession, email: str, password: str) -> User:
    user = await session.scalar(select(User).where(User.email == email.lower()))
    ok = verify_password(password, user.hashed_password if user else None)
    if user is None or not ok or not user.is_active:
        raise AuthenticationError("Incorrect e-mail or password")
    return user


async def list_users(session: AsyncSession) -> list[User]:
    return list((await session.scalars(select(User).order_by(User.id))).all())
```

**`app/services/projects.py`**

```python
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.errors import NotFoundError
from app.models import Project, Role, User
from app.schemas import ProjectCreate, ProjectUpdate


async def create_project(session: AsyncSession, owner: User, data: ProjectCreate) -> Project:
    project = Project(name=data.name, description=data.description, owner_id=owner.id)
    session.add(project)
    await session.commit()
    return project


async def list_projects(session: AsyncSession, user: User) -> list[Project]:
    stmt = select(Project).order_by(Project.id)
    if user.role != Role.admin:
        stmt = stmt.where(Project.owner_id == user.id)
    return list((await session.scalars(stmt)).all())


async def get_project(session: AsyncSession, user: User, project_id: int) -> Project:
    """Return the project if it exists AND the user may see it.

    Someone else's project gets the same 404 as a missing one, so ids can't be probed."""
    project = await session.get(Project, project_id)
    if project is None or (project.owner_id != user.id and user.role != Role.admin):
        raise NotFoundError(f"Project {project_id} not found")
    return project


async def update_project(session: AsyncSession, project: Project, data: ProjectUpdate) -> Project:
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(project, field, value)
    await session.commit()
    return project


async def delete_project(session: AsyncSession, project: Project) -> None:
    await session.delete(project)
    await session.commit()
```

**`app/services/tasks.py`**

```python
from datetime import UTC, datetime

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.errors import NotFoundError
from app.models import Project, Role, Task, TaskStatus, User
from app.schemas import TaskCreate, TaskQuery, TaskUpdate

SORT_COLUMNS = {"created_at": Task.created_at, "due_date": Task.due_date, "priority": Task.priority}


async def _ensure_assignee_exists(session: AsyncSession, assignee_id: int | None) -> User | None:
    if assignee_id is None:
        return None
    user = await session.get(User, assignee_id)
    if user is None:
        raise NotFoundError(f"Assignee {assignee_id} not found")
    return user


async def create_task(session: AsyncSession, project: Project, data: TaskCreate) -> tuple[Task, User | None]:
    assignee = await _ensure_assignee_exists(session, data.assignee_id)
    task = Task(project_id=project.id, **data.model_dump())
    session.add(task)
    await session.commit()
    return task, assignee


async def list_tasks(session: AsyncSession, project: Project, query: TaskQuery) -> tuple[list[Task], int]:
    conditions = [Task.project_id == project.id, Task.priority >= query.min_priority]
    if query.status is not None:
        conditions.append(Task.status == query.status)
    if query.q:
        conditions.append(Task.title.ilike(f"%{query.q}%"))

    total = await session.scalar(select(func.count()).select_from(Task).where(*conditions)) or 0

    descending = query.sort.startswith("-")
    column = SORT_COLUMNS[query.sort.lstrip("-")]
    order = column.desc() if descending else column.asc()
    stmt = select(Task).where(*conditions).order_by(order, Task.id).limit(query.limit).offset(query.offset)
    return list((await session.scalars(stmt)).all()), total


async def get_task(session: AsyncSession, user: User, task_id: int) -> Task:
    task = await session.get(Task, task_id)
    if task is None:
        raise NotFoundError(f"Task {task_id} not found")
    project = await session.get(Project, task.project_id)
    if project is None or (project.owner_id != user.id and user.role != Role.admin):
        raise NotFoundError(f"Task {task_id} not found")
    return task


def _apply_status(task: Task, status: TaskStatus) -> None:
    task.status = status
    task.completed_at = datetime.now(UTC) if status == TaskStatus.done else None


async def update_task(session: AsyncSession, task: Task, data: TaskUpdate) -> Task:
    changes = data.model_dump(exclude_unset=True)
    if "assignee_id" in changes:
        await _ensure_assignee_exists(session, changes["assignee_id"])
    if "status" in changes:
        _apply_status(task, changes.pop("status"))
    for field, value in changes.items():
        setattr(task, field, value)
    await session.commit()
    return task


async def complete_task(session: AsyncSession, task: Task) -> Task:
    _apply_status(task, TaskStatus.done)
    await session.commit()
    return task


async def delete_task(session: AsyncSession, task: Task) -> None:
    await session.delete(task)
    await session.commit()
```

### 4. Routers (the HTTP layer)

**`app/routers/__init__.py`** (an empty file: it only marks the folder as a package)


**`app/routers/health.py`**

```python
from fastapi import APIRouter
from sqlalchemy import text

from app.deps import SessionDep

router = APIRouter(tags=["health"])


@router.get("/health", summary="Liveness: is the process up?")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/ready", summary="Readiness: can we reach the database?")
async def ready(session: SessionDep) -> dict[str, str]:
    await session.execute(text("SELECT 1"))
    return {"status": "ready"}
```

**`app/routers/auth.py`**

```python
from typing import Annotated

from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm

from app.deps import SessionDep, SettingsDep
from app.schemas import Token, UserCreate, UserRead
from app.security import create_access_token
from app.services import users as user_service

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register(data: UserCreate, session: SessionDep):
    return await user_service.register_user(session, data)


@router.post("/token", response_model=Token, summary="Log in (OAuth2 password flow)")
async def login(
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
    session: SessionDep,
    settings: SettingsDep,
):
    user = await user_service.authenticate(session, form.username, form.password)
    token = create_access_token(
        user_id=user.id,
        role=user.role.value,
        secret=settings.secret_key.get_secret_value(),
        expires_minutes=settings.access_token_expire_minutes,
    )
    return Token(access_token=token, expires_in=settings.access_token_expire_minutes * 60)
```

**`app/routers/users.py`**

```python
from fastapi import APIRouter

from app.deps import AdminUser, CurrentUser, SessionDep
from app.schemas import UserRead
from app.services import users as user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserRead)
async def read_me(user: CurrentUser):
    return user


@router.get("", response_model=list[UserRead], summary="List all users (admin only)")
async def list_all(_: AdminUser, session: SessionDep):
    return await user_service.list_users(session)
```

**`app/routers/projects.py`**

```python
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Query, Response, status

from app.deps import CurrentUser, JobsDep, NotifierDep, SessionDep
from app.schemas import JobRead, Page, ProjectCreate, ProjectRead, ProjectUpdate, TaskCreate, TaskQuery, TaskRead
from app.services import projects as project_service
from app.services import tasks as task_service

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("", response_model=ProjectRead, status_code=status.HTTP_201_CREATED)
async def create_project(data: ProjectCreate, user: CurrentUser, session: SessionDep):
    return await project_service.create_project(session, user, data)


@router.get("", response_model=list[ProjectRead])
async def list_projects(user: CurrentUser, session: SessionDep):
    return await project_service.list_projects(session, user)


@router.get("/{project_id}", response_model=ProjectRead)
async def read_project(project_id: int, user: CurrentUser, session: SessionDep):
    return await project_service.get_project(session, user, project_id)


@router.patch("/{project_id}", response_model=ProjectRead)
async def update_project(project_id: int, data: ProjectUpdate, user: CurrentUser, session: SessionDep):
    project = await project_service.get_project(session, user, project_id)
    return await project_service.update_project(session, project, data)


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(project_id: int, user: CurrentUser, session: SessionDep) -> Response:
    project = await project_service.get_project(session, user, project_id)
    await project_service.delete_project(session, project)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# ---- tasks inside a project ----
@router.post("/{project_id}/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    project_id: int,
    data: TaskCreate,
    user: CurrentUser,
    session: SessionDep,
    notifier: NotifierDep,
    background: BackgroundTasks,
):
    project = await project_service.get_project(session, user, project_id)
    task, assignee = await task_service.create_task(session, project, data)
    if assignee is not None:
        # Runs AFTER the response has been sent, so the client does not wait for e-mail.
        background.add_task(
            notifier.send,
            to=assignee.email,
            subject=f"New task: {task.title}",
            body=f"{user.full_name} assigned you a task in '{project.name}'.",
        )
    return task


@router.get("/{project_id}/tasks", response_model=Page[TaskRead])
async def list_tasks(
    project_id: int,
    query: Annotated[TaskQuery, Query()],
    user: CurrentUser,
    session: SessionDep,
):
    project = await project_service.get_project(session, user, project_id)
    items, total = await task_service.list_tasks(session, project, query)
    return Page[TaskRead](items=items, total=total, limit=query.limit, offset=query.offset)


@router.post("/{project_id}/export", response_model=JobRead, status_code=status.HTTP_202_ACCEPTED)
async def export_tasks(
    project_id: int,
    response: Response,
    user: CurrentUser,
    session: SessionDep,
    jobs: JobsDep,
):
    project = await project_service.get_project(session, user, project_id)
    job = jobs.submit("export_tasks_csv", owner_id=user.id, payload={"project_id": project.id})
    response.headers["Location"] = f"/api/v1/jobs/{job.id}"
    return JobRead(id=job.id, kind=job.kind, status=job.status)
```

**`app/routers/tasks.py`**

```python
from fastapi import APIRouter, Response, status

from app.deps import CurrentUser, SessionDep
from app.schemas import TaskRead, TaskUpdate
from app.services import tasks as task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/{task_id}", response_model=TaskRead)
async def read_task(task_id: int, user: CurrentUser, session: SessionDep):
    return await task_service.get_task(session, user, task_id)


@router.patch("/{task_id}", response_model=TaskRead)
async def update_task(task_id: int, data: TaskUpdate, user: CurrentUser, session: SessionDep):
    task = await task_service.get_task(session, user, task_id)
    return await task_service.update_task(session, task, data)


@router.post("/{task_id}/complete", response_model=TaskRead)
async def complete_task(task_id: int, user: CurrentUser, session: SessionDep):
    task = await task_service.get_task(session, user, task_id)
    return await task_service.complete_task(session, task)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int, user: CurrentUser, session: SessionDep) -> Response:
    task = await task_service.get_task(session, user, task_id)
    await task_service.delete_task(session, task)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
```

**`app/routers/jobs.py`**

```python
from fastapi import APIRouter

from app.deps import CurrentUser, JobsDep
from app.errors import NotFoundError
from app.schemas import JobRead

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("/{job_id}", response_model=JobRead)
async def read_job(job_id: str, user: CurrentUser, jobs: JobsDep):
    job = jobs.get(job_id)
    if job is None or job.owner_id != user.id:
        raise NotFoundError(f"Job {job_id} not found")
    return JobRead(id=job.id, kind=job.kind, status=job.status, result=job.result, error=job.error)
```

**`app/routers/integrations.py`**

```python
import asyncio

from fastapi import APIRouter, HTTPException, Query

from app.deps import CurrentUser, RfcDep, SettingsDep

router = APIRouter(prefix="/integrations/sap", tags=["integrations"])


@router.get("/ping", summary="Call STFC_CONNECTION on the (simulated) SAP system")
async def ping_sap(
    user: CurrentUser,
    rfc: RfcDep,
    settings: SettingsDep,
    text: str = Query("hello", max_length=50),
):
    try:
        # The RFC client blocks, so it runs in a worker thread (Phase 5, Lesson 94).
        return await asyncio.wait_for(
            asyncio.to_thread(rfc.call, "STFC_CONNECTION", REQUTEXT=text),
            timeout=settings.sap_timeout_seconds,
        )
    except TimeoutError:
        raise HTTPException(status_code=504, detail="SAP system did not answer in time") from None
```

### 5. Migrations

`alembic init -t async migrations` creates the `migrations/` folder, `migrations/script.py.mako` (the template for new migration files; leave it as generated) and `alembic.ini`. You change **four values in `alembic.ini`** and **replace `migrations/env.py`**.

In `alembic.ini` (the rest of the generated file stays as it is) make sure these lines read:

```text
script_location = %(here)s/migrations
prepend_sys_path = .
path_separator = os
file_template = %%(year)d%%(month).2d%%(day).2d_%%(rev)s_%%(slug)s
```

and that no `sqlalchemy.url` line is active (the URL comes from the app's settings, see `env.py`). Then:

**`migrations/env.py`**

```python
"""Alembic environment: runs migrations against the same database the app uses."""

import asyncio
from logging.config import fileConfig

from alembic import context
from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from app import models  # noqa: F401  (importing registers every table on Base.metadata)
from app.config import get_settings
from app.database import Base
from app.models import UTCDateTime

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name, disable_existing_loggers=False)

# URL priority: set programmatically (tests) > TASKDESK_DATABASE_URL / .env (the app's settings).
if not config.get_main_option("sqlalchemy.url"):
    config.set_main_option("sqlalchemy.url", get_settings().database_url)

target_metadata = Base.metadata


def render_item(type_: str, obj, autogen_context):
    """Write migrations that do not import application code.

    Our custom column type is stored as a plain timezone-aware DateTime; spelling it that
    way keeps every old migration runnable even after `app.models` changes.
    """
    if type_ == "type" and isinstance(obj, UTCDateTime):
        return "sa.DateTime(timezone=True)"
    return False


def run_migrations_offline() -> None:
    """Emit the SQL as text instead of executing it (`alembic upgrade head --sql`)."""
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
        render_as_batch=True,
        render_item=render_item,
    )
    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,        # notice column type changes when autogenerating
        render_as_batch=True,     # lets SQLite emulate ALTER TABLE; harmless on PostgreSQL
        render_item=render_item,
    )
    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)
    await connectable.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    asyncio.run(run_async_migrations())
```

`migrations/versions/` holds the files that `alembic revision --autogenerate` writes for you. Yours will carry a different revision id from the author's, which is expected: generate it, do not copy it.

### 6. Tests

**`tests/conftest.py`**

```python
from collections.abc import Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.config import Settings
from app.main import create_app

PASSWORD = "correct-horse-battery"


@pytest.fixture
def settings() -> Settings:
    return Settings(
        environment="test",
        database_url="sqlite+aiosqlite:///:memory:",
        secret_key="test-secret-test-secret-test-secret-123",
        sap_latency_seconds=0.01,
        sap_timeout_seconds=0.5,
    )


@pytest.fixture
def app(settings: Settings) -> FastAPI:
    return create_app(settings)


@pytest.fixture
def client(app: FastAPI) -> Iterator[TestClient]:
    # `with` runs the lifespan: tables are created and the job worker started.
    with TestClient(app) as c:
        yield c


def register(client: TestClient, email: str, name: str = "Test User") -> dict:
    response = client.post(
        "/api/v1/auth/register",
        json={"email": email, "full_name": name, "password": PASSWORD},
    )
    assert response.status_code == 201, response.text
    return response.json()


def login(client: TestClient, email: str) -> dict[str, str]:
    response = client.post("/api/v1/auth/token", data={"username": email, "password": PASSWORD})
    assert response.status_code == 200, response.text
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


@pytest.fixture
def alice(client: TestClient) -> dict[str, str]:
    register(client, "alice@example.com", "Alice")
    return login(client, "alice@example.com")


@pytest.fixture
def bob(client: TestClient) -> dict[str, str]:
    register(client, "bob@example.com", "Bob")
    return login(client, "bob@example.com")


@pytest.fixture
def project(client: TestClient, alice: dict[str, str]) -> dict:
    response = client.post("/api/v1/projects", json={"name": "Website"}, headers=alice)
    assert response.status_code == 201
    return response.json()
```

**`tests/test_health_and_middleware.py`**

```python
from fastapi.testclient import TestClient


def test_health(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_ready_touches_database(client: TestClient):
    assert client.get("/ready").json() == {"status": "ready"}


def test_response_carries_request_id_and_timing(client: TestClient):
    response = client.get("/health")
    assert len(response.headers["x-request-id"]) == 12
    assert float(response.headers["x-process-time-ms"]) >= 0


def test_incoming_request_id_is_reused(client: TestClient):
    response = client.get("/health", headers={"X-Request-ID": "abc-123"})
    assert response.headers["x-request-id"] == "abc-123"


def test_unknown_route_uses_error_envelope(client: TestClient):
    response = client.get("/nope")
    assert response.status_code == 404
    body = response.json()["error"]
    assert body["code"] == "http_404"
    assert body["request_id"] == response.headers["x-request-id"]
```

**`tests/test_auth.py`**

```python
import jwt
import pytest
from fastapi.testclient import TestClient

from tests.conftest import PASSWORD, login, register


def test_register_hides_password(client: TestClient):
    body = register(client, "Carol@Example.com", "  Carol   Jones ")
    assert body["email"] == "carol@example.com"      # normalised
    assert body["full_name"] == "Carol Jones"        # whitespace cleaned
    assert "password" not in body and "hashed_password" not in body
    assert body["role"] == "member"


def test_duplicate_email_conflicts(client: TestClient):
    register(client, "dup@example.com")
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "DUP@example.com", "full_name": "Dup", "password": PASSWORD},
    )
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "conflict"


def test_weak_password_is_422_with_details(client: TestClient):
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "x@example.com", "full_name": "X", "password": "short"},
    )
    assert response.status_code == 422
    error = response.json()["error"]
    assert error["code"] == "validation_error"
    assert error["details"][0]["where"] == "body.password"


def test_login_and_me(client: TestClient):
    register(client, "me@example.com", "Me")
    headers = login(client, "me@example.com")
    me = client.get("/api/v1/users/me", headers=headers)
    assert me.status_code == 200
    assert me.json()["email"] == "me@example.com"


@pytest.mark.parametrize(
    ("email", "password"),
    [("me@example.com", "wrong-password"), ("ghost@example.com", PASSWORD)],
)
def test_bad_credentials_look_identical(client: TestClient, email: str, password: str):
    register(client, "me@example.com")
    response = client.post("/api/v1/auth/token", data={"username": email, "password": password})
    assert response.status_code == 401
    assert response.json()["error"]["message"] == "Incorrect e-mail or password"
    assert response.headers["www-authenticate"] == "Bearer"


def test_missing_token_is_401(client: TestClient):
    response = client.get("/api/v1/users/me")
    assert response.status_code == 401


def test_garbage_token_is_401(client: TestClient):
    response = client.get("/api/v1/users/me", headers={"Authorization": "Bearer not.a.jwt"})
    assert response.status_code == 401
    assert response.json()["error"]["message"] == "Invalid token"


def test_expired_token_is_401(client: TestClient, settings):
    register(client, "old@example.com")
    expired = jwt.encode(
        {"sub": "1", "exp": 1},  # 1970
        settings.secret_key.get_secret_value(),
        algorithm="HS256",
    )
    response = client.get("/api/v1/users/me", headers={"Authorization": f"Bearer {expired}"})
    assert response.status_code == 401
    assert response.json()["error"]["message"] == "Token has expired"


def test_token_signed_with_other_key_is_rejected(client: TestClient):
    register(client, "forge@example.com")
    forged = jwt.encode({"sub": "1", "exp": 4102444800}, "x" * 40, algorithm="HS256")
    response = client.get("/api/v1/users/me", headers={"Authorization": f"Bearer {forged}"})
    assert response.status_code == 401


def test_members_cannot_list_users(client: TestClient, alice):
    response = client.get("/api/v1/users", headers=alice)
    assert response.status_code == 403
    assert response.json()["error"]["code"] == "forbidden"
```

**`tests/test_projects_and_tasks.py`**

```python
import pytest
from fastapi.testclient import TestClient


def test_project_crud(client: TestClient, alice, project):
    pid = project["id"]
    assert client.get(f"/api/v1/projects/{pid}", headers=alice).json()["name"] == "Website"

    patched = client.patch(f"/api/v1/projects/{pid}", json={"description": "Marketing site"}, headers=alice)
    assert patched.json()["description"] == "Marketing site"
    assert patched.json()["name"] == "Website"          # untouched field kept

    assert client.delete(f"/api/v1/projects/{pid}", headers=alice).status_code == 204
    assert client.get(f"/api/v1/projects/{pid}", headers=alice).status_code == 404


def test_other_users_projects_are_hidden(client: TestClient, alice, bob, project):
    pid = project["id"]
    assert client.get(f"/api/v1/projects/{pid}", headers=bob).status_code == 404
    assert client.get("/api/v1/projects", headers=bob).json() == []
    assert len(client.get("/api/v1/projects", headers=alice).json()) == 1


def test_project_validation(client: TestClient, alice):
    response = client.post("/api/v1/projects", json={"name": ""}, headers=alice)
    assert response.status_code == 422


def make_task(client, headers, pid, **fields):
    payload = {"title": "Task", **fields}
    response = client.post(f"/api/v1/projects/{pid}/tasks", json=payload, headers=headers)
    assert response.status_code == 201, response.text
    return response.json()


def test_task_defaults(client: TestClient, alice, project):
    task = make_task(client, alice, project["id"], title="Write docs")
    assert task["status"] == "todo"
    assert task["priority"] == 3
    assert task["completed_at"] is None


def test_task_priority_range_enforced(client: TestClient, alice, project):
    response = client.post(f"/api/v1/projects/{project['id']}/tasks", json={"title": "x", "priority": 9}, headers=alice)
    assert response.status_code == 422
    assert response.json()["error"]["details"][0]["where"] == "body.priority"


def test_complete_sets_and_clears_timestamp(client: TestClient, alice, project):
    task = make_task(client, alice, project["id"])
    done = client.post(f"/api/v1/tasks/{task['id']}/complete", headers=alice).json()
    assert done["status"] == "done"
    assert done["completed_at"].endswith("Z")          # timezone-aware UTC
    reopened = client.patch(f"/api/v1/tasks/{task['id']}", json={"status": "todo"}, headers=alice).json()
    assert reopened["completed_at"] is None


def test_patch_can_clear_a_field_with_null(client: TestClient, alice, project):
    task = make_task(client, alice, project["id"], description="draft", due_date="2030-01-31")
    patched = client.patch(f"/api/v1/tasks/{task['id']}", json={"due_date": None}, headers=alice).json()
    assert patched["due_date"] is None
    assert patched["description"] == "draft"


@pytest.mark.parametrize("field", ["title", "status", "priority"])
def test_patch_rejects_null_for_required_fields(client: TestClient, alice, project, field):
    task = make_task(client, alice, project["id"])
    response = client.patch(f"/api/v1/tasks/{task['id']}", json={field: None}, headers=alice)
    assert response.status_code == 422
    assert field in response.json()["error"]["message"] or field in str(response.json()["error"]["details"])


def test_patch_project_name_cannot_be_null(client: TestClient, alice, project):
    response = client.patch(f"/api/v1/projects/{project['id']}", json={"name": None}, headers=alice)
    assert response.status_code == 422


def test_list_filter_sort_paginate(client: TestClient, alice, project):
    pid = project["id"]
    for i, priority in enumerate([1, 5, 3, 4, 2], start=1):
        make_task(client, alice, pid, title=f"Task {i}", priority=priority)
    client.post("/api/v1/tasks/1/complete", headers=alice)

    page = client.get(f"/api/v1/projects/{pid}/tasks", params={"sort": "-priority", "limit": 2}, headers=alice).json()
    assert [t["priority"] for t in page["items"]] == [5, 4]
    assert page["total"] == 5 and page["limit"] == 2 and page["offset"] == 0

    page2 = client.get(f"/api/v1/projects/{pid}/tasks", params={"sort": "-priority", "limit": 2, "offset": 2}, headers=alice).json()
    assert [t["priority"] for t in page2["items"]] == [3, 2]

    done = client.get(f"/api/v1/projects/{pid}/tasks", params={"status": "done"}, headers=alice).json()
    assert done["total"] == 1

    high = client.get(f"/api/v1/projects/{pid}/tasks", params={"min_priority": 4}, headers=alice).json()
    assert high["total"] == 2

    found = client.get(f"/api/v1/projects/{pid}/tasks", params={"q": "task 3"}, headers=alice).json()
    assert [t["title"] for t in found["items"]] == ["Task 3"]


@pytest.mark.parametrize(
    "params",
    [{"limit": 0}, {"limit": 101}, {"offset": -1}, {"sort": "title"}, {"status": "blocked"}, {"colour": "red"}],
)
def test_bad_list_parameters_are_422(client: TestClient, alice, project, params):
    response = client.get(f"/api/v1/projects/{project['id']}/tasks", params=params, headers=alice)
    assert response.status_code == 422


def test_deleting_project_deletes_its_tasks(client: TestClient, alice, project):
    task = make_task(client, alice, project["id"])
    client.delete(f"/api/v1/projects/{project['id']}", headers=alice)
    assert client.get(f"/api/v1/tasks/{task['id']}", headers=alice).status_code == 404


def test_cannot_touch_other_users_tasks(client: TestClient, alice, bob, project):
    task = make_task(client, alice, project["id"])
    for call in (
        client.get(f"/api/v1/tasks/{task['id']}", headers=bob),
        client.patch(f"/api/v1/tasks/{task['id']}", json={"title": "hacked"}, headers=bob),
        client.delete(f"/api/v1/tasks/{task['id']}", headers=bob),
    ):
        assert call.status_code == 404


def test_assignee_must_exist(client: TestClient, alice, project):
    response = client.post(f"/api/v1/projects/{project['id']}/tasks", json={"title": "x", "assignee_id": 999}, headers=alice)
    assert response.status_code == 404
    assert "Assignee 999" in response.json()["error"]["message"]
```

**`tests/test_background_and_jobs.py`**

```python
import time

from fastapi import FastAPI
from fastapi.testclient import TestClient

from tests.conftest import login, register


def test_assigning_a_task_sends_a_notification_after_response(client: TestClient, app: FastAPI, alice, project):
    bob = register(client, "bob@example.com", "Bob")
    response = client.post(
        f"/api/v1/projects/{project['id']}/tasks",
        json={"title": "Review PR", "assignee_id": bob["id"]},
        headers=alice,
    )
    assert response.status_code == 201
    # TestClient waits for background tasks before returning, so this is already done.
    sent = app.state.notifier.sent
    assert len(sent) == 1
    assert sent[0]["to"] == "bob@example.com"
    assert sent[0]["subject"] == "New task: Review PR"


def test_no_notification_without_assignee(client: TestClient, app: FastAPI, alice, project):
    client.post(f"/api/v1/projects/{project['id']}/tasks", json={"title": "Solo"}, headers=alice)
    assert app.state.notifier.sent == []


def wait_for_job(client: TestClient, headers, job_id: str, timeout: float = 5.0) -> dict:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        job = client.get(f"/api/v1/jobs/{job_id}", headers=headers).json()
        if job["status"] in ("done", "failed"):
            return job
        time.sleep(0.02)
    raise AssertionError("job did not finish")


def test_export_job_lifecycle(client: TestClient, alice, project):
    for title in ("First", "Second, with comma"):
        client.post(f"/api/v1/projects/{project['id']}/tasks", json={"title": title}, headers=alice)

    accepted = client.post(f"/api/v1/projects/{project['id']}/export", headers=alice)
    assert accepted.status_code == 202
    job = accepted.json()
    assert job["status"] == "queued"
    assert accepted.headers["location"] == f"/api/v1/jobs/{job['id']}"

    finished = wait_for_job(client, alice, job["id"])
    assert finished["status"] == "done"
    lines = finished["result"].splitlines()
    assert lines[0] == "id,title,status,priority,due_date"
    assert lines[2] == '2,"Second, with comma",todo,3,'


def test_jobs_are_private_to_their_owner(client: TestClient, alice, bob, project):
    job = client.post(f"/api/v1/projects/{project['id']}/export", headers=alice).json()
    assert client.get(f"/api/v1/jobs/{job['id']}", headers=bob).status_code == 404
    assert client.get("/api/v1/jobs/does-not-exist", headers=alice).status_code == 404
```

**`tests/test_integrations_and_errors.py`**

```python
import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.config import Settings
from app.main import create_app
from app.sap import RfcClient


def test_sap_ping_runs_blocking_client_off_the_loop(client: TestClient, alice):
    response = client.get("/api/v1/integrations/sap/ping", params={"text": "hi"}, headers=alice)
    assert response.status_code == 200
    assert response.json()["ECHOTEXT"] == "hi"


def test_sap_ping_times_out_with_504(client: TestClient, app, alice):
    app.state.rfc_client = RfcClient(latency_seconds=1.0)   # slower than the 0.5 s timeout
    response = client.get("/api/v1/integrations/sap/ping", headers=alice)
    assert response.status_code == 504
    assert response.json()["error"]["code"] == "http_504"


def test_unexpected_errors_become_500_without_leaking_details(settings):
    app = create_app(settings)

    @app.get("/boom")
    async def boom():
        raise RuntimeError("secret internal detail")

    with TestClient(app, raise_server_exceptions=False) as c:
        response = c.get("/boom")
    assert response.status_code == 500
    assert response.json()["error"]["code"] == "internal_error"
    assert "secret" not in response.text


def test_prod_refuses_the_default_secret():
    with pytest.raises(ValidationError, match="SECRET_KEY must be set"):
        Settings(environment="prod")
```

**`tests/test_migrations.py`**

```python
from pathlib import Path

from alembic import command
from alembic.autogenerate import compare_metadata
from alembic.config import Config
from alembic.migration import MigrationContext
from sqlalchemy import create_engine, inspect

from app.database import Base

ROOT = Path(__file__).resolve().parents[1]
APP_TABLES = {"users", "projects", "tasks"}


def alembic_config(db_file: Path) -> Config:
    config = Config(str(ROOT / "alembic.ini"))
    config.set_main_option("sqlalchemy.url", f"sqlite+aiosqlite:///{db_file}")
    return config


def table_names(db_file: Path) -> set[str]:
    engine = create_engine(f"sqlite:///{db_file}")   # a plain synchronous engine is fine for inspection
    try:
        return set(inspect(engine).get_table_names()) - {"alembic_version"}
    finally:
        engine.dispose()


def test_upgrade_creates_the_tables_and_downgrade_removes_them(tmp_path):
    db_file = tmp_path / "migrate.db"
    config = alembic_config(db_file)

    command.upgrade(config, "head")
    assert table_names(db_file) == APP_TABLES

    command.downgrade(config, "base")
    assert table_names(db_file) == set()


def test_migrations_match_the_models(tmp_path):
    """If someone edits models.py but forgets `alembic revision --autogenerate`, this fails."""
    db_file = tmp_path / "drift.db"
    command.upgrade(alembic_config(db_file), "head")

    engine = create_engine(f"sqlite:///{db_file}")
    try:
        with engine.connect() as connection:
            context = MigrationContext.configure(connection, opts={"compare_type": True})
            assert compare_metadata(context, Base.metadata) == []
    finally:
        engine.dispose()
```

### 7. Packaging and automation

**`Dockerfile`**

```text
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /srv

# 1) dependencies first: this layer is rebuilt only when requirements.txt changes
COPY requirements.txt .
RUN pip install -r requirements.txt asyncpg

# 2) then the code (changes often, so it comes last)
COPY alembic.ini .
COPY migrations ./migrations
COPY app ./app

# never run as root inside the container
RUN useradd --create-home --uid 10001 appuser
USER appuser

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2)"

# `fastapi run` = production mode: no reload, listens on 0.0.0.0
CMD ["fastapi", "run", "app/main.py", "--port", "8000", "--proxy-headers"]
```

**`docker-compose.yml`**

```yaml
# Local "production-like" stack: PostgreSQL + one-off migration + the API.
#   docker compose up --build
x-taskdesk-env: &taskdesk-env
  TASKDESK_ENVIRONMENT: prod
  TASKDESK_DATABASE_URL: postgresql+asyncpg://taskdesk:${DB_PASSWORD:?set DB_PASSWORD in .env}@db:5432/taskdesk
  TASKDESK_SECRET_KEY: ${SECRET_KEY:?set SECRET_KEY in .env}

services:
  db:
    image: postgres:17
    environment:
      POSTGRES_USER: taskdesk
      POSTGRES_PASSWORD: ${DB_PASSWORD:?set DB_PASSWORD in .env}
      POSTGRES_DB: taskdesk
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U taskdesk -d taskdesk"]
      interval: 5s
      timeout: 3s
      retries: 10

  migrate:                                   # runs once, applies migrations, exits
    build: .
    command: ["alembic", "upgrade", "head"]
    environment: *taskdesk-env
    depends_on:
      db:
        condition: service_healthy

  api:
    build: .
    ports:
      - "8000:8000"
    environment: *taskdesk-env
    depends_on:
      migrate:
        condition: service_completed_successfully
    restart: unless-stopped

volumes:
  pgdata:
```

**`.dockerignore`**

```text
.git
.venv
venv
__pycache__
*.pyc
.pytest_cache
.coverage
.env
*.db
tests
```

**`.github/workflows/ci.yml`**

```yaml
name: tests
on: [push, pull_request]

jobs:
  pytest:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
          cache: pip
      - run: pip install -r requirements-dev.txt
      - run: python -m pytest -q --cov=app --cov-report=term-missing
```

---

## Part C — Which file teaches what

| File | What it demonstrates | Lesson |
|------|----------------------|:------:|
| `config.py` | `BaseSettings`, `SecretStr`, validator that refuses the default secret in prod, cached `get_settings()` | 104 |
| `schemas.py` | `Annotated`/`Field` rules, validators, `ORMModel` (`from_attributes`), `PatchModel`, `Page[T]`, query-parameter model | 100 – 103, 106, 107 |
| `models.py`, `database.py` | SQLAlchemy 2.x typed models, async engine, session per request, `expire_on_commit=False`, custom `TypeDecorator` | 116 |
| `security.py` | Argon2id hashing, dummy hash against user enumeration, JWT with pinned algorithm and required claims | 113 |
| `errors.py` | domain exceptions, one JSON error envelope, catch-all handler | 110 |
| `middleware.py` | pure ASGI middleware, request-id `ContextVar`, log filter, timing | 109 |
| `deps.py` | `Annotated` dependency aliases, `app.state` access, `OAuth2PasswordBearer`, `require_role` factory | 108, 113 |
| `jobs.py`, `routers/projects.py` (`export`) | in-process queue, 202 + `Location`, polling | 112 |
| `notifier.py`, `routers/projects.py` (`create_task`) | `BackgroundTasks` after the response | 112 |
| `sap.py`, `routers/integrations.py` | blocking client behind `to_thread` + `wait_for` → 504 | 111 |
| `routers/*.py` | `APIRouter` prefixes, status codes, `response_model` | 105 – 107, 114 |
| `services/*.py` | business rules and queries, framework-free | 116 |
| `main.py` | app factory, lifespan, middleware order, router wiring | 105, 109, 116 |
| `tests/` | app-per-test, `TestClient` with lifespan, helpers, parametrize, migration guard | 115 |
| `migrations/env.py` | Alembic with async engine, `render_item`, batch mode | 116 |
| `Dockerfile`, `docker-compose.yml`, `ci.yml` | layered image, non-root, health check, `db → migrate → api`, CI | 116 |

---

## Part D — Running it, and fixing the usual problems

### A scripted tour

This script drives the real application (in memory, no server needed) through a typical session. Read the output as a story:

```python
import time

from fastapi.testclient import TestClient

from app.config import Settings
from app.main import create_app

settings = Settings(
    environment="test",
    database_url="sqlite+aiosqlite:///:memory:",
    secret_key="tour-secret-tour-secret-tour-secret-1",
    sap_latency_seconds=0.01,
)
API = "/api/v1"
PASSWORD = "correct-horse-battery"

with TestClient(create_app(settings)) as client:
    users = {}
    for name in ("Ada", "Grace"):
        email = f"{name.lower()}@example.com"
        r = client.post(f"{API}/auth/register", json={"email": email, "full_name": name, "password": PASSWORD})
        users[name] = r.json()
        print("register", name, "->", r.status_code, "id", r.json()["id"])

    token = client.post(f"{API}/auth/token", data={"username": "ada@example.com", "password": PASSWORD}).json()
    ada = {"Authorization": f"Bearer {token['access_token']}"}
    print("token type:", token["token_type"], "| expires in", token["expires_in"], "seconds")

    project = client.post(f"{API}/projects", json={"name": "Website relaunch"}, headers=ada).json()
    pid = project["id"]
    print("project:", project["id"], project["name"])

    for title, extra in (
        ("Design the home page", {"priority": 5}),
        ("Write copy", {"priority": 2, "assignee_id": users["Grace"]["id"]}),
        ("Set up hosting", {}),
    ):
        r = client.post(f"{API}/projects/{pid}/tasks", json={"title": title, **extra}, headers=ada)
        print("task", r.json()["id"], "->", r.status_code, r.json()["title"], "| priority", r.json()["priority"])

    mail = client.app.state.notifier.sent
    print("e-mails sent after the response:", [(m["to"], m["subject"]) for m in mail])

    page = client.get(f"{API}/projects/{pid}/tasks", params={"min_priority": 3, "sort": "-priority"}, headers=ada).json()
    print("urgent:", [t["title"] for t in page["items"]], "| total", page["total"], "limit", page["limit"])

    done = client.post(f"{API}/tasks/3/complete", headers=ada).json()
    print("completed task 3:", done["status"], "| completed_at set:", done["completed_at"] is not None)

    bad = client.patch(f"{API}/tasks/1", json={"priority": 9}, headers=ada)
    err = bad.json()["error"]
    print("bad patch ->", bad.status_code, err["code"], "|", err["details"][0]["where"])

    nope = client.get(f"{API}/tasks/1", headers={"Authorization": "Bearer not-a-token"})
    print("bad token ->", nope.status_code, nope.json()["error"]["message"])

    job = client.post(f"{API}/projects/{pid}/export", headers=ada)
    print("export accepted ->", job.status_code, "queued" if job.json()["status"] == "queued" else job.json()["status"])
    job_id = job.json()["id"]
    for _ in range(100):
        status = client.get(f"{API}/jobs/{job_id}", headers=ada).json()
        if status["status"] in ("done", "failed"):
            break
        time.sleep(0.02)
    print("job", status["status"])
    print(status["result"])

    sap = client.get(f"{API}/integrations/sap/ping", params={"text": "hello from TaskDesk"}, headers=ada).json()
    print("SAP says:", sap["RESPTEXT"], "|", sap["ECHOTEXT"])
```

```text
register Ada -> 201 id 1
register Grace -> 201 id 2
token type: bearer | expires in 1800 seconds
project: 1 Website relaunch
task 1 -> 201 Design the home page | priority 5
task 2 -> 201 Write copy | priority 2
task 3 -> 201 Set up hosting | priority 3
e-mails sent after the response: [('grace@example.com', 'New task: Write copy')]
urgent: ['Design the home page', 'Set up hosting'] | total 2 limit 20
completed task 3: done | completed_at set: True
bad patch -> 422 validation_error | body.priority
bad token -> 401 Invalid token
export accepted -> 202 queued
job done
id,title,status,priority,due_date
1,Design the home page,todo,5,
2,Write copy,todo,2,
3,Set up hosting,done,3,

SAP says: SAP simulated system, release 757 | hello from TaskDesk
```

### Day-to-day commands (cmd)

| Goal | Command |
|------|---------|
| activate the environment | `venv\Scripts\activate.bat` |
| run all tests | `python -m pytest -q` |
| run one file / one test | `python -m pytest -q tests\test_auth.py` / `python -m pytest -q -k "bad_credentials"` |
| show which lines the tests miss | `python -m pytest -q --cov=app --cov-report=term-missing` |
| development server (auto-reload) | `fastapi dev app/main.py` |
| production-style server | `fastapi run app/main.py --port 8000` |
| create the tables with migrations | `alembic upgrade head` |
| write a migration after a model change | `alembic revision --autogenerate -m "describe the change"` |
| set a variable for this window | `set TASKDESK_ENVIRONMENT=dev` |
| start the whole stack in containers | `docker compose up --build` |

### Troubleshooting

| What you see | Why, and the fix |
|--------------|------------------|
| `ModuleNotFoundError: No module named 'app'` | You ran pytest/alembic from the wrong folder or without `python -m`. Run from the project root (the folder containing `app\`) as `python -m pytest`. |
| `'fastapi' is not recognized as an internal or external command` | The virtual environment is not active, or `fastapi[standard]` is not installed. Run `venv\Scripts\activate.bat`, then `pip install -r requirements-dev.txt`. |
| `SettingsError error parsing value for field "cors_origins"` | List settings must be **JSON** in the environment: `["http://localhost:3000"]` with the brackets and double quotes, not `http://localhost:3000` (Lesson 104). |
| `ValidationError ... TASKDESK_SECRET_KEY must be set in production` | `TASKDESK_ENVIRONMENT=prod` refuses the default secret on purpose. Set `TASKDESK_SECRET_KEY` to a long random string. |
| `no such table: users` on a **prod** start | In prod the app does not create tables; run `alembic upgrade head` first. In dev/test the app creates them itself. |
| `test_migrations_match_the_models` fails | You changed `models.py` without a migration. Run `alembic revision --autogenerate -m "..."`, read the file, commit it with the model change. |
| `/docs` calls return 401 | Click **Authorize** and log in (username = e-mail). Tokens expire after 30 minutes. |
| `422` where you expected success | Read `error.details[].where`: it names the exact field that failed (Lesson 110). |
| Port 8000 already in use | Another server is running. Close it, or use `--port 8001`. |
| `docker compose` complains `set DB_PASSWORD in .env` | Copy `.env.example` to `.env` and fill in `DB_PASSWORD` and `SECRET_KEY`. |

---

# 🏁 Capstone Challenges

Ten challenges, in rough order of difficulty. Each one is something a real team would ask of this service, and each one exercises a different part of the phase. The rules:

1. **Write the test first** (or at least alongside). A change without a test is not finished.
2. **Run the whole suite** after each challenge: the 47 existing tests must stay green.
3. Try for a while before opening the hint, and for a while longer before opening the solution.

Every solution below was **built and run** against TaskDesk while this chapter was written: all ten sets of changes together bring the suite from 47 to **80 passing tests** (and challenge 1 alone lifts coverage from 96 % to 98 %). The code in the solutions is copied from that working version.

---

## Challenge 1 ⭐ — close the coverage gaps

In Lesson 115 the coverage report listed real untested behaviour. Write tests for each:

- a **disabled** user holding a still-valid token is rejected (`401`, `"User not found or disabled"`),
- an **admin** can list all users (and a **member** gets `403`),
- an **owner can delete their own task**,
- a `PATCH` with a **valid** `assignee_id` works (and an unknown one is `404`).

Hints: an admin must be created through the service layer (there is no public endpoint for it). Inside a test, `client.portal.call(coroutine_function)` runs async code on the same event loop as the app, and `client.app.state.session_factory()` gives you a database session.

<details>
<summary><b>Hint</b></summary>

```python
# file: tests/test_coverage_gaps.py (the idea)
async def create() -> None:
    async with client.app.state.session_factory() as session:
        await register_user(session, UserCreate(...), role=Role.admin)

client.portal.call(create)          # run it on the app's event loop, wait for it
headers = login(client, email)      # then log in over normal HTTP
```

To disable a user: load them with `select(User).where(User.email == ...)`, set `user.is_active = False`, `await session.commit()`, again through `client.portal.call`.

</details>

<details>
<summary><b>Solution</b></summary>

**`tests/test_coverage_gaps.py`**

```python
from fastapi.testclient import TestClient
from sqlalchemy import select

from app.models import Role, User
from app.schemas import UserCreate
from app.services.users import register_user
from tests.conftest import PASSWORD, login, register
from tests.test_projects_and_tasks import make_task


def make_admin(client: TestClient, email: str = "root@example.com") -> dict[str, str]:
    """Create an admin straight through the service layer, then log in over HTTP."""

    async def create() -> None:
        async with client.app.state.session_factory() as session:
            data = UserCreate(email=email, full_name="Root", password=PASSWORD)
            await register_user(session, data, role=Role.admin)

    client.portal.call(create)
    return login(client, email)


def test_disabled_user_is_rejected_even_with_a_valid_token(client: TestClient):
    register(client, "carol@example.com", "Carol")
    headers = login(client, "carol@example.com")
    assert client.get("/api/v1/users/me", headers=headers).status_code == 200

    async def disable() -> None:
        async with client.app.state.session_factory() as session:
            user = await session.scalar(select(User).where(User.email == "carol@example.com"))
            user.is_active = False
            await session.commit()

    client.portal.call(disable)
    response = client.get("/api/v1/users/me", headers=headers)
    assert response.status_code == 401
    assert response.json()["error"]["message"] == "User not found or disabled"


def test_admin_can_list_all_users(client: TestClient, alice):
    admin = make_admin(client)
    response = client.get("/api/v1/users", headers=admin)
    assert response.status_code == 200
    assert [u["email"] for u in response.json()] == ["alice@example.com", "root@example.com"]
    assert "hashed_password" not in response.json()[0]


def test_member_cannot_list_users(client: TestClient, alice):
    assert client.get("/api/v1/users", headers=alice).status_code == 403


def test_owner_deletes_own_task(client: TestClient, alice, project):
    task = make_task(client, alice, project["id"], title="Temporary")
    assert client.delete(f"/api/v1/tasks/{task['id']}", headers=alice).status_code == 204
    assert client.get(f"/api/v1/tasks/{task['id']}", headers=alice).status_code == 404


def test_patch_with_a_valid_assignee(client: TestClient, alice, project):
    bob = register(client, "bob@example.com", "Bob")
    task = make_task(client, alice, project["id"])
    response = client.patch(f"/api/v1/tasks/{task['id']}", json={"assignee_id": bob["id"]}, headers=alice)
    assert response.status_code == 200
    assert response.json()["assignee_id"] == bob["id"]


def test_patch_with_an_unknown_assignee_is_404(client: TestClient, alice, project):
    task = make_task(client, alice, project["id"])
    response = client.patch(f"/api/v1/tasks/{task['id']}", json={"assignee_id": 999}, headers=alice)
    assert response.status_code == 404
```

Run `python -m pytest -q --cov=app --cov-report=term-missing`:

```text
53 passed
TOTAL                           725     18    98%
```

The six new tests turned the gaps from Lesson 115 (`deps.py`, `routers/users.py`, `services/users.py`, `services/tasks.py`) into covered lines. What is left uncovered is logging set-up, the job-failure path and similar plumbing.

</details>

---

## Challenge 2 ⭐ — an architecture test

Lesson 116 promised: *services never import the web framework*. Turn the promise into a test that fails when somebody breaks it, and **prove it can fail**.

<details>
<summary><b>Hint</b></summary>

Use `ast.parse` on each file in `app/services/`, walk the tree for `ast.Import` / `ast.ImportFrom`, and compare the top-level names with `{"fastapi", "starlette"}`. Locate the folder with `pathlib.Path(app.services.__file__).parent`. Use `@pytest.mark.parametrize` over the files so a failure names the file.

</details>

<details>
<summary><b>Solution</b></summary>

**`tests/test_architecture.py`**

```python
import ast
import pathlib

import pytest

import app.services

SERVICES = sorted(pathlib.Path(app.services.__file__).parent.glob("*.py"))
FORBIDDEN = {"fastapi", "starlette"}


def imported_top_level_names(path: pathlib.Path) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.Import):
            names |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module.split(".")[0])
    return names


@pytest.mark.parametrize("path", SERVICES, ids=lambda p: p.name)
def test_services_do_not_import_the_web_framework(path: pathlib.Path):
    assert not (imported_top_level_names(path) & FORBIDDEN)
```

To prove it works, temporarily add `from fastapi import HTTPException` as the first line of `app/services/projects.py` and run it:

```text
FAILED tests/test_architecture.py::test_services_do_not_import_the_web_framework[projects.py]
1 failed, 3 passed
```

Remove the line again. A guard you have never seen fail is a guard you cannot trust. (Stretch: also forbid `app.routers` imports in services, and forbid `sqlalchemy` imports in routers.)

</details>

---

## Challenge 3 ⭐⭐ — find and fix the search bug

`GET /projects/{id}/tasks?q=...` filters titles with `ilike(f"%{q}%")`. There is a bug hiding in it. **Write a test that exposes it** first (create tasks titled `"100% done"`, `"plain task"`, `"a_b"`, `"axb"` and search for `%` and for `a_b`), then fix it.

<details>
<summary><b>Hint</b></summary>

In SQL's `LIKE`, `%` means "any characters" and `_` means "any single character". Whatever the user types is being interpreted as a pattern. The fix is to escape those characters (and the escape character itself) and tell SQLAlchemy which character is the escape: `ilike(pattern, escape="\\")`.

</details>

<details>
<summary><b>Solution</b></summary>

First the test (fails on the original code):

**`tests/test_like_escape.py`**

```python
from fastapi.testclient import TestClient

from tests.test_projects_and_tasks import make_task


def titles(client: TestClient, headers, project_id: int, q: str) -> list[str]:
    response = client.get(f"/api/v1/projects/{project_id}/tasks", params={"q": q, "sort": "priority"}, headers=headers)
    assert response.status_code == 200, response.text
    return sorted(item["title"] for item in response.json()["items"])


def test_search_treats_percent_and_underscore_literally(client: TestClient, alice, project):
    pid = project["id"]
    for title in ("100% done", "plain task", "a_b", "axb"):
        make_task(client, alice, pid, title=title)

    assert titles(client, alice, pid, "%") == ["100% done"]
    assert titles(client, alice, pid, "a_b") == ["a_b"]
    assert titles(client, alice, pid, "TASK") == ["plain task"]      # still case-insensitive
    assert titles(client, alice, pid, "\\") == []                    # a lone backslash is just a character
```

On the original code:

```text
>       assert titles(client, alice, pid, "%") == ["100% done"]
E       AssertionError: assert ['100% done',... 'plain task'] == ['100% done']
E         Left contains 3 more items, first extra item: 'a_b'
```

Searching for `%` matched **every** task. The fix, in `app/services/tasks.py`:

```python
# file: app/services/tasks.py
def escape_like(text: str) -> str:
    """Make %, _ and \\ match themselves inside a LIKE pattern (used with escape="\\")."""
    return text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
```

and in `list_tasks`, one changed line:

```python
# file: app/services/tasks.py (inside list_tasks)
        conditions.append(Task.title.ilike(f"%{escape_like(query.q)}%", escape="\\"))
```

Not a security hole (the value is still bound as a parameter, so no SQL injection), but a correctness bug, and a nice example of *input that is data in one layer and syntax in another*.

</details>

---

## Challenge 4 ⭐⭐ — a summary endpoint with two queries

Add `GET /api/v1/projects/{id}/summary` returning:

```text
{"project_id": 1, "total": 4, "by_status": {"todo": 3, "in_progress": 0, "done": 1}, "overdue": 1}
```

`overdue` = tasks with a `due_date` before today that are **not done**. Requirements: every status appears (even with count 0); the number of SQL queries must **not** grow with the number of tasks (prove it with a test that counts statements, as in Lesson 116); other users get `404`.

<details>
<summary><b>Hint</b></summary>

`select(Task.status, func.count()).where(...).group_by(Task.status)` returns one row per status that exists, so start from a dict with all statuses at zero and fill it in. Overdue is a second `select(func.count()).where(...)`. Make the service take `today` as a parameter, so tests don't depend on the clock.

</details>

<details>
<summary><b>Solution</b></summary>

The schema, the service function and the route:

```python
# file: app/schemas.py
class ProjectSummary(BaseModel):
    project_id: int
    total: int
    by_status: dict[TaskStatus, int]
    overdue: int
```

```python
# file: app/services/tasks.py
async def summarize(session: AsyncSession, project: Project, today: date) -> dict:
    """Counts per status and the number of overdue open tasks: two aggregate queries, any number of tasks."""
    rows = (
        await session.execute(
            select(Task.status, func.count()).where(Task.project_id == project.id).group_by(Task.status)
        )
    ).all()
    by_status = {status.value: 0 for status in TaskStatus}
    for status, count in rows:
        by_status[status.value] = count

    overdue = await session.scalar(
        select(func.count()).where(
            Task.project_id == project.id, Task.due_date < today, Task.status != TaskStatus.done
        )
    )
    return {"project_id": project.id, "total": sum(by_status.values()), "by_status": by_status, "overdue": overdue or 0}
```

```python
# file: app/routers/projects.py
@router.get("/{project_id}/summary", response_model=ProjectSummary)
async def project_summary(project_id: int, user: CurrentUser, session: SessionDep):
    project = await project_service.get_project(session, user, project_id)
    return await task_service.summarize(session, project, today=datetime.now(UTC).date())
```

The tests, including the statement counter:

**`tests/test_summary.py`**

```python
from fastapi.testclient import TestClient
from sqlalchemy import event

from tests.test_projects_and_tasks import make_task


def test_summary_counts_by_status_and_overdue(client: TestClient, alice, project):
    pid = project["id"]
    make_task(client, alice, pid, title="late", due_date="2000-01-01")                  # overdue, open
    done = make_task(client, alice, pid, title="finished", due_date="2000-01-01")        # old, but done
    make_task(client, alice, pid, title="future", due_date="2999-01-01")
    make_task(client, alice, pid, title="no date")
    client.post(f"/api/v1/tasks/{done['id']}/complete", headers=alice)

    body = client.get(f"/api/v1/projects/{pid}/summary", headers=alice).json()
    assert body == {
        "project_id": pid,
        "total": 4,
        "by_status": {"todo": 3, "in_progress": 0, "done": 1},
        "overdue": 1,
    }


def test_summary_of_an_empty_project_and_of_someone_elses(client: TestClient, alice, bob, project):
    pid = project["id"]
    assert client.get(f"/api/v1/projects/{pid}/summary", headers=alice).json()["total"] == 0
    assert client.get(f"/api/v1/projects/{pid}/summary", headers=bob).status_code == 404


def test_summary_uses_a_fixed_number_of_queries(client: TestClient, alice, project):
    pid = project["id"]
    for i in range(30):
        make_task(client, alice, pid, title=f"t{i}")

    statements: list[str] = []
    engine = client.app.state.engine.sync_engine

    def record(conn, cursor, statement, parameters, context, executemany):
        statements.append(statement.split()[0])

    event.listen(engine, "before_cursor_execute", record)
    try:
        client.get(f"/api/v1/projects/{pid}/summary", headers=alice)
    finally:
        event.remove(engine, "before_cursor_execute", record)

    # user lookup + project lookup + GROUP BY + overdue count: the same with 3 tasks or 3 000
    assert statements.count("SELECT") == 4
```

The count is 4 SELECTs: current user, project (ownership check), the `GROUP BY`, the overdue count: the same for 4 tasks or 40,000. Compare with the N+1 loop of Lesson 116.

</details>

---

## Challenge 5 ⭐⭐ — a new field, end to end, the professional way

Add `estimate_hours` (integer, 1 – 1000, optional) to tasks: model, create/update/read schemas, a migration, tests. **Order of work matters**: change the model first and watch the migration guard fail; then generate the migration.

<details>
<summary><b>Hint</b></summary>

1. Add the column to `Task` in `models.py`.
2. Run `python -m pytest -q tests\test_migrations.py`: `test_migrations_match_the_models` must fail, naming `estimate_hours`.
3. Make Alembic write the migration (`alembic revision --autogenerate -m "add task estimate hours"`) against a database that is at `head`; **read the generated file**.
4. Add the field to `TaskCreate`, `TaskUpdate` (it *may* be null: "no estimate") and `TaskRead`. `Task(**data.model_dump())` already passes it through.

</details>

<details>
<summary><b>Solution</b></summary>

The model line (inside `class Task`):

```python
# file: app/models.py (inside class Task)
    estimate_hours: Mapped[int | None] = mapped_column(default=None)
```

Before generating anything, the guard does its job:

```text
E       AssertionError: assert [('add_column...ble=<tasks>))] == []
E         Left contains one more item: ('add_column', None, 'tasks', Column('estimate_hours', Integer(), table=<tasks>))
1 failed, 1 passed
```

Generate the migration (cmd; on Linux use `export` instead of `set`):

```text
set TASKDESK_DATABASE_URL=sqlite+aiosqlite:///./scratch.db
alembic upgrade head
alembic revision --autogenerate -m "add task estimate hours"
alembic upgrade head
alembic current
```

```text
INFO  [alembic.autogenerate.compare.tables] Detected added column 'tasks.estimate_hours'
Generating migrations/versions/20261009_127c0677c37b_add_task_estimate_hours.py ...  done
INFO  [alembic.runtime.migration] Running upgrade e83dd7de4979 -> 127c0677c37b, add task estimate hours
127c0677c37b (head)
```

(Your revision ids and date will differ.) The useful part of the generated file:

```python
# file: migrations/versions/<date>_<id>_add_task_estimate_hours.py
def upgrade() -> None:
    with op.batch_alter_table('tasks', schema=None) as batch_op:
        batch_op.add_column(sa.Column('estimate_hours', sa.Integer(), nullable=True))


def downgrade() -> None:
    with op.batch_alter_table('tasks', schema=None) as batch_op:
        batch_op.drop_column('estimate_hours')
```

Then the three schema lines (one in each of `TaskCreate` and `TaskUpdate`, one in `TaskRead`):

```python
# file: app/schemas.py (TaskCreate and TaskUpdate)
    estimate_hours: Annotated[int | None, Field(ge=1, le=1000)] = None
```

```python
# file: app/schemas.py (TaskRead)
    estimate_hours: int | None
```

and the tests:

**`tests/test_estimate.py`**

```python
import pytest
from fastapi.testclient import TestClient

from tests.test_projects_and_tasks import make_task


def test_estimate_defaults_to_none_and_can_be_set_and_changed(client: TestClient, alice, project):
    pid = project["id"]
    assert make_task(client, alice, pid)["estimate_hours"] is None

    task = make_task(client, alice, pid, estimate_hours=8)
    assert task["estimate_hours"] == 8

    patched = client.patch(f"/api/v1/tasks/{task['id']}", json={"estimate_hours": 13}, headers=alice)
    assert patched.json()["estimate_hours"] == 13
    cleared = client.patch(f"/api/v1/tasks/{task['id']}", json={"estimate_hours": None}, headers=alice)
    assert cleared.json()["estimate_hours"] is None            # null is allowed here: "no estimate"


@pytest.mark.parametrize("bad", [0, -3, 1001, "soon"])
def test_estimate_validation(client: TestClient, alice, project, bad):
    response = client.post(f"/api/v1/projects/{project['id']}/tasks", json={"title": "x", "estimate_hours": bad}, headers=alice)
    assert response.status_code == 422
    assert response.json()["error"]["details"][0]["where"] == "body.estimate_hours"
```

Remember to delete `scratch.db` (it is not part of the project) and `set` the real URL back for your normal work.

</details>

---

## Challenge 6 ⭐⭐⭐ — cursor ("keyset") pagination

`limit`/`offset` pagination has two problems (Lesson 114): deep pages get slower, and items shift when rows are added while a client pages through. Add `GET /api/v1/projects/{id}/task-feed?after=<task id>&limit=<n>` returning

```text
{"items": [ ... ], "next_cursor": 7}      (next_cursor is null on the last page)
```

Rules: tasks in id order; `after` = "give me tasks with id greater than this"; **no phantom last page** when the total is an exact multiple of `limit`; a task created while the client is paging must not cause skipped or repeated items.

<details>
<summary><b>Hint</b></summary>

Ask the database for `limit + 1` rows. If you get more than `limit`, there is another page: return the first `limit` and use the last returned id as the cursor. Filter with `Task.id > after` (an indexed primary-key comparison, so page 1,000 costs the same as page 1).

</details>

<details>
<summary><b>Solution</b></summary>

```python
# file: app/schemas.py
class CursorPage[T](BaseModel):
    items: list[T]
    next_cursor: int | None = Field(description="Pass as ?after= to get the next page; null on the last page")
```

```python
# file: app/services/tasks.py
async def task_feed(session: AsyncSession, project: Project, *, after: int, limit: int) -> tuple[list[Task], int | None]:
    """Keyset pagination: "the next `limit` tasks with id > after". Cost does not grow with the page number."""
    stmt = select(Task).where(Task.project_id == project.id, Task.id > after).order_by(Task.id).limit(limit + 1)
    rows = list((await session.scalars(stmt)).all())
    has_more = len(rows) > limit
    items = rows[:limit]
    return items, (items[-1].id if has_more else None)
```

```python
# file: app/routers/projects.py
@router.get("/{project_id}/task-feed", response_model=CursorPage[TaskRead])
async def task_feed(
    project_id: int,
    user: CurrentUser,
    session: SessionDep,
    after: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
):
    project = await project_service.get_project(session, user, project_id)
    items, next_cursor = await task_service.task_feed(session, project, after=after, limit=limit)
    return CursorPage[TaskRead](items=items, next_cursor=next_cursor)
```

**`tests/test_cursor_feed.py`**

```python
from fastapi.testclient import TestClient

from tests.test_projects_and_tasks import make_task


def test_walk_the_whole_feed_page_by_page(client: TestClient, alice, project):
    pid = project["id"]
    created = [make_task(client, alice, pid, title=f"t{i}")["id"] for i in range(7)]

    seen: list[int] = []
    cursor = 0
    pages = 0
    while cursor is not None:
        body = client.get(f"/api/v1/projects/{pid}/task-feed", params={"after": cursor, "limit": 3}, headers=alice).json()
        seen += [item["id"] for item in body["items"]]
        cursor = body["next_cursor"]
        pages += 1

    assert seen == created            # every task exactly once, in order
    assert pages == 3                 # 3 + 3 + 1


def test_new_tasks_do_not_shift_later_pages(client: TestClient, alice, project):
    pid = project["id"]
    for i in range(4):
        make_task(client, alice, pid, title=f"t{i}")
    first = client.get(f"/api/v1/projects/{pid}/task-feed", params={"limit": 2}, headers=alice).json()
    make_task(client, alice, pid, title="arrives while the client is reading")
    second = client.get(
        f"/api/v1/projects/{pid}/task-feed", params={"after": first["next_cursor"], "limit": 2}, headers=alice
    ).json()
    assert [t["title"] for t in first["items"] + second["items"]] == ["t0", "t1", "t2", "t3"]
    assert second["next_cursor"] is not None        # the late arrival is on the next page, nothing skipped or repeated


def test_exact_multiple_has_no_phantom_page(client: TestClient, alice, project):
    pid = project["id"]
    for i in range(4):
        make_task(client, alice, pid, title=f"t{i}")
    body = client.get(f"/api/v1/projects/{pid}/task-feed", params={"limit": 4}, headers=alice).json()
    assert len(body["items"]) == 4 and body["next_cursor"] is None


def test_feed_validation_and_privacy(client: TestClient, alice, bob, project):
    pid = project["id"]
    assert client.get(f"/api/v1/projects/{pid}/task-feed", params={"limit": 0}, headers=alice).status_code == 422
    assert client.get(f"/api/v1/projects/{pid}/task-feed", headers=bob).status_code == 404
```

(`CursorPage[T]` sits next to `Page[T]` in `schemas.py`.) A production version would make the cursor **opaque** (for example base64 of the id, or of several sort keys) so clients can't depend on its meaning, and would allow other sort orders by including every sort key in the cursor.

</details>

---

## Challenge 7 ⭐⭐⭐ — optimistic concurrency with `ETag` / `If-Match`

Two people edit the same task; the second save must not silently overwrite the first. `GET /tasks/{id}` returns an `ETag`; `PATCH` accepts `If-Match` and answers `412 Precondition Failed` when the task changed since. The `ETag` of the `PATCH` response is the new version.

Decide the ETag yourself: it must change whenever **anything the client can see** changes.

<details>
<summary><b>Hint</b></summary>

A cheap, correct fingerprint: hash the JSON the API would return (`TaskRead.model_validate(task).model_dump_json()`), keep a short hex digest, wrap it in double quotes (ETags are quoted strings). Declare the header parameter as `if_match: Annotated[str | None, Header()] = None` (FastAPI maps `if_match` to `If-Match`). Raise `HTTPException(412, ...)` on mismatch. Whether a *missing* `If-Match` should be `428` is a policy decision: making it mandatory breaks existing clients.

</details>

<details>
<summary><b>Solution</b></summary>

The router, complete:

**`app/routers/tasks.py`**

```python
import hashlib
from typing import Annotated

from fastapi import APIRouter, Header, HTTPException, Response, status

from app.deps import CurrentUser, SessionDep
from app.models import Task
from app.schemas import TaskRead, TaskUpdate
from app.services import tasks as task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])


def etag_of(task: Task) -> str:
    """A fingerprint of exactly what the client sees: change any field and the ETag changes."""
    body = TaskRead.model_validate(task).model_dump_json()
    return '"' + hashlib.sha256(body.encode()).hexdigest()[:16] + '"'


@router.get("/{task_id}", response_model=TaskRead)
async def read_task(task_id: int, response: Response, user: CurrentUser, session: SessionDep):
    task = await task_service.get_task(session, user, task_id)
    response.headers["ETag"] = etag_of(task)
    return task


@router.patch("/{task_id}", response_model=TaskRead)
async def update_task(
    task_id: int,
    data: TaskUpdate,
    response: Response,
    user: CurrentUser,
    session: SessionDep,
    if_match: Annotated[str | None, Header()] = None,
):
    task = await task_service.get_task(session, user, task_id)
    if if_match is not None and if_match != etag_of(task):
        raise HTTPException(status.HTTP_412_PRECONDITION_FAILED, "The task changed since you read it; fetch it again")
    task = await task_service.update_task(session, task, data)
    response.headers["ETag"] = etag_of(task)
    return task


@router.post("/{task_id}/complete", response_model=TaskRead)
async def complete_task(task_id: int, user: CurrentUser, session: SessionDep):
    task = await task_service.get_task(session, user, task_id)
    return await task_service.complete_task(session, task)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int, user: CurrentUser, session: SessionDep) -> Response:
    task = await task_service.get_task(session, user, task_id)
    await task_service.delete_task(session, task)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
```

and the tests, including the "two readers" story:

**`tests/test_etag.py`**

```python
from fastapi.testclient import TestClient

from tests.test_projects_and_tasks import make_task


def test_lost_update_is_refused(client: TestClient, alice, project):
    task = make_task(client, alice, project["id"], title="Report")
    url = f"/api/v1/tasks/{task['id']}"

    ada_tag = client.get(url, headers=alice).headers["etag"]
    bob_tag = client.get(url, headers=alice).headers["etag"]          # a second reader loaded the same version
    assert ada_tag == bob_tag

    saved = client.patch(url, json={"title": "Final report"}, headers={**alice, "If-Match": ada_tag})
    assert saved.status_code == 200
    assert saved.headers["etag"] != ada_tag                            # the new version has a new ETag

    stale = client.patch(url, json={"priority": 5}, headers={**alice, "If-Match": bob_tag})
    assert stale.status_code == 412
    assert stale.json()["error"]["code"] == "http_412"
    assert client.get(url, headers=alice).json()["priority"] == 3      # Bob's write did not happen

    retry = client.patch(url, json={"priority": 5}, headers={**alice, "If-Match": saved.headers["etag"]})
    assert retry.status_code == 200
    assert retry.json() == {**client.get(url, headers=alice).json()}
    assert retry.json()["title"] == "Final report" and retry.json()["priority"] == 5


def test_if_match_is_optional_so_old_clients_keep_working(client: TestClient, alice, project):
    task = make_task(client, alice, project["id"])
    assert client.patch(f"/api/v1/tasks/{task['id']}", json={"priority": 2}, headers=alice).status_code == 200
```

Design notes: `If-Match` is **optional** here so the 47 original tests and any old client keep working; you can require it later (`428`) once clients are ready. The check and the write are not one atomic step, so two requests can still interleave between them; for strict safety add a `version` column and make the `UPDATE` itself conditional (`WHERE id = :id AND version = :seen`), which is the standard database-level answer.

</details>

---

## Challenge 8 ⭐⭐⭐ — an `Idempotency-Key` for creating tasks

Mobile networks drop responses. A client that retries `POST /projects/{id}/tasks` must not create a duplicate. Support an optional `Idempotency-Key` header: the **first** request with a key creates the task; a **retry with the same key and same body** returns the same task (same status, same id) plus the header `Idempotent-Replay: true`; the same key with a **different body** is `409`. Keys are private per user.

<details>
<summary><b>Hint</b></summary>

You need a store keyed by `(user_id, key)` holding a *fingerprint of the request* and the *response body*. Put it in its own small class (`app/idempotency.py`), create it in the lifespan on `app.state`, and expose it through a dependency (`IdempotencyDep`) like the notifier. Fingerprint = project id + the validated body's JSON. In the route, add `idempotency_key: Annotated[str | None, Header(min_length=8, max_length=100)] = None`.

</details>

<details>
<summary><b>Solution</b></summary>

The store:

**`app/idempotency.py`**

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class SavedResponse:
    fingerprint: str      # what the first request looked like
    body: dict            # what we answered


class IdempotencyStore:
    """Remembers the first answer for each (user, key). In memory = per worker: see the notes."""

    def __init__(self) -> None:
        self._saved: dict[tuple[int, str], SavedResponse] = {}

    def get(self, user_id: int, key: str) -> SavedResponse | None:
        return self._saved.get((user_id, key))

    def save(self, user_id: int, key: str, fingerprint: str, body: dict) -> None:
        self._saved[(user_id, key)] = SavedResponse(fingerprint, body)
```

Wiring (three small additions):

```python
# file: app/main.py (import, and inside lifespan)
from app.idempotency import IdempotencyStore
        app.state.idempotency = IdempotencyStore()
```

```python
# file: app/deps.py (a getter and an alias next to the others)
from app.idempotency import IdempotencyStore
def get_idempotency(request: Request) -> IdempotencyStore:
    return request.app.state.idempotency
IdempotencyDep = Annotated[IdempotencyStore, Depends(get_idempotency)]
```

The route (the new parts are the extra parameters, the replay check, and the final save):

```python
# file: app/routers/projects.py
@router.post("/{project_id}/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    project_id: int,
    data: TaskCreate,
    user: CurrentUser,
    session: SessionDep,
    notifier: NotifierDep,
    background: BackgroundTasks,
    response: Response,
    idempotency: IdempotencyDep,
    idempotency_key: Annotated[str | None, Header(min_length=8, max_length=100)] = None,
):
    project = await project_service.get_project(session, user, project_id)

    fingerprint = f"{project_id}:{data.model_dump_json()}"
    if idempotency_key is not None:
        saved = idempotency.get(user.id, idempotency_key)
        if saved is not None:
            if saved.fingerprint != fingerprint:
                raise ConflictError("This Idempotency-Key was already used for a different request")
            response.headers["Idempotent-Replay"] = "true"
            return saved.body

    task, assignee = await task_service.create_task(session, project, data)
    if assignee is not None:
        # Runs AFTER the response has been sent, so the client does not wait for e-mail.
        background.add_task(
            notifier.send,
            to=assignee.email,
            subject=f"New task: {task.title}",
            body=f"{user.full_name} assigned you a task in '{project.name}'.",
        )
    if idempotency_key is not None:
        idempotency.save(user.id, idempotency_key, fingerprint, TaskRead.model_validate(task).model_dump(mode="json"))
    return task
```

The tests:

**`tests/test_idempotency.py`**

```python
from fastapi.testclient import TestClient

KEY = {"Idempotency-Key": "order-42-attempt"}


def post_task(client: TestClient, headers, pid: int, title: str, extra: dict | None = None):
    return client.post(f"/api/v1/projects/{pid}/tasks", json={"title": title}, headers={**headers, **(extra or {})})


def count_tasks(client: TestClient, headers, pid: int) -> int:
    return client.get(f"/api/v1/projects/{pid}/tasks", headers=headers).json()["total"]


def test_retry_with_the_same_key_creates_one_task(client: TestClient, alice, project):
    pid = project["id"]
    first = post_task(client, alice, pid, "Pay invoice", KEY)
    retry = post_task(client, alice, pid, "Pay invoice", KEY)       # the client never saw the first answer

    assert first.status_code == retry.status_code == 201
    assert retry.json() == first.json()                              # the very same task, same id
    assert retry.headers["idempotent-replay"] == "true"
    assert "idempotent-replay" not in first.headers
    assert count_tasks(client, alice, pid) == 1


def test_same_key_with_a_different_body_is_a_conflict(client: TestClient, alice, project):
    pid = project["id"]
    post_task(client, alice, pid, "Pay invoice", KEY)
    clash = post_task(client, alice, pid, "Something else", KEY)
    assert clash.status_code == 409
    assert count_tasks(client, alice, pid) == 1


def test_without_a_key_every_post_creates_a_task(client: TestClient, alice, project):
    pid = project["id"]
    post_task(client, alice, pid, "Same")
    post_task(client, alice, pid, "Same")
    assert count_tasks(client, alice, pid) == 2


def test_keys_are_private_to_each_user(client: TestClient, alice, bob, project):
    pid = project["id"]
    post_task(client, alice, pid, "Pay invoice", KEY)
    # Bob cannot even see Alice's project, and his identical key is a different key
    assert post_task(client, bob, pid, "Pay invoice", KEY).status_code == 404
```

Know the limits: the store is in memory, so it is **per worker** (Lesson 116, section 6.2) and grows without bound. In production keep keys in the database (unique constraint on `(user_id, key)`) or Redis, with an expiry of 24 hours. Two identical requests arriving at the very same instant can both pass the check before either saves; a unique constraint, which makes the second insert fail, is what closes that gap.

</details>

---

## Challenge 9 ⭐⭐⭐ — slow down password guessing

Limit failed logins: after **5 failures** for the same client address + username within **60 seconds**, answer `429 Too Many Requests` with a `Retry-After` header (even for the correct password), using the standard error envelope. A successful login clears the counter. Other usernames are unaffected. Make the limits settings, and make the clock injectable so tests don't sleep.

<details>
<summary><b>Hint</b></summary>

A sliding window is a `deque` of timestamps per key: drop the ones older than the window, compare the length to the limit. Put the logic in a small class with a `clock` callable (default `time.monotonic`) so a test can pass a fake one. Add `TooManyRequestsError(AppError)` with `status_code = 429` and a `retry_after`, and let the existing `AppError` handler add the header. Call `check` *before* verifying the password, `record_failure` when authentication raises, `reset` on success.

</details>

<details>
<summary><b>Solution</b></summary>

The limiter:

**`app/ratelimit.py`**

```python
import math
import time
from collections import defaultdict, deque
from collections.abc import Callable

from app.errors import TooManyRequestsError


class FailureLimiter:
    """Allow at most `max_failures` failed attempts per key inside a sliding window.

    In memory, so the counters are per worker process (see Lesson 116, section 6.2):
    good enough to blunt a password-guessing script, not a substitute for a shared limiter.
    """

    def __init__(self, max_failures: int, window_seconds: float, clock: Callable[[], float] = time.monotonic) -> None:
        self.max_failures = max_failures
        self.window = window_seconds
        self.clock = clock
        self._failures: dict[str, deque[float]] = defaultdict(deque)

    def _recent(self, key: str) -> deque[float]:
        attempts = self._failures[key]
        cutoff = self.clock() - self.window
        while attempts and attempts[0] <= cutoff:
            attempts.popleft()
        return attempts

    def check(self, key: str) -> None:
        attempts = self._recent(key)
        if len(attempts) >= self.max_failures:
            wait = attempts[0] + self.window - self.clock()
            raise TooManyRequestsError("Too many failed attempts; try again later", retry_after=max(1, math.ceil(wait)))

    def record_failure(self, key: str) -> None:
        self._recent(key).append(self.clock())

    def reset(self, key: str) -> None:
        self._failures.pop(key, None)
```

The new error type, and the handler line that turns it into a header:

```python
# file: app/errors.py
class TooManyRequestsError(AppError):
    status_code = 429
    code = "too_many_requests"

    def __init__(self, message: str = "", *, retry_after: int = 60) -> None:
        super().__init__(message)
        self.retry_after = retry_after
```

```python
# file: app/errors.py (inside handle_app_error)
        if isinstance(exc, TooManyRequestsError):
            headers = {"Retry-After": str(exc.retry_after)}
```

Settings, wiring and the login route:

```python
# file: app/config.py (two new settings)
    login_max_failures: int = 5
    login_window_seconds: int = 60
```

```python
# file: app/main.py (inside lifespan, next to the other app.state lines)
        app.state.login_limiter = FailureLimiter(settings.login_max_failures, settings.login_window_seconds)
```

```python
# file: app/routers/auth.py
@router.post("/token", response_model=Token, summary="Log in (OAuth2 password flow)")
async def login(
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
    request: Request,
    session: SessionDep,
    settings: SettingsDep,
    limiter: LoginLimiterDep,
):
    key = f"{request.client.host if request.client else '?'}|{form.username.lower()}"
    limiter.check(key)                      # 429 + Retry-After once there were too many failures
    try:
        user = await user_service.authenticate(session, form.username, form.password)
    except AuthenticationError:
        limiter.record_failure(key)
        raise
    limiter.reset(key)
    token = create_access_token(
        user_id=user.id,
        role=user.role.value,
        secret=settings.secret_key.get_secret_value(),
        expires_minutes=settings.access_token_expire_minutes,
    )
    return Token(access_token=token, expires_in=settings.access_token_expire_minutes * 60)
```

(`LoginLimiterDep` is one more alias in `deps.py`, built exactly like `NotifierDep`.) The tests, including the fake clock:

**`tests/test_login_limit.py`**

```python
import pytest
from fastapi.testclient import TestClient

from app.errors import TooManyRequestsError
from app.ratelimit import FailureLimiter
from tests.conftest import PASSWORD, register


class FakeClock:
    def __init__(self) -> None:
        self.now = 1000.0

    def __call__(self) -> float:
        return self.now


def attempt(client: TestClient, email: str, password: str):
    return client.post("/api/v1/auth/token", data={"username": email, "password": password})


def test_unit_the_window_slides():
    clock = FakeClock()
    limiter = FailureLimiter(max_failures=2, window_seconds=60, clock=clock)
    limiter.record_failure("k")
    limiter.record_failure("k")
    with pytest.raises(TooManyRequestsError) as blocked:
        limiter.check("k")
    assert blocked.value.retry_after == 60
    clock.now += 61                      # the old failures fall out of the window
    limiter.check("k")                   # no exception


def test_five_wrong_passwords_lock_the_account_for_this_client(client: TestClient):
    register(client, "me@example.com")
    for _ in range(5):
        assert attempt(client, "me@example.com", "wrong-password").status_code == 401

    blocked = attempt(client, "me@example.com", PASSWORD)            # even the right password is refused now
    assert blocked.status_code == 429
    assert int(blocked.headers["retry-after"]) >= 1
    assert blocked.json()["error"]["code"] == "too_many_requests"


def test_other_accounts_are_not_affected_and_success_resets(client: TestClient):
    register(client, "me@example.com")
    register(client, "you@example.com")
    for _ in range(4):
        attempt(client, "me@example.com", "wrong-password")
    assert attempt(client, "me@example.com", PASSWORD).status_code == 200      # success resets the counter
    for _ in range(4):
        attempt(client, "me@example.com", "wrong-password")
    assert attempt(client, "me@example.com", PASSWORD).status_code == 200

    for _ in range(5):
        attempt(client, "you@example.com", "wrong-password")
    assert attempt(client, "you@example.com", PASSWORD).status_code == 429
    assert attempt(client, "me@example.com", PASSWORD).status_code == 200


def test_the_lock_expires(client: TestClient):
    clock = FakeClock()
    client.app.state.login_limiter.clock = clock
    register(client, "me@example.com")
    for _ in range(5):
        attempt(client, "me@example.com", "wrong-password")
    assert attempt(client, "me@example.com", PASSWORD).status_code == 429
    clock.now += 61
    assert attempt(client, "me@example.com", PASSWORD).status_code == 200
```

Know the limits: counters are per worker (Lesson 116), the key uses the connection's address (behind a proxy this needs `--proxy-headers` and a trusted `--forwarded-allow-ips`), and locking by username lets an attacker lock a victim out on purpose. Real systems combine per-IP limits, progressive delays and alerting, usually at the reverse proxy or API gateway.

</details>

---

## Challenge 10 ⭐⭐⭐ — a design question: make exports survive four workers

You deploy TaskDesk with `--workers 4` and the export-job status randomly returns `404` (you saw the transcript in Lesson 116). **Without writing the whole thing**, design the fix:

1. Where does the job's state live?
2. Who does the work, and how does a worker find work?
3. What changes in the API (if anything)?
4. What happens if a worker dies half-way through a job?
5. What do the tests look like?

<details>
<summary><b>Hint</b></summary>

State must live somewhere every process can see: the database. For "find work", think of a `status` column and a query that *claims* one queued row so that two workers can't take the same one (PostgreSQL has `SELECT ... FOR UPDATE SKIP LOCKED` for exactly this). Or hand the whole problem to an existing queue (Redis + a worker library) and keep only a status table in the database.

</details>

<details>
<summary><b>Solution (one good answer)</b></summary>

**State:** a `jobs` table (`id`, `kind`, `owner_id`, `payload` JSON, `status`, `result`, `error`, `created_at`, `started_at`, `finished_at`, `attempts`), created with an Alembic migration. `GET /jobs/{id}` becomes a `SELECT`, so any worker can answer it. **The API does not change**: still `202` + `Location` + polling, which is the benefit of having designed it as a resource in Lesson 112.

**Work:** run a separate worker process (same code base, different command, for example `python -m app.worker`). It loops: claim one row, run it, store the result.

```python
# a sketch of "claim one job" on PostgreSQL
claim = (
    select(Job)
    .where(Job.status == "queued")
    .order_by(Job.created_at)
    .limit(1)
    .with_for_update(skip_locked=True)      # other workers skip rows somebody has already locked
)
job = await session.scalar(claim)
if job is not None:
    job.status, job.started_at, job.attempts = "running", utcnow(), job.attempts + 1
    await session.commit()                   # the claim is visible to everyone now
```

SQLite does not support `SKIP LOCKED`; for local development a single worker is fine, which is another reason to run PostgreSQL in the compose stack.

**A worker dies:** the job stays `running` forever unless you plan for it. Store `started_at`; a periodic sweep re-queues jobs that have been `running` longer than a timeout (and increments `attempts`; after N attempts mark `failed`). This forces the work itself to be **idempotent** (running it twice must be harmless), the same property as Challenge 8.

**Tests:** (1) a unit test of the claim function with two sessions, asserting that two claims never return the same row (PostgreSQL only: mark it so it is skipped without a database); (2) the API tests from Lesson 112 stay unchanged because the contract is unchanged; (3) a test that a job stuck in `running` past the timeout is re-queued; (4) the Alembic guard test passes only if the migration exists.

**Alternative:** Celery, RQ, Dramatiq or Arq with Redis moves "find work" and "retry" into a library, leaving you the `jobs` status table for the API. More moving parts, fewer things to write. Either way, the lesson is the one from Lesson 116: **anything held in a Python variable belongs to one process.**

</details>

---

# ✅ Phase 6 Exit Checklist

Tick an item only if you could do it **without looking**, on a blank file. The ones you can't are your revision list.

**Pydantic (100 – 104)**
- [ ] Write a model with constraints (`Field`, `Annotated`), a validator for one field and one for the whole model, and read a `ValidationError` (`loc`, `msg`, `type`).
- [ ] Explain "validate once at the border" and why type hints alone don't protect you at runtime.
- [ ] Choose between `model_dump()`, `model_dump(mode="json")`, `model_dump_json()`, and between `exclude_unset`, `exclude_none`, `include`/`exclude`.
- [ ] Use `from_attributes`, `TypeAdapter`, `RootModel`, a generic model, `computed_field`, and a reusable `Annotated` type.
- [ ] Build a `BaseSettings` class with prefix, `.env`, `SecretStr`, a validator that rejects unsafe production config, and a cached accessor.

**FastAPI fundamentals (105 – 107)**
- [ ] Explain ASGI, Uvicorn, Starlette and FastAPI in one sentence each, and what the request does inside the framework.
- [ ] Declare path, query, header, cookie and body parameters; explain route order and why `/me` must come before `/{id}`.
- [ ] Split an API into `APIRouter`s with prefixes and tags; read the generated `/docs`.
- [ ] Design the Create / Read / Update model family, use `response_model`, and implement a correct `PATCH` (`exclude_unset`, and what to do about explicit `null`).

**Architecture of a request (108 – 112)**
- [ ] Write a dependency, a class dependency, a sub-dependency and a `yield` dependency; say when each is cached, and override one in a test.
- [ ] Write a pure ASGI middleware, explain middleware order, and what CORS does and does not protect.
- [ ] Build one consistent error envelope: domain exceptions, handlers, and the catch-all `500` that leaks nothing.
- [ ] Decide `def` versus `async def` for an endpoint, put blocking work in a thread, and add a timeout.
- [ ] Choose between `BackgroundTasks` and a real queue; implement `202` + `Location` + polling.

**Security, design, quality, delivery (113 – 116)**
- [ ] Hash passwords with Argon2id, issue and verify a JWT correctly (pinned algorithm, `exp`, string `sub`), and say what a JWT does *not* give you.
- [ ] Distinguish `401`, `403` and `404` for "not yours", and explain BOLA/IDOR with the line of code that prevents it.
- [ ] Apply REST resource naming, method semantics, status codes, pagination (offset vs cursor), versioning and deprecation headers.
- [ ] Write pytest tests with fixtures, parametrization, an app-per-test `TestClient`, a dependency override, and an async test; read a coverage report.
- [ ] Explain the router → service → model layering, N+1 and `selectinload`, why `expire_on_commit=False`, the Alembic workflow, and why in-memory state breaks with several workers.
- [ ] Read a Dockerfile and a compose file and explain every instruction.

**The capstone**
- [ ] TaskDesk runs, 47 tests pass, `alembic upgrade head` works on a fresh database.
- [ ] Challenges 1 – 5 done; at least two of 6 – 10 attempted.

**Explain-it-aloud questions** (two minutes each, to a rubber duck or a colleague)

1. A request arrives at `POST /api/v1/projects/1/tasks`. Walk through everything that happens, from the socket to the JSON, naming each layer.
2. Why does the same code serve tests, development and production, and what exactly differs?
3. A user reports "it was slow yesterday at 3 pm". Which tools from this phase do you reach for, in what order?
4. What can go wrong when you run two copies of the service? List at least four things that live in memory.

---

# 📌 Phase 6 Quick Reference

### Pydantic v2 in one screen

| I want to... | Write |
|--------------|-------|
| constrain a field | `name: Annotated[str, Field(min_length=1, max_length=100)]` |
| optional with a default | `note: str \| None = None` · mutable default: `Field(default_factory=list)` |
| validate one field | `@field_validator("email") @classmethod def f(cls, v): ...` |
| validate the whole model | `@model_validator(mode="after") def f(self) -> Self: ...` |
| parse data / JSON text | `Model.model_validate(d)` / `Model.model_validate_json(s)` |
| dump | `m.model_dump()` · `m.model_dump(mode="json")` · `m.model_dump_json()` |
| partial update data | `data.model_dump(exclude_unset=True)` |
| read from an ORM object | `model_config = ConfigDict(from_attributes=True)` |
| reject unknown input | `ConfigDict(extra="forbid")` |
| validate a non-model type | `TypeAdapter(list[int]).validate_python(...)` |
| settings from the environment | `class S(BaseSettings): model_config = SettingsConfigDict(env_prefix="APP_", env_file=".env")` |

### FastAPI in one screen

| I want to... | Write |
|--------------|-------|
| create the app | `app = FastAPI(title=..., lifespan=lifespan)` or a factory `create_app(settings)` |
| a route | `@router.get("/items/{item_id}", response_model=ItemRead, status_code=200)` |
| path / query / header | `item_id: int` · `q: Annotated[str \| None, Query(max_length=50)] = None` · `x: Annotated[str \| None, Header()] = None` |
| query model | `query: Annotated[TaskQuery, Query()]` |
| body | `data: ItemCreate` (a model parameter) |
| dependency | `Annotated[Session, Depends(get_session)]` · class dependency · `yield` dependency · `dependencies=[Depends(...)]` on a route/router/app |
| shared objects | `app.state.x = ...` in `lifespan`, read through `request.app.state` in a dependency |
| background work | `background: BackgroundTasks` → `background.add_task(fn, ...)` |
| error | `raise HTTPException(404, "...")` or a domain exception + `@app.exception_handler(...)` |
| middleware | pure ASGI class, `app.add_middleware(Cls)` (the **last added is the outermost**) |
| test | `with TestClient(app) as c: c.get(...)` · `app.dependency_overrides[dep] = fake` |

### Status codes you will actually use

| Code | When |
|------|------|
| 200 OK | successful read or update |
| 201 Created | successful `POST` that made a resource (add `Location` when useful) |
| 202 Accepted | work queued, not done yet (`Location` of the job) |
| 204 No Content | successful `DELETE`, no body |
| 304 / 412 / 428 | not modified / `If-Match` failed / `If-Match` required |
| 400 / 422 | malformed request / valid JSON but fails validation |
| 401 | not authenticated (send `WWW-Authenticate`) |
| 403 | authenticated but not allowed |
| 404 | not found, **or** "not yours" (don't reveal it exists) |
| 409 | conflict (duplicate e-mail, idempotency-key reuse) |
| 429 | too many requests (`Retry-After`) |
| 500 / 502 / 504 | our bug / bad upstream answer / upstream timeout |

### Security checklist for any endpoint

1. Is the caller **authenticated**? 2. Is the caller **allowed** to touch *this* object (not just this route)? 3. Does the response expose only what it should (`response_model`)? 4. Is every input validated (types, lengths, ranges)? 5. Are secrets out of the code, the logs and the responses? 6. Does failure look the same for "doesn't exist" and "not yours"?

### Commands (cmd)

```text
venv\Scripts\activate.bat                       activate the environment
pip install -r requirements-dev.txt             install everything
fastapi dev app/main.py                         development server (reload)
fastapi run app/main.py --port 8000 --proxy-headers     production-style server
python -m pytest -q                             all tests
python -m pytest -q --cov=app --cov-report=term-missing coverage
alembic revision --autogenerate -m "message"    new migration from model changes
alembic upgrade head                            apply migrations
alembic downgrade -1                            undo the last migration
alembic current / alembic history               where am I / what exists
docker compose up --build                       the whole stack
```

### Versions this phase was written against

`python 3.13`, `fastapi 0.143`, `starlette 1.7`, `pydantic 2.14`, `pydantic-settings`, `SQLAlchemy 2.x`, `alembic 1.20`, `PyJWT 2.15`, `pwdlib 0.3`, `pytest 9.1`, `pytest-asyncio 1.4`, `httpx2 2.13`. Libraries move; when something in a lesson behaves differently on your machine, check the installed versions first (`pip list`).

---

# 🌉 Bridge to Phase 7 — Data Structures & Algorithms

Phase 6 taught you to build **systems**. Phase 7 teaches you to reason about **the cost of the things inside them**. You have already met, in disguise, many of its ideas:

| You saw it in Phase 6 | The idea behind it | Phase 7 asks |
|-----------------------|--------------------|--------------|
| The N+1 problem: 3 projects = 4 queries, 3,000 = 3,001 | **Time complexity**: cost as a function of input size | How do I count the cost of a loop, and which growth rates are acceptable? |
| `?limit=20&offset=100000` gets slower, keyset pagination (`id > :after`) doesn't | **Searching**: scanning every row vs jumping straight to the right place | Linear search vs binary search; why sorted data and indexes change everything |
| `email` has a unique **index**; lookups by primary key are instant | **Trees** (B-trees) and **hash tables** | How does a dictionary find a key in about one step? How does an ordered index stay sorted? |
| `IdempotencyStore`, `JobManager._jobs`: a `dict` keyed by id | **Hash maps** | Collisions, load factors, why keys must be hashable |
| The login limiter's sliding window is a `deque`; the job queue is an `asyncio.Queue` | **Queues, deques, stacks** | FIFO/LIFO, amortised O(1) at both ends, when a list is the wrong tool |
| `Depends(...)` resolves sub-dependencies in the right order | **Graphs** and **topological sorting** | Directed acyclic graphs, cycle detection, ordering tasks that depend on each other |
| A job queue that should run urgent tasks first | **Heaps / priority queues** | How do I always get the smallest or largest item quickly? |
| Caching a result (`@lru_cache` on `get_settings`) | **Memoisation** and eviction policies | LRU caches, trade-offs between memory and time |
| `sorted(...)`, `ORDER BY priority DESC, id` | **Sorting** | Why `O(n log n)`, stable sorts, sorting by several keys |

One thought exercise to take with you: `list_tasks` filters by `project_id`, which has an index. Predict how its cost grows when a project goes from 100 tasks to 100,000, and what the index changes about that answer. Phase 7 gives you the vocabulary to answer it precisely.

Phase 7 has no web framework in it, only Python and careful thinking, and it is where the code you write in Phase 6 stops being "it works" and starts being "it works at ten thousand times the size".

*End of Phase 6.*
