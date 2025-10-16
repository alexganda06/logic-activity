# Part 1 – Arithmetic Operator

# Task 1: Basic Calculator
a = 15
b = 4

print("a =", a, "b =", b)
print("Addition:", a+b)
print("Subtraction:", a-b)
print("Multiplication:", a*b)
print("Floating-Point Division:", a/b)
print("Integer Division:", a//b)
print("Modulus:", a%b)
print("Exponentiation:", a**b)
print()

# Task 2: Order of Operations
r1 = 5 + 3 * 2 ** 2
r2 = (5 + 3) * 2 ** 2
r3 = 10 % 3 + 5 * 2

print("Result 1 =", r1)
print("Result 2 =", r2)
print("Result 3 =", r3)
print()

# Task 3: Unit Conversion
inch = int(input("Enter the number of inches: "))
ft = inch // 12
left_inch = inch % 12
print(inch, "inches is equal to", ft, "feet and", left_inch, "inches.")
print()

# Part 2 – Logical Operator

# Task 4: Movie Ticket Price
age = int(input("Enter your age: "))
student = input("Are you a student? (True/False): ")

if student == "True":
    student = True
else:
    student = False

price = 12
if age <= 12:
    price -= 3
elif age >= 65:
    price -= 4
elif student:
    price -= 2

print("Your ticket price is $", price)
print()

# Task 5: Secure Login System
user = "alice"
passw = "wonderland"
has2fa = True

in_user = input("Enter username: ")
in_pass = input("Enter password: ")
code = input("Enter 2FA code (123456): ")

if in_user == user and in_pass == passw and (not has2fa or code == "123456"):
    print("Login successful!")
else:
    print("Login failed!")
print()

# Challenge Problem
print("=== Shipping Cost Calculator ===")

w = float(input("Enter weight (lbs): "))
dest = input("Destination (domestic/international): ")
mem = input("Membership (standard/premium): ")

cost = 10

if w > 20:
    cost += 5

if mem == "premium":
    if dest == "international":
        print("International fee waived for premium member.")
    cost = cost * 0.8
else:
    if dest == "international":
        cost = cost * 2

print("Final Shipping Cost: $", round(cost, 2))
