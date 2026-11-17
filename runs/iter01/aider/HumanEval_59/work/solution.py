def largest_prime_factor(n: int) -> int:
    """Return the largest prime factor of n. Assume n > 1 and is not a prime.
    >>> largest_prime_factor(13195)
    29
    >>> largest_prime_factor(2048)
    2
    """
    # Initialize the largest prime factor
    largest_prime = -1

    # Divide n by 2 to remove all even factors
    while n % 2 == 0:
        largest_prime = 2
        n //= 2

    # n must be odd at this point, so we can skip one element (Note i = i + 2)
    for i in range(3, int(n**0.5) + 1, 2):
        # While i divides n, remove i and set largest_prime to i
        while n % i == 0:
            largest_prime = i
            n //= i

    # If n is a prime number greater than 2
    if n > 2:
        largest_prime = n

    return largest_prime

# Test cases
if __name__ == "__main__":
    print(largest_prime_factor(13195))  # Output: 29
    print(largest_prime_factor(2048))   # Output: 2
