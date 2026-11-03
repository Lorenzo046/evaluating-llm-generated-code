Here is a Python script that solves the problem:

```python
def even_odd_palindrome(n):
    def is_palindrome(num):
        return str(num) == str(num)[::-1]

    even_count = 0
    odd_count = 0

    for i in range(1, n+1):
        if is_palindrome(i):
            if i % 2 == 0:
                even_count += 1
            else:
                odd_count += 1

    return (even_count, odd_count)

# Test cases
print(even_odd_palindrome(3))  # Output: (1, 2)
print(even_odd_palindrome(12))  # Output: (4, 6)
```

This script defines a helper function `is_palindrome` that checks if a number is a palindrome by converting it to a string and comparing it with its reverse. It then iterates over the range from 1 to `n` (inclusive), and for each number, it checks if it is a palindrome. If it is, it checks if it is even or odd and increments the corresponding counter. Finally, it returns a tuple with the counts of even and odd palindromes.
