```
python
def is_bored(S):
    """
    You'll be given a string of words, and your task is to count the number
    of boredoms. A boredom is a sentence that starts with the word "I".
    Sentences are delimited by '.', '?' or '!'.
    """
    import re
    # Split the string into sentences using regex to match '.', '?' or '!'
    sentences = re.split(r'[.?!]\s*', S)
    # Count sentences that start with 'I '
    boredom_count = sum(sentence.startswith('I ') for sentence in sentences)
    return boredom_count

# Example usage:
S = "I am feeling bored. Are you? I think so. What about you?"
print(is_bored(S))  # Output should be 2
```