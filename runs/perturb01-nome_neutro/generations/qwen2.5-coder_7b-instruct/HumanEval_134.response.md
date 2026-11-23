```
python
def func(txt):
    # Check if the string is empty or ends with a space
    if not txt or txt.endswith(' '):
        return False
    
    # Split the string into words
    words = txt.split()
    
    # Get the last word
    last_word = words[-1]
    
    # Check if the last character is an alphabetical character and not part of a word
    if last_word.isalpha() and len(last_word) == 1:
        return True
    
    return False
```