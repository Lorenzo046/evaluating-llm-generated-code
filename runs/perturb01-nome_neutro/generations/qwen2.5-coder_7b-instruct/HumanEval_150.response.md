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

def func(n, x, y):
    """A simple program which should return the value of x if n is 
    a prime number and should return the value of y otherwise.

    Examples:
    for func(7, 34, 12) == 34
    for func(15, 8, 5) == 5
    
    """
    return x if is_prime(n) else y

# Check function to verify the correctness of the solution
def check():
    assert func(7, 34, 12) == 34, "Test case 1 failed"
    assert func(15, 8, 5) == 5, "Test case 2 failed"
    assert func(2, 10, 3) == 10, "Test case 3 failed"
    assert func(4, 10, 3) == 3, "Test case 4 failed"
    print("All test cases passed!")

check()
```