
Here is a self-contained Python script that solves the problem:
```
def largest_smallest_integers(lst):
    largest_negative = None
    smallest_positive = None
    for i in lst:
        if i < 0 and (largest_negative is None or i > largest_negative):
            largest_negative = i
        elif i > 0 and (smallest_positive is None or i < smallest_positive):
            smallest_positive = i
    return (largest_negative, smallest_positive)
```
This script uses a simple loop to iterate over the elements of the input list. For each element, it checks if it is a negative integer and if it is larger than the current largest negative integer, and if it is a positive integer and if it is smaller than the current smallest positive integer. If it is, it updates the corresponding variables. Finally, it returns a tuple containing the largest negative integer and the smallest positive integer.

Here is an example usage of the script:
```
print(largest_smallest_integers([2, 4, 1, 3, 5, 7]))
# Output: (None, 1)

print(largest_smallest_integers([]))
# Output: (None, None)

print(largest_smallest_integers([0]))
# Output: (None, None)
```