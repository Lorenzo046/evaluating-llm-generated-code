Here is a Python script that solves the problem:

```python
def total_match(lst1, lst2):
    sum1 = sum(len(word) for word in lst1)
    sum2 = sum(len(word) for word in lst2)
    if sum1 < sum2:
        return lst1
    elif sum1 > sum2:
        return lst2
    else:
        return lst1

# Test cases
print(total_match([], []))  # ➞ []
print(total_match(['hi', 'admin'], ['hI', 'Hi']))  # ➞ ['hI', 'Hi']
print(total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']))  # ➞ ['hi', 'admin']
print(total_match(['hi', 'admin'], ['hI', 'hi', 'hi']))  # ➞ ['hI', 'hi', 'hi']
print(total_match(['4'], ['1', '2', '3', '4', '5']))  # ➞ ['4']
```

This script works by first calculating the total number of characters in each list using a generator expression and the `sum` function. It then compares these sums and returns the list with the smaller sum. If the sums are equal, it returns the first list.
