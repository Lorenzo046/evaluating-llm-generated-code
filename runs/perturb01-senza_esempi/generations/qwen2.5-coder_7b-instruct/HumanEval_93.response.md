```
python
def encode(message):
    """
    Write a function that takes a message, and encodes in such a 
    way that it swaps case of all letters, replaces all vowels in 
    the message with the letter that appears 2 places ahead of that 
    vowel in the english alphabet. 
    Assume only letters. 
    """
    # Define the vowels and their corresponding encoded vowels
    vowels = 'aeiou'
    encoded_vowels = 'cgikm'
    
    # Initialize an empty string to store the encoded message
    encoded_message = ''
    
    # Iterate over each character in the message
    for char in message:
        # Check if the character is a vowel
        if char.lower() in vowels:
            # Find the index of the vowel in the vowels string
            index = vowels.index(char.lower())
            # Append the corresponding encoded vowel to the encoded message
            # Swap case based on the original character
            if char.islower():
                encoded_message += encoded_vowels[index].upper()
            else:
                encoded_message += encoded_vowels[index].lower()
        else:
            # If the character is not a vowel, swap its case
            if char.islower():
                encoded_message += char.upper()
            else:
                encoded_message += char.lower()
    
    # Return the encoded message
    return encoded_message
```