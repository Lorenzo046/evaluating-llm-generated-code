```
python
def func(lst):
    """Given a non-empty list of integers, return the sum of all of the odd elements that are in even positions.
    

    Examples
    func([5, 8, 7, 1]) ==> 12
    func([3, 3, 3, 3, 3]) ==> 9
    func([30, 13, 24, 321]) ==>0
    """
    return sum(x for i, x in enumerate(lst) if i % 2 == 1 and x % 2 == 1)
```