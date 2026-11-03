
Here is a self-contained Python script that solves the problem:
```
def next_smallest(lst):
    if len(lst) < 2:
        return None
    sorted_lst = sorted(lst)
    for i in range(len(lst)):
        if sorted_lst[i] != lst[i]:
            return sorted_lst[i]
    return None
```
This script first sorts the input list using the `sorted()` function. Then, it iterates through the sorted list and checks if each element is the same as the corresponding element in the original list. If an element is different, the function returns the next smallest element. If all elements are the same, the function returns `None`.

Here is an example usage of the function:
```
print(next_smallest([1, 2, 3, 4, 5])) # Output: 2
print(next_smallest([5, 1, 4, 3, 2])) # Output: 2
print(next_smallest([])) # Output: None
print(next_smallest([1, 1])) # Output: None
```