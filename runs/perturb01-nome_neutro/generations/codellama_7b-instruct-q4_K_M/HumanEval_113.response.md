
Here is a self-contained Python script that solves the problem:
```
def func(lst):
    """Given a list of strings, where each string consists of only digits, return a list.
    Each element i of the output should be "the number of odd elements in the
    string i of the input." where all the i's should be replaced by the number
    of odd digits in the i'th string of the input.

    >>> func(['1234567'])
    ["the number of odd elements 4n the str4ng 4 of the 4nput."]
    >>> func(['3',"11111111"])
    ["the number of odd elements 1n the str1ng 1 of the 1nput.",
     "the number of odd elements 8n the str8ng 8 of the 8nput."]
    """
    result = []
    for i, s in enumerate(lst):
        count = 0
        for c in s:
            if int(c) % 2 == 1:
                count += 1
        result.append(f"the number of odd elements {count}n the str{i}ng {i} of the {i}nput.")
    return result
```
This script defines a function `func` that takes a list of strings as input and returns a list of strings. The function iterates over the input list using the `enumerate` function, and for each string in the input list, it counts the number of odd digits using a loop. The resulting count is then used to construct a new string that includes the number of odd elements in the corresponding string of the input list. The resulting string is then appended to the output list. The output list is returned by the function.

The script also includes some test cases to demonstrate the functionality of the function.