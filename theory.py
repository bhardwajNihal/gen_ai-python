# Python Foundation Notes

## 1. Python Basics

### What Python does

- A program is a sequence of instructions.
- Python normally runs code from top to bottom.
- Python is case-sensitive: `name`, `Name`, and `NAME` are different.
- Indentation defines code blocks. Use four spaces per level.

if True:
    print("This line is inside the if block.")
```

### Output: `print()`

print("Hello")
print(10 + 5)
print("Age:", 20)
```

- Text must be inside quotes.
- `print()` displays values; it does not return a useful result.

### Variables

name = "Nihal"
age = 20
score = score + 10
```

- `=` means assign/store a value.
- Use descriptive `snake_case` names: `user_name`, `total_price`.
- Names cannot start with a number or contain spaces/hyphens.
- Avoid overwriting built-in names such as `list`, `str`, `type`, or `sum`.

### Comments

# This is a comment
```

### Input

name = input("Enter your name: ")
age = int(input("Enter your age: "))
```

- `input()` always returns text (`str`).
- Convert it with `int()` or `float()` before calculations.

### Imports

import math
print(math.sqrt(25))

from datetime import date
print(date.today())
```

- A module is a Python file containing reusable code.
- A package is a collection of related modules.

---

## 2. Data Types

### Basic types

name = "Nihal"       # str: text
age = 20             # int: whole number
price = 99.5         # float: decimal number
is_active = True     # bool: True or False
result = None        # no value / not available
```

print(type(name))  # <class 'str'>
```

Python is dynamically typed: a variable can later hold a different type, though this should be avoided unless necessary.

### Numbers

10 + 3   # 13
10 - 3   # 7
10 * 3   # 30
10 / 3   # 3.333...
10 // 3  # 3, floor division
10 % 3   # 1, remainder
2 ** 3   # 8, power
```

- `/` always produces a float.
- Use `//` for full groups/pages.
- Use `%` to check the remainder.
- Floating-point values can have tiny precision errors.

round(0.1 + 0.2, 2)  # 0.3
```

### Strings

text = "Python"
```

Strings are ordered and immutable.

text[0]     # "P"
text[-1]    # "n"
text[0:3]   # "Pyt"
text[3:]    # "hon"
```

Common methods:

text.lower()
text.upper()
text.strip()
text.replace("Python", "AI")
text.split()
text.startswith("Py")
text.endswith("on")
```

String formatting:

name = "Nihal"
score = 95

message = f"{name} scored {score}."
```

Useful escape characters:

"\n"  # new line
"\t"  # tab
"\""  # double quote inside text
```

### Booleans and comparisons

10 > 5     # True
10 < 5     # False
10 == 10   # True
10 != 5    # True
10 >= 10   # True
10 <= 9    # False
```

- `=` assigns.
- `==` compares values.
- `is` checks whether two names refer to the same object. Mainly use it with `None`.

if result is None:
    print("No result")
```

### Truthy and falsy values

Falsy values include:

False
None
0
0.0
""
[]
()
{}
set()
```

Most other values are truthy.

### Type conversion

int("25")       # 25
float("3.14")   # 3.14
str(99)         # "99"
bool(1)         # True
```

Invalid conversion raises an error:

int("hello")  # ValueError
```

---

## 3. Collections

### Lists

A list is ordered, mutable, and allows duplicates.

skills = ["Python", "SQL", "Git"]
```

skills[0]       # first item
skills[-1]      # last item
skills[1:3]     # slice
```

Common list methods:

skills.append("Docker")          # add one item
skills.extend(["AWS", "Linux"])  # add many items
skills.insert(1, "JavaScript")   # add at an index
skills.remove("SQL")             # remove by value
skills.pop()                     # remove and return last item
skills.pop(0)                    # remove and return by index
skills.clear()                   # remove all items
```

len(skills)
"Python" in skills
skills.sort()          # changes original list
sorted(skills)         # returns a new sorted list
```

List copying:

a = [1, 2]
b = a          # both names point to the same list
c = a.copy()   # independent shallow copy
```

### Tuples

