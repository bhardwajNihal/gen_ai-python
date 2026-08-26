# # Lesson 4: Loops 

# ## 1. Purpose of Loops

# Loops repeat code.

# Use a `for` loop when iterating through items in a collection.


# skills =", "SQL", "Git"]

# for skill in skills:
#     print(skill)
# ```

# Use a `while` loop when repetition should continue until a condition becomes false.


# count = 1

# while count <= 3:
#     print(count)
#     count += 1
# ```

# ---

# ## 2. Iterables

# An iterable is an object that can provide items one by one.

# Common iterables:

# ```text
# list, tuple, string, set, dictionary, range
# ```


# for letter i":
#     print(letter)
# ```


# for number in (10, 20, 30):
#     print(number)
# ```

# Sets have no guaranteed useful order:


# for tag in", "ai", "api"}:
#     print(tag)
# ```

# ---

# ## 3. `for` Loops

# Basic syntax:


# for item in collection:
#     # Repeated code
# ```

# Example:


# prices = [100, 250, 400]

# for price in prices:
#     print(price)
# ```

# The loop variable (`price`) receives one item at a time.

# ---

# ## 4. `range()`

# `range()` creates a sequence of integers, commonly used to repeat code a known number of times.


# range(5)         # 0, 1, 2, 3, 4
# range(2, 6)      # 2, 3, 4, 5
# range(0, 10, 2)  # 0, 2, 4, 6, 8
# range(10, 0, -1) # 10, 9, 8, ..., 1
# ```

# The stop value is excluded.


# for number in range(1, 6):
#     print(number)
# ```

# Output:

# ```text
# 1
# 2
# 3
# 4
# 5
# ```

# ---

# ## 5. `enumerate()`

# Use `enumerate()` when you need both an index and an item.


# skills =", "SQL", "Git"]

# for index, skill in enumerate(skills):
#     print(index, skill)
# ```

# Start numbering at `1` when presenting a user-friendly list.


# for position, skill in enumerate(skills, start=1):
#     print(f"{position}. {skill}")
# ```

# ---

# ## 6. `zip()`

# Use `zip()` to loop through multiple collections together.


# names = ["Asha", "Ravi"]
# scores = [90, 85]

# for name, score in zip(names, scores):
#     print(f"{name}: {score}")
# ```

# `zip()` stops when the shortest collection ends.

# ---

# ## 7. Looping Through Dictionaries


# user = {
#     "name": "Nihal",
#     "age": 20,
#     "city": "Mumbai"
# }
# ```

# Loop through keys:


# for key in user:
#     print(key)
# ```

# Loop through values:


# for value in user.values():
#     print(value)
# ```

# Loop through both keys and values:


# for key, value in user.items():
#     print(f"{key}: {value}")
# ```

# ---

# ## 8. `while` Loops

# A `while` loop repeats as long as its condition is true.


# count = 1

# while count <= 5:
#     print(count)
#     count += 1
# ```

# The condition must eventually become false. Otherwise, the loop becomes infinite.

# Wrong:


# count = 1

# while count <= 5:
#     print(count)
# ```

# # Correct:


# count = 1

# while count <= 5:
#     print(count)
#     count += 1
# ```

# Example: keep asking until valid input is received.


# password = ""

# while password !123":
#     password = input("Enter password: ")

# print("Access granted")
# ```

# ---

# ## 9. `break`

# `break` immediately stops the nearest loop.


# for number in range(1, 11):
#     if number == 5:
#         break
#     print(number)
# ```

# Output:

# ```text
# 1
# 2
# 3
# 4
# ```

# Use `break` when the desired item has been found or when continuation is unnecessary.

# ---

# ## 10. `continue`

# `continue` skips the rest of the current iteration and moves to the next item.


# for number in range(1, 6):
#     if number == 3:
#         continue
#     print(number)
# ```

# Output:

# ```text
# 1
# 2
# 4
# 5
# ```

# ---

# ## 11. `pass`

# `pass` does nothing. It is used as a placeholder.


# for item in items:
#     if item == "skip":
#         pass
#     else:
#         print(item)
# ```

# Usually, `continue` is more useful when you want to skip an item.

# ---

# ## 12. Loop `else`

# A loop can have an `else` block. It runs only if the loop finishes without `break`.


# numbers = [1, 2, 3]

# for number in numbers:
#     if number == 5:
#         break
# else:
#     print("5 was not found")
# ```

# This is useful for search operations.


# users = ["Asha", "Ravi", "Nihal"]
# target = "Nihal"

# for user in users:
#     if user == target:
#         print("User found")
#         break
# else:
#     print("User not found")
# ```

# ---

# ## 13. Nested Loops

# A nested loop is a loop inside another loop.


# for row in range(1, 4):
#     for column in range(1, 4):
#         print(f"Row: {row}, Column: {column}")
# ```

# The inner loop completes fully for every outer-loop item.

# Use nested loops for grids, tables, pair comparisons, and matrix-style data. Avoid unnecessary nested loops for large data because they can be slow.

# `break` stops only the nearest loop.

# ---

# ## 14. Updating Collections While Looping

# Avoid changing a list while directly looping through it.

# Risky:


# numbers = [1, 2, 3, 4]

# for number in numbers:
#     if number % 2 == 0:
#         numbers.remove(number)
# ```

# Safer:


# numbers = [1, 2, 3, 4]

# for number in numbers.copy():
#     if number % 2 == 0:
#         numbers.remove(number)
# ```

# Better for filtering:


# numbers = [1, 2, 3, 4]
# odd_numbers = []

# for number in numbers:
#     if number % 2 != 0:
#         odd_numbers.append(number)
# ```

# List comprehensions will provide a shorter filtering syntax later.

# ---

# ## 15. Common Mistakes

# ### Off-by-one errors


# for number in range(5):
#     print(number)
# ```

# This runs from `0` to `4`, not `1` to `5`.

# ### Using indexes when values are clearer

# Less clear:


# for index in range(len(skills)):
#     print(skills[index])
# ```

# Usually clearer:


# for skill in skills:
#     print(skill)
# ```

# Use `enumerate()` only when you truly need the index.

# ### Infinite `while` loops


# while True:
#     print("Never stops")
# ```

# Use `while True` only when an explicit `break`, return, or exception will end the loop.

# ### Wrong indentation


# for item in items:
# print(item)  # Error
# ```

# # Correct:


# for item in items:
#     print(item)
# ```
