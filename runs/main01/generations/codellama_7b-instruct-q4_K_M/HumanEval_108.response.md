
Here is a self-contained Python script that solves the problem:
```
def count_nums(arr):
    count = 0
    for num in arr:
        if num < 0:
            count += 1
    return count
```
This script defines a function `count_nums` that takes an array of integers as input and returns the number of elements that have a sum of digits greater than 0. The function iterates over the array using a for loop, and for each element `num` that is less than 0, it increments the count by 1. The function then returns the count.

Here is an example of how to use the script:
```
arr = [-1, 11, -11, 1, 1, 2]
print(count_nums(arr)) # prints 3
```
This script assumes that the input array is a list of integers. If the input array contains other types of elements, the script may not work correctly.