A tuple is ordered and immutable.

point = (10, 20)
```

x, y = point  # unpacking
```

A one-item tuple needs a trailing comma:

single = ("Python",)
```

Use tuples for fixed data such as coordinates, RGB values, or constant options.

### Sets

A set stores unique values and does not support indexing.

skills = {"Python", "SQL", "Python"}
# {"Python", "SQL"}
```

skills.add("Git")
skills.discard("Java")  # no error if missing
skills.remove("SQL")    # error if missing
```

Set operations:

a | b  # union: all unique items
a & b  # intersection: common items
a - b  # difference: in a but not b
a ^ b  # symmetric difference: in either, not both
```

Use `set()` for an empty set. `{}` creates an empty dictionary.

### Dictionaries

A dictionary stores key-value pairs.

user = {
    "name": "Nihal",
    "age": 20,
    "skills": ["Python", "AI"]
}
```

user["name"]                  # direct access; error if key is absent
user.get("email")             # returns None if absent
user.get("email", "Unknown")  # custom default
```

user["city"] = "Mumbai"  # add
user["age"] = 21         # update
del user["age"]          # delete
user.pop("city")         # delete and return value
```

user.keys()
user.values()
user.items()
```

- Dictionary keys must be unique and immutable.
- `key in dictionary` checks keys, not values.
- Dictionaries are commonly used for API and JSON data.

### JSON to Python mapping

| JSON             | Python           |
| ---------------- | ---------------- |
| object `{}`      | `dict`           |
| array `[]`       | `list`           |
| string           | `str`            |
| number           | `int` or `float` |
| `true` / `false` | `True` / `False` |
| `null`           | `None`           |

### Mutable vs immutable

Mutable:

```text
list, dict, set
```

Immutable:

```text
int, float, bool, str, tuple, None
```

---

## 4. Conditionals

Conditionals let a program make decisions.

age = 20

if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")
```

Rules:

- `if` starts the condition.
- `elif` means “otherwise, if.”
- `else` runs when every earlier condition is false.
- Only the first matching branch runs.
- Every condition block needs indentation.

### Logical operators

age >= 18 and has_id
is_admin or is_owner
not is_banned
```

if age >= 18 and country == "India":
    print("Allowed")
```

### Membership and identity

"Python" in skills
"Java" not in skills
value is None
value is not None
```

### Nested conditions

if is_logged_in:
    if is_admin:
        print("Admin dashboard")
```

Avoid deeply nested conditions when a simpler structure is possible.

### Conditional expression

status = "Adult" if age >= 18 else "Minor"
```

Use this only for short, clear decisions.

---

## 5. Loops

Loops repeat work.

### `for` loop

Use `for` when iterating through an iterable: list, string, tuple, set, dictionary, or range.

for skill in ["Python", "SQL", "Git"]:
    print(skill)
```

### `range()`

range(5)        # 0, 1, 2, 3, 4
range(2, 6)     # 2, 3, 4, 5
range(0, 10, 2) # 0, 2, 4, 6, 8
```

for number in range(1, 6):
    print(number)
```

The stop value is excluded.

### Dictionary loops

for key in user:
    print(key)

for value in user.values():
    print(value)

for key, value in user.items():
    print(key, value)
```

### `enumerate()`

Use it when you need both index and item.

skills = ["Python", "SQL"]

for index, skill in enumerate(skills, start=1):
    print(index, skill)
```

### `zip()`

Use it to iterate through multiple collections together.

names = ["Asha", "Ravi"]
scores = [90, 85]

for name, score in zip(names, scores):
    print(name, score)
```

### `while` loop

Use `while` when repetition should continue until a condition changes.

count = 1

while count <= 5:
    print(count)
    count += 1
```

Avoid infinite loops. The condition must eventually become false.

### Loop controls

break     # leave the loop immediately
continue  # skip the rest of the current iteration
pass      # placeholder; does nothing
```

for number in range(10):
    if number == 5:
        break
```

### Loop `else`

`else` runs only if the loop finishes normally, without `break`.

for number in [1, 2, 3]:
    if number == 5:
        break
else:
    print("5 was not found")
```

