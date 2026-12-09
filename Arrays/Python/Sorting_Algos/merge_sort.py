# Sorts a list in ascending order using the Merge Sort algorithm
def merge_sort(arr : list) -> list:

    # Helper function to merge two sorted lists into a single sorted list
    def merge_arr(left : list, right : list) -> list:
        result = []

        # Initialize pointers and lengths for both sublists
        i, j = 0, 0
        n, m = len(left), len(right)

        # Compare elements from both lists and append the smaller one to result
        while i < n and j < m:
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        # Append any remaining elements from the left list
        if i < n:
            while i < n:
                result.append(left[i])
                i += 1

        # Append any remaining elements from the right list
        if j < m:
            while j < m:
                result.append(right[j])
                j += 1

        return result 


    # Base case: a list with 0 or 1 element is already sorted
    if len(arr) <= 1:
        return arr

    # Find the midpoint to split the list into two halves
    mid = len(arr)//2

    # Divide the list into left and right sublists
    left_arr = arr[: mid]
    right_arr = arr[mid :]

    # Recursively sort both halves
    left = merge_sort(left_arr)
    right = merge_sort(right_arr)

    # Merge the sorted halves and return the combined list
    return merge_arr(left, right)

# Example array to sort
arr = [7, 4, 5, 87, 1, 4, 96, 4, 7]

# Print the sorted array
print(merge_sort(arr))