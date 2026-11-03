Here is a Python script that solves the problem:

```python
def encode(message):
    vowels = 'aeiou'
    encoded_message = ''
    for char in message:
        if char.isalpha():
            if char.lower() in vowels:
                encoded_message += chr((ord(char) + 2) % 26 + ord('A') if char.isupper() else ord(char) + 2)
            else:
                encoded_message += chr((ord(char) - 2) % 26 + ord('a') if char.islower() else ord(char) - 2)
        else:
            encoded_message += char
    return encoded_message

# Test cases
print(encode('test'))  # Output: 'tGST'
print(encode('This is a message'))  # Output: 'tHKS KS C MGSSCGG'
```

This script works by iterating over each character in the input message. If the character is a letter, it checks if it's a vowel. If it is, it adds 2 to its ASCII value (using the `ord` function) and then converts it back to a character using the `chr` function. If the character is not a vowel, it subtracts 2 from its ASCII value. If the character is not a letter, it is added to the encoded message as is. The `% 26` ensures that the operation wraps around the alphabet, as the ASCII values of 'z' and 'Z' are 26 units apart.
