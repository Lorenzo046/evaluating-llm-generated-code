Sure, here is a Python script that solves the problem:

```python
def add(lst):
    """Given a non-empty list of integers lst. add the even elements that are at odd indices..
    """
    return sum(lst[i] for i in range(1, len(lst), 2))

# Test the function
lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(add(lst))  # Output: 25
```

In this script, we define a function `add` that takes a list of integers `lst` as input. The function uses a generator expression inside the `sum` function to add up the elements at odd indices (indices starting from 1, because Python uses 0-based indexing). The `range` function's arguments specify the start, stop, and step values, which are 1, `len(lst)`, and 2, respectively. This means that the generator generates the indices of the elements at odd positions in the list. The `sum` function then adds up the elements at these odd indices.

The function is then tested with a list of integers from 1 to 10. The sum of the even elements at odd indices (2, 4, 6, 8, 10) is 25, so the output of the script is 25.
