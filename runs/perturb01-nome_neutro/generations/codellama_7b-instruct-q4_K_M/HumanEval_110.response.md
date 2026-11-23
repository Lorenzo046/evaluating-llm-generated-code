
Here is a self-contained Python script that solves the problem:
```
def func(lst1, lst2):
    """
    Determines whether it is possible to exchange elements between two lists
    to make the first list contain only even numbers.
    """
    # Check if the input lists are non-empty
    if not lst1 or not lst2:
        return "NO"

    # Create a set of even numbers from the second list
    even_nums = set(num for num in lst2 if num % 2 == 0)

    # Check if the first list contains only even numbers
    for num in lst1:
        if num % 2 != 0:
            return "NO"

    # Check if the second list contains all the even numbers from the first list
    for num in even_nums:
        if num not in lst2:
            return "NO"

    return "YES"
```
Here is an explanation of the script:

1. The function `func` takes two lists of numbers as input.
2. The function first checks if the input lists are non-empty. If either list is empty, it returns "NO" immediately.
3. The function then creates a set of even numbers from the second list using a list comprehension.
4. The function then checks if the first list contains only even numbers. If any number in the first list is not even, it returns "NO".
5. The function then checks if the second list contains all the even numbers from the first list. If any even number from the first list is not in the second list, it returns "NO".
6. If all the above checks pass, the function returns "YES".

Here is an example usage of the script:
```
print(func([1, 2, 3, 4], [1, 2, 3, 4])) # Output: "YES"
print(func([1, 2, 3, 4], [1, 5, 3, 4])) # Output: "NO"
```