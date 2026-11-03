Here is a Python script that solves the problem:

```python
def max_fill(grid, capacity):
    # Flatten the grid and count the number of 1s
    count = sum(sum(row) for row in grid)
    # Calculate the number of buckets needed
    return math.ceil(count / capacity)

# Test the function
print(max_fill([[0,0,1,0], [0,1,0,0], [1,1,1,1]], 1))  # Output: 6
print(max_fill([[0,0,1,1], [0,0,0,0], [1,1,1,1], [0,1,1,1]], 2))  # Output: 5
print(max_fill([[0,0,0], [0,0,0]], 5))  # Output: 0
```

This script first flattens the grid into a single list of values, then counts the number of 1s in the list. It then divides this count by the bucket capacity and rounds up to the nearest integer, as you need to fill the bucket at least once.
