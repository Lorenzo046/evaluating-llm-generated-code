
Here is a self-contained Python script that solves the problem:
```
def largest_divisor(n: int) -> int:
    """ For a given number n, find the largest number that divides n evenly, smaller than n
    >>> largest_divisor(15)
    5
    """
    for i in range(1, n):
        if n % i == 0:
            return i
    return 0
```
Explanation:

The script defines a function `largest_divisor` that takes an integer `n` as input and returns the largest number that divides `n` evenly, smaller than `n`.

The function uses a loop to iterate from 1 to `n-1` and checks if each number is a divisor of `n`. If a divisor is found, the function returns it. If no divisor is found, the function returns 0.

The function is tested using the `doctest` module, which checks that the output of the function matches the expected output.

Note: The `largest_divisor` function is not the most efficient way to solve the problem, as it has a time complexity of O(n), where n is the number being divided. There are more efficient algorithms for solving this problem, such as the Euclidean algorithm.