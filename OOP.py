# print("Hello World")
# n= 10
# for i in range(n,1,-1):
#     print(i, end="")

# name = "lokeyreddy512@gmail.com"
# print(list(name.split()))
# word = "ABCDCDC"
# s_w = "CDC"
# count = 0
# l = 0
# r = len(s_w) - 1
# if word[l:len(s_w)] == s_w:
#     count+=1
#     l += 1
#     r += 1
# print(count)
# n = 20
# if n % 3 == 0 and n % 5 == 0:
#     print("FizzBuzz")
# elif n % 3 == 0:
#     print("Fizz")
# elif n % 5 == 0:
#     print("Buzz")
# else:
#     print(n)
# n = -3
# for i in range(n,1):
#     print(i, end =" ")
# n = 8
# class Student():
#     def __init__(self,name,age,marks):
#         self.name = name
#         self.age = age
#         self.marks = marks
#     def display(self):
#         print("My Name is: ",self.name)
#         print("My Age is: ",self.age)
#         print("My Marks are: ",self.marks)
# s1 = Student("Lokey",23,901)
# s1.display()
# class Car():
#     def __init__(self,brand,price,miles):
#         self.brand = brand
#         self.price = price
#         self.miles = miles
#     def display(self):
#         print("Car Brand is: ",self.brand)
#         print("car Price is: ",self.price)
#         print("Car milage is: ",self.miles)
# c1 = Car("BMW",2300,67)
# c2 = Car("Ferrari",2999,78)
# c3 = Car("RedBull",2711,76)
# c1.display()
# c2.display()
# c3.display()
# class Student():
#     def __init__(self,name,m1,m2,m3):
#         self.name = name
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3

#     def display(self):
#         self.avg = (self.m1 + self.m2 + self.m3) // 3
#         print("My Name is Lokey: ",self.name)
#         print("My Average Marks are: ",self.avg)
# s1 = Student("lokey",42,62,63)
# s1.display()

# class Student():
#     def __init__(self, name, m1, m2, m3):
#         # your code
#         self.name = name
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3

#     def average(self):
#         # calculate average here
#         self.avg = (self.m1 + self.m2 + self.m3) // 3

#     def display(self):
#         # print name and average here
#         print("My Name is: ",self.name)
#         print("My Average is: ",self.avg)


# s1 = Student("Lokey", 42, 62, 63)

# # call the methods
# s1.average()
# s1.display()
# class student():
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def check_list(self):
#         if self.marks > 40:
#             print(f"{self.name} is passed")
#         else:
#             print(f"{self.name} is failed")

# s1 = student("lokey",67)
# s2 = student("nani",32)
# s1.check_list()
# s2.check_list()   

# class BankAcc():
#     def __init__(self,name,bal):
#         self.name = name
#         self.bal = bal
#     def deposit(self,amn):
#         self.bal += amn
#     def withdraw(self,wit):
#         if wit <= self.bal:
#             self.bal -= wit
#             print("WithDraw Succesful")
#         else:
#             print("insufficient Balance")
#     def display(self):
#         print("Account Holder Name: ",self.name)
#         print("remaining Balance is: ",self.bal)
# b1 = BankAcc("Lokey",1000)
# b1.deposit(1000)
# b1.withdraw(3000)
# b1.display()  

# class Ver():
#     college = "MITS"
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def display(self):
#         print(f"My name is {self.name} marks are {self.marks} from {self.college}")
# v1 = Ver("Lokey",32)
# v2 = Ver("Rahul",34)
# Ver.college = "ABC"          ##Ver.college = "ABC"-->its also works for changing the college name
# v1.display()
# v2.display()

### Class Method

# class Stu():
#     college = "MITS"
#     @classmethod
#     def create_class(cls, new_college):
#         cls.college = new_college

# Stu.create_class("ABC")
# print(Stu.college)

### Static Method

# class Claci():
#     @staticmethod
#     def add(a,b):
#         return a + b

# o1 = Claci.add(1,3)
# print(o1)
# class SQ():
#     @staticmethod
#     def squareofa(a):
#         return a**2
# o2 = SQ.squareofa(5)
# print(o2)


###  All Methods in a Single Program

# class Employee():
#     company = "Google"
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary
#     def display(self):
#         print(f"{self.name} working in {self.company} with {self.salary}")

