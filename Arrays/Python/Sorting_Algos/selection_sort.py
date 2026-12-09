# Sorts a list in-place in ascending order using the Selection Sort algorithm
def selection_sort(arr: list) -> list:
    # Store the length of the array
    n = len(arr)

    # Outer loop: move the boundary of the unsorted sublist forward
    for i in range(n - 1):
        # Assume the current index holds the smallest element
        min_idx = i

        # Inner loop: search the remaining unsorted elements for the true minimum
        for j in range(i + 1, n):
            # Update min_idx if a smaller element is found
            if arr[j] < arr[min_idx]:
                min_idx = j

        # Swap the found minimum element with the first unsorted element at index i
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

    # Return the sorted list
    return arr

# Example list before sorting
arr = [12, 11, 25, 34, 22, 90]
print(arr)

# Sort the list in ascending order and print the result
sorted_arr = selection_sort(arr) 
print(sorted_arr)