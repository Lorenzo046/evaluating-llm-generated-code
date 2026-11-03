
Here is a self-contained Python script that solves the problem:
```
def common(l1, l2):
    return sorted(set(l1).intersection(set(l2)))
```
Explanation:

* `set(l1)` creates a set from the first list `l1`.
* `set(l2)` creates a set from the second list `l2`.
* `set(l1).intersection(set(l2))` returns the intersection of the two sets, i.e., the elements that are common to both sets.
* `sorted(set(l1).intersection(set(l2)))` sorts the intersection of the two sets in ascending order.

Note that the `sorted` function is used to sort the intersection of the two sets in ascending order. If you want to sort the intersection in descending order, you can use the `sorted` function with the `reverse` parameter set to `True`. For example:
```
def common(l1, l2):
    return sorted(set(l1).intersection(set(l2)), reverse=True)
```
This will return the sorted intersection of the two lists in descending order.