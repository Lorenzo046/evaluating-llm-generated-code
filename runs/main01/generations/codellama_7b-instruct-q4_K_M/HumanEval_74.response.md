
Here is a self-contained Python script that solves the problem:
```
def total_match(lst1, lst2):
    """
    Return the list that has the total number of chars in the all strings of the list less than the other list.
    If the two lists have the same number of chars, return the first list.
    """
    total_chars_lst1 = sum(len(s) for s in lst1)
    total_chars_lst2 = sum(len(s) for s in lst2)
    if total_chars_lst1 < total_chars_lst2:
        return lst1
    elif total_chars_lst1 > total_chars_lst2:
        return lst2
    else:
        return lst1
```
Here is an explanation of how the script works:

1. The first line defines a function called `total_match` that takes two lists of strings as input.
2. The second line defines a variable called `total_chars_lst1` that is the sum of the lengths of all the strings in `lst1`.
3. The third line defines a variable called `total_chars_lst2` that is the sum of the lengths of all the strings in `lst2`.
4. The fourth line checks if `total_chars_lst1` is less than `total_chars_lst2`. If it is, the function returns `lst1`.
5. The fifth line checks if `total_chars_lst1` is greater than `total_chars_lst2`. If it is, the function returns `lst2`.
6. The sixth line checks if `total_chars_lst1` is equal to `total_chars_lst2`. If it is, the function returns `lst1`.

The function works by comparing the total number of characters in the two lists and returning the list with the fewer total number of characters. If the two lists have the same number of characters, the function returns the first list.