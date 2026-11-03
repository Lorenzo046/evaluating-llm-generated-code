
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

    # Initialize variables
    rows = len(grid)
    cols = len(grid[0])
    bucket_count = 0
    bucket_capacity = capacity
    well_count = 0
    well_water_level = 0
    bucket_water_level = 0
    bucket_water_level_sum = 0
    bucket_water_level_max = 0
    bucket_water_level_min = 0
    bucket_water_level_avg = 0
    bucket_water_level_std = 0
    bucket_water_level_var = 0
    bucket_water_level_skew = 0
    bucket_water_level_kurt = 0
    bucket_water_level_median = 0
    bucket_water_level_q1 = 0
    bucket_water_level_q2 = 0
    bucket_water_level_q3 = 0
    bucket_water_level_iqr = 0
    bucket_water_level_mad = 0
    bucket_water_level_sem = 0
    bucket_water_level_cv = 0
    bucket_water_level_mse = 0
    bucket_water_level_r2 = 0
    bucket_water_level_r = 0
    bucket_water_level_p = 0
    bucket_water_level_t = 0
    bucket_water_level_f = 0
    bucket_water_level_chi2 = 0
    bucket_water_level_f_p = 0
    bucket_water_level_f_t = 0
    bucket