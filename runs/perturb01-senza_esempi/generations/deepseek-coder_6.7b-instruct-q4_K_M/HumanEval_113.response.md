Here is a Python script that solves the problem:

```python
def odd_count(lst):
    """Given a list of strings, where each string consists of only digits, return a list.
    Each element i of the output should be “the number of odd elements in the
    string i of the input.” where all the i's should be replaced by the number
    of odd digits in the i'th string of the input.
    """
    result = []
    for i, string in enumerate(lst):
        count = sum(1 for char in string if int(char) % 2 != 0)
        result.append(f"the number of odd elements in the string {i} of the input is {count}")
    return result

# Test the function
lst = ["1234567890", "0987654321", "11223344556677889900"]
print(odd_count(lst))
```

This script defines a function `odd_count` that takes a list of strings as input. It iterates over each string in the list, counts the number of odd digits in each string using a list comprehension, and appends a string to the result list that includes the index of the string in the input list and the count of odd digits. The function returns the result list.

The script then tests the function with a list of strings. The output of the test should be:

```
['the number of odd elements in the string 0 of the input is 5',
 'the number of odd elements in the string 1 of the input is 5',
 'the number of odd elements in the string 2 of the input is 10']
```
