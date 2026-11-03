Here is a Python script that solves the problem:

```python
def solve(s):
    if not any(char.isalpha() for char in s):
        return s[::-1]
    else:
        return ''.join([char.upper() if char.islower() else char.lower() for char in s])

# Test cases
print(solve("1234"))  # "4321"
print(solve("ab"))  # "AB"
print(solve("#a@C"))  # "#A@c"
```

This script works by first checking if the string contains any letters. If it doesn't, it simply reverses the string and returns it. If it does, it goes through each character in the string, checks if it's a letter, and if it is, it changes its case. If it's not a letter, it leaves it as it is. The resulting characters are then joined together into a string and returned.
