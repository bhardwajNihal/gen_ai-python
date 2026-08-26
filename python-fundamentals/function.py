

def add(a, b):
    return a+b

# def sum(*nums):
#     return add(nums)

# result = sum(1,2,3,4,5)         # error : it accepts iterables

# result_tuple= sum((1,2,3,4,5))          #✅
# result_array = sum([1,2,3,4])         #✅

# print(result_array)
# print(result_tuple)


## *args
def sum_all(*nums):
    for num in nums:
        print(num)

    # return sum(nums)
    

# print(sum_all(1,2,3,4,5,6))
sum_all(1,2,3,4)



## *kwargs
    # can pass keyword arguments to the function
    # inside, it becomes a dictionary
    
def rand_function(**kwargs):
    # print(kwargs)             // dictionary
    for key,value in kwargs.items():
        print(key, "-->",value)


rand_function(name = "nihal", age = 55)



#######NOTES----------------------------------------------

# # Lesson 5: Functions in Python

# ## 1. Purpose of Functions

# A function is a named, reusable block of code.

# Use functions to:

# - Avoid repeating code.
# - Break a program into small tasks.
# - Make code easier to test, understand, and maintain.
# - Receive input, process it, and return a result.

# Python already provides built-in functions:

# ```python
# print("Hello")
# len("Python")
# type(20)
# ```

# You can create your own functions with `def`.

# ---

# ## 2. Defining and Calling a Function

# ```python
# def greet():
#     print("Hello")
# ```

# This only defines the function. Python does not run it yet.

# ```python
# greet()
# ```

# This calls the function.

# ```python
# def greet():
#     print("Hello")

# greet()
# greet()
# ```

# Output:

# ```text
# Hello
# Hello
# ```

# Function names should use `snake_case`.

# ```python
# def calculate_total():
#     pass
# ```

# ---

# ## 3. Parameters and Arguments

# A parameter is a variable in a function definition.

# An argument is the actual value passed when calling the function.

# ```python
# def greet(name):  # name is a parameter
#     print(f"Hello, {name}")

# greet("Nihal")   # "Nihal" is an argument
# ```

# A function can have multiple parameters.

# ```python
# def add(number_1, number_2):
#     print(number_1 + number_2)

# add(5, 3)
# ```

# ---

# ## 4. `return` vs `print`

# `print()` displays a value.

# ```python
# def add(number_1, number_2):
#     print(number_1 + number_2)
# ```

# `return` sends a value back to the caller.

# ```python
# def add(number_1, number_2):
#     return number_1 + number_2

# total = add(5, 3)
# print(total)
# ```

# Use `return` when another part of the program needs the result.

# ```python
# def calculate_discount(price, percent):
#     return price * percent / 100

# discount = calculate_discount(1000, 10)
# final_price = 1000 - discount
# ```

# A function without an explicit `return` returns `None`.

# ```python
# def greet():
#     print("Hello")

# result = greet()
# print(result)  # None
# ```

# ---

# ## 5. Returning Multiple Values

# Python returns multiple values as a tuple.

# ```python
# def get_user():
#     name = "Nihal"
#     age = 22
#     return name, age

# name, age = get_user()
# ```

# This is equivalent to:

# ```python
# result = get_user()
# name = result[0]
# age = result[1]
# ```

# ---

# ## 6. Positional Arguments

# Arguments are matched by their position.

# ```python
# def introduce(name, city):
#     print(f"{name} lives in {city}")

# introduce("Nihal", "Delhi")
# ```

# Order matters.

# ```python
# introduce("Delhi", "Nihal")
# ```

# This gives incorrect meaning, even though it is valid Python.

# ---

# ## 7. Keyword Arguments

# Keyword arguments specify which parameter receives each value.

# ```python
# def introduce(name, city):
#     print(f"{name} lives in {city}")

# introduce(city="Delhi", name="Nihal")
# ```

# Order does not matter when using keywords.

# Keyword arguments improve readability when a function has many parameters.

# ---

# ## 8. Default Arguments

# A default argument is used when the caller does not provide that value.

# ```python
# def greet(name, greeting="Hello"):
#     return f"{greeting}, {name}"

# print(greet("Nihal"))
# print(greet("Nihal", "Welcome"))
# ```

# Output:

# ```text
# Hello, Nihal
# Welcome, Nihal
# ```

# Parameters with defaults must come after required parameters.

# Correct:

# ```python
# def create_user(name, city="Delhi"):
#     pass
# ```

# Wrong:

# ```python
# # def create_user(city="Delhi", name):
# #     pass
# ```

# ---

# ## 9. `*args`

# Use `*args` when a function can receive any number of positional arguments.

# ```python
# def calculate_total(*numbers):
#     return sum(numbers)

# print(calculate_total(10, 20))
# print(calculate_total(10, 20, 30, 40))
# ```

# Inside the function, `numbers` is a tuple.

# ```python
# def show_values(*values):
#     print(values)
# ```

# ```python
# show_values(1, 2, 3)
# # (1, 2, 3)
# ```

# ---

