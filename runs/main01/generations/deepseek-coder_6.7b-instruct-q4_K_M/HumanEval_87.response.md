Here is a Python script that solves the problem:

```python
def get_row(lst, x):
    coordinates = []
    for i, row in enumerate(lst):
        for j, item in enumerate(row):
            if item == x:
                coordinates.append((i, j))
    coordinates.sort(key=lambda y: (y[0], -y[1]))
    return coordinates

# Test cases
print(get_row([
    [1,2,3,4,5,6],
    [1,2,3,4,1,6],
    [1,2,3,4,5,1]
], 1))  # [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]

print(get_row([], 1))  # []

print(get_row([[], [1], [1, 2, 3]], 3))  # [(2, 2)]
```

This script first iterates over the rows and columns of the input list, appending the coordinates of each occurrence of the target integer to a list. It then sorts the list of coordinates first by row (in ascending order) and then by column (in descending order). The lambda function used in the sorting operation ensures that the sort is stable, i.e., that equal elements retain their original order.
