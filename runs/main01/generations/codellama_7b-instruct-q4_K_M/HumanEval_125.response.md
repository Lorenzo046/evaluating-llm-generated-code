
Here is a self-contained Python script that solves the problem:
```
def split_words(txt):
    if txt.find(',') != -1:
        return txt.split(',')
    elif txt.find(' ') != -1:
        return txt.split()
    else:
        count = 0
        for c in txt:
            if ord(c) % 2 == 0:
                count += 1
        return count
```
Explanation:

* The function first checks if the input string contains a comma `,`. If it does, it splits the string on commas using the `split()` method.
* If the input string does not contain a comma, it checks if it contains a space ` `. If it does, it splits the string on spaces using the `split()` method.
* If the input string does not contain either commas or spaces, it counts the number of lower-case letters with odd order in the alphabet. This is done by iterating over the characters in the string and incrementing a counter for each lower-case letter with odd order.

The function returns the list of words or the count of lower-case letters with odd order, depending on the input.