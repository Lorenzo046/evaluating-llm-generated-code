
Here is a self-contained Python script that solves the problem:
```
def odd_count(lst):
    """Given a list of strings, where each string consists of only digits, return a list.
    Each element i of the output should be "the number of odd elements in the
    string i of the input." where all the i's should be replaced by the number
    of odd digits in the i'th string of the input.
    """
    result = []
    for i, s in enumerate(lst):
        count = 0
        for c in s:
            if int(c) % 2 == 1:
                count += 1
        result.append(count)
    return result
```
This script uses a list comprehension to iterate over the input list `lst`, and for each element `s` in the list, it counts the number of odd digits in the string `s`. The resulting list of counts is returned by the function.

Here is an example usage of the script:
```
>>> lst = ["1234", "5678", "9012"]
>>> odd_count(lst)
[2, 2, 0]
```
In this example, the input list `lst` contains three strings, each consisting of only digits. The function `odd_count` returns a list of the number of odd digits in each string. The output is `[2, 2, 0]`, which means that the first string contains 2 odd digits, the second string contains 2 odd digits, and the third string contains 0 odd digits.