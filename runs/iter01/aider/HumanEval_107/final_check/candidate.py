def is_palindrome(num):
    """
    Helper function to check if a number is a palindrome.
    """
    return str(num) == str(num)[::-1]

def even_odd_palindrome(n):
    """
    Given a positive integer n, return a tuple that has the number of even and odd
    integer palindromes that fall within the range(1, n), inclusive.
    """
    even_count = 0
    odd_count = 0
    
    for num in range(1, n + 1):
        if is_palindrome(num):
            if num % 2 == 0:
                even_count += 1
            else:
                odd_count += 1
    
    return (even_count, odd_count)

# Example usage:
if __name__ == '__main__':
    print(even_odd_palindrome(3))  # Output: (1, 2)
    print(even_odd_palindrome(12)) # Output: (4, 6)
