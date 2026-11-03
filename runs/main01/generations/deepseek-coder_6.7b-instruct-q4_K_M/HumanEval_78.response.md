Here is a Python script that solves the problem:

```python
def hex_key(num):
    prime_hex_digits = ['2', '3', '5', '7', 'B', 'D']
    return sum(hex_digit in prime_hex_digits for hex_digit in num)

# Test cases
print(hex_key("AB"))  # Output: 1
print(hex_key("1077E"))  # Output: 2
print(hex_key("ABED1A33"))  # Output: 4
print(hex_key("123456789ABCDEF0"))  # Output: 6
print(hex_key("2020"))  # Output: 2
```

This script defines a function `hex_key` that takes a hexadecimal number as a string and returns the count of hexadecimal digits that are primes. It does this by creating a list of prime hexadecimal digits and then using a generator expression to count the number of times each digit in the input string appears in the list of prime digits. The `sum` function then adds up these counts to give the total number of prime digits.
