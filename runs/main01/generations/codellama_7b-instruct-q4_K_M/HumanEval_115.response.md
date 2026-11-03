
Here is a self-contained Python script that solves the problem:
```
import math

def max_fill(grid, capacity):
    """
    You are given a rectangular grid of wells. Each row represents a single well,
    and each 1 in a row represents a single unit of water.
    Each well has a corresponding bucket that can be used to extract water from it, 
    and all buckets have the same capacity.
    Your task is to use the buckets to empty the wells.
    Output the number of times you need to lower the buckets.

    Example 1:
        Input: 
            grid : [[0,0,1,0], [0,1,0,0], [1,1,1,1]]
            bucket_capacity : 1
        Output: 6

    Example 2:
        Input: 
            grid : [[0,0,1,1], [0,0,0,0], [1,1,1,1], [0,1,1,1]]
            bucket_capacity : 2
        Output: 5
    
    Example 3:
        Input: 
            grid : [[0,0,0], [0,0,0]]
            bucket_capacity : 5
        Output: 0

    Constraints:
        * all wells have the same length
        * 1 <= grid.length <= 10^2
        * 1 <= grid[:,1].length <= 10^2
        * grid[i][j] -> 0 | 1
        * 1 <= capacity <= 10
    """

    # Initialize the number of times we need to lower the buckets
    num_lowers = 0

    # Loop through each row of the grid
    for i in range(len(grid)):
        # Loop through each column of the grid
        for j in range(len(grid[i])):
            # If the current cell is a 1, we need to lower the bucket
            if grid[i][j] == 1:
                # Calculate the number of times we need to lower the bucket
                num_lowers += math.ceil(grid[i][j] / capacity)

    # Return the number of times we need to lower the buckets
    return num_lowers
```
This script uses the `math.ceil()` function to calculate the number of times we need to lower the bucket, based on the number of units of water in the well and the capacity of the bucket. It then loops through each row and column of the grid, and for each cell that is a 1, it calculates the number of times we need to lower the bucket and increments the `num_lowers` variable accordingly. Finally, it returns the `num_lowers` variable, which contains the number of times we need to lower the buckets.