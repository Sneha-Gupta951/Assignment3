# task1
import math


def factorial(n):
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Enter a number: "))
result = factorial(num)

print("factorial of", num, "is", result)

# task2

number = int(input("Enter a number: "))
square_root = math.sqrt(number)
print("square root of", number, "is", square_root)
log = math.log(number)

print("log of", number, "is", log)

sin = math.sin(number)
print("sin of", number, "is", sin)



