Here is a Python script that solves the problem:

```python
def compare_one(a, b):
    if isinstance(a, str):
        a = float(a.replace(',', '.'))
    if isinstance(b, str):
        b = float(b.replace(',', '.'))

    if a > b:
        return a
    elif b > a:
        return b
    else:
        return None

# Test cases
print(compare_one(1, 2.5))  # ➞ 2.5
print(compare_one(1, "2,3"))  # ➞ "2,3"
print(compare_one("5,1", "6"))  # ➞ "6"
print(compare_one("1", 1))  # ➞ None
```

This script first checks if the input variables are strings. If they are, it replaces the comma with a dot (as per the note in the problem statement) and converts them to floats. Then it compares the variables and returns the larger one. If the variables are equal, it returns None.
