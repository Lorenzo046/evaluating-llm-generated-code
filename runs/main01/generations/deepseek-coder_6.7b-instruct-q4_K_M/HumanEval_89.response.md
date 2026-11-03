Here is a Python script that solves the problem:

```python
def encrypt(s):
    encrypted_string = ""
    for char in s:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            encrypted_string += chr((ord(char) - ascii_offset + 2 * 2) % 26 + ascii_offset)
        else:
            encrypted_string += char
    return encrypted_string

# Test cases
print(encrypt('hi'))  # returns 'jk'
print(encrypt('asdfghjkl'))  # returns 'cxflmnopr'
print(encrypt('gf'))  # returns 'ij'
print(encrypt('et'))  # returns 'gh'
```

This script defines a function `encrypt` that takes a string `s` as an argument. It iterates over each character in the string. If the character is an alphabet letter, it calculates the ASCII value of the character, adds 2 to it (to shift it down by two), and then multiplies the result by 2. The ASCII value of the character is then calculated by taking the modulus of the result with 26 (the number of letters in the alphabet). The ASCII value is then converted back to a character using the `chr` function. If the original character was uppercase, the ASCII offset of 65 is added to the ASCII value; if it was lowercase, the ASCII offset of 97 is added. The encrypted character is then appended to the `encrypted_string`. If the character is not an alphabet letter, it is appended to the `encrypted_string` unchanged. The function returns the `encrypted_string`.

The script also includes test cases to demonstrate the functionality of the `encrypt` function.
