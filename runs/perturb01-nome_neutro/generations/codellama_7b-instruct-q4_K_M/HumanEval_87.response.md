
Here is a self-contained Python script that solves the problem:
```
def func(lst, x):
    """
    Given a 2D list, find all occurrences of the integer x and return a list of tuples,
    where each tuple is a coordinate (row, column) starting with 0.
    Sort the coordinates initially by rows in ascending order, and then sort the coordinates
    of the same row by columns in descending order.
    """
    result = []
    for i, row in enumerate(lst):
        for j, col in enumerate(row):
            if col == x:
                result.append((i, j))
    result.sort(key=lambda tup: (tup[0], -tup[1]))
    return result
```
Here is an explanation of the script:

1. The script defines a function `func` that takes two arguments: `lst` (the 2D list), and `x` (the integer to find).
2. The function first initializes an empty list `result` to store the coordinates of the occurrences of `x`.
3. The function then iterates over the rows of the 2D list using a nested loop. For each row, it iterates over the columns using another nested loop.
4. For each column that contains the integer `x`, the function appends a tuple of the form `(i, j)` to the `result` list, where `i` is the row index and `j` is the column index.
5. The function then sorts the `result` list using the `sort` method, with the `key` argument set to a lambda function that takes a tuple of the form `(i, j)` and returns a tuple of the form `(i, -j)`. This sorts the coordinates initially by rows in ascending order, and then sorts the coordinates of the same row by columns in descending order.
6. Finally, the function returns the sorted `result` list.

Here is an example usage of the script:
```
lst = [
  [1,2,3,4,5,6],
  [1,2,3,4,1,6],
  [1,2,3,4,5,1]
]
x = 1
print(func(lst, x)) # [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]
```
This script should produce the expected output for the given input.