Here is a Python script that solves the problem:

```python
def is_bored(S):
    """
    You'll be given a string of words, and your task is to count the number
    of boredoms. A boredom is a sentence that starts with the word 
    "I". Sentences are delimited by '.', '?' or '!'.
   
    For example:
    >>> is_bored("Hello world")
    0
    >>> is_bored("The sky is blue. The sun is shining. I love this weather")
    1
    """
    # Split the string into sentences
    sentences = [sentence.strip() for sentence in re.split("[.!?]", S) if sentence]
    
    # Count the number of sentences starting with "I"
    boredoms = sum(1 for sentence in sentences if sentence.startswith("I"))
    
    return boredoms
```

This script uses the `re` module to split the input string into sentences. It then counts the number of sentences that start with "I".

Please note that this script assumes that the input string `S` is correctly formatted. If the input string might not be correctly formatted, you should add error checking to handle such cases.
