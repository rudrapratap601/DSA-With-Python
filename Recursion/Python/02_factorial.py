"""
Find the factorial of a number
"""

# Method 1

def factorial(fact, i, n):
    if i > n:
        print(fact)
        return
    factorial(fact * i, i + 1, n)

factorial(1, 1, 5)

# Method 2

def factorial_(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_(n - 1) 

print(factorial_(5))