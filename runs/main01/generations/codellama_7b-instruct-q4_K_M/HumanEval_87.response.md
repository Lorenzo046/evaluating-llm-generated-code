
Here is a self-contained Python script that solves the problem:
```
def get_row(lst, x):
    """
    Given a 2D list, find all occurrences of the integer x and return a list of tuples,
    where each tuple is a coordinate (row, column) starting with 0.
    Sort the coordinates initially by rows in ascending order, and then sort the coordinates
    of each row by columns in descending order.
    """
    result = []
    for i, row in enumerate(lst):
        for j, col in enumerate(row):
            if col == x:
                result.append((i, j))
    return sorted(result, key=lambda x: (x[0], -x[1]))
```
Here is an explanation of the script:

1. The script defines a function `get_row` that takes two arguments: `lst` (a 2D list), and `x` (an integer).
2. The function first iterates over the rows of the 2D list using a nested loop.
3. For each row, it iterates over the columns using another nested loop.
4. For each column, it checks if the value at that position is equal to `x`. If it is, it appends a tuple containing the row and column indices to a list called `result`.
5. After iterating over all rows and columns, the function returns the `result` list, which contains all the coordinates of the integer `x` in the 2D list.
6. The `sorted` function is used to sort the `result` list by rows in ascending order, and then by columns in descending order. The `key` argument of the `sorted` function is a lambda function that takes a tuple and returns a tuple with the first element being the row index and the second element being the negative of the column index. This is done to sort the coordinates in descending order of the column index.

Here is an example usage of the script:
```
lst = [
  [1,2,3,4,5,6],
  [1,2,3,4,1,6],
  [1,2,3,4,5,1]
]

print(get_row(lst, 1))
# Output: [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]
```
In this example, the function is called with the 2D list `lst` and the integer `1` as arguments. The function returns a list of tuples, where each tuple is a coordinate (row, column) starting with 0. The list is sorted by rows in ascending order, and then by columns in descending order.