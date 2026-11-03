Here is a Python script that solves the problem:

```python
def words_in_sentence(sentence):
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True

    words = sentence.split()
    result = []

    for word in words:
        if is_prime(len(word)):
            result.append(word)

    return ' '.join(result)

# Test cases
print(words_in_sentence("This is a test"))  # Output: "is"
print(words_in_sentence("lets go for swimming"))  # Output: "go for"
```

This script first defines a helper function `is_prime(n)` that checks if a number `n` is prime. It then splits the input sentence into words and checks the length of each word. If the length is a prime number, it adds the word to the result list. Finally, it joins the words in the result list into a string with spaces in between and returns it.
