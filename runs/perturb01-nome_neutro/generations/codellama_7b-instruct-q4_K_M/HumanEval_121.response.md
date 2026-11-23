
Here is a self-contained Python script that solves the problem:
```
def func(lst):
    """Given a non-empty list of integers, return the sum of all of the odd elements that are in even positions.
    

    Examples
    func([5, 8, 7, 1]) ==> 12
    func([3, 3, 3, 3, 3]) ==> 9
    func([30, 13, 24, 321]) ==>0
    """
    sum = 0
    for i in range(len(lst)):
        if i % 2 == 0 and lst[i] % 2 != 0:
            sum += lst[i]
    return sum
```
This script defines a function `func` that takes a list of integers as input and returns the sum of all the odd elements that are in even positions. The function uses a for loop to iterate over the elements of the list, and checks if the current element is in an even position (i.e., `i % 2 == 0`) and is an odd number (i.e., `lst[i] % 2 != 0`). If both conditions are true, the function adds the current element to the sum. The function returns the sum at the end.

Here are some examples of how to use the function:
```
>>> func([5, 8, 7, 1])
12
>>> func([3, 3, 3, 3, 3])
9
>>> func([30, 13, 24, 321])
0
```