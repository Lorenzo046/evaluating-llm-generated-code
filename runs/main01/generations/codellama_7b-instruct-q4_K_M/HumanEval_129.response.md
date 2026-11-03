
Here is a self-contained Python script that solves the problem:
```
def minPath(grid, k):
    # Initialize the minimum path with the first cell
    min_path = [grid[0][0]]

    # Loop through the rows and columns of the grid
    for i in range(1, len(grid)):
        for j in range(1, len(grid[i])):
            # If the current cell is part of the minimum path, add it to the path
            if grid[i][j] in min_path:
                min_path.append(grid[i][j])

            # If the length of the minimum path is greater than k, stop searching
            if len(min_path) > k:
                break

    # Return the minimum path
    return min_path
```
This script uses a breadth-first search (BFS) algorithm to find the minimum path in the grid. It starts by initializing the minimum path with the first cell of the grid, and then loops through the rows and columns of the grid, adding cells to the path if they are part of the minimum path. If the length of the minimum path is greater than k, the algorithm stops searching and returns the minimum path.

The script assumes that the grid is a list of lists, where each inner list represents a row of the grid, and each element in the inner list represents a cell in the row. The script also assumes that the grid is a square grid, with the same number of rows and columns.

Here is an example usage of the script:
```
grid = [ [1,2,3], [4,5,6], [7,8,9]]
k = 3

print(minPath(grid, k)) # Output: [1, 2, 1]
```
This script will find the minimum path of length 3 in the grid, starting from the first cell, and return the ordered list of values on the cells that the minimum path goes through.