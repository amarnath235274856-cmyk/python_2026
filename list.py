# list
list=[]
print(list)
print(type(list))

list_1=["amarnath",[1,2,3,4],1,2,3,4,(1,2,3,4)]
print(list_1)
print(type(list_1))


# list_2=list()
# print(list_2)
# print(type(list_2))

# indexing
# positive indexing
list_3=[1,2,3,4,56,7,8,9,10]
print(list_3[0])
print(list_3[3])
print(list_3[5])
print(list_3[8])

list_3=[1,2,3,4,5,6,7,8,9,10]
print(list_3[0:3])
print(list_3[2:3])
print(list_3[4:8])
print(list_3[5:9])
print(list_3[0:10])

# negative indexing
list_3=[1,2,3,4,56,7,8,9,10]
print(list_3[-0])
print(list_3[-2])
print(list_3[-4])
print(list_3[-5])
print(list_3[-9])

# sclicing
name="amarnath is good boy"
print(name[0:8])
print(name[9:11])
print(name[12:17])
print(name[17:20])

print(len(name))

print(name[::-1])
print(name[::2])
print(name[0:9:1])


# list methods
# List methods example
# append
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5]
numbers.append(7)
print(numbers)

# extend
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5]
numbers.extend([1,2,3,4,5,6,"python life","amarnath","sairam"])
print(numbers)

# copy
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5]
result=numbers.copy()
print(result)
print(numbers)
result.append(10)
print(result)

# count
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5]
print(numbers.count(1))

# clear
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5]
numbers.clear()
print(numbers)

# index                                 ## Returns the index of the first 
# occurrence of a
sample = [3, 1, 4, 1, 5, 9, 2, 6, 5]

print(sample.index(1))

# remove              # Removing the first occurrence of 1
sample = [3, 1, 4, 1, 5, 9, 2, 6, 5]
sample.remove(1)
print(sample)

# pop
sample = [3, 1, 4, 1, 5, 9, 2, 6, 5]
obj=sample.pop(4)
print(sample)
print(obj)

# insert
sample = [3, 1, 4, 1, 5, 9, 2, 6, 5]
sample.insert(2, 10)      # Inserting 10 at index 2
print(sample)

# reverse
sample = [3, 1, 4, 1, 5, 9, 2, 6, 5]
sample.reverse()
print(sample)

# sort
sample = [3, 1, 4, 1, 5, 9, 2, 6, 5]
sample.sort(reverse=True)
print(sample)

# nested list
list_1=[[1,2,3],
        [4,5,6],
        [7,8,9]]
print(list_1[0][1])
print(list_1[1][1])
print(list_1[2][1])
print(list_1[0][2])

# 5. List Comprehensions:
# Syntax
# [expression for item in iterable]
empty_list=[]
for i in range(1,6):
    result=i**2
    empty_list.append(result)
print(empty_list)

# Syntax
# [expression for item in iterable]
result=[i**2 for i in range(1,6)]
print(result)

empty_list=[]
for i in range(1,6):
    if i%2==0:
        empty_list.append(i)
print(empty_list)

# syntax
# [expression for item in iterable if condition]
result=[i for i in range(1,6) if i%2==0]
print(result)



# tasks
# Task 1:
# Reverse List:
# Write Python code to reverse the order of elements in the given list 
# Print the reversed list.
# my_list = [10, 20, 30, 40, 50, 11]
# # Your code here
# my_list . 
# # Output should be: [11,50,40,30,20,10
my_list = [10, 20, 30, 40, 50, 11]
my_list.reverse()
print(my_list)

# Task 2:
# Common Elements:
# Given two lists 
# them.
# list1 and 
# list2 , find and print the common elements between 
# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7, 8]
# # Your code here
# 2
# Quiz Questions:
# # Output should be: [4, 5]
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
result=[x for x in list1 if x in list2]
print(result)

# Task 3:
# Unique Elements:
# Create a new list 
# unique_list containing only the unique elements from the 
# given list 
# original_list . Print the unique list.
# original_list = [1, 2, 2, 3, 4, 4, 5]
# Your code here
# Output should be: [1, 2, 3, 4, 5]
original_list = [1, 2, 2, 3, 4, 4, 5]
duplicate_list=[]
for i in original_list:
    if i not in duplicate_list:
        duplicate_list.append(i)
print(duplicate_list)

# Task 4:
# Remove Duplicates:
# Remove duplicate elements from the given list 
# without duplicates while preserving the order.
# duplicated_list and print the list 
# duplicated_list = [1, 2, 2, 3, 4, 4, 5]
# Your code here
# Output should be: [1, 2, 3, 4, 5]
duplicated_list = [1, 2, 2, 3, 4, 4, 5]
original_list=[]
for i in duplicate_list:
    if i not in original_list:
        original_list.append(i)
print(original_list)

# Exercise 1 List Concatenation
# Write a Python script that concatenates two lists and prints the result.
list_1=[1,2,3,4,5]
list_2=[6,7,8,9,10]
result=list_1+list_2
print(result)

# Exercise 2 List Repetition
# Write a Python script that repeats a list three times and prints the result.
list_1=[1,2,3,4,5]
print(list_1*3)

# Exercise 3 List Removal
# Write a Python script that removes the elements at even indices from a list.
list=[]
numbers=[1,2,3,4,5,6,7,8,9,10]
for i in numbers:

    if i%2==0:
        list.append(i)
print(list)



# Exercise 4 List Insertion
# Write a Python script that inserts the numbers 10, 11, and 12 at the beginning of 
# a list
numbers=[1,2,3,4,5,6,7,8,9,10]
numbers[0:0]=[10,11,12,]
print(numbers)
# List comprehensions
#  Square Numbers Create a list of squares of numbers from 1 to 10.
for i in range(1,11):
    result=i**2
    print(result)

#  Even Numbers Generate a list of even numbers from 1 to 20.
even_numbers=[]
for i in range(1,21):
    if i%2==0:
        even_numbers.append(i)
print("even numbers:", even_numbers)

# Words Lengths Given a list of words, create a list containing the lengths of 
# each word.
# words = ["apple", "banana", "cherry", "date"]
empty_list=[]
words = ["apple", "banana", "cherry", "date"]
for i in words:
    # if i==words:
        empty_list.append(len(i))
print(empty_list)
# print(len(empty_list[1]))
# print(len(empty_list[2]))
# print(len(empty_list[3]))

