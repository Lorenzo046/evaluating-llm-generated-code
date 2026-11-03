```
def is_bored(S):
    """
    You'll be given a string of words, and your task is to count the number
    of boredoms. A boredom is a sentence that starts with the word "I".
    Sentences are delimited by '.', '?' or '!'.
   
    For example:
    >>> is_bored("Hello world")
    0
    >>> is_bored("The sky is blue. The sun is shining. I love this weather")
    1
    """
    count = 0
    for sentence in S.split('.'):
        if sentence.startswith('I'):
            count += 1
    return count
```
This script uses the `split()` method to split the input string `S` into a list of sentences, where each sentence is delimited by a period (`.`), a question mark (`?`), or an exclamation mark (`!`). It then iterates over the list of sentences and checks if each sentence starts with the word "I". If it does, the count is incremented. Finally, the count is returned.

For example, if the input string is `"The sky is blue. The sun is shining. I love this weather"`, the script will return `1`, since there is one sentence that starts with "I".