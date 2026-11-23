
Here is a self-contained Python script that solves the problem:
```
def sum_to_n(n: int):
    """sum_to_n is a function that sums numbers from 1 to n.
    """
    return sum(range(1, n+1))
```
Explanation:

* The `range` function generates a sequence of numbers from 1 to `n+1`.
* The `sum` function calculates the sum of the elements in the sequence.
* The `n+1` in the `range` function is necessary because the `range` function does not include the upper bound in the sequence.

Example usage:
```
print(sum_to_n(5))  # prints 15
```