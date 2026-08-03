### MOdules--->A module is simply a Python file containing code that you can reuse in another Python file
# from math_operations import addition,substraction,multiply,division 
# print(addition(2,3))
# print(substraction(8,3))
# print(multiply(3,5))
# print(division(9,3))

### PAckages ---> A package is basically a folder containing related Python modules.

# from operations.arithmetic import addition,substraction,multiply
# from operations.comparision import maximum, minimum
# print(addition(2,5))
# print(substraction(5,3))
# print(multiply(23,456))

# print(maximum(3,6))
# print(minimum(45,45))

### import 
# import math,random
# print(math.sqrt(144))
# print(math.pi)
# print(math.factorial(5))
# print(random.randint(1,6))

### EXCEPTION HANDLING---> An exception is an error that occurs while the program is running

# try
# except
# else-->The else block executes only if there was no exception
# finally-->finally executes whether an exception occurs or not.
# raise-->intentionally create an exception using raise

# a = 10
# b = 0

# print(a / b) #Zero divise error

# number = int(input("Enter a number: ")) #if user enters "name" it raises ##Value error

# try:
#     a = int(input("Enter a Value: "))
#     b = int(input("Enter b value: "))
#     c = a+b
# except ValueError:
#     print("enter Numbers only")
# else:
#     print(c)
# finally:
#     print("Code is executed successfully")

# try:
#     a = int(input("Enter a value: "))
#     b =  int(input("Enter b value: "))
#     c = a/b
# except ValueError:
#     print("Enter Numbers Only")
# except ZeroDivisionError:
#     print("Cannot be divided by zero")
# else:
#     print(c)
# finally:
#     print("Program Execution is completed")

# try:
#     age = int(input("Enter your Age: "))
# except ValueError:
#     print("Enter Numbers only")
# if age <=17:
#     raise ValueError("you are not Eligible")
# else:
#     print("You are Eligible")

# try:
#     age = int(input("Enter your age: "))
#     if age < 0:
#         raise ValueError("Age not in negetive")
#     if age < 18:
#         raise ValueError("You must be 18 years or older")
#     if age > 60:
#         raise ValueError("You must be 60 or lower")
# except ValueError as e:
#     print(e)
# else:
#     print("you are eligible")

### FILE Handling--->File handling is very important because real applications constantly work with 
#                    files—logs, configuration files, datasets, reports, JSON, CSV, etc

# File Modes
# Mode	Meaning
# r	Read
# w	Write
# a	Append
# x	Create new file
# r+	Read + write

# file = open("example.txt", "r")
# "example.txt" → file name
# "r" → mode (read)
# file → file object

### Reading file 
# file = open("example.txt", "r")
# content = file.read()
# print(content)
# file.close()

### Reading only one line 
# file = open("example.txt", "r")
# print(file.readline())
# print(file.readline())
# file.close()

## Readlines()-->Reads all lines and returns them as a list
# file = open("example.txt", "r")
# lines = file.readlines()
# print(lines)
# file.close()

## Write File--> "w" replaces the existing content
# file = open("example.txt", "w")
# file.write("Python is awesome")
# file.close()

## Append--> "a" the content doesnt change it will add to the existing content
# file = open("example.txt","a")
# file.write("\nMachine Learning is more awesome")
# file.close()

# with open("student.txt","w") as file:
#     file.write("Name: Lokey \nCollege: MITS \nAge: 22")

# with open("student.txt","r") as file:
#     content = file.read()
# print(content)

# read()       → entire file → string
# readline()   → one line    → string
# readlines()  → all lines   → list

# with open("student.txt","r") as file:
#     content = file.readlines()
#     for i in content:
#         print(i)

# with open("student.txt","a") as file:
#     content = file.write("\ncourse: Artificial Intelligence")
# with open("student.txt","r") as file:
#     content = file.read()
#     print(content)

# try:
#     with open("student_data.txt","r") as file:
#         content = file.read()
#         print(content)
# except FileNotFoundError:
#     print("File Not found")

### Lambda Functions-->A lambda function is a small, anonymous function that is usually used when you need a simple function for a short operation
## General syntax is ==> "lambda arguments: expression"

## NOrmal function 
# def square(x):
#     return x * x

# print(square(5))

##Lambda function
# square = lambda x: x*x
# print(square(5))
# sq = lambda x:x**2
# print(sq(5))
# max_num = lambda a,b:max(a,b)
# print(max_num(5,7))
# even_odd = lambda x:x%2==0
# print(even_odd(5))
# print(even_odd(4))

## map() in lambda Functions
# numbers = [2, 4, 6, 8, 10]
# res = map(lambda x : x**2, numbers)
# print(list(res))
# res2 = map(lambda x: x**3, numbers)
# print(list(res2))
# res3 = map(lambda x: x+10, numbers)
# print(list(res3))

## filter() in lambda Functions

# map()    → "Change the values"
# filter() → "Choose the values"

