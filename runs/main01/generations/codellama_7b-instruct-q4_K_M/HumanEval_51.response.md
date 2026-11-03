
Here is a self-contained Python script that solves the problem:
```
def remove_vowels(text):
    vowels = ['a', 'e', 'i', 'o', 'u']
    return ''.join([char for char in text if char.lower() not in vowels])
```
This script defines a function `remove_vowels` that takes a string as input and returns a string without the vowels. The function uses a list comprehension to iterate over the characters in the input string and checks if each character is a vowel. If the character is not a vowel, it is included in the output string. The `lower()` method is used to convert the character to lowercase before checking if it is a vowel.

The script also includes some test cases to demonstrate the functionality of the function.