# ## 10. `**kwargs`

# Use `**kwargs` when a function can receive any number of keyword arguments.

# ```python
# def show_user(**details):
#     print(details)

# show_user(name="Nihal", age=22, city="Delhi")
# ```

# Inside the function, `details` is a dictionary.

# ```python
# def show_user(**details):
#     for key, value in details.items():
#         print(f"{key}: {value}")
# ```

# `args` and `kwargs` are conventions. The `*` and `**` create their special behaviour.

# ---

# ## 11. Unpacking Arguments

# Use `*` to unpack a list or tuple into positional arguments.

# ```python
# def add(number_1, number_2):
#     return number_1 + number_2

# values = [5, 3]

# print(add(*values))
# ```

# Use `**` to unpack a dictionary into keyword arguments.

# ```python
# def introduce(name, city):
#     print(f"{name} lives in {city}")

# details = {
#     "name": "Nihal",
#     "city": "Delhi"
# }

# introduce(**details)
# ```

# Dictionary keys must match the parameter names.

# ---

# ## 12. Scope: Local and Global Variables

# A local variable exists only inside its function.

# ```python
# def example():
#     message = "Inside function"
#     print(message)

# example()

# # print(message)  # Error
# ```

# A global variable is created outside all functions.

# ```python
# course = "Python"

# def show_course():
#     print(course)

# show_course()
# ```

# A function can read a global variable, but avoid changing global variables inside functions.

# ```python
# score = 0

# def increase_score():
#     global score
#     score += 1
# ```

# This works, but returning a value is usually clearer.

# ```python
# def increase_score(score):
#     return score + 1

# score = increase_score(score)
# ```

# ---

# ## 13. Mutable Arguments

# Lists, dictionaries, and sets can be changed inside a function.

# ```python
# def add_skill(skills):
#     skills.append("Python")

# my_skills = []
# add_skill(my_skills)

# print(my_skills)  # ["Python"]
# ```

# The function changes the original list because lists are mutable.

# Use `.copy()` when you need to protect the original collection.

# ```python
# def add_skill(skills):
#     copied_skills = skills.copy()
#     copied_skills.append("Python")
#     return copied_skills
# ```

# ---

# ## 14. Avoid Mutable Default Arguments

# Wrong:

# ```python
# def add_skill(skill, skills=[]):
#     skills.append(skill)
#     return skills
# ```

# The same list is reused across function calls.

# Correct:

# ```python
# def add_skill(skill, skills=None):
#     if skills is None:
#         skills = []

#     skills.append(skill)
#     return skills
# ```

# ---

# ## 15. Docstrings

# A docstring explains what a function does.

# ```python
# def calculate_total(price, quantity):
#     """Return the total price for a quantity of items."""
#     return price * quantity
# ```

# Use docstrings for public, important, or non-obvious functions.

# ---

# ## 16. Type Hints

# Type hints describe expected argument and return types.

# ```python
# def add(number_1: int, number_2: int) -> int:
#     return number_1 + number_2
# ```

# ```python
# def create_user(name: str, age: int) -> dict:
#     return {
#         "name": name,
#         "age": age
#     }
# ```

# Type hints improve readability and editor support. Python does not enforce them automatically.

# ---

# ## 17. Lambda Functions

# A lambda is a short, one-expression function.

# ```python
# square = lambda number: number ** 2

# print(square(5))
# ```

# Equivalent normal function:

# ```python
# def square(number):
#     return number ** 2
# ```

# Use `def` for most functions. Use lambda only for short, simple operations.

# ---

# ## 18. Recursion

# Recursion is when a function calls itself.

# ```python
# def countdown(number):
#     if number == 0:
#         return

#     print(number)
#     countdown(number - 1)
# ```

# Every recursive function needs a base case. The base case stops the repeated calls.

# Without a base case, Python eventually raises `RecursionError`.

# ---

# ## 19. Early Return

# Use `return` early to handle invalid cases and reduce nesting.

# ```python
# def calculate_average(numbers):
#     if not numbers:
#         return None

#     return sum(numbers) / len(numbers)
# ```

# This is clearer than placing the main calculation inside a large `else` block.

# ---

# ## 20. Common Mistakes

# ### Defining but not calling a function

# ```python
# def greet():
#     print("Hello")

# # Nothing prints until this is called:
# greet()
# ```

# ### Forgetting to return a value

# ```python
# def add(a, b):
#     print(a + b)

# total = add(2, 3)
# print(total)  # None
# ```

# Correct:

# ```python
# def add(a, b):
#     return a + b
# ```

# ### Calling a function with missing arguments

# ```python
# def greet(name):
#     print(name)

# # greet()  # TypeError
# ```

# ### Returning too early in a loop

# ```python
# def find_even(numbers):
#     for number in numbers:
#         return number  # Stops during the first loop iteration
# ```

# Use `return` only when the intended result has been found.

# ### Changing data unexpectedly

# ```python
# def clear_tasks(tasks):
#     tasks.clear()
# ```

# This modifies the original list. Use a copy if modification is not intended.