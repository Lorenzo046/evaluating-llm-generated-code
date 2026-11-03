Here is a Python script that solves the problem:

```python
def sorted_list_sum(lst):
    # Filter out strings with odd lengths
    lst = [word for word in lst if len(word) % 2 == 0]
    # Sort the list by length and then alphabetically
    lst.sort()
    lst.sort(key=len)
    return lst

# Test the function
print(sorted_list_sum(["aa", "a", "aaa"]))  # => ["aa"]
print(sorted_list_sum(["ab", "a", "aaa", "cd"]))  # => ["ab", "cd"]
```

This script first filters out the strings with odd lengths from the list. Then it sorts the list by length and then alphabetically. The function `sort()` sorts the list in-place, so we call it twice to first sort by length and then by alphabetical order.
