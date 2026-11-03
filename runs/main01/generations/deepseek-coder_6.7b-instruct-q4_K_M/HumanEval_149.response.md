Here is a Python script that solves the problem:

```python
def sorted_list_sum(lst):
    # Filter out strings with odd lengths
    lst = [x for x in lst if len(x) % 2 == 0]
    # Sort the list by length and then alphabetically
    lst.sort()
    lst.sort(key=len)
    return lst

# Test the function
print(sorted_list_sum(["aa", "a", "aaa"]))  # ["aa"]
print(sorted_list_sum(["ab", "a", "aaa", "cd"]))  # ["ab", "cd"]
```

This script first filters out the strings with odd lengths from the list. Then it sorts the list by length and then alphabetically. The `sort()` function is used twice to achieve this order. The first `sort()` call sorts the list alphabetically, and the second `sort()` call sorts the list by length.
