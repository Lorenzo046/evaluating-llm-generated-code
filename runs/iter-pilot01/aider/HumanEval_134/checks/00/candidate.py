def check_if_last_char_is_a_letter(txt):
    '''
    Create a function that returns True if the last character
    of a given string is an alphabetical character and is not
    a part of a word, and False otherwise.
    Note: "word" is a group of characters separated by space.

    Examples:
    check_if_last_char_is_a_letter("apple pie") ➞ False
    check_if_last_char_is_a_letter("apple pi e") ➞ True
    check_if_last_char_is_a_letter("apple pi e ") ➞ False
    check_if_last_char_is_a_letter("") ➞ False 
    '''
    # Strip any trailing whitespace
    txt = txt.rstrip()
    
    # Check if the string is empty after stripping
    if not txt:
        return False
    
    # Get the last character
    last_char = txt[-1]
    
    # Check if the last character is an alphabetical character
    if not last_char.isalpha():
        return False
    
    # Check if the last character is not part of a word
    if len(txt) == 1 or txt[-2] == ' ':
        return True
    
    return False
