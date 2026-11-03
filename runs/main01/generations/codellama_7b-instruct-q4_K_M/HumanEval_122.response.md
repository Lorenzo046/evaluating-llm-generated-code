
Here is a self-contained Python script that solves the problem:
```
def add_elements(arr, k):
    """
    Given a non-empty array of integers arr and an integer k, return
    the sum of the elements with at most two digits from the first k elements of arr.

    Example:

        Input: arr = [111,21,3,4000,5,6,7,8,9], k = 4
        Output: 24 # sum of 21 + 3

    Constraints:
        1. 1 <= len(arr) <= 100
        2. 1 <= k <= len(arr)
    """
    # Initialize the sum to 0
    sum = 0

    # Iterate over the first k elements of the array
    for i in range(k):
        # If the current element has at most two digits, add it to the sum
        if len(str(arr[i])) <= 2:
            sum += arr[i]

    # Return the sum
    return sum
```
This script uses a for loop to iterate over the first k elements of the array, and checks if each element has at most two digits using the `len` function to get the length of the string representation of the element. If the element has at most two digits, it is added to the sum. The sum is returned at the end of the function.

Here is an example usage of the script:
```
arr = [111,21,3,4000,5,6,7,8,9]
k = 4
print(add_elements(arr, k)) # Output: 24
```
This script assumes that the input array is a non-empty array of integers, and that the value of k is between 1 and the length of the array (inclusive). If these assumptions are not met, the script may produce incorrect results or throw an error.