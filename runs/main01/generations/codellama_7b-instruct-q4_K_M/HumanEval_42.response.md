
Here is a self-contained Python script that solves the problem:
```
def incr_list(l: list):
    return [x + 1 for x in l]
```
This script uses a list comprehension to iterate over the input list `l` and add 1 to each element, creating a new list with the incremented elements.

Here is an example of how to use the script:
```
>>> incr_list([1, 2, 3])
[2, 3, 4]
```
This will return the list `[2, 3, 4]` as expected.

Note that the script assumes that the input list `l` is a list of integers. If the input list contains other types of elements, the script may not work as expected.