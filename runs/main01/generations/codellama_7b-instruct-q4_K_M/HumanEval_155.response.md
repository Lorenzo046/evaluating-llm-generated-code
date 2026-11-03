
Here is a self-contained Python script that solves the problem:
```
def even_odd_count(num):
    """Given an integer. return a tuple that has the number of even and odd digits respectively.

     Example:
        even_odd_count(-12) ==> (1, 1)
        even_odd_count(123) ==> (1, 2)
    """
    even_count = 0
    odd_count = 0
    for digit in str(abs(num)):
        if int(digit) % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return (even_count, odd_count)
```
This script uses a for loop to iterate over the digits of the absolute value of the input integer. For each digit, it checks if it is even or odd and increments the corresponding count variable. Finally, it returns a tuple with the number of even and odd digits.

Note that the script uses the `abs()` function to get the absolute value of the input integer, and the `str()` function to convert the integer to a string.