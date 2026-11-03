Here is a Python script that solves the problem:

```python
def reverse_delete(s, c):
    # Delete all the characters in s that are equal to any character in c
    for char in c:
        s = s.replace(char, '')

    # Check if the result string is palindrome
    is_palindrome = s == s[::-1]

    return (s, is_palindrome)

# Test the function
print(reverse_delete("abcde", "ae"))  # should return ('bcd', False)
print(reverse_delete("abcdef", "b"))  # should return ('acdef', False)
print(reverse_delete("abcdedcba", "ab"))  # should return ('cdedc', True)
```

This script first replaces all characters in `s` that are in `c` with an empty string, effectively deleting them. Then it checks if the resulting string is the same as its reverse (which would make it a palindrome). The function returns a tuple containing the resulting string and a boolean indicating whether it is a palindrome.
