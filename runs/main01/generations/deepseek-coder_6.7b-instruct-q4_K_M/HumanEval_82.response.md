Here is a Python script that solves the problem:

```python
def prime_length(string):
    length = len(string)
    if length < 2:
        return False
    for i in range(2, int(length ** 0.5) + 1):
        if length % i == 0:
            return False
    return True

# Test cases
print(prime_length('Hello'))  # True
print(prime_length('abcdcba'))  # True
print(prime_length('kittens'))  # True
print(prime_length('orange'))  # False
```

This script defines a function `prime_length` that takes a string as input and returns `True` if the length of the string is a prime number and `False` otherwise. The function works by first checking if the length of the string is less than 2, in which case it returns `False` because the length of the string cannot be a prime number. Then it checks if the length of the string is divisible by any number from 2 to the square root of the length plus 1. If it finds a number that divides the length evenly, it returns `False` because the length is not a prime number. If it doesn't find any such number, it returns `True` because the length is a prime number.
