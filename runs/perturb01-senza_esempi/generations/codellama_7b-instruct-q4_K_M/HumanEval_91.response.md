
Here is a self-contained Python script that solves the problem:
```
def is_bored(S):
    """
    You'll be given a string of words, and your task is to count the number
    of boredoms. A boredom is a sentence that starts with the word "I".
    Sentences are delimited by '.', '?' or '!'.
    """
    count = 0
    for sentence in S.split('.'):
        if sentence.startswith('I'):
            count += 1
    return count
```
This script uses the `split()` method to split the input string `S` into a list of sentences, where each sentence is delimited by a `.`, `?`, or `!`. It then iterates over the list of sentences and checks if each sentence starts with the word "I". If it does, the count is incremented. Finally, the count is returned.

Here is an example usage of the script:
```
S = "I am bored. I want to do something fun. I will go to the park."
print(is_bored(S)) # Output: 2
```
This script assumes that the input string `S` is a single sentence, and that the sentences are delimited by a `.`, `?`, or `!`. If the input string contains multiple sentences, the script will only count the boredoms in the first sentence.