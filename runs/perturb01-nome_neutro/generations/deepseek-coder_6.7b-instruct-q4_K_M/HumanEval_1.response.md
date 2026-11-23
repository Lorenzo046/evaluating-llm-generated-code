Here is a Python script that solves the problem:

```python
from typing import List

def func(paren_string: str) -> List[str]:
    paren_string = paren_string.replace(" ", "")  # Remove spaces
    result = []
    stack = []
    start = 0
    for i, char in enumerate(paren_string):
        if char == '(':
            stack.append(i)
        elif char == ')':
            if not stack:
                raise ValueError("Invalid parentheses string")
            start = stack.pop()
            if not stack:
                result.append(paren_string[start:i+1])
    if stack:
        raise ValueError("Invalid parentheses string")
    return result

print(func('(  )  (( ))  (( )( ))'))  # ['()', '(())', '(()())']
```

This script uses a stack to keep track of the open parentheses. When it encounters a closed parenthesis, it pops the last open parenthesis from the stack and uses it to slice the string. This slice is added to the result list. If the stack is not empty at the end of the string, it means there are unbalanced parentheses, so a ValueError is raised.
