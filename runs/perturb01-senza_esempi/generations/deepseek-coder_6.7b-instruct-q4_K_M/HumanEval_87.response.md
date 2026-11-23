Here is a Python script that solves the problem:

```python
def get_row(lst, x):
    coordinates = []
    for i, row in enumerate(lst):
        for j, val in enumerate(row):
            if val == x:
                coordinates.append((i, j))
    coordinates.sort(key=lambda y: (y[0], -y[1]))
    return coordinates

# Test the function
print(get_row([
    [1,2,3,4,5,6],
    [1,2,3,4,1,6],
    [1,2,3,4,5,1]
], 1))
```

This script first iterates over the rows and columns of the input list, checking each value to see if it matches the target integer. If it does, it adds the coordinates of that value to a list. The coordinates are then sorted first by row (in ascending order) and then by column (in descending order). The lambda function used in the sorting step is a way to specify that the sorting should be done by the second element of each tuple, but in descending order.
