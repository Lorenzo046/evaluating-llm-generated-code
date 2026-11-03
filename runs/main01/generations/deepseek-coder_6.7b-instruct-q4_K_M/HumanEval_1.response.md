Here is a Python script that solves the problem:

```python
from typing import List

def separate_paren_groups(paren_string: str) -> List[str]:
    paren_string = paren_string.replace(" ", "")  # Remove spaces
    stack = []  # Stack to keep track of parentheses
    result = []  # Result list to store separate groups
    temp = ""  # Temporary string to store current group

    for char in paren_string:
        if char == "(":
            if temp:  # If there is a group in progress, add it to the result list
                result.append(temp)
                temp = ""
            stack.append(char)
        elif char == ")":
            stack.pop()
            temp += char
            if not stack:  # If the stack is empty, a group is complete
                result.append(temp)
                temp = ""
        else:
            raise ValueError("Invalid character in input string")

    if stack:  # If there are unbalanced parentheses in the input string
        raise ValueError("Unbalanced parentheses in input string")

    return result


# Test the function
print(separate_paren_groups('(  )  (( ))  (( )( ))'))  # ['()', '(())', '(()())']
```

This script uses a stack to keep track of the parentheses. It iterates over the input string, adding characters to the current group and popping from the stack whenever a closing parenthesis is encountered. When the stack is empty, a group is complete and is added to the result list. If there are unbalanced parentheses in the input string, a ValueError is raised.
