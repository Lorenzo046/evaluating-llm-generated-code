Here is a Python script that solves the problem:

```python
def count_nums(arr):
    count = 0
    for num in arr:
        digit_sum = 0
        for digit in str(num):
            digit_sum += int(digit)
        if digit_sum > 0:
            count += 1
    return count

# Test cases
print(count_nums([]) == 0)
print(count_nums([-1, 11, -11]) == 1)
print(count_nums([1, 1, 2]) == 3)
```

This script defines a function `count_nums` that takes an array of integers and returns the number of elements which has a sum of digits greater than 0. It does this by iterating over each number in the array, converting each number to a string, and then iterating over each character in the string (which are the digits of the number). It sums up these digits and checks if the sum is greater than 0. If it is, it increments a counter. Finally, it returns the count.

The test cases at the end of the script are used to verify that the function works as expected.
