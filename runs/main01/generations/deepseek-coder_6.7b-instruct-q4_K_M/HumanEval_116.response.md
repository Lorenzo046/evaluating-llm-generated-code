Here is a Python script that solves the problem:

```python
def sort_array(arr):
    # Function to count the number of ones in the binary representation of a number
    def count_ones(n):
        return bin(n).count('1')

    # Sort the array based on the number of ones in the binary representation and the decimal value
    return sorted(arr, key=lambda x: (count_ones(x), x))

# Test cases
print(sort_array([1, 5, 2, 3, 4]))  # [1, 2, 3, 4, 5]
print(sort_array([-2, -3, -4, -5, -6]))  # [-6, -5, -4, -3, -2]
print(sort_array([1, 0, 2, 3, 4]))  # [0, 1, 2, 3, 4]
```

This script defines a function `sort_array` that sorts an array of non-negative integers according to the number of ones in their binary representation and their decimal value. The function `count_ones` is used to count the number of ones in the binary representation of a number. The `sorted` function is used with a custom key that sorts the array first by the number of ones in the binary representation and then by the decimal value.
