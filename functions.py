# functions
# fun def and fun calloing
def greet():
    number=int(input("enter numbers:"))
    print(number)
greet()

def add():
    num_1=10
    num_2=20
    print(num_1+num_2)
add()


# return statement
def sub(x,y):
    return x-y
print(sub(110,10))

# parameters and arguments
def greet(a,b):
    print(a+b) 

    print(f"we are using addition operation:") 
greet(10,10)

# arbitary arguments
def greet(*a):
    print(a)

greet(1,2.0,"python life",[1,2,3,4,5])

# keyword arguments
def greet(**a):
    print(a)
greet(a="amar",b="sai",c="hemu",d="kiran",e="anand")


def details(name=None,age=None,rollnumber=None):
    print(name,age,rollnumber)
details("amar",19,6159)
details("kishore",20)
details("madhu")



def discount(price,discount):

    discount=(price*discount)/100
    final_price=price-discount

    return final_price
print(discount(100,10))


# another one 

def discount(price=100, discount=50):
    discount=(price*discount)/100
    final_price=price-discount
    return final_price
print(discount(1000,10))
print(discount(2000,10))
print(discount(3000,10))
print(discount(100000))
print(discount())

# math
# import math
# print(math.sqrt(36))
# print(math.pi)
# print(math.pow(10,2))


def add(a,b):
    print(a+b)

def sub(a,b):
    print(a-b)

def mul(a,b):
    print(a*b)

def div(a,b):
    print(a/b)

add(10,20)
sub(20,10)
mul(10,10)
div(10,2)



import random
print(random.randint(1,20))
print(random.random())



import random
names=["amarnath","sairam","hemu","kiran","anand"]
print(random.choice(names))

import random
list=[1,2,3,4,5,6,7,8,9,10]
print(random.sample(list,5))

import  random
list=[1,2,3,4,5,6,7,8,9,10]
result=random.shuffle(list)
print(result)

from datetime import datetime
result=datetime.now()
print(result)

import os

print(os.getcwd())


# functions task
# Task 1: Add Function
# Write a Python function named  add that takes two arguments a and 
# b and
# returns their sum.
def add(a,b):
    return a+b
obj=add(10,20)
print(obj)


# Task 2: Square Function
# Write a Python function named 
# square that takes a number 
# x as input and 
# returns its square
def square(x):
    return x**2
obj=square(10)
print(obj)


# Task 3: Factorial Function
# Write a Python function named factorial that takes a positive integer
# n as input and returns its factorial.
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
print(factorial(5))

# 4: Maximum Function
# Write a Python function named 
# maximum that takes a list of numbers as input and 
# returns the maximum value in the list.
def maximum(numbers):
    return max(numbers)
print(max([1,7,59,78]))

# Task 5: Reverse Function
# Write a Python function named 
# reverse that takes a string s as input and
# returns its reverse.
def reverse(s):
    return s[::-1]
print(reverse("amarnath"))

# Task 6: Check Prime Function
# Write a Python function named 
# s as input and 
# is_prime that takes a positive integer 
# n as input 
# and returns 
# True if 
# n is prime, otherwise false
def is_prime(n):
    if n<=1:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
    return True
print(is_prime(7))


# Task 7: Fibonacci Function
# Write a Python function named fibonacci that takes a positive integer  n as 
# input and returns the nth Fibonacci number.
def fibonaci(n):
    a=0
    b=1
    for i in range(n-1):
        a,b=b,a+b
    return a
print(fibonaci(7))

# Task 8: Palindrome Function
# Write a Python function named 
# is_palindrome that takes a string 
# returns 
# True if 
# s is a palindrome, otherwise 
def is_palindrome(s):
    return s==s[::-1]
print(is_palindrome("rotar"))
print(is_palindrome("junnu"))


# Task 9: Sum of Squares Function
# Write a Python function named 
# s as input and 
# False .
# sum_of_squares that takes a list of numbers as 
# input and returns the sum of the squares of those numbers.
def sum_of_squares(numbers):
    total = 0

    for i in numbers:
        total += i * i

    return total

print(sum_of_squares([1, 2, 3, 4]))
# Task 10: Average Function
# 2
# Functions Quiz:
# average that takes a list of numbers as input and 
# Write a Python function named 
# returns the average value
def average(numbers):
    return sum(numbers)/len(numbers)
print(average([1,2,3,4,5,6,7,8,9,10]))