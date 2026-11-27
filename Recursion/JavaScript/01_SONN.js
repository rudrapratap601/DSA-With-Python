/*
Sum of N natural numbers using recursion
*/

// Method 1

let n_sum = (sum, i, n) => {
    if (i > n){
        console.log(sum);
        return
        
    }
    
    n_sum(sum + i, i + 1, n)
}

n_sum(0, 1, 4)

// Method 2

let sum_n = (n) => {
    if(n === 1){
        return 1
    }

    return n + sum_n(n - 1)
}

console.log(sum_n(10));
