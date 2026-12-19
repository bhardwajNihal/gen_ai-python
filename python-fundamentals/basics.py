

# print("hello")

# print("python fundamentals!\n-print statements\noutput\ninput\nvariables\ndatatypes\ntypecasting ")


# name = input("enter your name : ")
# age = int(input("enter your age : "))

# print(f"hello mr.  {name}, you are {age} years old, learning python for ai and ml")

# # datatypes
# A data type tells Python what kind of value it is storing and what operations can be performed on it.

# name = "Nihal"      # str
# age = 20            # int
# price = 99.5        # float
# is_active = True    # bool
# result = None       # NoneType
# ```

# Check a type:

# print(type(name))  # <class 'str'>
# ```

# Python is dynamically typed. You do not declare a variable’s type beforehand.

# value = 10
# value = "ten"
# ```

# This is allowed, but avoid changing a variable to an unrelated type.

# ---

# ## 2. Numeric Types

# ### Integer: `int`

# Whole numbers without decimals.

# age = 20
# score = -5
# year = 2026
# ```

# ### Float: `float`

# Numbers with decimals.

# price = 499.99
# rating = 4.5
# temperature = -2.7
# ```

# ### Arithmetic operators

# 10 + 3   # 13: addition
# 10 - 3   # 7: subtraction
# 10 * 3   # 30: multiplication
# 10 / 3   # 3.333...: division
# 10 // 3  # 3: floor division
# 10 % 3   # 1: remainder
# 2 ** 3   # 8: power
# ```

# - `/` always returns a float.
# - `//` gives the number of complete groups.
# - `%` gives the remaining amount.

# total_items = 17
# items_per_page = 5

# full_pages = total_items // items_per_page  # 3
# remaining = total_items % items_per_page    # 2
# ```

# ### Float precision

# Some decimal calculations are not stored exactly.

# 0.1 + 0.2  # 0.30000000000000004
# ```

# Round values for display:

# round(0.1 + 0.2, 2)  # 0.3
# ```

# ---

# ## 3. Strings: `str`

# A string is text inside quotes.

# name = "Nihal"
# course = 'Python'
# ```

# Strings can contain letters, spaces, numbers, and symbols.

# message = "Python 3.12 is useful."
# ```

# ### String indexing

# A string is ordered. Index positions start at `0`.

# word = "Python"

# word[0]    # "P"
# word[1]    # "y"
# word[-1]   # "n"
# word[0:3]  # "Pyt"
# word[3:]   # "hon"
# ```

# The final index in a slice is excluded.

# ### Strings are immutable

# You cannot modify one character directly.

# word = "python"

# # word[0] = "P"  # Error
# ```

# Create a new string instead:

# word = "P" + word[1:]
# ```

# ### Joining and formatting strings

# first_name = "Nihal"
# last_name = "Kumar"

# full_name = first_name + " " + last_name
# ```

# Use f-strings to include variables in text:

# name = "Nihal"
# score = 95

# message = f"{name} scored {score} marks."
# ```

# ### Common string methods

# text = "  Python Is Easy  "

# text.lower()                    # "  python is easy  "
# text.upper()                    # "  PYTHON IS EASY  "
# text.strip()                    # "Python Is Easy"
# text.replace("Easy", "Powerful")      # "Python is Powerful"
# text.split()                    # ["Python", "Is", "Easy"]
# text.startswith("  Py")         # True
# text.endswith("  ")             # True
# text.count("P")                 # 1
# ```


##########
# String methods usually return a new string; they do not change the original one.
##########
name = "nihal is a student"
print(name.upper())
print(name.replace("nihal", "rohit"))
print(name)

# text = "python"
# text.upper()

# print(text)  # python

# text = text.upper()
# print(text)  # PYTHON
# ```

# ### Escape characters

# "\n"  # New line
# "\t"  # Tab
# "\""  # Double quote inside a string
# ```

# print("Name: Nihal\nCourse: Python")
# ```

# ---

# ## 4. Boolean: `bool`

# A boolean has only two values:

# True
# False
# ```

# Booleans are commonly created through comparisons.

# 10 > 5      # True
# 10 < 5      # False
# 10 == 10    # True
# 10 != 5     # True
# 10 >= 10    # True
# 10 <= 9     # False
# ```

# - `=` assigns a value.
# - `==` compares two values.
# - `!=` means “not equal to.”

# ### Logical operators

# age >= 18 and has_id
# is_admin or is_owner
# not is_banned
# ```

# ### Truthy and falsy values

# Falsy values:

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

# Most other values are truthy.

# ---

# ## 5. `None`

# `None` means no value exists yet, or a value is intentionally absent.

# result = None
# ```

# It is different from `0`, `False`, and an empty string.

# score = 0       # A number exists
# active = False  # A boolean value exists
# name = ""       # Text exists but is empty
# result = None   # No value
# ```

# Check for `None` using `is`:

# if result is None:
#     print("No result found")
# ```

# ---

# ## 6. Type Conversion

# Conversion changes a value from one data type to another.

# int("25")        # 25
# float("3.14")    # 3.14
# str(99)          # "99"
# bool(1)          # True
# ```

# ### Input conversion

# `input()` always returns a string.

# age = input("Enter your age: ")
# print(type(age))  # str
# ```

# Convert before calculation:

# age = int(input("Enter your age: "))
# next_year_age = age + 1
# ```

# Invalid conversion raises an error:

# int("hello")  # ValueError
# ```

# ---

# ## 7. Lists: `list`