#     @classmethod
#     def change_company(cls, new_company):
#         cls.company = new_company

#     @staticmethod
#     def is_valid_salary(salary):
#         if salary >= 20000:
#             return True
#         else:
#             return False
# e1 = Employee("ravi",30000)
# e2 = Employee("Navi",40000)
# e3 = Employee("Kavi",50000)
# e1.display()
# e2.display()
# o1 = Employee.change_company("Amazon")
# print(Employee.company)
# o2 = Employee.is_valid_salary(20000)
# print(o2)

### OOP - Inheritence
# Inheritance allows one class to acquire the properties and methods of another class.
# Parent Class
#     |
#  Child Class
## The child can use parent code

# class Animal():
#     def eat(self):
#         print("Animals can eat enything")
# class Dog(Animal):
#     def bark(self):
#         print("Dog is Barking at thief")
# e1 = Dog()
# e1.eat()
# e1.bark()

# Animal → Parent / Base / Superclass
# Dog    → Child / Derived / Subclass

### Inheriting __init__()

# class Person():
#     def __init__(self,name):
#         self.name = name
#     def display(self):
#         print(f"Name is : {self.name}")
# class Student(Person):
#     pass
# obj = Student("Lokey")
# obj.display()
# Even though Student doesn't have its own __init__(), it inherits the parent's __init__()

### Child can add its own functionality

# class Person():
#     def __init__(self,name):
#         self.name = name
#     def display(self):
#         print(f"My name is: {self.name}")
# class Student(Person):
#     def func(self):
#         print(f"{self.name} was studying for the exam")

# stu = Student("Lokey")
# stu.display()
# stu.func()

# Parent functionality
#        +
# Child functionality
#        ↓
# Child object

### Rule
# class A:
#     def method_a(self):
#         print("A")
# class B(A):
#     def method_b(self):
#         print("B")
# obj = B()
# obj.method_a()  # inherited
# obj.method_b()  # own method

# class Vehicle():
#     def __init__(self,brand):
#         self.brand = brand
#     def display(self):
#         print("Vehicle is started")
# class Car(Vehicle):
#     def drive(self):
#         print("Car is driving")
# obj = Car("Toyota")
# obj.display()
# obj.drive()
# print(obj.brand)

### Method Overriding
# Method overriding happens when a child class provides its own implementation of a method that already exists in the parent class

# class Vehicle():
#     def start(self):
#         print("Vehicle is mooving")
# class Car(Vehicle):
#     def start(self):
#         print("Car is moving")
# car = Car()
# car.start()
# Even though Vehicle has: start()
# Python uses the Car version because the child overrides the parent's method

## Python searches like
# Car
#  ↓
# Does Car have start()? → YES → use it
#  ↓
# Don't need Vehicle.start()

# class Animal():
#     def sound(self):
#         print("Animals may sound differently")
# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")
# dog = Dog()
# dog.sound()

### super() Keyword
## Super() is used to call the parents methods in child class
# class Animal():
#     def sound(self):
#         print("Animals may sound")
# class Dog(Animal):
#     def sound(self):
#         super().sound()
#         print("Dog can bark")
# dog = Dog()
# dog.sound()
# Call the sound() method from my parent class.

# dog.sound()
#      ↓
# Dog.sound()
#      ↓
# super().sound()
#      ↓
# Animal.sound()

## super() with __init__()
# class Person():
#     def __init__(self,name):
#         self.name = name

# class Student(Person):
#     def __init__(self, name,college):
#         super().__init__(name)
#         self.college = college
# stu = Student("Lokey","MITS")
# print(stu.name,stu.college)

# calls the parent's __init__().
# Without it, self.name wouldn't be created by Person.__init__()

# class Person():
#     def __init__(self,name):
#         self.name = name
#     def display(self):
#         print(f"Person is: {self.name}")
# class Student(Person):
#     def __init__(self, name, college):
#         super().__init__(name)
#         self.college = college
#     def display(self):
#         super().display()
#         print(f"College is: {self.college}")
# stu = Student("Lokey","MITS")
# stu.display()

### Encapsulation
## Encapsulation means controlling access to the data and methods inside a class
## Python commonly uses these for implementing Encapsulation
# public
# _protected
# __private