---

## 6. Functions

A function groups reusable instructions.

def greet():
    print("Hello")
```

Call it:

greet()
```

### Parameters and arguments

def greet(name):
    print(f"Hello, {name}")

greet("Nihal")
```

- Parameter: variable in the function definition.
- Argument: actual value passed when calling the function.

### Return values

def add(a, b):
    return a + b

total = add(5, 3)
```

- `return` sends a value back to the caller.
- `print()` only displays a value.
- A function without `return` returns `None`.

### Default and keyword arguments

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

greet("Nihal")
greet("Nihal", "Hi")
greet(name="Nihal", greeting="Welcome")
```

### `*args` and `**kwargs`

def total(*numbers):
    return sum(numbers)

def show_user(**details):
    print(details)
```

- `*args` collects extra positional arguments into a tuple.
- `**kwargs` collects extra keyword arguments into a dictionary.

### Scope

global_value = "outside"

def example():
    local_value = "inside"
```

- Local variables exist only inside their function.
- A function can read a global variable.
- Avoid changing global variables with `global`; prefer passing values and returning results.

### Type hints

def add(a: int, b: int) -> int:
    return a + b
```

Type hints improve readability and editor support. Python does not enforce them automatically.

### Lambda functions

A lambda is a short, one-expression function.

square = lambda number: number ** 2
```

Use normal `def` functions for anything non-trivial.

### Recursion

A recursive function calls itself.

def countdown(number):
    if number == 0:
        return
    print(number)
    countdown(number - 1)
```

A recursive function needs a base case, otherwise it never stops.

---

## 7. Comprehensions

Comprehensions create collections in a compact form.

### List comprehension

squares = [number ** 2 for number in range(1, 6)]
```

Equivalent loop:

squares = []

for number in range(1, 6):
    squares.append(number ** 2)
```

### Filtered comprehension

even_numbers = [number for number in range(10) if number % 2 == 0]
```

### Dictionary comprehension

squares = {number: number ** 2 for number in range(1, 6)}
```

### Set comprehension

lengths = {len(word) for word in ["AI", "Python", "Code"]}
```

### Generator expression

squares = (number ** 2 for number in range(1_000_000))
```

Use comprehensions when they are simple and readable. Use regular loops for complex logic, multiple conditions, or side effects.

---

## 8. Iterators and Generators

### Iterable and iterator

An iterable is an object you can loop over: list, string, tuple, dictionary, set, or range.

numbers = [1, 2, 3]
iterator = iter(numbers)

next(iterator)  # 1
next(iterator)  # 2
```

An iterator produces one item at a time and is exhausted after the final item.

### Generators

A generator is a memory-efficient iterator created with `yield`.

def count_up_to(limit):
    current = 1

    while current <= limit:
        yield current
        current += 1
```

for number in count_up_to(3):
    print(number)
```

- `return` ends a function completely.
- `yield` pauses the function, saves its state, and produces a value.
- Generators are lazy: values are produced only when needed.
- A generator cannot be reused after exhaustion; create a new one.

Use generators for large files, large datasets, paginated API results, and streams of data.

### `yield from`

def combined():
    yield from [1, 2, 3]
    yield from [4, 5]
```

It yields values from another iterable or generator.

---

## 9. Decorators

A decorator modifies or adds behaviour to a function without changing its original code.

Functions are first-class objects: they can be stored in variables, passed to functions, and returned from functions.

from functools import wraps

def log_calls(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"Calling {function.__name__}")
        return function(*args, **kwargs)
    return wrapper

@log_calls
def add(a, b):
    return a + b

add(2, 3)
```

`@log_calls` is equivalent to:

add = log_calls(add)
```

Use decorators for logging, timing, authentication, validation, retries, caching, and access control.

Always use `@wraps(function)` in real decorators. It preserves the original function’s name and documentation.

---

## 10. Object-Oriented Programming (OOP)

### Class and object

- A class is a blueprint.
- An object is an instance created from that blueprint.

class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

