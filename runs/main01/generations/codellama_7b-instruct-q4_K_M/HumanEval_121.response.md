
Here is a self-contained Python script that solves the problem:
```
def solution(lst):
    """Given a non-empty list of integers, return the sum of all of the odd elements that are in even positions.
    

    Examples
    solution([5, 8, 7, 1]) ==> 12
    solution([3, 3, 3, 3, 3]) ==> 9
    solution([30, 13, 24, 321]) ==>0
    """
    sum = 0
    for i in range(len(lst)):
        if i % 2 == 0 and lst[i] % 2 != 0:
            sum += lst[i]
    return sum
```
This script uses a for loop to iterate over the elements of the list, and checks if the current index is even and the current element is odd. If both conditions are true, the script adds the current element to the sum. The final sum is returned at the end of the function.

Note that this script assumes that the input list is non-empty, and that all elements are integers. If the input list is empty or contains non-integer elements, the script will raise a `TypeError` or `IndexError` exception, respectively.