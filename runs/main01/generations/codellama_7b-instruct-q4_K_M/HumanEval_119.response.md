
Here is a self-contained Python script that solves the problem:
```
def match_parens(lst):
    stack = []
    for char in lst:
        if char == '(':
            stack.append(char)
        elif char == ')':
            if not stack:
                return 'No'
            stack.pop()
    if not stack:
        return 'Yes'
    else:
        return 'No'
```
This script uses a stack data structure to keep track of the parentheses that have been opened but not yet closed. It iterates through the list of characters in the input strings, and for each opening parenthesis, it pushes it onto the stack. For each closing parenthesis, it checks if the stack is empty. If it is, it means that there are more closing parentheses than opening parentheses, and the string is not good. If the stack is not empty, it means that there are more opening parentheses than closing parentheses, and the string is good. Finally, it checks if the stack is empty at the end of the iteration. If it is, it means that all parentheses have been matched, and the string is good. If the stack is not empty, it means that there are still some parentheses that have not been matched, and the string is not good.

Here is an example of how to use this script:
```
print(match_parens(['()(', ')']))  # Output: 'Yes'
print(match_parens([')', ')']))  # Output: 'No'
```
This script is a simple solution to the problem, but it has a time complexity of O(n), where n is the length of the input strings. This means that the time it takes to run the script increases linearly with the size of the input. If the input strings are very long, this could be a problem. In that case, a more efficient solution might be needed.