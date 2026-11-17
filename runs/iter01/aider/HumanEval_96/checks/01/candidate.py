def is_prime(num):
    """Helper function to check if a number is prime."""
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

def count_up_to(n):
    """Function to return the first n prime numbers less than n."""
    primes = []
    num = 2
    count = 0
    while count < n:
        if is_prime(num):
            primes.append(num)
            count += 1
        num += 1
    return primes

# Example usage:
if __name__ == '__main__':
    import sys
    n = int(sys.argv[1])
    print(count_up_to(n))
