def generate_integers(a, b):
    """
    Given two positive integers a and b, return the even digits between a
    and b, in ascending order.

    For example:
    generate_integers(2, 8) => [2, 4, 6, 8]
    generate_integers(8, 2) => [2, 4, 6, 8]
    generate_integers(10, 14) => []
    """
    # Ensure the range is from the smaller number to the larger number
    start = min(a, b)
    end = max(a, b)
    
    # Generate the list of even digits in the range
    even_digits = [digit for digit in range(start, end + 1) if digit % 2 == 0]
    
    return even_digits
