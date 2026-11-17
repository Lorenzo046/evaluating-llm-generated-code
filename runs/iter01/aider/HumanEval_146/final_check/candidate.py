def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns 
    the number of elements in the array that are greater than 10 and both 
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1 
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
    def is_odd_digit(digit):
        return int(digit) % 2 != 0

    def first_last_digits_odd(num):
        num_str = str(abs(num))
        return is_odd_digit(num_str[0]) and is_odd_digit(num_str[-1])

    return sum(1 for num in nums if num > 10 and first_last_digits_odd(num))
