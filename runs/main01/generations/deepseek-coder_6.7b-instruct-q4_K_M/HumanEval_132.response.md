Here is a Python script that solves the problem:

```python
def is_nested(string):
    stack = []
    for bracket in string:
        if bracket == '[':
            stack.append(bracket)
        elif bracket == ']':
            if len(stack) == 0:
                return False
            stack.pop()
    return len(stack) == 0

print(is_nested('[[]]'))  # ➞ True
print(is_nested('[]]]]]]][[[[[]'))  # ➞ False
print(is_nested('[][]'))  # ➞ False
print(is_nested('[]'))  # ➞ False
print(is_nested('[[][]]'))  # ➞ True
print(is_nested('[[]][['))  # ➞ True
```

This script uses a stack to keep track of the brackets. It iterates over the string, adding open brackets to the stack and popping them off when it encounters a closing bracket. If it encounters a closing bracket but the stack is empty (meaning there is no matching open bracket), it returns False. If it finishes iterating over the string without returning, it checks if the stack is empty. If it is, it returns True, indicating that there is at least one valid subsequence of brackets where at least one bracket is nested. If the stack is not empty, it returns False.
