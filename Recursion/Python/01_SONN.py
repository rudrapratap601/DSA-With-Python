"""
Sum of N natural numbers using recursion
"""
# Method 1

def sonn(sum, i, n):
    if i > n:
        print(sum)
        return

    sonn(sum + i, i + 1, n)

sonn(0, 1, 4)

# Method 2

def sonn_(n):
    if n == 1:
        return 1
    return n + sonn_(n - 1)

print(sonn_(10))