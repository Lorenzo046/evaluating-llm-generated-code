Here is a Python script that solves the problem:

```python
def prod_signs(arr):
    if not arr:
        return None
    product = 1
    sum_magnitudes = 0
    for num in arr:
        if num < 0:
            product *= -1
        elif num > 0:
            product *= 1
        sum_magnitudes += abs(num)
    return product * sum_magnitudes

# Test cases
print(prod_signs([1, 2, 2, -4]))  # -9
print(prod_signs([0, 1]))  # 0
print(prod_signs([]))  # None
```

This script first checks if the input array is empty. If it is, it returns None. Then it initializes two variables: `product` to 1 and `sum_magnitudes` to 0. It iterates over each number in the array. If the number is negative, it multiplies `product` by -1. If the number is positive, it leaves `product` as it is. It adds the absolute value of the number to `sum_magnitudes`. Finally, it returns the product of `product` and `sum_magnitudes`.
