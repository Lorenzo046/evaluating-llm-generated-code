
Here is a self-contained Python script that solves the problem:
```
def sorted_list_sum(lst):
    """
    Accepts a list of strings as a parameter,
    deletes the strings that have odd lengths from it,
    and returns the resulted list with a sorted order,
    The list is always a list of strings and never an array of numbers,
    and it may contain duplicates.
    The order of the list should be ascending by length of each word, and you
    should return the list sorted by that rule.
    If two words have the same length, sort the list alphabetically.
    The function should return a list of strings in sorted order.
    You may assume that all words will have the same length.
    For example:
    assert list_sort(["aa", "a", "aaa"]) => ["aa"]
    assert list_sort(["ab", "a", "aaa", "cd"]) => ["ab", "cd"]
    """
    # Create a new list to store the sorted and filtered words
    sorted_list = []
    # Iterate over the input list and filter out the words with odd lengths
    for word in lst:
        if len(word) % 2 == 0:
            sorted_list.append(word)
    # Sort the filtered list by length and then alphabetically
    sorted_list.sort(key=lambda x: (len(x), x))
    return sorted_list
```
Here is an explanation of the script:

1. The function `sorted_list_sum` takes a list of strings as a parameter.
2. It creates a new list `sorted_list` to store the sorted and filtered words.
3. It iterates over the input list `lst` and filters out the words with odd lengths using the `if` statement.
4. It appends the filtered words to the `sorted_list`.
5. It sorts the `sorted_list` by length and then alphabetically using the `sort` method and the `key` parameter.
6. It returns the sorted list of strings.

Note that the `key` parameter in the `sort` method is a function that takes a word as an argument and returns a tuple of the length of the word and the word itself. This is used to sort the list by length and then alphabetically.