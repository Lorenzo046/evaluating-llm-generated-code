Here is a Python script that solves the problem:

```python
def odd_count(lst):
    result = []
    for i, s in enumerate(lst):
        odd_digits = sum(int(c) % 2 for c in s)
        element = f"the number of odd elements {odd_digits}n the str{odd_digits}ng {odd_digits} of the {odd_digits}nput."
        result.append(element)
    return result

# Test cases
print(odd_count(['1234567']))
print(odd_count(['3',"11111111"]))
```

This script defines a function `odd_count` that takes a list of strings as input. It iterates over the list, for each string, it counts the number of odd digits by converting each digit to an integer and checking if it's odd (i.e., if the remainder of the division by 2 is not 0). It then constructs a string with the count of odd digits and appends it to the result list. The function returns the result list.

The test cases are the examples provided in the problem statement.
