Here is a Python script that solves the problem:

```python
def histogram(test):
    # Split the string into a list of words
    words = test.split()

    # Create an empty dictionary to store the counts
    counts = {}

    # Iterate over the words
    for word in words:
        # If the word is already in the dictionary, increment its count
        if word in counts:
            counts[word] += 1
        # Otherwise, add it to the dictionary with a count of 1
        else:
            counts[word] = 1

    # Find the maximum count
    max_count = max(counts.values(), default=0)

    # Create a new dictionary to store the results
    result = {}

    # Iterate over the counts
    for word, count in counts.items():
        # If the count is the maximum count, add it to the results
        if count == max_count:
            result[word] = count

    return result

# Test the function
print(histogram('a b c'))  # {'a': 1, 'b': 1, 'c': 1}
print(histogram('a b b a'))  # {'a': 2, 'b': 2}
print(histogram('a b c a b'))  # {'a': 2, 'b': 2}
print(histogram('b b b b a'))  # {'b': 4}
print(histogram(''))  # {}
```

This script first splits the input string into a list of words. It then counts the occurrences of each word and stores these counts in a dictionary. It finds the maximum count and then creates a new dictionary that only includes the words that have this maximum count.
