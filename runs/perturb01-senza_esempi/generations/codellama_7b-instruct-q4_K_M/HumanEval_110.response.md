
Here is a self-contained Python script that solves the problem:
```
def exchange(lst1, lst2):
    """
    Determines whether it is possible to exchange elements between two lists
    to make the first list contain only even numbers.
    """
    # Check if the first list contains only even numbers
    if all(num % 2 == 0 for num in lst1):
        return "YES"
    
    # Check if the second list contains only odd numbers
    if all(num % 2 != 0 for num in lst2):
        return "NO"
    
    # Exchange elements between the two lists
    for i in range(len(lst1)):
        if lst1[i] % 2 != 0:
            lst1[i], lst2[i] = lst2[i], lst1[i]
    
    # Check if the first list contains only even numbers
    if all(num % 2 == 0 for num in lst1):
        return "YES"
    else:
        return "NO"
```
Explanation:

The function first checks if the first list contains only even numbers. If it does, it returns "YES".

If the first list contains only odd numbers, it checks if the second list contains only odd numbers. If it does, it returns "NO".

If the first list contains both even and odd numbers, it exchanges elements between the two lists until the first list contains only even numbers.

Finally, it checks if the first list contains only even numbers. If it does, it returns "YES". Otherwise, it returns "NO".

Note: The function assumes that the input lists will be non-empty.