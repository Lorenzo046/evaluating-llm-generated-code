
Here is a self-contained Python script that solves the problem:
```
def solution(lst):
    """Given a non-empty list of integers, return the sum of all of the odd elements that are in even positions.
    """
    sum = 0
    for i in range(len(lst)):
        if i % 2 == 0 and lst[i] % 2 != 0:
            sum += lst[i]
    return sum
```
Explanation:

* The function `solution` takes a list of integers as input.
* It uses a for loop to iterate over the list.
* For each element in the list, it checks if the index is even (i.e., `i % 2 == 0`) and if the element is odd (i.e., `lst[i] % 2 != 0`).
* If both conditions are true, the element is added to the sum.
* The function returns the sum at the end.

Example usage:
```
lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(solution(lst)) # Output: 25
```
Note: The function assumes that the input list is non-empty and that all elements are integers. If the input list is empty or contains non-integer elements, the function may produce unexpected results.