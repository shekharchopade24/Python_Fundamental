# Python Function Module

# 1. Addition
def add(a, b):
    return a + b


# 2. Subtraction
def subtract(a, b):
    return a - b


# 3. Multiplication
def multiply(a, b):
    return a * b


# 4. Division
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


# 5. Factorial
def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers"

    result = 1
    for i in range(1, n + 1):
        result *= i

    return result


# 6. Check Even or Odd
def even_odd(n):
    if n % 2 == 0:
        return "Even Number"
    return "Odd Number"


# 7. Check Prime Number
def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True