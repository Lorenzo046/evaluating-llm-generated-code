
Here is a self-contained Python script that solves the problem:
```
def is_palindrome(string: str) -> bool:
    """ Test if given string is a palindrome """
    return string == string[::-1]


def make_palindrome(string: str) -> str:
    """ Find the shortest palindrome that begins with a supplied string.
    Algorithm idea is simple:
    - Find the longest postfix of supplied string that is a palindrome.
    - Append to the end of the string reverse of a string prefix that comes before the palindromic suffix.
    """
    if not string:
        return ''
    # Find the longest postfix of the string that is a palindrome
    postfix = string[::-1]
    while not is_palindrome(postfix):
        postfix = postfix[:-1]
    # Append the reverse of the prefix to the end of the string
    prefix = string[:-len(postfix)]
    return prefix + postfix[::-1]


# Test the function
print(make_palindrome(''))  # ''
print(make_palindrome('cat'))  # 'catac'
print(make_palindrome('cata'))  # 'catac'
```
The script defines two functions: `is_palindrome` and `make_palindrome`. The `is_palindrome` function takes a string as input and returns `True` if the string is a palindrome, and `False` otherwise. The `make_palindrome` function takes a string as input and returns the shortest palindrome that begins with the supplied string.

The `make_palindrome` function first checks if the input string is empty. If it is, it returns an empty string. Otherwise, it finds the longest postfix of the string that is a palindrome using a loop that repeatedly removes the last character of the string and checks if it is a palindrome. If no such postfix is found, the function returns an empty string.

Once a postfix is found, the function appends the reverse of the prefix to the end of the string to form a palindrome. The prefix is the string that comes before the palindromic suffix, and it is obtained by removing the last `len(postfix)` characters from the input string.

The script then tests the `make_palindrome` function with three inputs: an empty string, a string 'cat', and a string 'cata'. The output of the function is printed for each input.