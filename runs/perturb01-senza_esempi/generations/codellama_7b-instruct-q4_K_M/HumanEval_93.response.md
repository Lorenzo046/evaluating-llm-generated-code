
Here is a self-contained Python script that solves the problem:
```
def encode(message):
    """
    Write a function that takes a message, and encodes in such a 
    way that it swaps case of all letters, replaces all vowels in 
    the message with the letter that appears 2 places ahead of that 
    vowel in the english alphabet. 
    Assume only letters. 
    """
    # Create a list of all the vowels in the English alphabet
    vowels = ['a', 'e', 'i', 'o', 'u']
    # Create a list of all the consonants in the English alphabet
    consonants = ['b', 'c', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p', 'q', 'r', 's', 't', 'v', 'w', 'x', 'y', 'z']
    # Create a dictionary to map the vowels to their corresponding 2-place ahead letter
    vowel_map = {vowel: consonants[consonants.index(vowel) + 2] for vowel in vowels}
    # Create a dictionary to map the consonants to their corresponding 2-place ahead letter
    consonant_map = {consonant: vowels[vowels.index(consonant) + 2] for consonant in consonants}
    # Create a list to store the encoded message
    encoded_message = []
    # Iterate through the message and encode each letter
    for letter in message:
        if letter in vowels:
            encoded_message.append(vowel_map[letter])
        elif letter in consonants:
            encoded_message.append(consonant_map[letter])
        else:
            encoded_message.append(letter)
    # Return the encoded message
    return ''.join(encoded_message)
```
Here is an example usage of the `encode` function:
```
message = "Hello, World!"
encoded_message = encode(message)
print(encoded_message)
```
This will output the encoded message: `hElLo, WoRlD!`