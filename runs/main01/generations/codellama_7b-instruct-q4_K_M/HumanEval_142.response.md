
Here is a self-contained Python script that solves the problem:
```
def sum_squares(lst):
    result = 0
    for i, x in enumerate(lst):
        if i % 3 == 0:
            result += x ** 2
        elif i % 4 == 0 and i % 3 != 0:
            result += x ** 3
    return result
```
Explanation:

* The function `sum_squares` takes a list of integers as input.
* It uses a for loop to iterate over the list.
* For each element `x` in the list, it checks if the index `i` is a multiple of 3 or 4.
* If `i` is a multiple of 3, it squares `x` and adds it to the result.
* If `i` is a multiple of 4 and not a multiple of 3, it cubes `x` and adds it to the result.
* The function returns the sum of all the elements in the list.

Test cases:

* `sum_squares([1, 2, 3])` should return `6`
* `sum_squares([])` should return `0`
* `sum_squares([-1, -5, 2, -1, -5])` should return `-126`

Note: The function assumes that the input list is a list of integers. If the input list contains non-integer elements, the function may raise a `TypeError`.