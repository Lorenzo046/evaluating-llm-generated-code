
Here is a self-contained Python script that solves the problem:
```
def prime_length(string):
    """
    Check if the length of the string is a prime number
    """
    length = len(string)
    if length <= 1:
        return False
    for i in range(2, int(length ** 0.5) + 1):
        if length % i == 0:
            return False
    return True
```
Explanation:

* The function `prime_length` takes a string as input and returns a boolean value indicating whether the length of the string is a prime number.
* The function first checks if the length of the string is less than or equal to 1. If it is, it returns `False` because the length of an empty string is not a prime number.
* If the length of the string is greater than 1, the function checks if it is divisible by any number between 2 and the square root of the length of the string. If it is divisible by any number, it returns `False`.
* If the length of the string is not divisible by any number between 2 and the square root of the length of the string, it returns `True`.

Here is an example of how to use the function:
```
print(prime_length('Hello')) # True
print(prime_length('abcdcba')) # True
print(prime_length('kittens')) # True
print(prime_length('orange')) # False
```