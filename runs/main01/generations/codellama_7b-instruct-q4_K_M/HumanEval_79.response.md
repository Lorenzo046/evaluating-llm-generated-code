
Here is a self-contained Python script that solves the problem:
```
def decimal_to_binary(decimal):
    """You will be given a number in decimal form and your task is to convert it to
    binary format. The function should return a string, with each character representing a binary
    number. Each character in the string will be '0' or '1'.

    There will be an extra couple of characters 'db' at the beginning and at the end of the string.
    The extra characters are there to help with the format.

    Examples:
    decimal_to_binary(15)   # returns "db1111db"
    decimal_to_binary(32)   # returns "db100000db"
    """
    binary = ''
    while decimal > 0:
        binary = str(decimal % 2) + binary
        decimal //= 2
    return 'db' + binary + 'db'
```
This script uses a while loop to repeatedly divide the input decimal number by 2 and append the remainder to a string. The resulting string is then returned with the extra 'db' characters at the beginning and end.

For example, if the input is 15, the script will first divide 15 by 2 and get a remainder of 1. The script will then append the remainder (1) to the string, and repeat the process until the input is 0. The resulting string will be "1111". The script will then return "db1111db".

Similarly, if the input is 32, the script will first divide 32 by 2 and get a remainder of 0. The script will then append the remainder (0) to the string, and repeat the process until the input is 0. The resulting string will be "100000". The script will then return "db100000db".