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
# True

# OR
print(age >= 18 or has_license)
# True

# NOT
print(not has_license)
# False