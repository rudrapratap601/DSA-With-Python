def insertion_sort(arr: list) -> list:
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        # Shift elements greater than key one position to the right
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        # Insert key into its correct position
        arr[j + 1] = key

    return arr


nums = [7, 4, 5, 87, 1, 4, 96, 4, 7]
print(insertion_sort(nums))  # Output: [1, 4, 4, 4, 5, 7, 7, 87, 96]