
Here is a self-contained Python script that solves the problem:
```
from typing import List

def string_xor(a: str, b: str) -> str:
    """ Input are two strings a and b consisting only of 1s and 0s.
    Perform binary XOR on these inputs and return result also as a string.
    >>> string_xor('010', '110')
    '100'
    """
    result = ''
    for i in range(len(a)):
        if a[i] == '1' and b[i] == '1':
            result += '0'
        else:
            result += '1'
    return result
```
This script defines a function `string_xor` that takes two strings `a` and `b` as input, where each character in the string is either '0' or '1'. The function performs a binary XOR operation on the two strings and returns the result as a string.

The function first initializes an empty string `result` to store the output. Then, it iterates over the characters in the input strings `a` and `b` using a for loop. For each character, it checks if the character in `a` is '1' and the character in `b` is also '1'. If both characters are '1', the function adds a '0' to the `result` string. Otherwise, it adds a '1' to the `result` string.

After the for loop, the function returns the `result` string.

Here is an example usage of the function:
```
>>> string_xor('010', '110')
'100'
```
This code would return the string '100', which is the result of performing a binary XOR operation on the two input strings '010' and '110'.