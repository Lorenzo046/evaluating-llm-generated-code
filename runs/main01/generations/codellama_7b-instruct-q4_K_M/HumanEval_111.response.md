
Here is a self-contained Python script that solves the problem:
```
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
    # Split the input string into a list of individual letters
    letters = test.split()
    # Create an empty dictionary to store the letter counts
    letter_counts = {}
    # Iterate over the list of letters and increment the count for each letter
    for letter in letters:
        if letter in letter_counts:
            letter_counts[letter] += 1
        else:
            letter_counts[letter] = 1
    # Find the letter with the highest count and return it
    highest_count = 0
    highest_letter = None
    for letter, count in letter_counts.items():
        if count > highest_count:
            highest_count = count
            highest_letter = letter
    return {highest_letter: highest_count}
```
This script uses the `split()` method to split the input string into a list of individual letters, and then iterates over the list using a `for` loop to increment the count for each letter. The `if` statement checks if the letter is already in the dictionary, and if so, increments its count. If the letter is not in the dictionary, it adds it with a count of 1. Finally, the script finds the letter with the highest count and returns it in a dictionary with the corresponding count.

Note that this script assumes that the input string is a space-separated list of lowercase letters. If the input string contains other characters, such as uppercase letters or punctuation, the script may not work correctly.