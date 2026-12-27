# advanced functions
# lambda function
# syntax
# lambda arguments: expression
def add(a,b):
    return a+b
obj=add(10,10)
print(obj)

result=lambda a,b:a+b
print(result(10,10))


# filter function
# Syntax:
# filter(function, iterable)
list_1=[1,2,3,4,5,6,7,8,9,10]
empty_list=[]
for i in list_1:
    if i%2==0:
        empty_list.append(i)
print(empty_list)

list_1=[1,2,3,4,5,6,7,8,9,10]
def even(x):
    return x%2==0
result=filter(even,list_1)
print(list(result))

list_1=[1,2,3,4,5,6,7,8,9,10]
result=filter(lambda a:a%2==0,list_1)
print(list(result))


# map function
# Syntax:
# map(function, iterable, ...)
list_1=[1,2,3,4,5,6,7,8,9,10]
def squares(x):
    return x**2
result=map(squares,list_1)
print(list(result))

list_1=[1,2,3,4,5,6,7,8,9,10]
result=map(lambda a:a**2,list_1)
print(list(result))


list_1=[1,2,3,4,5,6,7,8,9,10]
list_2=[1,2,3,4,5,6,7,8,9,10]
result=map(lambda a,b:a**b,list_1,list_2)
print(list(result))


# reduce function
# Syntax:
# from functools import reduce
# reduce(function, iterable[, initializer])#initializer--option
from functools import reduce
list_1=[1,2,3,4,5,6,7,8,9,10]
def sub(a,b):
    return a+b
result=reduce(sub,list_1)
print(result)

from functools import reduce
list_1=[1,2,3,4,5,6,7,8,9,10]
result=reduce(lambda a,b:a+b, list_1)
print(result)

from functools import reduce
list_1=[1,2,3,4,5,6,7,8,9,10]
print(reduce(lambda a,b:a+b, list_1))


# Generator function
def add(a,b):
    return a+b
obj=add(10,20)
print(obj)

def sample():
    yield 10+10
    yield 20
    yield 20*20
result=sample()

print(result.__next__())    
print(result.__next__())   
print(result.__next__())   

list_1=[1,2,-3,4,5,6,-7,8,9,-10]
result=filter(lambda a:a>0,list_1)
print(list(result))



# advanced functions task
# Write a Python function 
# square_all(numbers) that takes a list of numbers as input 
# and returns a new list containing the square of each number in the input list. 
# Use the 
# map() function with a lambda function to implement this.
list_1=[1,2,3,4,5]
result=map(lambda a:a**2,list_1)
print(list(result))

# Write a Python function 
# filter_positive(numbers) that takes a list of numbers as 
# input and returns a new list containing only the positive numbers from the 
# input list. Use the 
# filter() function with a lambda function to implement this.
list_2=[-1,-2,-3,-4,-5,-6,-7,-8,-9,-10,-20,-25,59,78]
result=filter(lambda a:a>0,list_2)
print(list(result))

# Write a Python function 
# calculate_factorial(n) that calculates the factorial of a 
# given number n. Use the 
# reduce() function with an appropriate lambda 
# function to implement this.
# from functions import reduce
# def factorial(x):
#     return x
# number=5
# result=reduce(factorial,number)
# print("factorial:",number)
from functools import reduce

def calculate_factorial(n):
    return reduce(lambda a, b: a * b, range(1, n + 1), 1)

print(calculate_factorial(5))

# Write a Python function 
# count_vowels(string) that takes a string as input and 
# returns the count of vowels (a, e, i, o, u) in the input string. Use the 
# reduce() 
# function with an appropriate lambda function to implement this.
from functools import reduce

def count_vowels(string):
    return reduce(lambda count, ch: count + 1 if ch in "aeiouAEIOU" else count, string, 0)

print(count_vowels("amarnath"))