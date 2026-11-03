Here is a Python script that solves the problem:

```python
from typing import List

def string_xor(a: str, b: str) -> str:
    """ Input are two strings a and b consisting only of 1s and 0s.
    Perform binary XOR on these inputs and return result also as a string.
    >>> string_xor('010', '110')
    '100'
    """
    # Ensure both strings are of the same length by padding the shorter one with zeros
    max_len = max(len(a), len(b))
    a = a.zfill(max_len)
    b = b.zfill(max_len)

    # Perform XOR operation and join the result
    xor_result = [str(int(a[i]) ^ int(b[i])) for i in range(max_len)]

    return ''.join(xor_result)

# Test the function
print(string_xor('010', '110'))  # Output: '100'
```

This script first ensures that both input strings `a` and `b` are of the same length by padding the shorter one with zeros. It then performs the XOR operation on each pair of corresponding characters in `a` and `b`, and joins the result into a single string.
