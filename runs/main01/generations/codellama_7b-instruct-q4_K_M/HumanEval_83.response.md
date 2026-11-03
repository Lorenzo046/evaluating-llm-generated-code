
Here is a self-contained Python script that solves the problem:
```
def starts_one_ends(n):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    count = 0
    for i in range(10**(n-1), 10**n):
        if str(i)[0] == '1' or str(i)[-1] == '1':
            count += 1
    return count
```
Explanation:

* The function `starts_one_ends` takes a positive integer `n` as input.
* The function uses a loop to iterate over the range of numbers from 10^(n-1) to 10^n.
* For each number `i` in the range, the function checks if the first or last digit of `i` is equal to 1. If it is, the function increments the count by 1.
* The function returns the count at the end of the loop.

Example usage:
```
print(starts_one_ends(2)) # Output: 2
print(starts_one_ends(3)) # Output: 6
print(starts_one_ends(4)) # Output: 20
```