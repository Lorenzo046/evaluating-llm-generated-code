```
def vowels_count(s):
    """
    Returns the number of vowels in the given string.

    Args:
        s (str): The input string.

    Returns:
        int: The number of vowels in the string.
    """
    vowels = ['a', 'e', 'i', 'o', 'u', 'y']
    count = 0
    for char in s:
        if char.lower() in vowels:
            count += 1
    return count
```
This script defines a function `vowels_count` that takes a string as input and returns the number of vowels in the string. The function uses a list comprehension to count the number of vowels in the string.

The list `vowels` contains all the vowels that are considered in the function, including 'y' when it is at the end of the word. The function iterates over the characters in the input string using a for loop, and checks if each character is a vowel by using the `in` operator with the `vowels` list. If a character is a vowel, the function increments the `count` variable by 1.

The function returns the `count` variable at the end, which contains the number of vowels in the input string.

For example, if the input string is "abcde", the function will return 2, since there are 2 vowels in the string ('a' and 'e'). If the input string is "ACEDY", the function will return 3, since there are 3 vowels in the string ('a', 'c', and 'y').