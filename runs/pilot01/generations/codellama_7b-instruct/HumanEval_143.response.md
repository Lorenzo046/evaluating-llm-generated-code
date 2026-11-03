
Here is a Python script that solves the problem:
```
def words_in_sentence(sentence):
    words = sentence.split()
    prime_words = []
    for word in words:
        if is_prime(len(word)):
            prime_words.append(word)
    return ' '.join(prime_words)

def is_prime(n):
    if n == 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
```
Explanation:

The `words_in_sentence` function takes a sentence as input and returns a string containing only the prime-length words from the original sentence.

The function first splits the sentence into a list of words using the `split` method. It then iterates over the list of words and checks if each word's length is prime using the `is_prime` function. If the word's length is prime, it is added to the `prime_words` list.

Finally, the function joins the `prime_words` list into a single string using the `join` method.

The `is_prime` function takes an integer `n` as input and returns `True` if `n` is prime and `False` otherwise. It does this by iterating over the numbers from 2 to the square root of `n` and checking if `n` is divisible by any of them. If it is not divisible by any of them, it must be prime.

For example, if `n = 10`, the function will iterate over the numbers from 2 to 10 and check if 10 is divisible by any of them. Since it is not divisible by any of them, it must be prime.

Here is an example usage of the `words_in_sentence` function:
```
sentence = "This is a test"
print(words_in_sentence(sentence)) # Output: "is"
```
This will print the string "is" containing only the prime-length words from the original sentence.