# Sorts a list in-place in ascending or descending order using the Bubble Sort algorithm
def bubble_sort(arr: list, ascending = True) -> list:
    """This function will sort the array ascending to descending"""
    # Store the length of the array
    n = len(arr)

    if ascending:
        # Outer loop: each pass bubbles the largest unsorted element to the end
        for i in range(n):
            # Flag to track whether any swaps occurred during this pass
            is_swap = False     
            # Inner loop: compare adjacent elements up to the unsorted boundary
            for j in range(n - 1 - i):
        
                # Swap if the current element is greater than the next element
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    is_swap = True

            # Exit early if no swaps occurred (the list is already sorted)
            if is_swap == False:
                return arr
    else:
        # Outer loop: handles descending order sorting
         for i in range(n):
            # Flag to track whether any swaps occurred during this pass
            is_swap = False
            # Inner loop: compare adjacent elements across the array
            for j in range(n - 1):

                # Swap if the current element is smaller than the next element
                if arr[j] < arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    is_swap = True

            # Exit early if no swaps occurred (the list is already sorted)
            if is_swap == False:
                return arr
                

    # Return the sorted list
    return arr

# Example list before sorting
arr = [12, 11, 25, 34, 22, 90]
print(arr)

# Sort the list in ascending order and print the result
sorted_arr = bubble_sort(arr) 
print(sorted_arr)