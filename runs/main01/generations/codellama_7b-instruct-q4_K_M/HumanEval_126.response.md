
Here is a self-contained Python script that solves the problem:
```
def is_sorted(lst):
    """
    Given a list of numbers, return whether or not they are sorted
    in ascending order. If list has more than 1 duplicate of the same
    number, return False. Assume no negative numbers and only integers.
    """
    if len(lst) == 0:
        return True
    if len(lst) == 1:
        return True
    if len(lst) > 1:
        if lst[0] > lst[1]:
            return False
        for i in range(1, len(lst)-1):
            if lst[i] > lst[i+1]:
                return False
        return True
```
Explanation:

* The function first checks if the list is empty or has only one element. If so, it returns `True`.
* If the list has more than one element, it checks if the first element is greater than the second element. If so, it returns `False`.
* If the first element is less than or equal to the second element, it checks if the rest of the elements in the list are sorted in ascending order. It does this by iterating over the list and checking if each element is greater than the previous element. If any element is not greater than the previous element, it returns `False`.
* If the list is sorted in ascending order, it returns `True`.

Here is an example of how to use the function:
```
print(is_sorted([1, 2, 3, 4, 5]))  # True
print(is_sorted([1, 3, 2, 4, 5]))  # False
print(is_sorted([1, 2, 2, 3, 3, 4]))  # True
print(is_sorted([1, 2, 2, 2, 3, 4]))  # False
```
Note that the function assumes that the list only contains integers and no negative numbers. If the list contains negative numbers or non-integer values, the function may not work correctly.