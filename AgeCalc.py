name = input("What is your name? ")   # asks the user for their name and saves it
age = input("How old are you? ")      # asks for age (as text first)
age = int(age)                        # changes age from text to a number

next_year_age = age + 1               # adds 1 to the age

print("Hello, " + name + "!")         # prints greeting
print("Next year you will be " , next_year_age)   # prints result of math
