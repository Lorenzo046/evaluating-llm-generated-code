Here is a Python script that solves the problem:

```python
def add_elements(arr, k):
    """
    Given a non-empty array of integers arr and an integer k, return
    the sum of the elements with at most two digits from the first k elements of arr.

    Example:

        Input: arr = [111,21,3,4000,5,6,7,8,9], k =4
        Output: 24 # sum of 21 + 3

    Constraints:
        • 1 <= len(arr) <= 100
        • 1 <= k <= len(arr)
    """
    return sum(x for x in arr[:k] if len(str(abs(x))) <= 2)

# Test the function
arr = [111,21,3,4000,5,6,7,8,9]
k = 4
print(add_elements(arr, k))  # Output: 24
```

This script defines a function `add_elements` that takes a list of integers `arr` and an integer `k` as input. It then sums up the elements of `arr` that have at most two digits from the first `k` elements of `arr`. The function uses a generator expression to create the sum, which is then returned by the function. The function is then tested with the provided example.
