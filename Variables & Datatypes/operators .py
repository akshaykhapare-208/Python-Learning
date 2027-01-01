# 1. Arithmetic operators: +, -, *, / etc
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

# 2. Assignment operators: =, +=, -= etc
x = 10

x += 5
print(x)  # 15

x -= 3
print(x)  # 12

x *= 2
print(x)  # 24

# 3. Comparison operators: ==, >, >=, <, != etc
age = 20

print(age == 20)  # True
print(age != 18)  # True
print(age > 18)   # True
print(age < 18)   # False

# 4. Logical operators: and, or, not.
age = 22
has_license = True

# AND
print(age >= 18 and has_license)
print("True and True: ", True and True)
print("True and False: ", True and False)
print("False and True: ", False and True)
print("False and False: ", False and False)
# True

# OR
print(age >= 18 or has_license)
print("True or True: ", True or True)
print("True or False: ", True or False)
print("False or True: ", False or True)
print("False or False: ", False or False)
# True

# NOT
print(not has_license)
print("not True: ", not True)
print("not False: ", not False)
# False