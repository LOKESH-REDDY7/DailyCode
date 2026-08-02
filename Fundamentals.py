### Varables --> A variable is a name used to store a value.

### Data Types
# Type	Example
# int	10
# float	10.5
# str	"Lokey"
# bool	True / False
# list	[10, 20, 30]
# tuple	(10, 20, 30)
# set	{10, 20, 30}
# dict {"name": "Lokey"}


# age = 10
# name = "lokey"
# college = "MITS"
# branch = "CSE"
# cgpa = 8.9
# is_graduated = True
# year = 2026
# experience = 0
# print(type(age))
# print(type(name))
# print(type(college))
# print(type(branch))
# print(type(cgpa))
# print(type(is_graduated))
# print(f"I am {name}, I am {age} years old and i graduated in {year}")

## IP/OP --> input() allows the user to enter information while the program is running.

# name = input("Enter your name: ")
# age = int(input("Enter Your age: "))
# college = input("Enter your college: ")
# cgpa = float(input("Enter your cgpa: "))
# print(name)
# print(age)
# print(college)
# print(cgpa)
# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# college = input("enter your college")
# print(f"My name is {name} i am {age} years old and I am from {college}")

### Operators are symbols/keywords that allow us to perform operations on values.

# +    Addition
# -    Subtraction
# *    Multiplication
# /    Division
# //   Floor Division
# %    Modulus
# **   Exponent

# a = int(input("Enter a value: "))
# b = int(input("Enter b value: "))
# print("Addition: ",a+b)
# print("Sub: ",a-b)
# print("Multip: ",a*b)
# print("Div: ",a/b)
# print("FloorDIV: ",a//b)
# print("MOd: ",a%b)
# print("Power: ",a**b)

### Comparison operators compare two values and return either

# ==    Equal to
# !=    Not equal to
# >     Greater than
# <     Less than
# >=    Greater than or equal to
# <=    Less than or equal to
# a = int(input("Enter value: "))
# b = int(input("enter value: "))
# print(a==b)
# print(a != b)
# print(a<b)
# print(a>b)
# print(a<= b)
# print(a>=b)

### Assignment oper

# =      Assignment
# +=     Add and assign
# -=     Subtract and assign
# *=     Multiply and assign
# /=     Divide and assign
# //=    Floor divide and assign
# %=     Modulus and assign
# **=    Power and assign

# a = 100
# a += 20
# print(a)
# a -= 10
# print(a)
# a *= 2
# print(a)
# a /= 5
# print(a)

### Logical operators are used to combine conditions.

# age = 25
# print(age > 18 and age < 60)
# print(age < 18 or age > 60)
# st = True
# print(not st)

### Membership Operators--> They check whether a value exists inside a collection such as a string, list, tuple, set, or dictionary.
# lang = ["telugu","kannada","Hindi","Tamil"]
# print("telugu" in lang)
# print("mara" in lang)
# print("kannada" not in lang)
# print("Marvadi" not in lang)

### Identity Operators 
# a = [10, 20, 30]
# b = [10, 20, 30]
# c = a
# print(a == b)
# print(a is b)
# print(a == c)
# print(a is c)

### Strings

# word = "python"
# print(word[0])
# print(word[-1])
# print(word[2])
# print(word[-2])
# print(len(word))

# word = "PythonProgramming"
# print(word[:6])
# print(word[6:])
# print(word[2:6])
# print(word[:6])
# print(word[12:])

# word = "PythonProgramming"
# print(word[::2])
# print(word[::3])
# print(word[::-1])
# print(word[:6])
# print(word[-6:])

# email = "lokeyreddy@gmail.com"
# username = email[:10]
# print(username)
# domain = email[11:16]
# print(domain)
# exeten = email[-3:]
# print(exeten)
# x = "I am Lokey"
# print(x.strip())

# text = "   python is easy to learn   "
# print(text.upper())
# print(text.lower())
# print(text.capitalize())
# print(text.title())
# print(text.strip())
# print(text.replace("easy","hard"))

# email = "lokeyreddy@gmail.com"

# print(email.split())

