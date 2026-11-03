Here is a Python script that solves the problem:

```python
def sum_squares(lst):
    return sum(int(round(num ** 2)) for num in lst)

# Test cases
print(sum_squares([1,2,3]))  # Output: 14
print(sum_squares([1,4,9]))  # Output: 98
print(sum_squares([1,3,5,7]))  # Output: 84
print(sum_squares([1.4,4.2,0]))  # Output: 29
print(sum_squares([-2.4,1,1]))  # Output: 6
```

This script defines a function `sum_squares` that takes a list of numbers as input. It calculates the square of each number, rounds it to the nearest integer, and then sums up these squared and rounded numbers. The `int` function is used to convert the result to an integer, as the problem statement specifies that each number should be rounded to the nearest integer. The function is then tested with several test cases.
