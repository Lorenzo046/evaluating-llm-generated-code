
Here is a self-contained Python script that solves the problem:
```
def words_in_sentence(sentence):
    """
    You are given a string representing a sentence,
    the sentence contains some words separated by a space,
    and you have to return a string that contains the words from the original sentence,
    whose lengths are prime numbers,
    the order of the words in the new string should be the same as the original one.

    Example 1:
        Input: sentence = "This is a test"
        Output: "is"

    Example 2:
        Input: sentence = "lets go for swimming"
        Output: "go for"

    Constraints:
        * 1 <= len(sentence) <= 100
        * sentence contains only letters
    """
    words = sentence.split()
    prime_words = []
    for word in words:
        if is_prime(len(word)):
            prime_words.append(word)
    return " ".join(prime_words)

def is_prime(n):
    if n == 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
```
This script defines a function `words_in_sentence` that takes a string `sentence` as input and returns a string that contains the words from the original sentence, whose lengths are prime numbers, in the same order as the original sentence.

The function first splits the input sentence into a list of words using the `split()` method. Then, it iterates over the list of words and checks if each word's length is prime using the `is_prime()` function. If the word's length is prime, it is added to a new list of prime words. Finally, the new list of prime words is joined into a single string using the `join()` method.

The `is_prime()` function is a simple implementation of the prime number test. It checks if a number is prime by iterating from 2 to the square root of the number and checking if the number is divisible by any of those numbers. If the number is not divisible by any of those numbers, it is prime.

Note that this script assumes that the input sentence contains only letters and does not contain any spaces or other special characters. If the input sentence can contain other characters, you may need to modify the script accordingly.