def encode(message):
    """
    Write a function that takes a message, and encodes in such a 
    way that it swaps case of all letters, replaces all vowels in 
    the message with the letter that appears 2 places ahead of that 
    vowel in the english alphabet. 
    Assume only letters. 
    
    Examples:
    >>> encode('test')
    'TGST'
    >>> encode('This is a message')
    'tHKS KS C MGSSCGG'
    """
    # Define the mapping of vowels to their corresponding characters 2 places ahead
    vowel_map = {
        'a': 'c', 'e': 'g', 'i': 'k', 'o': 'q', 'u': 'w',
        'A': 'C', 'E': 'G', 'I': 'K', 'O': 'Q', 'U': 'W'
    }
    
    # Initialize an empty list to store the encoded characters
    encoded_chars = []
    
    # Iterate over each character in the message
    for char in message:
        if char in vowel_map:
            # Replace the vowel with the corresponding character
            encoded_chars.append(vowel_map[char])
        else:
            # Swap the case of the character
            encoded_chars.append(char.swapcase())
    
    # Join the list of encoded characters into a single string and return it
    return ''.join(encoded_chars)

# Example usage
if __name__ == '__main__':
    print(encode('test'))  # Output: 'TGST'
    print(encode('This is a message'))  # Output: 'tHKS KS C MGSSCGG'