# 1. Public
# class Student:
#     def __init__(self):
#         self.name = "Lokesh"
# student = Student()
# print(student.name)
# name is public and can be accessed directly.

# 2.Protected — "_"
# class Student:
#     def __init__(self):
#         self._marks = 90
# student = Student()
# print(student._marks)
# So _marks isn't truly private. It's mainly a convention
# The "_" indicates:
# "This is intended for internal/subclass use"

# 3.Private — "__"
# class Student:
#     def __init__(self):
#         self.__marks = 90   ## It will give an error
# student = Student()
# print(student.__marks)      ##AttributeError               ### This  will not work

# Python internally changes the name through name mangling
#So, __marks becomes approximately:  _Student__marks
#it is technically works
# print(student._Student__marks)                             ### This will work

# class BankAccount():
#     def __init__(self,balance):
#         self.__balance = balance
#     def deposit(self, amount):
#         self.__balance += amount
#     def show_bal(self):
#         print(f"Balance is: {self.__balance}")
# bank = BankAccount(20000)
# bank.deposit(10000)
# bank.show_bal()

### Polymorphism
# Polymorphism means "many forms."
# it means the same method/interface can behave differently depending on the object.

# class Dog():
#     def sound(self):
#         print("Dog barks like bow bow")

# class Cat():
#     def sound(self):
#         print("Cat sounds like moew moew")
# dog = Dog()
# cat = Cat()
# dog.sound()
# cat.sound()

# Both objects have the same method:
# sound()
# but they behave differently.

## Polymorphism with a common function
# class Dog():
#     def sound(self):
#         print("Dog barks")
# class Cat():
#     def sound(self):
#         print("Cat Moew")
# def animal_sound(animal):
#     animal.sound()
# dog = Dog()
# cat = Cat()
# animal_sound(dog)
# animal_sound(cat)

# Polymorpism with a common Function is a very important Python concept called duck typing:
# "If it behaves like the required object, Python can use it.

### Polymorphism with inheritance

# class Animal():
#     def sound(self):
#         print("Animals May sound")
# class Dog(Animal):
#     def sound(self):
#         print("Dog Barks")
# class Cat(Animal):
#     def sound(self):
#         print("Cat Moews")
# animals = [Animal(), Dog(), Cat()]
# for i in animals:
#     i.sound()
# Different behavior depending on the object

### Abstraction
# Abstraction means hiding implementation details and exposing only what is necessary.
## Example is 
# Withdraw money
# Deposit money
# Check balance
# You don't need to know the internal implementation of the banking system.

## 1. Abstract Classes 
# Python provides the abc module for abstraction

# from abc import ABC, abstractmethod
# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass

# Here 
# @abstractmethod
# def sound(self): means ---> Every child class must implement sound().

## Implementing abstract class 
# from abc import ABC, abstractmethod
# class Animal(ABC):
#     @abstractmethod
#     def sound(self):
#         pass
# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")
# class Cat(Animal):
#     def sound(self):
#         print("Cat meows")
# dog = Dog()
# cat = Cat()
# dog.sound()
# cat.sound()

# animal = Animal() # for this you cannot directly create the abstract class 
# it will cause an error because Animal contains an abstract method that hasn't been implemented

# Animal
#    │
#    ├── sound() ← required
#    │
#    ├───────────────┐
#    ↓               ↓
#  Dog             Cat
#  sound()         sound()
#  implemented     implemented

# from abc import ABC, abstractmethod
# import math

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius = radius
#     def area(self):
#         print(math.pi*self.radius**2)
# class Rectange(Shape):
#     def __init__(self,length,width):
#         self.length = length
#         self.width = width
#     def area(self):
#         print(self.length*self.width)
# cir = Circle(4)
# rec = Rectange(4,5)
# cir.area()
# rec.area()

### Multiple Inheritence
# Multiple inheritance means a single child class inherits from multiple parent classes

# class Father():
#     def father_method(self):
#         print("this is father method")
# class Mother():
#     def mother_method(self):
#         print("this is mother method")
# class Child(Mother,Father):
#     def child_method(self):
#         print("this is child method")
# child = Child()
# child.father_method()
# child.mother_method()
# child.child_method()

# Father ──┐
#          ├──> Child
# Mother ──┘

### Multiple Inheritance with __init__()


