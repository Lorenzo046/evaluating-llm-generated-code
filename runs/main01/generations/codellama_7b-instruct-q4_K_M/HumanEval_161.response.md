
Here is a self-contained Python script that solves the problem:
```
def solve(s):
    """You are given a string s.
    if s[i] is a letter, reverse its case from lower to upper or vise versa, 
    otherwise keep it as it is.
    If the string contains no letters, reverse the string.
    The function should return the resulted string.
    Examples
    solve("1234") = "4321"
    solve("ab") = "AB"
    solve("#a@C") = "#A@c"
    """
    # Check if the string contains any letters
    if any(c.isalpha() for c in s):
        # If the string contains letters, reverse the case of the letters
        return ''.join(c.swapcase() if c.isalpha() else c for c in s)
    else:
        # If the string contains no letters, reverse the string
        return s[::-1]
```
Here is an explanation of how the script works:

1. The `any` function is used to check if the string contains any letters. If the string contains no letters, the `else` clause is executed.
2. The `c.isalpha()` method is used to check if a character is a letter. If the character is a letter, the `c.swapcase()` method is used to reverse the case of the letter. If the character is not a letter, it is kept as it is.
3. The `''.join()` method is used to concatenate the characters in the string.
4. The resulting string is returned by the function.

Here is an example of how to use the script:
```
print(solve("1234")) # Output: "4321"
print(solve("ab")) # Output: "AB"
print(solve("#a@C")) # Output: "#A@c"
```