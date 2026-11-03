```
python
def find_max(words):
    # Initialize variables to keep track of the word with maximum unique characters
    max_unique_chars = 0
    max_word = ""
    
    # Iterate through each word in the list
    for word in words:
        # Use a set to find unique characters in the current word
        unique_chars = set(word)
        
        # Check if the current word has more unique characters than the previous maximum
        if len(unique_chars) > max_unique_chars:
            max_unique_chars = len(unique_chars)
            max_word = word
        # If the number of unique characters is the same, check lexicographical order
        elif len(unique_chars) == max_unique_chars and word < max_word:
            max_word = word
    
    return max_word

# Test cases
print(find_max(["name", "of", "string"]))  # Output: "string"
print(find_max(["name", "enam", "game"]))  # Output: "enam"
print(find_max(["aaaaaaa", "bb", "cc"]))  # Output: "aaaaaaa"
```