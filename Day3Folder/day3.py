# Write all your codes for Day 3 here.
# COMMENT out the previous task before going on to the next task
print("hello from day3")

########################################################################
# Task 1:
# name = input("What is your name: ")
# title = input("What is the title: ")
# command = input("What is the command: ")

# print(title + " " +  name + " commands the peasants to " + command + "!")


########################################################################
# Task 2:
# name = "Peter" #string var
# num_pens = 20 #integer

# name = input("Name: ")


# print(name + " bought " + str(num_pens) + " pens ")

########################################################################
# Task 3:

# num1 = input("Num1: ")

# num2 = input("Num2: ")

# print(num1 + "+" + num2 + "=" + str(int(num1) + int(num2)))

########################################################################
# Task 4:

# cost_Apple = 5
# num_item = input("How many are you buying? ")
# total_cost = 5 * int(num_item)

# print("The total cost of " + num_item + " Apples " + "is $" + str(total_cost))





########################################################################
# Task 5:


########################################################################
# Task 6:
# real_pw = "passme"

# user_input = input("what is the password: ")

# if real_pw == user_input:
#     print("Access granted")
# else:
#     print("Access denied")

########################################################################
# Task 7:
# import random

# for i in range(10):
#     num = random.randint(1,100)

#     print(num)


########################################################################
# Task 8:
import random
num1 = random.randint(1,10)
num2 = random.randint(1,10)

user_input = input(str(num1) + "+" + str(num2) + "= ")
sum = (num1+num2)

if int(user_input) == sum:
    print("You are smart")
else: 
    print("Go see the principal")




########################################################################
# Additional exercises: