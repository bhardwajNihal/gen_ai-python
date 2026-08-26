
# #1.

# name = "nihal"
# age = 22
# city = "mumbai"
# print(f"hi, my name is {name}, i am {age} years old, and I live in {city}")

# # 2.
# item1 = 1000
# item2 = 500
# item3 = 1200

# total = item1 + item2 + item3 
# gst = (18/100)*total

# print("total price : " ,total)
# print("gst : ", gst)
# print("final amount including gst : ", total + gst)


# #3
# raw_name = "  nIhAl kUmAr  "
# print(raw_name.strip())
# print(raw_name.strip().lower().title())           
# print(len(raw_name.strip()))


# # 4. 
# skills = ["Python", "SQL", "Git"]
# #    - Add "Docker"             
# #    - Remove "SQL"
# #    - Replace "Git" with "GitHub"
# #    - Print the final list
# #    - Print the number of skills

# skills.append("docker")
# print(skills)
# skills.pop(1)
# skills.remove("Git")
# skills.insert(2,"Github")
# print(skills)
# print(len(skills))




# # 5. Unique technologies

# tools = ["Python", "Git", "Python", "SQL", "Git", "Docker"]
# #    Convert it into a set to remove duplicates. Then add "Linux" and print the final set.

# toolset = set()
# for tool in tools:
#     toolset.add(tool)

# toolset.add("Linux")
# print(toolset)





# # 6. Student dictionary
# #    Create a dictionary named student with keys:
# #    name, age, city, skills
# #    Then:
# #    - Add a course key
# #    - Update the age
# #    - Print every key-value pair using a loop


# # dictionary declaration
# dict = {
#     "name" : "",
#     "age" : None,
#     "city" : "",
#     "skills" : []
# }

# print(dict)

# dict["name"] = "nihal"          # value assignment to keys
# dict["age"] = 22
# dict["city"] = "delhi"
# dict["skills"] = ["dsa", "python", "fastapi", "full-stack MERN"]
# dict["course"] = "agentic ai"

# for key,value in dict.items():
#     print(key, ": ", value)



# # 7. Pass/fail and grade
# #    Ask the user for their score. Convert it to an integer and print:
# #    A: 90–100
# #    B: 75–89
# #    C: 40–74
# #    Fail: below 40
# #    Invalid score: below 0 or above 100

# marks = int(input("enter your marks : "))

# if(marks < 0 or marks >100): 
#     print("Invalid marks!")
# elif(marks > 90): 
#     print("A")
# elif(marks > 75):
#     print("B")
# else:
#     print("C")






# 8. Login check
#    Store a correct username and password in variables.
#    Ask the user for both values. Print:
#    - "Login successful" if both match
#    - "Incorrect username or password" otherwise


# username = "nihal"
# password = "nihal2112"

# while True:         # loop won't exit until the cred match
#     input_username = input("username : ")
#     input_password = input("password : ")
#     if(input_username==username and input_password==password):
#         print("user logged in !")
#         break
#     else: print("invalid cred!")

    







# 9. Even-number total
#    Use a for loop with range() to find the sum of all even numbers from 1 to 100.
#    Print the final total only.

# sum = 0

# for i in range(1,101):
#     if(i % 2 ==0 ): sum += i

# print(sum)




# 10. Number guessing program
#    Set:
secret_number = 7
#    Use a while loop to repeatedly ask the user to guess the number.
# - Print "Too low" if the guess is smaller.
# - Print "Too high" if the guess is larger.
# - Print "Correct!" and stop the loop when the guess is right.


print("no. guessing game !")


while True:
    try:
        num = int(input("enter a no. between 1 to 100 : "))
        if(num > secret_number): print("too high")
        elif(num < secret_number): print("too low")
        else:
            print("you won !!!")
            break
    except ValueError:
        print("Invalid input. Please enter a whole number.")



    
