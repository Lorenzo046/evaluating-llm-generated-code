
Here is a self-contained Python script that solves the problem:
```
def how_many_times(string: str, substring: str) -> int:
    """ Find how many times a given substring can be found in the original string. Count overlaping cases.
    >>> how_many_times('', 'a')
    0
    >>> how_many_times('aaa', 'a')
    3
    >>> how_many_times('aaaa', 'aa')
    3
    """
    count = 0
    for i in range(len(string)):
        if string[i:i+len(substring)] == substring:
            count += 1
    return count
```
This script defines a function `how_many_times` that takes two string arguments: `string` and `substring`. The function returns an integer that represents the number of times the `substring` can be found in the `string`. The function uses a loop to iterate over the characters in the `string`, and checks if the substring is found at each position. If the substring is found, the function increments the `count` variable. The function returns the `count` variable at the end.

The script also includes some test cases to demonstrate the functionality of the function. The test cases are written using the `doctest` module, which allows you to write test cases in a natural language format.

To use this script, you can simply copy and paste it into a Python file, and then run it using the `python` command. For example:
```
python my_script.py
```
This will run the script and print the output of the `how_many_times` function for each of the test cases.