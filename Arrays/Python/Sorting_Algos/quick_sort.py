# Sorts a list in-place in ascending order using the Quick Sort algorithm
def quick_sort(nums, low, high):

    # Helper function to place the pivot in its correct sorted position
    def partition(nums, low, high):
        # Choose the first element as the pivot
        pivot = nums[low]
        # Initialize left (i) and right (j) pointers
        i, j = low, high

        # Move pointers toward each other until they cross
        while i < j:
            # Move i right until finding an element greater than the pivot
            while nums[i] <= pivot and i <= high - 1:
                i += 1
            # Move j left until finding an element less than or equal to the pivot
            while nums[j] > pivot and j >= low + 1:
                j -= 1

            # Swap out-of-place elements on opposite sides
            if i < j:
                nums[i], nums[j] = nums[j], nums[i]

        # Place the pivot in its final sorted position at index j
        nums[low], nums[j] = nums[j], nums[low]
        return j
    
    # Recursively sort subarrays if there are at least two elements
    if low < high:
        # Partition the array and get the pivot's final index
        p_indx = partition(nums, low, high)
        # Recursively sort elements before the pivot
        quick_sort(nums, low, p_indx - 1)
        # Recursively sort elements after the pivot
        quick_sort(nums, p_indx + 1, high)

    # Return the sorted list
    return nums


# Example list and its length
nums = [3, 1, 2, 8, 7, 6, 9]
n = len(nums)

# Sort the entire list and print the result
print(quick_sort(nums, 0, n - 1))