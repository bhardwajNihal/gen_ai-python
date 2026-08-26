# # Lesson 3: Conditionals in Python

# ## 1. Purpose of Conditionals

# Conditionals let a program make decisions.

# ```python
# age = 20

# if age >= 18:
#     print("Adult")
# ```

# A condition produces either `True` or `False`.

# ```python
# age >= 18  # True
# ```

# Python runs the indented block only when the condition is `True`.

# ---

# ## 2. Comparison Operators

# ```python
# a == b  # Equal to
# a != b  # Not equal to
# a > b   # Greater than
# a < b   # Less than
# a >= b  # Greater than or equal to
# a <= b  # Less than or equal to
# ```

# Examples:

# ```python
# score = 75

# score >= 40  # True
# score == 100 # False
# score != 0   # True
# ```

# Important:

# ```python
# age = 18    # Assignment: store 18 in age
# age == 18   # Comparison: ask whether age is 18
# ```

# ---

# ## 3. `if`, `elif`, and `else`

# ```python
# score = 75

# if score >= 90:
#     print("Grade A")
# elif score >= 75:
#     print("Grade B")
# elif score >= 40:
#     print("Pass")
# else:
#     print("Fail")
# ```

# Rules:

# - `if` starts a condition.
# - `elif` means “otherwise, if.”
# - `else` runs when every earlier condition is false.
# - Only the first matching branch runs.
# - Every `if`, `elif`, and `else` line ends with `:`.
# - The code inside each branch must be indented.

# Order matters:

# ```python
# score = 95

# if score >= 40:
#     print("Pass")
# elif score >= 90:
#     print("Grade A")
# ```

# This prints `Pass`, because the first condition is already true. Put more specific conditions first.

# Correct version:

# ```python
# if score >= 90:
#     print("Grade A")
# elif score >= 40:
#     print("Pass")
# ```

# ---

# ## 4. Indentation

# Indentation defines a code block.

# ```python
# if True:
#     print("Inside the block")

# print("Outside the block")
# ```

# Use four spaces for indentation. Do not mix tabs and spaces.

# Wrong:

# ```python
# if True:
# print("Error")
# ```

# ---

# ## 5. Logical Operators

# Logical operators combine or reverse conditions.

# ### `and`

# Both conditions must be true.

# ```python
# age = 20
# has_id = True

# if age >= 18 and has_id:
#     print("Entry allowed")
# ```

# ### `or`

# At least one condition must be true.

# ```python
# is_admin = False
# is_owner = True

# if is_admin or is_owner:
#     print("Edit allowed")
# ```

# ### `not`

# Reverses a boolean value.

# ```python
# is_banned = False

# if not is_banned:
#     print("Access allowed")
# ```

# ### Short-circuit behaviour

# Python may stop checking as soon as it knows the result.

# ```python
# False and anything  # False; Python need not check anything
# True or anything    # True; Python need not check anything
# ```

# This is useful for safe checks:

# ```python
# user = None

# if user is not None and user["is_admin"]:
#     print("Admin")
# ```

# Python checks `user is not None` first. It does not try `user["is_admin"]` when `user` is `None`.

# ---

# ## 6. Truthy and Falsy Values

# Conditions do not always need `== True`.

# ```python
# if is_logged_in:
#     print("Welcome")
# ```

# Falsy values:

# ```python
# False
# None
# 0
# 0.0
# ""
# []
# ()
# {}
# set()
# ```

# Example:

# ```python
# tasks = []

# if tasks:
#     print("Tasks exist")
# else:
#     print("No tasks")
# ```

# Avoid unnecessary comparisons:

# ```python
# # Less clear
# if is_logged_in == True:

# # Clear
# if is_logged_in:
# ```

# ---

# ## 7. Membership Tests

# Use `in` and `not in` to check whether a value exists in a collection or string.

# ```python
# skills = ["Python", "SQL"]

# if "Python" in skills:
#     print("Python found")

# if "Java" not in skills:
#     print("Java not found")
# ```

# ```python
# email = "user@example.com"

# if "@" in email:
#     print("Possibly valid email")
# ```

# For a dictionary, `in` checks keys.

# ```python
# user = {"name": "Nihal", "age": 20}

# "name" in user           # True
# "Nihal" in user          # False
# "Nihal" in user.values() # True
# ```

# ---

# ## 8. Identity Tests

# Use `is` and `is not` mainly when checking for `None`.

# ```python
# result = None

# if result is None:
#     print("No result available")

# if result is not None:
#     print("Result available")
# ```

# Use `==` to compare values. Do not normally use `is` for strings, numbers, or lists.

# ---

# ## 9. Nested Conditionals

# A conditional inside another conditional is called nesting.

# ```python
# is_logged_in = True
# is_admin = False

# if is_logged_in:
#     if is_admin:
#         print("Admin dashboard")
#     else:
#         print("User dashboard")
# else:
#     print("Please log in")
# ```

# Use nesting only when the inner condition depends on the outer condition. Avoid excessive nesting because it makes code hard to read.

# ---

# ## 10. Conditional Expressions

# A conditional expression is a short one-line decision.

# ```python
# age = 20

# status = "Adult" if age >= 18 else "Minor"
# ```

# Use it only for simple conditions.

# ---

# ## 11. `pass`

# `pass` is a placeholder. It does nothing.

# ```python
# if user_is_admin:
#     pass
# else:
#     print("Access denied")
# ```

# It is useful when planning code that will be added later.

# ---

# ## 12. `match` and `case` (Python 3.10+)

# Use `match` when comparing one value against several fixed options.

# ```python
# command = "start"

# match command:
#     case "start":
#         print("Starting")
#     case "stop":
#         print("Stopping")
#     case "help":
#         print("Showing help")
#     case _:
#         print("Unknown command")
# ```

# `case _` is the default case, similar to `else`.

# Use `if`/`elif` for ranges and complex conditions. Use `match` for fixed known choices.

# ---

# ## 13. Common Mistakes

# ```python
# if age = 18:  # Wrong: = assigns

# if age == 18:  # Correct: == compares
# ```

# ```python
# age = input("Age: ")

# if age >= 18:  # Wrong: input is text
# ```

# ```python
# age = int(input("Age: "))

# if age >= 18:  # Correct
#     print("Adult")
# ```

# ```python
# if name:  # Checks that name is not empty
#     print("Name entered")
# ```

# ```python
# if name == "":  # Explicitly checks for an empty string
#     print("Name is empty")
# ```