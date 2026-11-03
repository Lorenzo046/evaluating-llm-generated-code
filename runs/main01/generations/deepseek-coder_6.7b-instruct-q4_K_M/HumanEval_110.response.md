Here is a Python script that solves the problem:

```python
def exchange(lst1, lst2):
    odd_lst1 = sum(x % 2 != 0 for x in lst1)
    even_lst2 = sum(x % 2 == 0 for x in lst2)
    if odd_lst1 <= even_lst2:
        return "YES"
    else:
        return "NO"

print(exchange([1, 2, 3, 4], [1, 2, 3, 4]))  # Output: "YES"
print(exchange([1, 2, 3, 4], [1, 5, 3, 4]))  # Output: "NO"
```

This script works by counting the number of odd numbers in `lst1` and even numbers in `lst2`. If there are more or equal even numbers in `lst2` than odd numbers in `lst1`, it means it's possible to exchange elements between `lst1` and `lst2` to make all the elements of `lst1` to be even. Otherwise, it's not possible.
