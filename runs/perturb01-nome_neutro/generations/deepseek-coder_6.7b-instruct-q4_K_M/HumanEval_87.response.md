Here is a Python script that solves the problem:

```python
def func(lst, x):
    coordinates = []
    for i, row in enumerate(lst):
        for j, element in enumerate(row):
            if element == x:
                coordinates.append((i, j))
    coordinates.sort(key=lambda x: (x[0], -x[1]))
    return coordinates

# Test cases
print(func([
    [1,2,3,4,5,6],
    [1,2,3,4,1,6],
    [1,2,3,4,5,1]
], 1))  # [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

print(func([], 1))  # []

print(func([[], [1], [1, 2, 3]], 3))  # [(2, 2)]
```

This script first iterates over the rows and columns of the input list, appending the coordinates of any occurrences of the target integer to a list. It then sorts the list of coordinates first by row (in ascending order) and then by column (in descending order). The lambda function used in the sorting operation ensures that the sort is stable, i.e., that equal elements retain their relative order.
