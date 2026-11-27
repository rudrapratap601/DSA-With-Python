"""
Reverse an Array using recursion

example - 

num = [5, 7, 3, 2, 1, 8, 10, 5]

left = 2 (Index)
right = 5 (Index)

output - [5, 7, 8, 1, 2, 3, 10, 5]
"""

def reverse(arr, left, right):
    left = left
    right = right

    if left >= right:
        print(arr)
        return

    arr[left], arr[right] = arr[right], arr[left]

    reverse(arr, left + 1, right - 1)

arr = [5, 7, 3, 2, 1, 8, 10, 5]
reverse(arr, 2, 5)