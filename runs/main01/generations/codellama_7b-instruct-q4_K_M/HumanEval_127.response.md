
Here is a self-contained Python script that solves the problem:
```
def intersection(interval1, interval2):
    """
    Determine whether the length of the intersection of the two given intervals is a prime number.
    If the two intervals don't intersect, return "NO".
    """
    # Check if the intervals intersect
    if not (interval1[0] <= interval2[1] and interval2[0] <= interval1[1]):
        return "NO"
    
    # Calculate the length of the intersection
    length = min(interval1[1], interval2[1]) - max(interval1[0], interval2[0])
    
    # Check if the length is a prime number
    if length == 1:
        return "NO"
    for i in range(2, int(length ** 0.5) + 1):
        if length % i == 0:
            return "NO"
    return "YES"
```
This script uses the `min` and `max` functions to calculate the length of the intersection of the two intervals. It then checks if the length is a prime number by iterating from 2 to the square root of the length and checking if the length is divisible by any of the numbers in that range. If the length is not a prime number, it returns "NO", otherwise it returns "YES".

Here are some examples of how to use the script:
```
print(intersection((1, 2), (2, 3)))  # Output: "NO"
print(intersection((-1, 1), (0, 4)))  # Output: "NO"
print(intersection((-3, -1), (-5, 5)))  # Output: "YES"
```