# numbers = [3, 8, 12, 15, 20, 7, 30, 11]
# res1 = filter(lambda x:x%2 == 0, numbers)
# print(list(res1))
# res2 = filter(lambda x:x > 10, numbers)
# print(list(res2))
# res3 = filter(lambda x: x % 3 == 0, numbers)
# print(list(res3))

## reduce()--->It repeatedly combines values until you get one final value since its not a builtin function like map() and filter()
# from functools import reduce
# numbers = [2, 3, 4, 5]
# res1 = reduce(lambda a,b : a+b, numbers)
# print(res1)
# res2 = reduce(lambda a,b:a*b, numbers)
# print(res2)
# res3 = reduce(lambda a,b: max(a,b),numbers)
# print(res3)

### Iterators--> converts the iterable into an iterator,
### We'll learn why list is iterable but not an iterator, and what happens when next() reaches the end
# numbers = [10, 20, 30, 40]
# iterator = iter(numbers)
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))

# numbers = [10, 20, 30]
# try:
#     iterator = iter(numbers)
#     print(next(iterator))
#     print(next(iterator))
# except StopIteration:
#     print("iteration is Stopped Here")

### Generators are one of the most useful Python concepts for handling large amounts of data efficiently
## A generator uses yield
## A normal function uses return
## Once return executes, the function ends.

### What does yield do...?
## yield --> pauses the function and remembers where it stopped

# def numbers():
#     print("Starting")
#     yield 10

#     print("Middle")
#     yield 20

#     print("Ending")
#     yield 30
# gen = numbers()

# print(next(gen))
# print(next(gen))
# print(next(gen))

## For the Above Code the execution will be like
# next(gen)
#    ↓
# Starting
#    ↓
# yield 10
#    ↓
# pause

# next(gen)
#    ↓
# resume
#    ↓
# Middle
#    ↓
# yield 20
#    ↓
# pause

# next(gen)
#    ↓
# resume
#    ↓
# Ending
#    ↓
# yield 30

# Generator vs List

# numbers = [1, 2, 3, 4, 5]
# The entire list is stored in memory.

# A generator:
# def numbers():
#     for i in range(1, 6):
#         yield i
# produces values one at a time.
# This becomes very useful when working with millions of records.

## A function containing yield is called a generator function
# def count():
#     yield 1
#     yield 2
#     yield 3
# result = count() # Calling the generator function

# def number():
#     yield 10
#     yield 20
#     yield 30
#     yield 40                    ## OUTPUT is 
#     yield 50                      10 
# gen = number()                    20
# print(next(gen))                  30 ## the generator is paused after 30
# print(next(gen))                  40 ## continues from where it stopped
# for i in number():                50 ## Because the generator remembers its position
#     print(i)

# def generate_numbers(n):
#     for i in range(n):
#         yield i
# gen = generate_numbers(5)

### DECORATORS
# Decorators are a very important Python concept, especially when you start working with FastAPI, Flask, authentication, logging, and APIs.

# In Decorators --> Functions can be stored in variables
# Python treats functions like objects.

# def greet():
#     print("Hello")
# x = greet
# x()
# Output:

# Hello-->output

# Notice one thing here 
# x = greet
# not:
# x = greet()
# The first stores the function itself
## Functions can be passed to other functions
# def greet():
#     print("Hello")
# def execute(func):
#     func()
# execute(greet)
# Output:

# Hello ---> output

# Here:
# execute(greet)
# passes greet as an argument but actually greet is function that we created so thats the decorators will do

### Creating a Decorator
# Now:
# def decorator(func):
#     def wrapper():
#         print("Before function")
#         func()
#         print("After function")

#     return wrapper

# We can apply it on: 
# def greet():
#     print("Hello")
# greet = decorator(greet)
# greet()
# Output:

# Before function
# Hello               ### Output 
# After function

# This is the basic idea behind decorators.

### The @ Syntax

# Python gives us a cleaner way:

# @decorator
# def greet():
#     print("Hello")

# This is 
    # |
    # |
    # v
# @decorator
# def greet():

# is essentially equivalent to:

# def greet():
#     print("Hello")
# greet = decorator(greet)

# So when you see:

# @app.route(...)
# in Flask 

# And 

# @app.get(...)
# in FastAPI, you're seeing decorator syntax.


# def my_decorator(func):
#     def wrapper():
#         print("before Function")
#         func()
#         print("after Function")
#     return wrapper

# def hello():
#     print("hello")
# hello = my_decorator(hello)
# hello()

## Now using @ — the real decorator syntax.
## hello = my_decorator(hello) This can be replaced with @my_decorator

# def my_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Before function")
#         func(*args, **kwargs)
#         print("After function")
#     return wrapper

# @my_decorator
# def hello(name):
#     print(f"Hello {name}")
# hello("Lokesh")
# hello("Ravi")