# text = "Python Java C++ JavaScript"
# lis = text.split()
# print(lis)
# print("|".join(lis))

# text = "Python is easy and Python is powerful"
# print(text.find("easy"))
# print(text.count("Python"))
# print(text.startswith("Python"))
# print(text.endswith("Programming"))

### LISTS 
### A list is a collection of multiple values stored in a single variable
### A list can contain different data types:
### Lists are ordered and mutable

# lang = ["Python", "Java", "C++"]
# print(lang)
# print(lang[0])
# print(lang[-1])
# lang[1] = "javascript"
# print(lang)
# print(lang.append("Go"))
# print(lang.insert(1, "C"))
# print(lang.remove("C++"))
# print(lang.pop())
# print(lang)

# numbers = [40, 10, 30, 20, 10, 50, 10]
# print(len(numbers))
# print(numbers.count(10))
# numbers.sort()
# print(numbers)
# new_num = sorted(numbers)
# print(new_num)
# print(numbers.index(30))
# numbers.reverse()
# print(numbers).

### TUPLES

# student = ("Lokey", 22, "CSE", 8.9)
# print(len(student))
# print(student[0])
# print(student[-1])
# student[0] = "Rahul"
# print(student)

# student = ("Lokey", 22, "CSE", 8.9)
# name, age, branch, cgp = student
# print(name)
# print(age)
# print(branch)
# print(cgp)

### SETS are collection of unique elements
# numbers = {10, 20, 30, 20, 10, 40, 30}
# print(numbers)
# print(len(numbers))
# numbers.add(50)
# print(numbers)
# numbers.remove(20)
# print(numbers)
# print(30 in numbers)

# A = {10, 20, 30, 40}
# B = {30, 40, 50, 60}
# print(A | B)
# print(A & B)
# print(A - B)
# print(A ^ B)

### DICTIONARIES This is a very important Python concept, especially for APIs, JSON, databases, and AI/ML work.

# A dictionary stores data as key-value pairs:

# student = {
#     "name": "Lokey",
#     "age": 22,
#     "branch": "CSE",
#     "cgpa": 8.9
# }
# print(student["name"])
# print(student["cgpa"])
# student["college"] = "MITS"
# print(student)
# del student["branch"]
# student["age"] = 23
# print(student)

# student = {
#     "name": "Lokey",
#     "age": 22,
#     "course": "AI",
#     "cgpa": 8.9
# }
# print(student.keys())
# print(student.values())
# print(student.items())
# print(student.get("email","Not Available"))
# student.update({"college" : "MITS"})
# print(student)
# course = student.pop("course")
# print(course)
# print(student)

# college = {
#     "student1": {
#         "name": "Lokey",
#         "marks": 85
#     },
#     "student2": {
#         "name": "Rahul",
#         "marks": 72
#     }
# }

# print(college["student1"]["name"])
# print(college["student1"]["marks"])
# print(college["student2"]["name"])
# print(college["student2"]["marks"])

### CONDITIONAL Statements if, elif, else

# marks = int(input("Enter your marks: "))
# if 90 <= marks <= 100:
#     print("A")
# elif 75 <= marks <= 89:
#     print("B")
# elif 60 <= marks <= 74:
#     print("C")
# elif 40 <= marks <= 59:
#     print("D")
# else:
#     print("Fail")

# age = int(input("Enter your age: "))
# marks = int(input("Enter your Marks: "))
# if age >= 18 and marks >= 60:
#     print("Eligible")
# else:
#     print("Not Eligible")

# allowed_roles = ["AI Engineer", "Data Scientist", "Python Developer"]
# role = input("Enter your role")
# if role in allowed_roles:
#     print("Role is Available")
# else:
#     print("Role is not Available")

## Case-insensitive version

## If the user enters:

## python developer

## your current program won't match "Python Developer" because Python strings are case-sensitive.

# allowed_roles = ["AI Engineer", "Data Scientist", "Python Developer"]
# role = input("Enter your role: ").lower()
# if role in [r.lower() for r in allowed_roles]:
#     print("Role is Available")
# else:
#     print("Role is not Available")

