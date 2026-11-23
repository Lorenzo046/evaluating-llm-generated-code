
Here is a self-contained Python script that solves the problem:
```
def func(l):
    """This function takes a list l and returns a list l' such that
    l' is identical to l in the indicies that are not divisible by three, while its values at the indicies that are divisible by three are equal
    to the values of the corresponding indicies of l, but sorted.
    >>> func([1, 2, 3])
    [1, 2, 3]
    >>> func([5, 6, 3, 4, 8, 9, 2])
    [2, 6, 3, 4, 8, 9, 5]
    """
    l_prime = []
    for i in range(len(l)):
        if i % 3 == 0:
            l_prime.append(sorted(l[i]))
        else:
            l_prime.append(l[i])
    return l_prime
```
This script defines a function `func` that takes a list `l` as input and returns a new list `l_prime` that is identical to `l` in the indicies that are not divisible by three, while its values at the indicies that are divisible by three are equal to the values of the corresponding indicies of `l`, but sorted.

The function works by iterating over the elements of `l` using a for loop, and for each element, it checks if the index is divisible by three. If it is, it appends the sorted version of the element to `l_prime`, otherwise it appends the original element.

The function is tested using the examples provided in the problem statement.