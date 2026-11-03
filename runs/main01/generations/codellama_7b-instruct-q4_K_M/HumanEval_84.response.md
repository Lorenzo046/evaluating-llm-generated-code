
Here is a self-contained Python script that solves the problem:
```
def solve(N):
    """Given a positive integer N, return the total sum of its digits in binary.
    
    Example
        For N = 1000, the sum of digits will be 1 the output should be "1".
        For N = 150, the sum of digits will be 6 the output should be "110".
        For N = 147, the sum of digits will be 12 the output should be "1100".
    
    Variables:
        @N integer
             Constraints: 0 ≤ N ≤ 10000.
    Output:
         a string of binary number
    """
    # Convert the input number to binary
    binary_string = bin(N)[2:]
    # Calculate the sum of digits
    sum_of_digits = 0
    for digit in binary_string:
        sum_of_digits += int(digit)
    # Return the sum of digits as a binary string
    return bin(sum_of_digits)[2:]
```
This script uses the `bin()` function to convert the input number to binary, and then calculates the sum of digits by iterating over the binary string and adding up the digits. Finally, it returns the sum of digits as a binary string using the `bin()` function again.

Note that this script assumes that the input number is a positive integer, and that the output should be a string of binary digits. If the input number can be negative or if the output should be a string of decimal digits, then the script will need to be modified accordingly.