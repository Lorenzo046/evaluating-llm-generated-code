
Here is a self-contained Python script that solves the problem:
```
def sort_third(l: list):
    """This function takes a list l and returns a list l' such that
    l' is identical to l in the indicies that are not divisible by three, while its values at the indicies that are divisible by three are equal
    to the values of the corresponding indicies of l, but sorted.
    """
    l_prime = []
    for i in range(len(l)):
        if i % 3 == 0:
            l_prime.append(sorted(l[i]))
        else:
            l_prime.append(l[i])
    return l_prime
```
This script defines a function `sort_third` that takes a list `l` as input and returns a new list `l_prime` that is identical to `l` in the indicies that are not divisible by three, but has its values at the indicies that are divisible by three sorted.

The function works by iterating over the indices of `l` using a `for` loop, and for each index `i`, it checks if `i` is divisible by three using the modulo operator (`%`). If `i` is not divisible by three, the function appends the value of `l[i]` to `l_prime` without any changes. If `i` is divisible by three, the function appends the sorted version of `l[i]` to `l_prime`.

The function returns `l_prime`, which is the sorted list that satisfies the requirements specified in the problem statement.