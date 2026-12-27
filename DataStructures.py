# 1. List
# Ordered
# Mutable (can be changed)
# Allows duplicate values
# Allows different data types
# Uses square brackets [ ]
# Elements have index positions starting from 0
# Can add, remove, or modify elements
list=[1,2,3,4,5]
print(list)

list=[1,2,3,4,5,6,7,8,9,10]
list[1]=20
print(list)

list_1=[1,2,3,4,5,5,4,3,2,1]
print(list_1)

list_2=[1,1.234,"amarnath",[1,2,3,4,5]]
print(list_2)

list=[1,2,3,4,5,6,7,8,9,10]
print(list[0])
print(list[5])
print(list[9])

list=[1,2,3,4,5,6,7,8,9,10]
list.append(11)
print(list)

list.remove(9)
print(list)

list[8]=9
print(list)


# 2. Tuple
# Ordered
# Immutable (cannot be changed after creation)
# Allows duplicate values
# Allows different data types
# Uses parentheses ( )
# Elements have index positions starting from 0
# Good for data that should remain fixed
tuple=(1,2,3,4,5,6,7,8,9,10)
print(tuple)

# tuple.append(9)
# print(tuple)  attribute error:tuple object has no attribute append

tuple=(1,2,3,4,5,5,4,3,2,1)
print(tuple)

tuple=(1,1.0,"amarnath",(1,2,3),)
print(tuple)
print(tuple[2])

# 3. Set
# Unordered
# Mutable
# Does not allow duplicate values
# Allows different data types
# Uses curly brackets { }
# No indexing
# Useful when you want only unique values
set={1,2,3,4,5,6,7,8,9,10,"amar","sai","hemu"}
print(set)

set={1,2,3,4,5,6,7,8,9,10,1,2,3,4,5,6}
print(set)

set={1,2.0,"AMARNATH",(1,2,3,4,5,6,7,8)}
print(set)

# set[0]=10
# print(set)      type error:set object do not support item assimgment

# 4. Dictionary
# Stores data as key : value pairs
# Mutable
# Keys must be unique
# Values can be duplicated
# Keys must be immutable/hashable types
# Uses curly brackets { }
# Access data using the key, not an index
dictonary={
    1:"amarnath",
    2:"sai",
    3:"hemu",
    4:"anand",
           }
print(dictonary)


dictonary_1={
    1:"amarnath",
    2:"sai",
    3:"hemu",
    4:"anand",
    5:"amarnath",
    2:"some",      #keys must be unique
           }
print(dictonary_1)



# type conversions
# int_____float
a=10
print(type(a))
b=float(a)
print(b)
print(type(b))

# float_____int
c=10.00
print(type(c))
d=int(c)
print(d)
print(type(d))

# str______int
e="143"
print(type(e))
f=int(e)
print(f)
print(type(f))

# str______float
g="1432"
print(type(g))
h=float(g)
print(h)
print(type(h))

# int____str
i=100
print(type(i))
j=str(i)
print(j)
print(type(j))

# float____str
k=10.0011
print(k)
print(type(k))
m=str(k)
print(m)
print(type(m))

# Print Statement:
# Write a Python program that prints your name
print("amarnath")
# Comments:
# Create a Python script with both single-line and multi-line comments
# explaining the purpose of the script.

# addition of two numbers  this is single line comment starts with hashtag
num_1=10
num_2=20
print(num_1+num_2)
"""
Addition of two numbers
first value 10
and second value 20
inside this block is called multi line comment
"""
# Data Structures & Data Types:
# Define a list containing three different data types.
# Define a set containing employee idʼs.
list=[1,1.0,"amarnath"]
print(list)

employee_id={"25MC1A6159","25MC1A6137","25MC1A6163"}
print(employee_id)

# String Operations:
# Concatenate two strings and print the result.
string_1="amar"
string_2="nath"
result=string_1+string_2
print(result)

# Python Keywords:
# Create a variable with a name that is a Python keyword. What happens?
# observation..
# if=100
# print(if)      its says syntax error

# Python Variables:
# Declare two variables, one storing an integer and the other a string.
# Print their values.
sample_1=100
name="amarnath"
print(sample_1)
print(name)

# Type Conversions:
# Convert a float to an integer and print the result.
# Convert an integer to a string and display the output
x=10.10
result=int(x)
print(result)


x=10
result=float(x)
print(result)

# Simple Input & Output:
# Take the user's age as input and print a message using that input.
age=input("enter the input:")
print(age)

# Print Statement:
# Write a program that prints a pattern using multiple print statements
print("amarnath")
print("from anantapur")
print("which is located in andhrapradesh")
print("my aim is to became full stack developer on python")

# Comments:
1
# Coding Exercise
# Create a Python script for a simple task and add comments to
# explain each step.
a=10
b=20
print(a+b)
"""
first operator assing value is ten
second operator assing value is twenty
addition of two operators

"""

# Data Structures & Data Types:
# Implement a program that uses a dictionary to store information
# about a book (title, author, publication year).
dictonary={
    "title":"person details",
    "author":"elon musk",
    "publication":"space x",
    "year":2022,
           }
print("title:",dictonary["title"])
print("author:",dictonary["author"])
print("publication:",dictonary["publication"])
print("year:",dictonary["year"])

# String Operations:
# Write a python program that takes a string as input ( 35 ) and return
# float value.
string="35"
result=float(string)
print(result)

# Concatenate Strings:
# Write a program to take two names as input and print them together
first_name=input("enter first name:")
second_name=input("enter second name:")
print(first_name+second_name)

# Type Conversions:
# Create a program that takes user input for their age, converts it to
# an integer, adds 5, and then prints the result.
age=input("enter your age:")
print(age)
print(type(age))
result=int(age)
print(result)
print(type(result))
result_1=result+5
print("your present age",result_1)

# Simple Input & Output:
# Build a calculator program that takes two numbers as input and
# performs the arithmetic operation.
a=int(input("enter a value:"))
b=int(input("enter b value:"))
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)