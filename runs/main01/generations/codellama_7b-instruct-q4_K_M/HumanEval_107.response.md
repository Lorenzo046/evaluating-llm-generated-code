
Here is a self-contained Python script that solves the problem:
```
def even_odd_palindrome(n):
    """
    Given a positive integer n, return a tuple that has the number of even and odd
    integer palindromes that fall within the range(1, n), inclusive.
    """
    even_count = 0
    odd_count = 0
    for i in range(1, n+1):
        if is_palindrome(i):
            if is_even(i):
                even_count += 1
            else:
                odd_count += 1
    return (even_count, odd_count)

def is_palindrome(n):
    """
    Check if a number is a palindrome.
    """
    return str(n) == str(n)[::-1]

def is_even(n):
    """
    Check if a number is even.
    """
    return n % 2 == 0
```
The `even_odd_palindrome` function takes a positive integer `n` as input and returns a tuple that has the number of even and odd integer palindromes that fall within the range(1, n), inclusive.

The function first initializes two counters `even_count` and `odd_count` to 0.

Then, it iterates over the range(1, n+1) using a for loop, and for each number `i` in the range, it checks if `i` is a palindrome using the `is_palindrome` function. If `i` is a palindrome, it checks if `i` is even using the `is_even` function, and increments the appropriate counter.

Finally, the function returns the tuple `(even_count, odd_count)`.

The `is_palindrome` function simply checks if a number is a palindrome by converting it to a string and comparing it to the reversed string.

The `is_even` function checks if a number is even by dividing it by 2 and checking if the remainder is 0.