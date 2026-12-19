# comprehensions : can be applied to an iterables = list, tuple, set

# each item can be modified at once to return new iterable


# 1. list comprehension

## syntax 
    # new_list = [expression of item in iterable]

list = [1,2,3,4,5]

squares = [num**2 for num in list]

# print(squares)
names = ["nihal", "harsh", "ayush"]
# print([name.capitalize() for name in names])

## filtering items
nums = [1,2,3,4,5,6,7,8]
even = [num for num in nums if num%2==0]

### if else inside a comprehension

tags = ['even' if num%2==0 else 'odd' for num in nums]
print(tags)


# print(even)


skills = ["js", "java", "python", "go"]

# print([skill for skill in skills if skill=="python"])


### multiple conditions

numbers = range(1, 21)

result = [
    number
    for number in numbers
    if number % 2 == 0 and number>15
]

# print(result)


#### set comprehension
words = ["Python", "python", "AI", "ai"]

unique_lowercase_words = {
    word.lower()
    for word in words
}



####9. Nested Comprehensions

# A nested comprehension has more than one for.

# here printing all possible ordered pairs
pairs = [
    (num, letter)
    for num in range(1,4)
    for letter in ['a', 'b']
]
print(pairs)



#Dictionary Comprehensions


names = ["Nihal", "Asha", "Ravi"]

name_lengths = {
    name: len(name)
    for name in names
}



scores = {
    "Nihal": 90,
    "Asha": 85,
    "Ravi": 78
}

bonus_scores = {
    name: score + 5
    for name, score in scores.items()
}

