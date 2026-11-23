
Here is a self-contained Python script that solves the problem:
```
def same_chars(s0: str, s1: str):
    """
    Check if two words have the same characters.
    """
    return sorted(s0) == sorted(s1)
```
Explanation:

* The `sorted()` function is used to sort the characters of the two words.
* The `==` operator is used to check if the sorted characters of the two words are the same.

Test cases:
```
print(same_chars("apple", "pleap")) # True
print(same_chars("apple", "banana")) # False
print(same_chars("", "")) # True
```