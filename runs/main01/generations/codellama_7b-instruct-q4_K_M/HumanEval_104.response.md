
Here is a self-contained Python script that solves the problem:
```
def unique_digits(x):
    """Given a list of positive integers x. return a sorted list of all 
    elements that hasn't any even digit.

    Note: Returned list should be sorted in increasing order.
    
    For example:
    >>> unique_digits([15, 33, 1422, 1])
    [1, 15, 33]
    >>> unique_digits([152, 323, 1422, 10])
    []
    """
    # Initialize an empty list to store the unique digits
    unique_digits = []

    # Iterate over the input list
    for num in x:
        # Check if any digit in the number is even
        for digit in str(num):
            if int(digit) % 2 == 0:
                # If any digit is even, skip this number
                break
        else:
            # If no digit is even, add the number to the list of unique digits
            unique_digits.append(num)

    # Sort the list of unique digits in increasing order
    unique_digits.sort()

    return unique_digits
```
This script uses a simple loop to iterate over the input list `x`. For each number in the list, it checks if any of its digits is even by using the modulo operator (`%`). If any digit is even, the script breaks out of the loop and moves on to the next number. If no digit is even, the script adds the number to the list of unique digits.

After all the numbers have been processed, the script sorts the list of unique digits in increasing order using the `sort()` method.

Note that this script assumes that the input list `x` contains only positive integers. If the input list can contain negative integers or other types of numbers, the script will need to be modified accordingly.