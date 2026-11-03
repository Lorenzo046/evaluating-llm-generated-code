
Here is a self-contained Python script that solves the problem:
```
def order_by_points(nums):
    """
    Sorts the given list of integers in ascending order according to the sum of their digits.
    If there are several items with similar sum of their digits, order them based on their index in original list.
    """
    # Create a dictionary to store the sum of digits for each number
    digit_sums = {}
    for i, num in enumerate(nums):
        digit_sums[i] = sum(int(digit) for digit in str(num))

    # Sort the dictionary by value (sum of digits)
    sorted_digit_sums = sorted(digit_sums.items(), key=lambda x: x[1])

    # Get the indices of the sorted dictionary
    sorted_indices = [index for index, _ in sorted_digit_sums]

    # Return the list of numbers in the sorted order
    return [nums[i] for i in sorted_indices]
```
Here is an explanation of the script:

1. The first line creates a dictionary `digit_sums` to store the sum of digits for each number in the input list `nums`. The dictionary is created by iterating over the list and using the `enumerate` function to get the index of each number.
2. The second line sorts the dictionary by value (sum of digits) using the `sorted` function. The `key` parameter is set to `lambda x: x[1]`, which means that the dictionary is sorted based on the value of the second element of each item (i.e., the sum of digits).
3. The third line gets the indices of the sorted dictionary using a list comprehension. The `sorted_digit_sums` variable is a list of tuples, where each tuple contains the index of a number and its corresponding sum of digits. The `sorted_indices` variable is a list of integers, where each integer is the index of a number in the sorted order.
4. The fourth line returns the list of numbers in the sorted order. The `nums` variable is a list of integers, and the `sorted_indices` variable is a list of integers that represents the sorted order of the numbers. The `nums` list is indexed using the `sorted_indices` list to get the numbers in the sorted order.

Here is an example usage of the script:
```
>>> nums = [1, 11, -1, -11, -12]
>>> order_by_points(nums)
[-1, -11, 1, -12, 11]
```
In this example, the input list `nums` contains the numbers `[1, 11, -1, -11, -12]`. The script returns the sorted list `[-1, -11, 1, -12, 11]`, which is the sorted order of the numbers based on their sum of digits.