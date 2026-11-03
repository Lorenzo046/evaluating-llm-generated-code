
Here is a self-contained Python script that solves the problem:
```
def pluck(arr):
    smallest_value = None
    smallest_index = None
    for i, value in enumerate(arr):
        if value % 2 == 0 and (smallest_value is None or value < smallest_value):
            smallest_value = value
            smallest_index = i
    return [smallest_value, smallest_index] if smallest_value is not None else []
```
This script uses a simple loop to iterate over the elements of the input array. For each element, it checks if it is an even number and if it is smaller than the current smallest even value. If it is, it updates the `smallest_value` and `smallest_index` variables accordingly.

At the end of the loop, the script returns a list containing the smallest even value and its index. If there are no even values in the input array, the script returns an empty list.

Here is an example usage of the script:
```
arr = [4, 2, 3]
print(pluck(arr)) # Output: [2, 1]

arr = [1, 2, 3]
print(pluck(arr)) # Output: [2, 1]

arr = []
print(pluck(arr)) # Output: []

arr = [5, 0, 3, 0, 4, 2]
print(pluck(arr)) # Output: [0, 1]
```