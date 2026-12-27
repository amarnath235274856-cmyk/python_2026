# arithmetic operators
# + - * / // % **
num_1=10
num_2=20
print(num_1+num_2)

num_1=10
num_2=20
print(num_1-num_2)

num_1=10
num_2=20
print(num_1*num_2)

num_1=10
num_2=20
print(num_1/num_2)

num_1=100
num_2=20
print(num_1//num_2)

num_1=10
num_2=3
print(num_1%num_2)

num_1=10
num_2=2
print(num_1**num_2)


# assingment operators
#  += -= *= /= 
num_3=50
num_3+=1
print(num_3)
num_3-=5
print(num_3)
num_3*=2
print(num_3)
num_3=num_3/5
print(num_3)

# comparison operators
# == != < > <= >= 
sample_1=999
sample_2=99
print(sample_1==sample_2)
print(sample_1!=sample_2)
print(sample_1<sample_2)
print(sample_1>sample_2)
print(sample_1>=sample_2)
print(sample_1<=sample_2)

# loical operators
# AND OR NOT
first_cost=100
second_cost=90
print(first_cost==100 and second_cost==900)
print(first_cost==100 or second_cost==90)
print(not first_cost==100)

# identity operators
# is     is not
num_1=100
num_2=200
print(num_1 is num_2)
print(num_1 is not num_2)

a=[1,2,3,4,5]
print(id(a))
b=a
print(a is b)
c=[1,2,3,4,5]
print(a is c)
print(id(c))

# membership operators
# in   not in
list=("apples", "bananas", "oranges", "mangoes", "kiwi")
print("kiwi" in list)
print("apples" not in list)

# output formatting f strings
num_1=100
num_2=200
print(num_1+num_2)
print(f"num_1 value is {num_1} and num_2 value is {num_2} and final output is {num_1+num_2}")

# Exercise: Create a program that takes user input for their name and age. 
# Use formatted strings (f-strings) to print a message welcoming the user and
# stating their age
name=input("enter your name:")
age=input("enter your age:")
print(f"my name is {name} and i am  {age} old")

# Create a list called 
# numbers that contains integers from 1 to 10
# Check if the number 5 is in the list.
# Quiz Questions:
# Check if the number 15 is not in the list
numbers=[1,2,3,4,5,6,7,8,9,10]
print(numbers)
print(5 in numbers)
print(15 not in numbers)

# Exercise 1:
# Write a Python program to calculate the area of a rectangle using the given 
# formula: 
# area = length * width . Take the values of length and width as inputs from 
# the user
length=int(input("enter the length:"))
width=int(input("enter the width:"))
area = length * width
print(area)

# Exercise 2:
# Write a Python program to demonstrate incrementing and decrementing a variable
product_cost=100
product_cost+=1
print(product_cost)

rice=2700
rice-=100
print(rice)

# Exercise 3:
# Write a Python program to convert temperature from Celsius to Fahrenheit. The 
# formula for conversion is: 
# F = (C * 9/5) + 32 . Take the temperature in Celsius as 
# 2
# input from the user
celsius=float(input("enter temprature in celsius:"))
farhenheit=(celsius*9/5)+35
print(farhenheit)

# Exercise 4:
# Write a Python program to calculate the simple interest given the principal 
# amount, rate, and time (in years)
principle_amount=100
rate=50
year=2
simple_interest=principle_amount*rate*year/100
print(simple_interest)

# Exercise 5:
# Write a Python program to concatenate two strings and display the result. The 
# strings should be taken as input from the user
name_1=input("enter first name:")
name_2=input("enter second name:")
print(name_1+name_2)

# Exercise 6:
# Write a Python program to convert a distance from kilometers to miles.
kilometers=float(input("eneter distance of kilometrs:"))
miles=kilometers*0.621371
print(miles)