user_1 = User("Nihal", 20)
```

### `self`

`self` refers to the current object.

class User:
    def introduce(self):
        return f"I am {self.name}"
```

### Instance attributes and class attributes

class User:
    platform = "My App"  # class attribute: shared

    def __init__(self, name):
        self.name = name  # instance attribute: unique per object
```

### Instance methods

class Account:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
```

### Inheritance

A child class can reuse and extend a parent class.

class Animal:
    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return "Bark"
```

This is method overriding: the child replaces inherited behaviour.

### `super()`

Use `super()` to call a parent method.

class Employee:
    def __init__(self, name):
        self.name = name

class Developer(Employee):
    def __init__(self, name, language):
        super().__init__(name)
        self.language = language
```

### Encapsulation

Python uses conventions rather than strict private fields.

self._internal_value   # internal-use convention
self.__secret          # name-mangled attribute
```

Use properties to control access or validation.

class User:
    def __init__(self, age):
        self.age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value
```

### Class methods and static methods

class User:
    total_users = 0

    @classmethod
    def get_total_users(cls):
        return cls.total_users

    @staticmethod
    def is_valid_age(age):
        return age >= 0
```

- Instance method: works with one object; receives `self`.
- Class method: works with the class; receives `cls`.
- Static method: utility function placed inside the class; receives neither.

### Special methods

class User:
    def __str__(self):
        return "User object"

    def __repr__(self):
        return "User(...)"
```

- `__str__` controls readable output for `print(object)`.
- `__repr__` is useful for debugging.
- `__len__`, `__eq__`, `__iter__`, and others define built-in behaviour.

### Composition

Composition means one object contains or uses another object.

class Engine:
    def start(self):
        return "Engine started"

class Car:
    def __init__(self):
        self.engine = Engine()
```

Prefer composition when an object “has a” relationship; use inheritance for a genuine “is a” relationship.

---

## 11. Files

Use `with` to open files. It closes the file automatically, even if an error occurs.

with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

### File modes

| Mode  | Meaning                              |
| ----- | ------------------------------------ |
| `"r"` | Read; file must exist                |
| `"w"` | Write; creates or overwrites file    |
| `"a"` | Append; creates file if absent       |
| `"x"` | Create; error if file already exists |
| `"b"` | Binary mode                          |
| `"t"` | Text mode; default                   |

### Reading

file.read()       # entire file as one string
file.readline()   # one line
file.readlines()  # list of lines
```

Memory-efficient reading:

with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

### Writing

with open("output.txt", "w", encoding="utf-8") as file:
    file.write("Hello\n")
```

### `pathlib`

from pathlib import Path

path = Path("data") / "users.json"
```

`pathlib` is safer and clearer than manually joining paths with strings.

### JSON files

import json

data = {"name": "Nihal", "skills": ["Python", "AI"]}

