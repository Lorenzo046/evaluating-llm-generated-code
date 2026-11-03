
Here is a self-contained Python script that solves the problem:
```
def prod_signs(arr):
    if not arr:
        return None
    product = 1
    for num in arr:
        sign = 1 if num > 0 else -1 if num < 0 else 0
        product *= sign
    return product
```
Explanation:

* The function first checks if the input array is empty. If it is, it returns `None` using the `return` statement.
* If the array is not empty, it initializes a variable `product` to 1.
* It then iterates over the array using a `for` loop, and for each element `num` in the array, it calculates the sign of `num` using the ternary operator `sign = 1 if num > 0 else -1 if num < 0 else 0`.
* It then multiplies `product` by the sign of `num` using the `*` operator.
* Finally, it returns the product using the `return` statement.

Note that the function uses the `if not arr:` syntax to check if the input array is empty. This is a more concise way of checking if a list is empty than using `if len(arr) == 0:`.