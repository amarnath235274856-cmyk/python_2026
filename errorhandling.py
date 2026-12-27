# Error Handling
# try:
#     # Code that may raise an exception 
#     # ...
# except ExceptionType as e:
#     # Handle the exception
#     # ...
# else:
#     # Code to execute if no exception is raised 
#     # ...
# finally:
#     # Code to execute regardless of whether an exception was 
#     # ...
try:
    number1=int(input("enter number1:"))
    number2=int(input("enter number2:"))
    result=number1/number2
except ZeroDivisionError as e:
    print("zeroDivisionError:",{e})
except ValueError as e:
    print("value error:", {e})
else:
    print("adding two  oprations result:", {result})
finally:
    print("finally block always execute if the condition is fail or true")

# ValueError Raised when an operation or function receives an argument of 
# the correct type but an inappropriate value):
# 1
# Error Handling
# try:
#     # code that might raise a ValueError
# except ValueError as e:
#     print(f"ValueError: {e}")
try:
    # a=10
    b=int("hello")
    # result=b
except ValueError as e:
    print("value error:",{e})
# else:
#     print("value error occured :",{result})

# TypeError Raised when an operation or function is applied to an object of an 
# inappropriate type):
# try:
#     # code that might raise a TypeError
# except TypeError as e:
#     print(f"TypeError: {e}")
try:

    # a=int(input("enter number 1:"))
    # b=int(input("enter number 2:"))
    result=10+"hello"
except TypeError as e:
    print("type error:",{e})
else:
    print(result)

# FileNotFoundError Raised when a file or directory is requested but cannot be 
# found):
# try:
#     # code that might raise a FileNotFoundError
# except FileNotFoundError as e:
#     print(f"FileNotFoundError: {e}")
try:

    some=open("student.txt" , "r")
    print(some)
except FileNotFoundError as e:
    print("error is :",{e})


# FileNotFoundError Raised when a file or directory is requested but cannot be 
# found):
# try:
#     # code that might raise a FileNotFoundError
# except FileNotFoundError as e:
#     print(f"FileNotFoundError: {e}")
try:
    a=10
    b=0
    result=a/b
except ZeroDivisionError as e:
    print("error is:", {e})

# IndexError Raised when a sequence subscript is out of range):
# try:
#     # code that might raise an IndexError
# except IndexError as e:
#     print(f"IndexError: {e}")
try:
    list=[1,2,3,4,5,6,7,8,9,10]
    print(list[20])
except IndexError as e:
    print("error is :", {e})

# KeyError (Raised when a dictionary key is not found):
# 2
# Error Handling
# try:
#     # code that might raise a KeyError
# except KeyError as e:
#     print(f"KeyError: {e}")3
try:
    dict={1:"amar",
          2:"sai",
          3:"sudha"}
    print(dict[4])
except KeyError as e:
    print("error is :",{e})
else:
    print("key error:")

# RuntimeError Raised when an error is detected that doesnʼt fall in any of the 
# other categories):
# try:
#     # code that might raise a RuntimeError
# except RuntimeError as e:
#     print(f"RuntimeError: {e}")

try:
    age=20
    if age<18:
        raise RuntimeError("not eligble to vote:")
    print("eligble:")
except RuntimeError as e:
    print("error is:",{e})

# Exception Base class for all exceptions):
# 3
# Error Handling
# try:
#     # code that might raise any exception
# except Exception as e:
#     print(f"Exception: {e}")
# try:
#     d=10
#     e=0
#     result=d/e
# except Exception as e:
#     print("error is :",{e})
try:
    a = 10
    b = 0

    result = a / b

except Exception as e:
    print("Error:", e)

# AttributeError Raised when an attribute reference or assignment fails):
# try:
#     # code that might raise an AttributeError
# except AttributeError as e:
#     print(f"AttributeError: {e}")
try:
    hello=20
    hello.pop(30)
except AttributeError as e:
    print("error is :",{e})

# OverflowError (Raised when an arithmetic operation exceeds 
# the limits of the current Python interpreter):
# try:
#     # code that might raise an OverflowError
# except OverflowError as e:
#     print(f"OverflowError: {e}")
import math

try:
    num = 1000
    result = math.exp(num)

    print("Result:", result)

except OverflowError as e:
    print("Number is too large",{e})


# IOError Base class for I/O-related errors):
# try:
#     # code that might raise an IOError
# except IOError as e:
#     print(f"IOError: {e}"
# try:
#     file=open("amar.txt","r")
#     data=file.read()
#     print(data)
#     file.close()
# except IOError as e:
#     print("error is :" ,{e})
try:
    file = open("student.txt", "r")

    data = file.read()

    print(data)

    file.close()

except IOError as e:
    print("Unable to read file",{e})