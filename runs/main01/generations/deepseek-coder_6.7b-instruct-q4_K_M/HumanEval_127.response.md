Here is a Python script that solves the problem:

```python
def intersection(interval1, interval2):
    # Determine the intersection of the two intervals
    start = max(interval1[0], interval2[0])
    end = min(interval1[1], interval2[1])

    # If the intervals don't intersect, return "NO"
    if start > end:
        return "NO"

    # Calculate the length of the intersection
    length = end - start + 1

    # Check if the length is a prime number
    if length < 2:
        return "NO"
    for i in range(2, int(length**0.5) + 1):
        if length % i == 0:
            return "NO"
    return "YES"
```

This script first calculates the intersection of the two intervals. If the intervals don't intersect, it returns "NO". Otherwise, it calculates the length of the intersection and checks if this length is a prime number. If the length is a prime number, it returns "YES", otherwise it returns "NO".
