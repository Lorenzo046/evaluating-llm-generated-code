
Here is a self-contained Python script that solves the problem:
```
def sort_array(array):
    """
    Given an array of non-negative integers, return a copy of the given array after sorting,
    you will sort the given array in ascending order if the sum( first index value, last index value) is odd,
    or sort it in descending order if the sum( first index value, last index value) is even.

    Note:
    * don't change the given array.

    Examples:
    * sort_array([]) => []
    * sort_array([5]) => [5]
    * sort_array([2, 4, 3, 0, 1, 5]) => [0, 1, 2, 3, 4, 5]
    * sort_array([2, 4, 3, 0, 1, 5, 6]) => [6, 5, 4, 3, 2, 1, 0]
    """

    # Calculate the sum of the first and last elements of the array
    first_last_sum = array[0] + array[-1]

    # Create a copy of the array
    sorted_array = array[:]

    # Sort the array in ascending order if the sum is odd, or sort it in descending order if the sum is even
    if first_last_sum % 2 == 0:
        sorted_array.sort(reverse=True)
    else:
        sorted_array.sort()

    return sorted_array
```
This script first calculates the sum of the first and last elements of the array using the `+` operator. It then creates a copy of the array using the slice notation `[:]`.

Next, it sorts the array in ascending order if the sum is odd, or sorts it in descending order if the sum is even using the `sort()` method. The `sort()` method takes an optional `reverse` parameter that can be set to `True` to sort the array in descending order.

Finally, the script returns the sorted array.

Note that this script assumes that the input array is a list of non-negative integers. If the input array contains negative integers or other types of data, the script may not work as expected.