with open("user.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2)

with open("user.json", encoding="utf-8") as file:
    loaded_data = json.load(file)
```

- `json.dump()` writes Python data to a JSON file.
- `json.load()` reads JSON into Python data.

---

## 12. Exception Handling

An exception is an error that happens while a program is running.

try:
    age = int(input("Age: "))
except ValueError:
    print("Enter a valid whole number.")
```

### Full structure

try:
    result = 10 / number
except ZeroDivisionError:
    print("Cannot divide by zero.")
except TypeError:
    print("Invalid type.")
else:
    print("Success:", result)
finally:
    print("This always runs.")
```

- `try`: code that may fail.
- `except`: handles a specific error.
- `else`: runs only if no exception occurs.
- `finally`: runs whether an error occurs or not.

Catch specific exceptions. Avoid this:

except:
    pass
```

It hides useful errors.

### Raising exceptions

def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
```

### Custom exceptions

class InvalidAgeError(ValueError):
    pass
```

Common exceptions:

```text
ValueError       Correct type, invalid value
TypeError        Invalid operation or wrong type
KeyError         Dictionary key missing
IndexError       List/tuple index missing
FileNotFoundError File does not exist
ZeroDivisionError Division by zero
ImportError      Import failed
AttributeError   Object does not have requested attribute
```

---

## 13. Multithreading, Multiprocessing, and the GIL

### Process vs thread

- A process is an independent running program with separate memory.
- A thread is a smaller execution path inside one process.
- Threads in one process share memory.
- Processes need more startup time and memory than threads.

### The GIL

In standard CPython, the Global Interpreter Lock (GIL) allows only one thread to execute Python bytecode at a time.

Result:

- Threads are useful for I/O-bound tasks.
- Threads do not usually speed up CPU-bound Python calculations.
- Multiple processes can use multiple CPU cores.

### I/O-bound vs CPU-bound

I/O-bound tasks spend time waiting:

```text
HTTP/API requests, database calls, files, downloads, waiting for users
```

Use threads or `asyncio`.

CPU-bound tasks spend time calculating:

```text
large calculations, image/video processing, machine-learning preprocessing
```

Use multiprocessing.

### Threads

from concurrent.futures import ThreadPoolExecutor

def fetch_data(url):
    # Make a network request
    return url

urls = ["url_1", "url_2"]

with ThreadPoolExecutor(max_workers=5) as executor:
    results = list(executor.map(fetch_data, urls))
```

Threads can cause race conditions when multiple threads change shared data at the same time.

from threading import Lock

lock = Lock()

with lock:
    # safely change shared data
    pass
```

Avoid holding locks longer than necessary. Poor lock design can cause deadlocks.

### Multiprocessing

from multiprocessing import Process

def work():
    print("Working")

if __name__ == "__main__":
    process = Process(target=work)
    process.start()
    process.join()
```

On Windows, use `if __name__ == "__main__":` when starting processes.

For simpler CPU-bound parallel work:

from concurrent.futures import ProcessPoolExecutor
```

Processes do not share normal Python variables. Use returned values, queues, pipes, or shared-memory tools to communicate.

---

## 14. Asyncio

`asyncio` handles many waiting tasks efficiently in one thread using an event loop.

It is useful for concurrent API calls, agent tools, database calls, web scraping, and network I/O.

### Coroutines

import asyncio

async def fetch_data():
    await asyncio.sleep(1)
    return "Data"
```

- Calling `fetch_data()` creates a coroutine object.
- It does not run until it is awaited or scheduled as a task.
- `await` pauses the current coroutine and lets the event loop work on other tasks.

### Running async code

async def main():
    result = await fetch_data()
    print(result)

asyncio.run(main())
```

### Concurrent tasks

async def main():
    task_1 = asyncio.create_task(fetch_data())
    task_2 = asyncio.create_task(fetch_data())

    result_1 = await task_1
    result_2 = await task_2
```

Or:

results = await asyncio.gather(fetch_data(), fetch_data())
```

### Important rule: do not block the event loop

Wrong:

import time

async def task():
    time.sleep(2)  # blocks all async tasks
```

Correct:

async def task():
    await asyncio.sleep(2)
```

Use async libraries for asynchronous work. A normal blocking library call blocks the event loop.

For a blocking function that cannot be replaced:

result = await asyncio.to_thread(blocking_function)
```

### Timeouts

result = await asyncio.wait_for(fetch_data(), timeout=5)
```

### Semaphores: limit concurrency

Useful when APIs have rate limits.

semaphore = asyncio.Semaphore(5)

async def limited_fetch(url):
    async with semaphore:
        return await fetch_data()
```

### Threading vs multiprocessing vs asyncio

| Tool            | Best for                                        | Main limitation                          |
| --------------- | ----------------------------------------------- | ---------------------------------------- |
| Threading       | Blocking I/O, existing synchronous libraries    | GIL limits CPU-bound Python work         |
| Multiprocessing | CPU-bound work, multiple CPU cores              | Higher memory and communication overhead |
| Asyncio         | Many concurrent I/O tasks using async libraries | Blocking code freezes the event loop     |

### Key distinction

- Concurrency: tasks make progress during overlapping time periods.
- Parallelism: tasks literally execute at the same time on different CPU cores.
- `asyncio` provides concurrency, not CPU parallelism.
- Multiprocessing provides real CPU parallelism.
