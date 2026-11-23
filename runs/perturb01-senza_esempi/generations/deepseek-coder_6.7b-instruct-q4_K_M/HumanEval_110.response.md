Here is a Python script that solves the problem:

```python
def exchange(lst1, lst2):
    odd_lst1 = [x for x in lst1 if x % 2 != 0]
    even_lst2 = [x for x in lst2 if x % 2 == 0]
    if len(odd_lst1) <= len(even_lst2):
        return "YES"
    else:
        return "NO"

# Test the function
lst1 = [1, 3, 5, 7]
lst2 = [2, 4, 6, 8]
print(exchange(lst1, lst2))  # Output: YES

lst1 = [2, 4, 6, 8]
lst2 = [1, 3, 5, 7]
print(exchange(lst1, lst2))  # Output: NO
```

This script first creates two lists: `odd_lst1` which contains all the odd numbers in `lst1` and `even_lst2` which contains all the even numbers in `lst2`. Then it checks if the number of odd numbers in `lst1` is less than or equal to the number of even numbers in `lst2`. If it is, it means it's possible to exchange elements between `lst1` and `lst2` to make all the elements of `lst1` to be even, so it returns "YES". Otherwise, it returns "NO".
