Here is a Python script that solves the problem:

```python
def exchange(lst1, lst2):
    odd_lst1 = [num for num in lst1 if num % 2 != 0]
    even_lst2 = [num for num in lst2 if num % 2 == 0]
    if len(odd_lst1) > len(even_lst2):
        return "NO"
    else:
        return "YES"

print(exchange([1, 2, 3, 4], [1, 2, 3, 4]))  # "YES"
print(exchange([1, 2, 3, 4], [1, 5, 3, 4]))  # "NO"
```

This script works by first creating two lists: `odd_lst1`, which contains all the odd numbers in `lst1`, and `even_lst2`, which contains all the even numbers in `lst2`. It then compares the lengths of these two lists. If there are more odd numbers in `lst1` than even numbers in `lst2`, it means it's not possible to exchange elements to make all numbers in `lst1` even, so it returns "NO". Otherwise, it returns "YES".
