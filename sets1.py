# union 
set_1={1,2,3,4}
set_2={4,5,6}
result=set_2.union(set_1)
print(result)

# intersection
set_1={1,2,3,4}
set_2={4,5,6}
result=set_2.intersection(set_1)
print(result)

# symmetric diffence
set_1={1,2,3,4}
set_2={4,5,6}
result=set_2.symmetric_difference(set_1)
print(result)

# difference
set_1={1,2,3,4}
set_2={4,5,6}
result=set_1.difference(set_2)
print(result)

# disjoint
set_1={1,2,3}
set_2={4,5,6,2}
result=set_1.isdisjoint(set_2)
print(result)

# subset
set_1={1,2,3}
set_2={1,2,3,4}
result=set_1.issubset(set_2)
print(result)

# superset
set_1={1,2,3}
set_2={1,2,3,4}
result=set_1.issuperset(set_2)
print(result)


# frozenset
set={1,2,3,4,5,6,7,8,9,10}
print(set)
result=frozenset(set)
# result.add(11)
print(result)

# Task 1: Set Intersection
# Write Python code to find and print the intersection of the following two sets:
# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# Your code here
# Output should be: {4, 5}
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
result=set1.intersection(set2)
print(result)

# Task 2: Set Union
# Write Python code to find and print the union of the following two sets:
# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# Your code here
# Output should be: {1, 2, 3, 4, 5, 6, 7, 8}
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
result=set1.union(set2)
print(result)

# Task 3: Set Difference
# set2 :
# Write Python code to find and print the elements present in 
# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# Sets Quiz
# set1 but not in 
2
# Your code here
# Output should be: {1, 2, 3}
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
result=set1.difference(set2)
print(result)

# Task 4: Set Symmetric Difference
# Write Python code to find and print the symmetric difference of the following 
# two sets:
# set1 = {1, 2, 3, 4, 5}
# set2 = {4, 5, 6, 7, 8}
# Your code here
# Output should be: {1, 2, 3, 6, 7, 8}
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
result=set1.symmetric_difference(set2)
print(result)

# Task 5: Set Membership Test
# Write Python code to check if the element 3 is present in the set 
# my_set = {1, 2, 3, 4, 5}
# Your code here
# Output should be: True
my_set = {1, 2, 3, 4, 5}
result=3 in my_set
print(result)

# Exercise 1: Set Intersection
# Write a Python script that finds and prints the intersection of two sets
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
result=set1.intersection(set2)
print(result)

# Exercise 2: Set Union
# Write a Python script that finds and prints the union of two sets.
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
result=set1.union(set2)
print(result)
# Exercise 3: Set Difference
# Write a Python script that finds and prints the difference between two sets.
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
result=set1.difference(set2)
print(result)
# Exercise 4: Set Symmetric Difference
# Write a Python script that finds and prints the symmetric difference between 
# two sets
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
result=set1.symmetric_difference(set2)
print(result)