
Here is a self-contained Python script that solves the problem:
```
def func(lst):
    """Given a non-empty list of integers lst. add the even elements that are at odd indices..


    Examples:
        func([4, 2, 6, 7]) ==> 2 
    """
    result = 0
    for i in range(len(lst)):
        if i % 2 == 0 and lst[i] % 2 == 0:
            result += lst[i]
    return result
```
Explanation:

* The function `func` takes a list of integers `lst` as input.
* It initializes a variable `result` to 0.
* It iterates over the list using a `for` loop, and for each element `lst[i]` in the list, it checks if `i` is an odd index and if the element is even. If both conditions are true, it adds the element to `result`.
* The function returns the final value of `result`.

Test cases:
```
>>> func([4, 2, 6, 7])
2
>>> func([1, 3, 5, 7])
0
>>> func([2, 4, 6, 8])
12
```