# OOPS
class phone():
    def calling(self,):
        print(f" he is calling:")
result=phone()
result.calling()

# class and object
class person_details():

    name="amar"
    collage="rk collage"
    course="b_tech in aiml"
    roll_no=6159

    def details(self):
        print(f"silent boy {self.name}")

    def details1(self):
        print(f"{self.name} is studying at {self.collage}")

    def details2(self):
        print(f"his roll number is {self.roll_no}")

object=person_details()
object.details()
object.details1()
object.details2()

# multiple objects calling from sinle class
class smart_phone():
    company="iQZ10x"
    ram="8gb"
    color="blue"
    storage=128

    def calling(self,company,ram,color):
        print(f"he is calling from {company} and the ram is {ram} and color is {color}")

    def message(self,message):
        print(f"{message} sent successfully !")

# craeting object
# object_name=class_name()
result=smart_phone()
result.calling("nokia","4gb","yellow")
result.message("hello junnu")

result1=smart_phone()
result1.calling("samsung","6gb","pink")
result1.message("chitti thalli")

# __init__
class laptop():
    def __init__(self,company="samsung",color="silver",size="15.6inch"):
        self.company=company
        self.color=color
        self.size=size

    def display_color(self,):
        print("company:",self.company)
        print("color:",self.color)
        print("size:",self.size)




sample=laptop()
sample.display_color()


sample1=laptop("dell","white","13 inches")
sample1.display_color()


# single inheritance
# Single inheritance means one child class inherits from only one parent class.
class father():
    def house(self,):
        print(f"father has a house !")

class  child(father):
    def land(self,):
        print(f"child has a land !")

child=child()
child.house()
child.land()
        
# 2. Multiple Inheritance
# Multiple inheritance means one child class inherits
# properties and methods from two or more parent classes.
class father():
    def land(self,):
        print(f"father has a land !")

class mother():
    def gold(self,):
        print(f"mother have 5 grams of gold !")

class child(father,mother):
    def display(self):
        print("he can access both nother and father class ! ")

object=child()
object.land()
object.gold()
object.display()



# 3. Multilevel Inheritance

# Multilevel inheritance means a class 
# inherits from another derived class, creating a chain of inheritance.
class grandfather():
    def land(self,):
        print(f"grandfather has a land !")

class father(grandfather):
    def properties(self,):
        print(f"grand father class inherits father !")

class child(father):
    def bike(self,):
        print(f"father property can inherit child !")

obj=child()
obj.bike()
obj.properties()
obj.land()


# 4. Hierarchical Inheritance
# Hierarchical inheritance means multiple
# child classes inherit from one common parent class.
class animal:
    def eat(self,):
        print(f"animal  eat food !")

class dog(animal):
    def barks(self,):
        print(f"dog barks !")

class cat(animal):
    def meows(self):
        print(f"cat sounds like meows !")

object=cat()
object.meows()
object.eat()


# 5. Hybrid Inheritance
# Hybrid inheritance is a combination of two or more types of inheritance.
# Let's understand using a combination
#  of hierarchical and multiple inheritance.
class A:
    def display(self):
        print(f"hello junnu !")

class B:
    def display1(self):
        print(f"this is your amar !")

class C:
    def display2(self):
        print(f"amar loves junnu !")

class D(B,C,A):
    def display3(self):
        print(f"this is hericial class !")

result2=D()
result2.display3()
result2.display2()
result2.display1()
result2.display()

# ENCAPSULATION
# A. Public Variables
# Definition: Public variables can be accessed 
# from inside and outside the class.
class public():
    def __init__(self):
        self.name="amarnath"
object=public()
print(object.name)

# B. Protected Variables
# Definition: Protected variables are 
# intended to be accessed within the class and its subclasses.
class amar():
    def display(self,):
        self._name="amarnath"      
        print(f"his name is {self._name}")

class tmarks(amar):
    def display2(self,):
        self._marks=90
        print(f"his marks is {self._marks}")

