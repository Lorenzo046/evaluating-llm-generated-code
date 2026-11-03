Here is a Python script that solves the problem:

```python
def sort_array(array):
    if not array:
        return array
    if len(array) == 1:
        return array

    first = array[0]
    last = array[-1]

    if (first + last) % 2 == 0:
        return sorted(array, reverse=True)
    else:
        return sorted(array)

# Test cases
print(sort_array([]))  # []
print(sort_array([5]))  # [5]
print(sort_array([2, 4, 3, 0, 1, 5]))  # [0, 1, 2, 3, 4, 5]
print(sort_array([2, 4, 3, 0, 1, 5, 6]))  # [6, 5, 4, 3, 2, 1, 0]
```

This script first checks if the array is empty or contains only one element. If so, it returns the array as it is, as there's nothing to sort.

Then it gets the first and last elements of the array. It calculates the sum of these two elements and checks if it's even or odd.

If the sum is even, it sorts the array in descending order (using the `sorted` function with `reverse=True`). If the sum is odd, it sorts the array in ascending order (using the `sorted` function without `reverse`).

Finally, it tests the function with the provided test cases.
