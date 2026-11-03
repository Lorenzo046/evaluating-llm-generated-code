Here is a Python script that solves the problem:

```python
def max_fill(grid, capacity):
    count = 0
    for row in grid:
        count += sum(row)
    return math.ceil(count / capacity)

# Test the function
print(max_fill([[0,0,1,0], [0,1,0,0], [1,1,1,1]], 1))  # Output: 6
print(max_fill([[0,0,1,1], [0,0,0,0], [1,1,1,1], [0,1,1,1]], 2))  # Output: 5
print(max_fill([[0,0,0], [0,0,0]], 5))  # Output: 0
```

This script works by iterating over each row in the grid and summing the number of 1s in each row. It then divides this total by the capacity of the bucket and rounds up to the nearest integer, since you can't have a fraction of a bucket. This gives the number of times you need to lower the buckets.