# def my_decorator(func):
#     def wrapper(*args):
#         print("before function")
#         func(*args)
#         print("after function")
#     return wrapper
# @my_decorator
# def add(a,b):
#     print(a+b)
# add(2,4)

# concept: return()

# The challenge specifically used:

# result = add(10, 20)
# print(result)

# add() needs to return a + b, rather than print it.

# And your decorator needs to capture and return that value.

# def my_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Before function")
#         result = func(*args, **kwargs)
#         print("After function")
#         return result
#     return wrapper


# @my_decorator
# def add(a, b):
#     return a + b
# result = add(10, 20)
# print(result)

# Output:

# Before function
# After function
# 30

# he key pattern to remember

# This is an extremely important decorator pattern:

# def wrapper(*args, **kwargs):
#     result = func(*args, **kwargs)
#     return result

# Structure of execution of decorators
# arguments
#    ↓
# wrapper(*args, **kwargs)
#    ↓
# original function
#    ↓
# result
#    ↓
# return result

# def my_decorator(func):
#     def wrapper(*args,**kwargs):
#         print("Before function")
#         res = func(*args,**kwargs)
#         print("After Function")
#         return res
#     return wrapper
# @my_decorator
# def introduce(name,age):
#     return f"My name is {name} and I am {age} years old"
# result = introduce("lokey",236)
# print(result)

### RECURSION

## A recursive function is a function that calls itself:

# def countdown(n):
#     if n == 0:
#         return
#     print(n)
#     countdown(n-1)
# countdown(5)

## Python Executes recorsion like this way

# countdown(3)
#     ↓
# print(3)
#     ↓
# countdown(2)
#     ↓
# print(2)
#     ↓
# countdown(1)
#     ↓
# print(1)
#     ↓
# countdown(0)
#     ↓
# return


# The crucial part is base case ans it is given below

# if n == 0:
#     return
# Without a base case, recursion can continue indefinitely

# The Recursive case

# countdown(n - 1)
# This makes the function call itself with a smaller/simpler problem

##Factorial by recursion
# def fact(n):
#     if n == 1:
#         return 1
#     return n*fact(n-1)
# print(fact(6))

# def fibonacci(n):
#     if n <= 1:
#         return n
#     return fibonacci(n-1) + fibonacci(n -2)
# print(fibonacci(6))

# Common recursion mistakes

# Mistake 1 — No base case
# def test(n):
#     print(n)
#     test(n - 1)
# This never knows when to stop.
# Eventually Python raises:
# RecursionError

# Mistake 2 — Wrong base case
# def factorial(n):
#     if n == 100:
#         return 1
#     return n * factorial(n - 1)
# Calling factorial(5) will never reach 100.
# The base case must be reachable.

# Mistake 3 — Not moving toward the base case
# def countdown(n):
#     if n == 0:
#         return
#     countdown(n + 1)
# Starting with 5 gives:
# 5 → 6 → 7 → 8 → ...
# It moves away from 0.
# You need:
# countdown(n - 1)

# Mistake 4 — Forgetting return
# This is especially important with factorial:
# def factorial(n):
#     if n == 1:
#         return 1
#     n * factorial(n - 1)
# The recursive calculation happens, but the result isn't returned.

### Enumerate 
##enumerate() is useful when you're looping through a collection and need both the index and the value

# Without enumerate
# names = ["Lokesh", "Ravi", "John"]
# for i in range(len(names)):
#     print(i, names[i])

# with enumerate()
# list1 = ["lokey","pranay","praneeth","khalid","ram","koushi","likki","vikki"]
# for index,val in enumerate(list1):
#     print(index, val)
## By Default enumerate() starts with zero

# skills = ["Python", "SQL", "Machine Learning", "Deep Learning", "Generative AI"]
# for i,v in enumerate(skills,start=1):
#     print(i,v)

## ZIP --> zip() is used to combine corresponding elements from multiple iterables

# names = ["loke","pranay","praneeth","khalid","ram","koushi","likki","vikki"]
# ages = [232,45,56,7,7,67,89,45]
# res = zip(names,ages)
# print(list(res))

# Using zip() in a loo
# We can directly unpack the pairs.

# names = ["loke","pranay","praneeth","khalid","ram","koushi","likki","vikki"]
# ages = [232,45,56,7,7,67,89,45]
# for name,age in zip(names,ages):
#     print(name,age)

# students = ["Lokesh", "Ravi", "John", "Anil"]
# marks = [85, 92, 78, 88]
# for name,scor in zip(students,marks):
#     print(f"{name} scored {scor}")

## any() and all()
## These are very useful when working with conditions and collections.

## any() returns True if at least one element is truthy

numbers = [12, 18, 24, 30, 36]
res = any(x>30 for x in numbers)
print(res)


## all() returns True only if every element is truthy

res2 = all(x%6==0 for x in numbers)
print(res2)

res3 = any(x%2 != 0 for x in numbers)
print(res3)