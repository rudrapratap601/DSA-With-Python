"""
Find the Fibonacci Number
"""

def fibo(idx : int):

    if idx == 0 or idx == 1:
        return idx

    return fibo(idx - 1) + fibo(idx - 2)

print(fibo(7))
