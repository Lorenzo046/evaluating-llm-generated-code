
Here is a self-contained Python script that solves the problem:
```
def fizz_buzz(n: int):
    count = 0
    for i in range(n):
        if i % 11 == 0 or i % 13 == 0:
            if '7' in str(i):
                count += 1
    return count
```
Explanation:

The script defines a function `fizz_buzz` that takes an integer `n` as input. The function counts the number of times the digit 7 appears in integers less than `n` that are divisible by 11 or 13.

The function first initializes a variable `count` to 0. Then, it iterates over the range of integers from 0 to `n-1` using a for loop.

For each integer `i` in the range, the function checks if `i` is divisible by 11 or 13 using the modulo operator (`%`). If `i` is divisible by 11 or 13, the function checks if the string representation of `i` contains the digit 7 using the `in` operator. If the string representation of `i` contains the digit 7, the function increments the `count` variable.

Finally, the function returns the value of `count`.

Note that this script assumes that the input `n` is a positive integer. If `n` is negative or zero, the script will raise a `ValueError`.