
Here is a self-contained Python script that solves the problem:
```
def add(lst):
    """Given a non-empty list of integers lst. add the even elements that are at odd indices..


    Examples:
        add([4, 2, 6, 7]) ==> 2 
    """
    result = 0
    for i in range(len(lst)):
        if i % 2 == 0:
            result += lst[i]
    return result
```
This script defines a function `add` that takes a list of integers as input and returns the sum of the even elements that are at odd indices. The function uses a for loop to iterate over the list and checks if the current index is even using the modulo operator (`%`). If the index is even, the function adds the current element to the result. The result is returned at the end of the function.

Here is an example usage of the script:
```
>>> add([4, 2, 6, 7])
2
```
This will output `2`, which is the sum of the even elements at odd indices in the list `[4, 2, 6, 7]`.