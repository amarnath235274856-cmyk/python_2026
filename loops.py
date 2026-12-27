data=["amar","sai","hemu","anand"]
for item in data:
    print(f"your data is valid")
    print(f"thank you")
    break

name="amarnath"
for n in name:
    print(name)
    break


# range
# for syntax
# for variable in sequence:
    # block of code to be executed
for i in range(11):
    print(i)

for i in range(1,11):
    print(i)

for i in range(1,11,1):
    print(i)

# multiplication of table
table=int(input("enter the number:"))
for i in range(1,11):
    print(f"{table} * {i} = {table * i}")

table=int(input("enter number:"))

for i in range(1,11):
    for j in range(1,2):
         
        print(f"{table} * {i} = {table * i}")


for i in range(1,11):
    for j in range(1,11):
        print(f"{i} * {j} = {i * j}")
    print("-"*30)


# while condition:
#    block of code to executed
age=18
while age>=10:
    print("eligble:")
    break

while True:
    print("amarnath")
    while True:
        print("sairam")
        print("he is my brother")
        break
    break

while True:
    name=input("enter name:")
    print(name)
    if name=="amarnath":
        print("login successful:")
        break

# Exercise 1 Sum of Squares
# Write a Python program that calculates and prints the sum of the squares of 
# numbers from 1 to 5 using a for loop
sum=0
for i in range(1,6):
    sum+=i**2
print("sum of squares=",sum)

# Exercise 2 Countdown
# Write a Python program that uses a 
# while loop to print a countdown from 5 to 1.
count=5
while count>=1:
    
    print(count)
    count-=1

# Exercise 3 Multiplication Table with Nested For Loop
# Write a Python program to print the multiplication table for a user-specified 
# number using a nested for loop.
table=int(input("enter number:"))
for i in range(1,11):
    for j in range(1,2):
        print(f"{table}*{i}={table*i}")
# Exercise 4 
# Write a Python program that uses a "for" loop to find the sum of all even 
# numbers between 0 and 10 (inclusive).
sum=0
for i in range(1,11):
    if i%2==0:
        sum+=i
print("sum of even numbers=", sum)


# Exercise 5
# Calculate the sum of all numbers from 1 to a given number
numbers=int(input("enter number:"))
sum=0
for i in range(1,numbers+1):
    sum+=i
print("sum all of all numbers from  1 to given number =",sum)

# Exercise 6
# Display numbers from a list using loop
list=["amar","sai","hemu","kiran"]
for i in list:
    print(i)

# Exercise 7
# Display numbers from 10 to 1 using for loop
for i in range(-10,0):
    print(i)

# Exercise 8 
# Write a Python program to print the cube of all numbers from 1 to a given 
# number
numbers=int(input("enter number:"))
for i in range(1,numbers+1):
    print(i*i*i)