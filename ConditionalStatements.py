# if
# age=int(input("enter your age:"))
# if age<=19:
#     print(f"he is eligble to vote because he is above {age} ")


# if else
# marks=int(input("enter your marks:"))
# if marks>90 and marks<100:
#     print(f"he got a grade ")
# else:
#     print(f"invalid login")


# nested if_else
# age=int(input("enter the number:"))
# if age>=18:
#     if age>=25:
#         print("he is elible for driving:")
#     else:
#         print("not elgible for driving:")
# else:
#     print("he is not elgible to vote:")


# if elif-else
# marks=int(input("enter amarnath marks what garde he got:"))
# if marks>=90 and marks<=100:
#     print(f"he got a grade")
# elif marks>=80 and marks<=89:
#     print(f"he got b grade")
# elif marks>=70 and marks<=79:
#     print(f"he got c grade")
# elif marks>=60 and marks<=69:
#     print(f"he got d grade")
# elif marks>=50 and marks<=59:
#     print(f"he got e grade")
# elif marks>=40 and marks<=35:
#     print(f"pass")
# else:
#     print(f"he failed because he got {marks} marks")

# short hand if 
# syntax
# if condition:statement
age=19
if age>=18:print(f"elgible to vote because his age is {age}")

# short hand if-else
marks=80
print(f"he got A grade because his marks is {marks}")if marks>=90 else print(f"not elgible")



# Vowel Checker:
# Write a Python program that takes a character as input and checks whether 
# it is a vowel or not. Use the 
# if-else statement
character=input("enter the character:")
if character in "aeiouAEIOU":
    print("vowel")
else:
    print("not vowel")

# Age Group Classification
# Write a program that takes an age as input and classifies the person into 
# one of the following age groups:
# Child: 012 years
# Teenager: 1317 years
# Adult: 1864 years
# Senior: 65 years and older
age=int(input("enter your input:"))
if age>=0 and age<=12:
    print("child")
elif age>=13 and age<=17:
    print("teenageer")
elif age>=18 and age<=64:
    print("Adult")
elif age>=65:
    print("senior")
else:
    print("invalid")

# Number Classifier:
# Write a program that takes an integer as input and classifies it as positive, 
# negative, or zero. Use the 
# if-elif-else statement.
number=int(input("enter number:"))
if number>0:
    print("positive")
elif number<0:
    print("negative")
else:
    print("zero")
#  Leap Year Checker:
# Create a program that checks whether a given year is a leap year or not. A 
# leap year is divisible by 4, but not by 100 unless it is divisible by 400.
leap_year=int(input("enter number:"))
if leap_year % 4 == 0:
    print("leap year")
elif leap_year % 400 == 0:
    print("not a leap year")
elif leap_year % 400 == 0:
    print("leap year")
else:
    print("invalid")

# Calculator:
# Build a simple calculator program that takes two numbers and an operator 
# (+, -, *, /) as input and performs the corresponding operation
# a=int(input("enter a value:"))
# b=int(input("enter b value:"))
# opr=input("enter operator(+,-,*,/):")
# if opr=="+":
#     print(a+b)
# elif opr=="-":
#     print(a-b)
# elif opr=="*":
#     print(a*b)
# elif opr=="/":
#     print(a/b)
# else:
#     print("invalid operator")

#  Short Hand If:
# Rewrite the following code using the short-hand 
# if statement:
# 2
# Quiz Questions:
# x = 8
# if x % 2 == 0: result = "Even"
# else: result = "Odd"
x=8
result = "even" if x%2==0 else  "odd"
print(result)

# Discount Calculator:
# Create a program that calculates the final price after applying a discount. 
# The program should take the original price and the discount percentage as 
# input.

price = float(input("Enter original price: "))
discount = float(input("Enter discount percentage: "))

discount_amount = price * discount / 100
final_price = price - discount_amount

print("Final price:", final_price)

#  BMI Calculator:
# Write a program that calculates the Body Mass Index BMI using the 
# formula: BMI  weight (kg) / (height (m))^2. The program should take 
# weight and height as input.
weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))

bmi = weight / (height * height)

print("BMI:", bmi)