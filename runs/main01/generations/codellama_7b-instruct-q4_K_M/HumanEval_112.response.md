```
def reverse_delete(s, c):
    """
    Task
    We are given two strings s and c, you have to deleted all the characters in s that are equal to any character in c
    then check if the result string is palindrome.
    A string is called palindrome if it reads the same backward as forward.
    You should return a tuple containing the result string and True/False for the check.
    Example
    For s = "abcde", c = "ae", the result should be ('bcd',False)
    For s = "abcdef", c = "b"  the result should be ('acdef',False)
    For s = "abcdedcba", c = "ab", the result should be ('cdedc',True)
    """
    # Step 1: Delete all characters in s that are equal to any character in c
    result = ""
    for char in s:
        if char not in c:
            result += char
    # Step 2: Check if the result string is palindrome
    is_palindrome = result == result[::-1]
    return (result, is_palindrome)
```
This script defines a function `reverse_delete` that takes two strings `s` and `c` as input. The function first deletes all the characters in `s` that are equal to any character in `c` using a for loop. Then, it checks if the result string is a palindrome by comparing it to its reverse. Finally, the function returns a tuple containing the result string and a boolean indicating whether it is a palindrome.

The function first deletes all the characters in `s` that are equal to any character in `c` using a for loop. The loop iterates over each character in `s` and checks if it is not in `c`. If the character is not in `c`, it is added to the result string.

Next, the function checks if the result string is a palindrome by comparing it to its reverse. The `==` operator is used to check if the string is equal to its reverse. If the strings are equal, the result is a palindrome.

Finally, the function returns a tuple containing the result string and a boolean indicating whether it is a palindrome. The boolean is `True` if the result string is a palindrome and `False` otherwise.

Here are some examples of how to use the function:
```
print(reverse_delete("abcde", "ae")) # Output: ('bcd', False)
print(reverse_delete("abcdef", "b")) # Output: ('acdef', False)
print(reverse_delete("abcdedcba", "ab")) # Output: ('cdedc', True)
```