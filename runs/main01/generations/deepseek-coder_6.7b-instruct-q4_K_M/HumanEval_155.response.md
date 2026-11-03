Here is a Python script that solves the problem:

```python
def even_odd_count(num):
    even_count = 0
    odd_count = 0
    for digit in str(abs(num)):
        if int(digit) % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return (even_count, odd_count)

# Test cases
print(even_odd_count(-12))  # ==> (1, 1)
print(even_odd_count(123))  # ==> (1, 2)
```

This script works by converting the absolute value of the input number to a string, then iterating over each character in the string. If the character is an even number (i.e., the remainder of the division by 2 is 0), it increments the `even_count` variable. Otherwise, it increments the `odd_count` variable. Finally, it returns a tuple containing the counts of even and odd digits.
