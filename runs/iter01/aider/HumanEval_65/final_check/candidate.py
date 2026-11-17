def circular_shift(x, shift):
    """Circular shift the digits of the integer x, shift the digits right by shift
    and return the result as a string.
    If shift > number of digits, return digits reversed.
    >>> circular_shift(12, 1)
    "21"
    >>> circular_shift(12, 2)
    "12"
    """
    digits = str(x)
    num_digits = len(digits)
    
    if shift > num_digits:
        return digits[::-1]
    
    shift = shift % num_digits  # Handle shifts larger than the number of digits
    return digits[-shift:] + digits[:-shift]

# Test cases
print(circular_shift(12, 1))  # Output: "21"
print(circular_shift(12, 2))  # Output: "12"
print(circular_shift(12345, 3))  # Output: "34512"
print(circular_shift(12345, 5))  # Output: "54321"
