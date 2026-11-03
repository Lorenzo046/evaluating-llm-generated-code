
Here is a self-contained Python script that solves the problem:
```
def hex_key(num):
    """
    You have been tasked to write a function that receives a hexadecimal number as a string and counts the number of hexadecimal digits that are primes (prime number, or a prime, is a natural number greater than 1 that is not a product of two smaller natural numbers).
    Hexadecimal digits are 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B, C, D, E, F.
    Prime numbers are 2, 3, 5, 7, 11, 13, 17,...
    So you have to determine a number of the following digits: 2, 3, 5, 7, B (=decimal 11), D (=decimal 13).
    Note: you may assume the input is always correct or empty string, and symbols A,B,C,D,E,F are always uppercase.
    Examples:
    For num = "AB" the output should be 1.
    For num = "1077E" the output should be 2.
    For num = "ABED1A33" the output should be 4.
    For num = "123456789ABCDEF0" the output should be 6.
    For num = "2020" the output should be 2.
    """

    # Initialize a counter for the number of prime digits
    prime_count = 0

    # Iterate over the characters in the input string
    for char in num:
        # Convert the character to an integer
        digit = int(char, 16)

        # Check if the digit is prime
        if digit in [2, 3, 5, 7, 11, 13]:
            # Increment the counter if the digit is prime
            prime_count += 1

    # Return the number of prime digits
    return prime_count
```
This script defines a function `hex_key` that takes a string `num` as input and returns the number of hexadecimal digits in `num` that are prime. The function uses a loop to iterate over the characters in `num`, converts each character to an integer using the `int` function with base 16, and checks if the integer is prime using a list of prime numbers. If the integer is prime, the function increments a counter and continues to the next character. The function returns the counter at the end.

Here are some examples of how to use the function:
```
print(hex_key("AB")) # Output: 1
print(hex_key("1077E")) # Output: 2
print(hex_key("ABED1A33")) # Output: 4
print(hex_key("123456789ABCDEF0")) # Output: 6
print(hex_key("2020")) # Output: 2
```