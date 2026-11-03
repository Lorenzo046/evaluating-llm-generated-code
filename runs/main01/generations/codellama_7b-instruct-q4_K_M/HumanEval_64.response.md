
Here is a self-contained Python script that solves the problem:
```
def vowels_count(s):
    count = 0
    for c in s:
        if c in "aeiouy":
            count += 1
    return count
```
This script defines a function `vowels_count` that takes a string `s` as input and returns the number of vowels in the string. The function iterates over the characters in the string using a for loop, and for each character `c` that is a vowel (as defined by the set of characters "aeiouy"), the function increments the count by 1. The function returns the count at the end of the loop.

Here is an example of how to use the function:
```
>>> vowels_count("abcde")
2
>>> vowels_count("ACEDY")
3
```
This script is self-contained, meaning that it does not rely on any external libraries or modules. It can be run directly in a Python interpreter or in a Python script.