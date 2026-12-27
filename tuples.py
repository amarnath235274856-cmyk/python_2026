tup=()
print(tup)
print(type(tup))

tuple_1=(1,2.0,"amar")
print(tuple_1)
print(type(tuple_1))

tuple_2=tuple()
print(type(tuple_2))

# length
tuple_3=(1,2,3,4,5,5,4,3,7,0,8,1,4)
print(tuple_3)
print(len(tuple_3))

# count
tuple_4=(1,2,3,4,5,5,4,3,7,0,8,1,4)
print(tuple_4)
print(tuple_4.count(5))

# index
tuple_5=(1,2,3,4,5,5,4,3,7,0,8,1,4)
print(tuple_5)
print(tuple_5.index(1))

# tuple concat
tuple_6=(1,2,3,4,5)
tuple_7=(6,7,8,9,10)
result=tuple_6+tuple_7
print(result)

# tuple repetation
print(result)

# membership test
market=("apple","banana","orange")
result="apple" in market
print(result)

# tuples task
# Create a Tuple Write a program that creates a tuple containing three 
# elements: your name, your age, and your favorite color. Then print the 
# tuple
sample_tuple=("amarnath","19","pink")
print(sample_tuple)

# Access Tuple Elements Write a program that creates a tuple containing the 
# days of the week. Then, print the third element of the tuple
sample_tuple_1=("monday","tuesday","wednesday","thursday","friday","saturday","sunday")
print(sample_tuple_1[2])

#  Tuple Concatenation Write a program that creates two tuples, one 
# containing odd numbers from 1 to 5 and another containing even numbers 
# from 2 to 6. Concatenate these two tuples and print the result.
sample_tuple_2=(1,3,5)
sample_tuple_3=(2,4,6)
result=sample_tuple_2+sample_tuple_3
print(result)

#  Tuple Unpacking Write a program that defines a tuple containing the 
# dimensions of a rectangle (length and width). Then, unpack this tuple into 
# two variables and calculate the area of the rectangle.
rectangle=(10,20)
length,width=rectangle
area=length*width
print("area of a rectangle:",area)

# Check if an Element Exists Write a program that checks if a given element 
# exists in a tuple
sample_tuple_4=(1,2,3,4,5,6,7,8,9,10)
result=2
if result in sample_tuple_4:
    print("exists")
else:
    print("not exists")


# Write a Python program to generate a bill for a supermarket purchase. The 
# program should store the items and their prices in a list of tuples. It should 
# then iterate over this list to print out each item along with its price. Finally, 
# calculate and print the total cost of all the items
# Sample Input:
# items = [("Apple", 99), ("Banana", 99), ("Milk", 49)]
# Sample Output:
# Item
# Price-------------------
# Apple
# 99.00
# Banana 99.00
# Milk
# 49.00-------------------
# Total
# 247.00

items = [("Apple", 99), ("Banana", 99), ("Milk", 49)]

total = 0

print("Item       Price")
print("-------------------")

for item, price in items:
    print(item, "    ", format(price, ".2f"))
    total = total + price

print("-------------------")
print("Total:", format(total, ".2f"))




# greetings.py
def say_hello(name):
    return f"Hello, {name}!"

default_user = "Guest"

