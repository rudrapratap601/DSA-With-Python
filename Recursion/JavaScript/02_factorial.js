/*

Find the factorial of a number

*/

// Method 1

let factorial = (fact, i, n) => {
    if (i > n){
        console.log(fact);
        return
    }
    
    factorial(fact * i, i + 1, n)
}

factorial(1, 1, 5)

// Method 2

let = factorial_ = (n) => {
    if(n == 1 || n == 0){
        return 1
    }

    return n * factorial_(n - 1)
}

console.log(factorial_(5));
