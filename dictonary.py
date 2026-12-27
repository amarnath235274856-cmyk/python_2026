# dictonary and its methods
dict={}
print(type(dict))

# sample=dict()
# print(sample)
# print(type(sample))

# dictonary methods
# clear
dictonary={1:"amar",2:"sai",3:"hemu",4:"anand"}
dictonary.clear()
print(dictonary)

# copy
dictonary={1:"amar",2:"sai",3:"hemu",4:"anand"}
result=dictonary.copy()
print(result)

dictonary.clear()
print(dictonary)

# get
dictonary={1:"amar",2:"sai",3:"hemu",4:"anand"}
result=dictonary.get(1)
print(result)

result_1=dictonary.get(4)
print(result_1)

# keys values and then items
dictonary={1:"amar",2:"sai",3:"hemu",4:"anand"}
result=dictonary.keys()
print(result)
result_1=dictonary.values()
print(result_1)
result_2=dictonary.items()
print(result_2)
print(dictonary)

# pop
dictonary={1:"amar",2:"sai",3:"hemu",4:"anand"}
result=dictonary.pop(2)
print(dictonary)
print(result)

# update
dictonary={1:"amar",2:"sai",3:"hemu",4:"anand"}
dictonary_1={5:"spandana",6:"lakshmi"}
dictonary_1.update(dictonary)
print(dictonary_1)

# Task 1: Dictionary Update
# Write Python code to add a new key-value pair to the following dictionary:
# my_dict = {'name': 'python', 'age': 25}
# # Your code here
# # Output should be: {'name': 'python', 'age': 25, 'city': 'we
# st godavari'}
my_dict = {'name': 'python', 'age': 25}
sample={'city': 'west godavari'}
my_dict.update(sample)
print(my_dict)

# Task 2: Dictionary Access
# Write Python code to access and print the value associated with the key 'price' in 
# the following dictionary:
# 2
# Dictionary Quiz:
# product_info = {'name': 'Laptop', 'brand': 'Dell', 'price': 1
# 200}
# Your code here
# Output should be: 1200
product_info = {'name': 'Laptop', 'brand': 'Dell', 'price': 1200}
result=product_info.get('price')
print(result)

# Task 3: Dictionary Removal
# Write Python code to remove the key-value pair with the key 'city' from the 
# following dictionary:
# my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
# Your code here
# Output should be: {'name': 'John', 'age': 30}
my_dict = {'name': 'python', 'age': 30, 'city': 'Bhimavaram'}
my_dict.pop('city')
print(my_dict)

# Task 4: Dictionary Keys
# Write Python code to print all the keys present in the following dictionary:
# Your code here
# my_dict = {'name': 'python', 'age': 25, 'city': 'Rajahmundry'}
# Output should be: ['name', 'age', 'city']
my_dict = {'name': 'python', 'age': 25, 'city': 'Rajahmundry'}
print(my_dict.keys())
# print(my_dict)

# Task 5: Dictionary Values
# Write Python code to print all the values present in the following dictionary:

# my_dict = {'name': 'python', 'age': 25, 'city': 'tanuku'}
# Your code here
# Output should be: ['python', 25, 'tanuku']
my_dict = {'name': 'python', 'age': 25, 'city': 'tanuku'}
print(my_dict.values())


# Exercise 1: Dictionary Update
# Write a Python script that updates a dictionary with a new key-value pair.
sample={1:"amar"}
sample_1={2:"sai"}
sample.update(sample_1)
print(sample)

# Exercise 2: Dictionary Access
# Write a Python script that accesses and prints the value associated with a specific 
# key in a dictionary.
dictonary={1:"amar",2:"sai",3:"hemu",4:"anand"}
print(dictonary[1])

# Exercise 3: Dictionary Removal
# Write a Python script that removes a key-value pair from a dictionary
dictonary={1:"amar",2:"sai",3:"hemu",4:"anand"}
dictonary.pop(1)
print(dictonary)

# Exercise 4: Dictionary Keys
# Write a Python script that prints all the keys present in a dictionary.
dictonary={1:"amar",2:"sai",3:"hemu",4:"anand"}
print(dictonary.keys())

# Exercise 5: Dictionary Values
# Write a Python script that prints all the values present in a dictionary.
dictonary={1:"amar",2:"sai",3:"hemu",4:"anand"}
print(dictonary.values())