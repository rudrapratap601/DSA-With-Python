/*
Sort an Array using Selection Sort
*/

// Sorts an array in-place in ascending or descending order
function s_sort(arr, ascending = true){
    // Store the length of the array
    n = arr.length

    // Outer loop: move the boundary of the unsorted subarray forward
    for (let i = 0; i < n; i++){

        // Assume the current index holds the target (minimum or maximum) value
        min_idx = i

        // Inner loop: search the remaining unsorted elements for the true target
        for(let j = i + 1; j < n; j++){

            if (ascending){

                // Find the smallest element for ascending order
                if (arr[j] < arr[min_idx]){
    
                    min_idx = j
                    
                }
            }
            
            else {

                // Find the largest element for descending order
                if (arr[j] > arr[min_idx]){
    
                    min_idx = j
            }
        }

    }

        // Swap the found target element with the element at index i
        let temp = arr[i]
        arr[i] = arr[min_idx]
        arr[min_idx] = temp

    }

    // Return the sorted array
    return arr
}


// Test cases for descending and ascending sorting
console.log(s_sort([64, 6, 9, 25, 110], false)); 
console.log(s_sort([64, 6, 9, 25, 110], true));