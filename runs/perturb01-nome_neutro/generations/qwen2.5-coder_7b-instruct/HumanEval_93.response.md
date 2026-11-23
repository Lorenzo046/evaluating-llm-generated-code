```
python
def func(message):
    """
    Write a function that takes a message, and encodes in such a 
    way that it swaps case of all letters, replaces all vowels in 
    the message with the letter that appears 2 places ahead of that 
    vowel in the english alphabet. 
    Assume only letters. 
    
    Examples:
    >>> func('test')
    'TGST'
    >>> func('This is a message')
    'tHKS KS C MGSSCGG'
    """
    # Define the mapping for vowel replacement
    vowel_map = {'a': 'c', 'e': 'g', 'i': 'k', 'o': 'q', 'u': 'w', 
                 'A': 'C', 'E': 'G', 'I': 'K', 'O': 'Q', 'U': 'W'}
    
    # Initialize the encoded message
    encoded_message = ''
    
    # Iterate through each character in the message
    for char in message:
        # Swap the case of the character
        swapped_char = char.swapcase()
        
        # Replace the vowel if it exists in the vowel_map
        if swapped_char in vowel_map:
            encoded_message += vowel_map[swapped_char]
        else:
            encoded_message += swapped_char
    
    return encoded_message

# Test cases
print(func('test'))  # Output: 'TGST'
print(func('This is a message'))  # Output: 'tHKS KS C MGSSCGG'
```