# A list stores multiple values in order.

# skills = ["Python", "SQL", "Git"]
# ```

# Properties:

# - Ordered
# - Mutable
# - Allows duplicates
# - Can contain different data types

# user = ["Nihal", 20, True]
# ```

# ### Access list items

# skills[0]       # "Python"
# skills[-1]      # "Git"
# skills[1:3]     # ["SQL", "Git"]
# ```

# ### Change a list

# skills[0] = "Python 3"
# ```

# ### Common list methods

# skills.append("Docker")             # Add one item
# skills.extend(["AWS", "Linux"])     # Add many items
# skills.insert(1, "JavaScript")      # Insert at index
# skills.remove("SQL")                # Remove by value
# skills.pop()                        # Remove and return final item
# skills.pop(0)                       # Remove and return item by index
# skills.clear()                      # Remove all items
# ```

# len(skills)             # Number of items
# "Python" in skills      # Membership check
# skills.sort()           # Sort original list
# sorted(skills)          # Return a new sorted list
# ```

# ### List copying

# a = [1, 2]
# b = a

# b.append(3)

# print(a)  # [1, 2, 3]
# ```

# `a` and `b` refer to the same list.

# Create a separate copy:

# a = [1, 2]
# b = a.copy()
# ```

# ---

# ## 8. Tuples: `tuple`

# A tuple is similar to a list, but cannot be changed after creation.

# coordinates = (19.0760, 72.8777)
# ```

# Properties:

# - Ordered
# - Immutable
# - Allows duplicates

# coordinates[0]  # 19.076
# ```

# Tuple unpacking:

# point = (10, 20)

# x, y = point
# ```

# One-item tuple:

# single_item = ("Python",)
# ```

# Use tuples for fixed values such as coordinates, RGB colours, and configuration values.

# ---

# ## 9. Sets: `set`

# A set stores unique values.

# skills = {"Python", "SQL", "Python"}

# print(skills)  # {"Python", "SQL"}
# ```

# Properties:

# - Unordered
# - Mutable
# - No duplicate values
# - Cannot use indexes

# Create an empty set:

# skills = set()
# ```

# `{}` creates an empty dictionary, not a set.

# ### Common set methods

# skills.add("Git")
# skills.remove("SQL")      # Error if absent
# skills.discard("Java")    # No error if absent
# ```

# ### Set operations

# required = {"Python", "SQL", "Git"}
# current = {"Python", "SQL"}

# required | current  # Union: all unique values
# required & current  # Intersection: common values
# required - current  # Difference: missing from current
# required ^ current  # In either set, but not both
# ```

# Use a set for unique tags, visited URLs, completed IDs, or removing duplicates.

# ---

# ## 10. Dictionaries: `dict`

# A dictionary stores data as key-value pairs.

# user = {
#     "name": "Nihal",
#     "age": 20,
#     "is_student": True
# }
# ```

# Properties:

# - Keys are unique.
# - Keys must be immutable, usually strings or integers.
# - Values can be any type.
# - Dictionaries are mutable.
# - Modern Python preserves insertion order.

# ### Access values

# user["name"]               # "Nihal"
# user.get("email")          # None if absent
# user.get("email", "N/A")   # Custom default
# ```

# `user["email"]` raises a `KeyError` if the key does not exist. `.get()` is safer for optional data.

# ### Add, update, and remove values

# user["city"] = "Mumbai"    # Add
# # user["age"] = 21           # Update

# del user["is_student"]     # Delete
# user.pop("city")           # Delete and return value
# ```

# ### Dictionary views

# user.keys()
# user.values()
# user.items()
# ```

# "name" in user             # True: checks keys
# "Nihal" in user.values()   # True: checks values
# ```

# ### Nested data

# profile = {
#     "name": "Nihal",
#     "skills": ["Python", "AI"],
#     "location": {
#         "city": "Mumbai",
#         "country": "India"
#     }
# }

# profile["skills"][0]            # "Python"
# profile["location"]["city"]     # "Mumbai"
# ```

# Dictionaries and lists are the main Python structures used for JSON, APIs, and AI-tool responses.

# ---

# ## 11. JSON and Python Mapping

# | JSON | Python |
# |---|---|
# | Object `{}` | Dictionary `dict` |
# | Array `[]` | List `list` |
# | String | `str` |
# | Number | `int` or `float` |
# | `true` / `false` | `True` / `False` |
# | `null` | `None` |

# ---

# ## 12. Mutable vs Immutable Types

# ### Mutable: can change after creation

# ```text
# list, dict, set
# ```

# ### Immutable: cannot change after creation

# ```text
# int, float, bool, str, tuple, None
# ```

# Example:

# name = "Nihal"
# name = "Aman"
# ```

# The original string is not changed. Python creates a new string and makes `name` refer to it.

# ---

# ## 13. Choosing the Correct Type

# names = ["Asha", "Ravi"]                 # List: ordered items
# coordinates = (19.07, 72.87)             # Tuple: fixed ordered values
# tags = {"python", "ai", "api"}            # Set: unique values
# user = {"name": "Nihal", "age": 20}       # Dictionary: labelled values
# ```

# Use:

# - `str` for text.
# - `int` for counts, indexes, and whole values.
# - `float` for decimal values.
# - `bool` for true/false states.
# - `None` for missing or not-yet-available values.
# - `list` for ordered, changeable collections.
# - `tuple` for fixed ordered collections.
# - `set` for unique items.
# - `dict` for labelled, structured data.