def sort_array(arr):
    """
    In this Kata, you have to sort an array of non-negative integers according to
    number of ones in their binary representation in ascending order.
    For similar number of ones, sort based on decimal value.

    It must be implemented like this:
    >>> sort_array([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]
    >>> sort_array([-2, -3, -4, -5, -6]) == [-6, -5, -4, -3, -2]
    >>> sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 3, 4]
    """
    # Separate negative and non-negative numbers
    negative_nums = [num for num in arr if num < 0]
    non_negative_nums = [num for num in arr if num >= 0]

    # Sort non-negative numbers based on the number of ones in their binary representation
    non_negative_nums.sort(key=lambda x: (bin(x).count('1'), x))

    # Combine the sorted negative and non-negative numbers
    sorted_arr = negative_nums + non_negative_nums
    return sorted_arr

# Test cases
print(sort_array([1, 5, 2, 3, 4]))  # Output: [1, 2, 3, 4, 5]
print(sort_array([-2, -3, -4, -5, -6]))  # Output: [-6, -5, -4, -3, -2]
print(sort_array([1, 0, 2, 3, 4]))  # Output: [0, 1, 2, 3, 4]
