Here is a Python script that solves the problem:

```python
def func(lst1, lst2):
    odd_lst1 = [x for x in lst1 if x % 2 != 0]
    even_lst2 = [x for x in lst2 if x % 2 == 0]
    if len(odd_lst1) <= len(even_lst2):
        return "YES"
    else:
        return "NO"

print(func([1, 2, 3, 4], [1, 2, 3, 4]))  # Output: "YES"
print(func([1, 2, 3, 4], [1, 5, 3, 4]))  # Output: "NO"
```

This script works by first creating two lists: `odd_lst1` which contains all the odd numbers from `lst1`, and `even_lst2` which contains all the even numbers from `lst2`. Then it checks if the number of odd numbers in `lst1` is less than or equal to the number of even numbers in `lst2`. If it is, it means it's possible to exchange elements between `lst1` and `lst2` to make all the elements of `lst1` to be even, so it returns "YES". Otherwise, it returns "NO".
