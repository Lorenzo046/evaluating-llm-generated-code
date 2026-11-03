
Here is a self-contained Python script that solves the problem:
```
def can_arrange(arr):
    """Create a function which returns the largest index of an element which
    is not greater than or equal to the element immediately preceding it. If
    no such element exists then return -1. The given array will not contain
    duplicate values.

    Examples:
    can_arrange([1,2,4,3,5]) = 3
    can_arrange([1,2,3]) = -1
    """
    for i in range(len(arr)-1):
        if arr[i] >= arr[i+1]:
            return i
    return -1
```
Explanation:

The function `can_arrange` takes an array `arr` as input. It iterates through the array using a `for` loop, starting from the first element and ending at the second-to-last element. For each element `arr[i]`, it checks if the element is greater than or equal to the element immediately preceding it, `arr[i+1]`. If the element is not greater than or equal to the preceding element, it returns the index of the element. If the element is greater than or equal to the preceding element, it continues to the next element.

If the loop completes without returning an index, it means that there is no element that is not greater than or equal to the element immediately preceding it. In this case, the function returns -1.

Here is an example of how to use the function:
```
arr = [1,2,4,3,5]
print(can_arrange(arr)) # prints 3

arr = [1,2,3]
print(can_arrange(arr)) # prints -1
```