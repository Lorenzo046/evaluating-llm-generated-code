Here is a Python script that solves the problem:

```python
def decimal_to_binary(decimal):
    binary = bin(decimal).replace("0b", "")
    return "db" + binary + "db"

# Test the function
print(decimal_to_binary(15))  # returns "db1111db"
print(decimal_to_binary(32))  # returns "db100000db"
```

This script uses Python's built-in `bin` function to convert the decimal number to binary. The `replace` method is used to remove the "0b" prefix that `bin` adds to the binary string. The "db" characters are then added to the start and end of the binary string.
