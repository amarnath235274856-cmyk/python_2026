# Break Statement:
# Syntax:
# for item in iterable:
# if condition:
# break
for i in range(1,10):
    if i==5:
        
        break
    print(i)
print(f"last iteration is {i}")

for i in range(1,20):
    if i>5:
        break
    print(i)
print(f"last iteration is {i}")

list=[1,2,3,4,5,6,7,8,9,10]
for i in list:
    if i==10:

        print(f"found")
        break
else:
    print(f"not found")

# continue
# Syntax:
# for item in iterable:
# if condition:
# continue
# # code here will be skipped if the condition is met
for i in range(1,10):
    if i==6:
        
        continue
    print(i)
print(f"last iteration is {i}")

for i in range(1,20):
    if i==10:
        pass
print(f"is iteration occurs {i}")


# Problem 1 Using 
# break in a While Loop
# Write a Python program that takes a list of numbers as input 
# numbers = [25, 30, 
# 20, 40, 15, 25] and prints the sum of the numbers. However, if the sum exceeds 
# 100, stop adding numbers and print "Sum exceeded 100".
numbers=[25,30,20,40,15,25]
sum=0
for i in numbers:

    sum+=i

    if sum>=100:

        break
print(sum)

# Problem 2 Using 
# continue in a For Loop
# Write a Python script that uses a for loop to iterate through numbers from 1 to 
# 600. Print only the odd numbers, skipping the even ones using the 
# statement
for i in range(1,601):
    if i%2!=0:
        print(i)
        continue
        
print(f"last iteration is {i}")


# Problem 3 Using 
# pass in Conditional Statements
# continue 
# 1
# Quiz and Coding Exercise
# Write a Python script that checks if a number is even or odd. If the number is 
# even, print "Even"; if odd, do nothing (use the 
# pass statement).
number=10
if number%2!=0:
    print("even")
    
else:
    pass


# Problem 4 Combining Transfer Statements
# Write a Python script that iterates through a list of words. If the word is "break," 
# exit the loop using the 
# break statement. If the word is "skip," skip the rest of the 
# code for the current iteration using the 
# continue statement. For any other word, 
# print the word.
list_1=["amar","skip","madhu","break","lokesh","kishore","kanna"]
for word in list_1:

    if word=="break":
        break
    elif word=="skip":
        continue
    else:
        print(word)
        

words = ["hello", "python", "skip", "java", "break", "coding"]

for word in words:
    if word == "break":
        break
    elif word == "skip":
        continue
    else:
        print(word)