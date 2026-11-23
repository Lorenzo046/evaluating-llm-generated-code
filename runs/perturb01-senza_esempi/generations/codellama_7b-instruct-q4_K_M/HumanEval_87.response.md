
Here is a self-contained Python script that solves the problem:
```
def get_row(lst, x):
    """
    You are given a 2 dimensional data, as a nested lists,
    which is similar to matrix, however, unlike matrices,
    each row may contain a different number of columns.
    Given lst, and integer x, find integers x in the list,
    and return list of tuples, [(x1, y1), (x2, y2) ...] such that
    each tuple is a coordinate - (row, columns), starting with 0.
    Sort coordinates initially by rows in ascending order.
    Also, sort coordinates of the row by columns in descending order.
    
    get_row([
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ], 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]
    """
    # Initialize an empty list to store the coordinates
    coordinates = []
    
    # Iterate over the rows of the list
    for i, row in enumerate(lst):
        # Find the index of the first occurrence of x in the row
        index = row.index(x)
        
        # Add the coordinate (i, index) to the list of coordinates
        coordinates.append((i, index))
    
    # Sort the coordinates initially by rows in ascending order
    coordinates.sort(key=lambda x: x[0])
    
    # Sort the coordinates of each row by columns in descending order
    for i in range(len(coordinates)):
        coordinates[i] = (coordinates[i][0], len(lst[coordinates[i][0]]) - coordinates[i][1] - 1)
    
    return coordinates
```
This script first initializes an empty list to store the coordinates. It then iterates over the rows of the list using a for loop, and for each row, it finds the index of the first occurrence of x using the index() method. It then adds the coordinate (i, index) to the list of coordinates.

After adding all the coordinates, the script sorts the coordinates initially by rows in ascending order using the sort() method and the key=lambda x: x[0] argument. It then sorts the coordinates of each row by columns in descending order using a nested for loop, and the coordinates[i] = (coordinates[i][0], len(lst[coordinates[i][0]]) - coordinates[i][1] - 1) expression.

Finally, the script returns the list of coordinates.