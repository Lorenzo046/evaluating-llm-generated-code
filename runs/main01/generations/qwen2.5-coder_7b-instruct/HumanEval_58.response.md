```
python
def common(l1: list, l2: list):
    """Return sorted unique common elements for two lists.
    >>> common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>> common([5, 3, 2, 8], [3, 2])
    [2, 3]

    """
    # Convert both lists to sets to remove duplicates and find common elements
    common_elements = set(l1) & set(l2)
    # Return the sorted list of common elements
    return sorted(common_elements)
```