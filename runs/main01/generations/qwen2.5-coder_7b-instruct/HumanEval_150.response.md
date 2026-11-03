```
python
def is_prime(num):
    """Helper function to check if a number is prime."""
    if num <= 1:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def x_or_y(n, x, y):
    """A simple program which should return the value of x if n is 
    a prime number and should return the value of y otherwise."""
    return x if is_prime(n) else y

# Test cases
print(x_or_y(7, 34, 12))  # Expected output: 34
print(x_or_y(15, 8, 5))   # Expected output: 5
```