```
python
def histogram(test):
    """Given a string representing a space separated lowercase letters, return a dictionary
    of the letter with the most repetition and containing the corresponding count.
    If several letters have the same occurrence, return all of them.
    
    Example:
    histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}
    histogram('a b b a') == {'a': 2, 'b': 2}
    histogram('a b c a b') == {'a': 2, 'b': 2}
    histogram('b b b b a') == {'b': 4}
    histogram('') == {}

    """
    if not test:
        return {}
    
    # Split the input string into a list of letters
    letters = test.split()
    
    # Create a dictionary to count occurrences of each letter
    letter_count = {}
    for letter in letters:
        if letter in letter_count:
            letter_count[letter] += 1
        else:
            letter_count[letter] = 1
    
    # Find the maximum count
    max_count = max(letter_count.values(), default=0)
    
    # Filter the dictionary to include only letters with the maximum count
    result = {letter: count for letter, count in letter_count.items() if count == max_count}
    
    return result
```