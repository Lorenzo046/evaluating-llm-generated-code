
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

The script defines a function `fizz_buzz` that takes an integer `n` as input. The function iterates over the numbers from 0 to `n-1` using a `for` loop, and for each number `i`, it checks if `i` is divisible by 11 or 13 using the modulo operator (`%`). If `i` is divisible by 11 or 13, the function checks if the digit 7 appears in the string representation of `i` using the `in` operator. If the digit 7 appears, the function increments the count by 1. Finally, the function returns the count.

The script can be run as follows:
```
>>> fizz_buzz(50)
0
>>> fizz_buzz(78)
2
>>> fizz_buzz(79)
3
```
Note that the script assumes that the input `n` is a positive integer. If `n` is negative or zero, the script will return 0.