
Here is a self-contained Python script that solves the problem:
```
def encrypt(s):
    """Create a function encrypt that takes a string as an argument and
    returns a string encrypted with the alphabet being rotated. 
    The alphabet should be rotated in a manner such that the letters 
    shift down by two multiplied to two places.
    For example:
    encrypt('hi') returns 'lm'
    encrypt('asdfghjkl') returns 'ewhjklnop'
    encrypt('gf') returns 'kj'
    encrypt('et') returns 'ix'
    """
    # Rotate the alphabet by 2 * 2 = 4 positions
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    rotated_alphabet = alphabet[4:] + alphabet[:4]
    # Replace each letter in the input string with the corresponding letter in the rotated alphabet
    encrypted_string = ''
    for letter in s:
        index = alphabet.index(letter)
        encrypted_string += rotated_alphabet[index]
    return encrypted_string
```
This script defines a function `encrypt` that takes a string as an argument and returns a string encrypted with the alphabet being rotated. The alphabet is rotated by 2 * 2 = 4 positions, and the function replaces each letter in the input string with the corresponding letter in the rotated alphabet.

For example, if we call the function with the input string `'hi'`, it will return the encrypted string `'lm'`, since the letter `'h'` is replaced with the letter `'l'` in the rotated alphabet, and the letter `'i'` is replaced with the letter `'m'`.

Similarly, if we call the function with the input string `'asdfghjkl'`, it will return the encrypted string `'ewhjklnop'`, since the letters in the input string are replaced with the corresponding letters in the rotated alphabet.

Note that this script assumes that the input string only contains lowercase letters. If the input string contains uppercase letters, the script will need to be modified to handle the uppercase letters as well.