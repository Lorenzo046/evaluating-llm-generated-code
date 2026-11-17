def is_prime(num: int) -> bool:
    """Check if a number is prime."""
    if num <= 1:
        return False
    if num <= 3:
        return True
    if num % 2 == 0 or num % 3 == 0:
        return False
    i = 5
    while i * i <= num:
        if num % i == 0 or num % (i + 2) == 0:
            return False
        i += 6
    return True

def prime_fib(n: int) -> int:
    """
    prime_fib returns n-th number that is a Fibonacci number and it's also prime.
    >>> prime_fib(1)
    2
    >>> prime_fib(2)
    3
    >>> prime_fib(3)
    5
    >>> prime_fib(4)
    13
    >>> prime_fib(5)
    89
    """
    if n <= 0:
        raise ValueError("n must be a positive integer")
    
    fib1, fib2 = 0, 1
    count = 0
    
    while True:
        fib_next = fib1 + fib2
        fib1, fib2 = fib2, fib_next
        if is_prime(fib_next):
            count += 1
            if count == n:
                return fib_next

# Example usage:
if __name__ == "__main__":
    import doctest
    doctest.testmod()
