Here is a Python script that solves the problem:

```python
def func(lst):
    result = []
    for i, s in enumerate(lst):
        odd_count = sum(int(c) % 2 for c in s)
        new_s = "the number of odd elements {}n the str{}ng {} of the {}nput.".format(odd_count, odd_count, odd_count, odd_count)
        result.append(new_s)
    return result

# Test cases
print(func(['1234567']))
print(func(['3', "11111111"]))
```

This script defines a function `func` that takes a list of strings as input. It iterates over the list, for each string, it counts the number of odd digits by converting each digit to an integer and checking if it's odd (i.e., if the remainder of the division by 2 is not 0). It then constructs a new string using this count and appends it to the result list. The function returns the resulting list.

The test cases are the examples provided in the problem statement.