sample=tmarks()
sample.display2()
sample.display()

# C. Private Variables
# Definition: Private variables are intended to
# be accessed only within the class.

# In Python, we use double underscores __ before the variable name.
class amar():
    def display(self,):
        self.__name="amarnath"      
        print(f"his name is {self.__name}")

class tmarks(amar):
    def display2(self,):
        self.__marks=90
        print(f"his marks is {self.__marks}")

sample=tmarks()
# print(sample.__name)
# print(sample.__marks)
sample.display2()
sample.display()

# 4. Getter and Setter Methods
# Getter and Setter methods provide controlled access to private variables.
# What is Getter?
# A getter method is used to retrieve the value of a private variable.
# What is Setter?
# A setter method is used to update the value of a private variable.
class student():
    def __init__(self):
        self.__marks=0

    def get_marks(self,):
        return self.__marks

    def set_marks(self,marks):
        if 0<=marks<=100:

            self.__marks=marks

        else:
            print("invalid !")

object=student()
object.set_marks(90)
print(f"marks:",object.get_marks())
        

# setter and getters
class employee:
    def __init__(self,name,salary):
        self.name=name
        self._salary=salary

    def get_salary(self,):
        return self._salary

    def set_salary(self,salary):
        if salary>0:
            self._salary=salary
            print("salary updated succesfully !")
        else:
            print("invalid salary !")

    def display(self,):
        print("name:",self.name)
        print("salary:",self._salary)

object2=employee("amarnath",1000000000)
object2.display()

object2.set_salary(2000000000)

print(f"updated salary:",object2.get_salary())



# 1. What is Polymorphism in Python?
# Polymorphism means one name, many forms.

# In Python, polymorphism allows the same method name to perform different actions depending on the object.
class students:

    def name(self,):
        print(" amarnath ")

class person:

    def name(self,):
        print(" madhu ")

obj=person()
obj1=students()
obj.name()
obj1.name()

# 3. Polymorphism in Our Bank Management Project
# Let's implement polymorphism using our banking project.

# We have two types of accounts:
# - Savings Account
# - Current Account
# Both have a withdraw() method, but their withdrawal rules are different.

class bankaccount:
    def withdraw(self,amount):
        print("normal withdraw successful ! ")

class savingsaccount(bankaccount):
    def withdraw(self,amount):
        print("savings withdraw successful ! ")

class currentaccount(bankaccount):
    def withdraw(self, amount):
        print("current account withdraw successful !")

result=currentaccount()
result1=savingsaccount()

result.withdraw(100)
result1.withdraw(200)


# 1. Polymorphism using Different Classes
class student:
    def display(self,):
        print("this is student class !")

class teacher:
    def display(self,):

        print("this is teacher class")

a=teacher()
b=student()
a.display()
b.display()


#  Polymorphism using Inheritance (Method Overriding)

# Interview Definition
# Method Overriding: When a child class provides its own implementation
#  of a method that is already
#  defined in its parent class, it is called Method Overriding.
# Polymorphism using Operators (Operator Overloading)

a=10
b=20
result=a+b
print(result)

c="amar"
d="nath"
result1=c+d
print(result1)

# 5. Real-World Example – Payment System
class bank:
    def payment(self,):
        print("this is  bank class !")
class bankaccount:
    def payment(self,):
        print("this is bankaccount class !")
def account(obj):
      obj.payment()
a=bankaccount()
b=bank()
account(a)
account(b)

# class bank:
#     def payment(self):
#         print("this is bank class!")


# class bankaccount:
#     def payment(self):
#         print("this is bankaccount class!")


# def account(obj):
#     obj.payment()


# a = bankaccount()
# b = bank()

# account(a)
# account(b)

# 1. What is Abstraction?
# Abstraction means hiding internal implementation details 
# and showing only essential features to the user.
from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("Dog barks")


d = Dog()
d.sound()