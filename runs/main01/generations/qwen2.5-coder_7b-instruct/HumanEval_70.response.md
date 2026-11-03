```
python
def strange_sort_list(lst):
    '''
    Given list of integers, return list in strange order.
    Strange sorting, is when you start with the minimum value,
    then maximum of the remaining integers, then minimum and so on.

    Examples:
    strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]
    strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]
    strange_sort_list([]) == []
    '''
    sorted_list = sorted(lst)
    result = []
    while sorted_list:
        if sorted_list:
            result.append(sorted_list.pop(0))
        if sorted_list:
            result.append(sorted_list.pop())
    return result
```