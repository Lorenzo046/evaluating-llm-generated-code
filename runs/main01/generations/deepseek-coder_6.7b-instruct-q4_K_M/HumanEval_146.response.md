Here is a Python script that solves the problem:

```python
def specialFilter(nums):
    count = 0
    for num in nums:
        if num > 10:
            str_num = str(abs(num))  # convert number to string to access digits
            if int(str_num[0]) in [1, 3, 5, 7, 9] and int(str_num[-1]) in [1, 3, 5, 7, 9]:
                count += 1
    return count

# Test cases
print(specialFilter([15, -73, 14, -15]))  # Output: 1
print(specialFilter([33, -2, -3, 45, 21, 109]))  # Output: 2
```

This script defines a function `specialFilter` that takes a list of numbers as input. It initializes a counter `count` to 0. Then it iterates over each number in the input list. If the number is greater than 10, it converts the number to a string and checks if the first and last characters (digits) are odd (1, 3, 5, 7, 9). If they are, it increments the counter. Finally, it returns the counter.

The test cases at the end of the script demonstrate how to use the function with different inputs.
