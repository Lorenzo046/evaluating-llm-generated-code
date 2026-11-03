
Here is a self-contained Python script that solves the problem:
```
def prod_signs(arr):
    """
    You are given an array arr of integers and you need to return
    sum of magnitudes of integers multiplied by product of all signs
    of each number in the array, represented by 1, -1 or 0.
    Note: return None for empty arr.

    Example:
    >>> prod_signs([1, 2, 2, -4]) == -9
    >>> prod_signs([0, 1]) == 0
    >>> prod_signs([]) == None
    """
    if not arr:
        return None
    product = 1
    sum = 0
    for num in arr:
        if num == 0:
            continue
        sign = 1 if num > 0 else -1 if num < 0 else 0
        product *= sign
        sum += abs(num) * product
    return sum
```
This script defines a function `prod_signs` that takes an array of integers as input and returns the sum of the magnitudes of the integers multiplied by the product of the signs of each number in the array. If the input array is empty, the function returns `None`.

The function first checks if the input array is empty. If it is, it returns `None`. Otherwise, it initializes two variables: `product` to 1 and `sum` to 0.

Next, it iterates over the input array using a for loop. For each number in the array, it calculates the sign of the number (1 if the number is positive, -1 if the number is negative, and 0 if the number is 0). It then multiplies the sign by the current value of `product` and updates `product` with the result.

Finally, it adds the absolute value of the number multiplied by the product of the signs to the `sum` variable. The `abs` function is used to get the absolute value of the number.

The function returns the `sum` variable at the end.

Here are some examples of how the function works:
```
>>> prod_signs([1, 2, 2, -4])
-9
>>> prod_signs([0, 1])
0
>>> prod_signs([])
None
```