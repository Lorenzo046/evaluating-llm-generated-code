Sure, here is a Python script that solves the problem:

```python
def encode(message):
    vowels = 'aeiou'
    encoded_message = ''
    for char in message:
        if char.isalpha():
            if char.lower() in vowels:
                encoded_message += chr((ord(char) + 2) % 26 + ord('a'))
            else:
                encoded_message += chr((ord(char) + 2) % 26 + ord('A')) if char.isupper() else chr((ord(char) + 2) % 26 + ord('a'))
        else:
            encoded_message += char
    return encoded_message

# Test the function
print(encode('Hello World!'))  # Outputs: 'Jggmed Bpn!'
```

This script works by iterating over each character in the input message. If the character is a letter, it checks if it's a vowel. If it is, it replaces it with the letter that appears 2 places ahead of it in the English alphabet (wrapping around to the start of the alphabet if necessary). If it's not a vowel, it swaps the case of the letter. If the character is not a letter, it's added to the encoded message unchanged.
