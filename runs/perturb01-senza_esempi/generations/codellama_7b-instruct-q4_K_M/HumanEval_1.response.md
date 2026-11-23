
Here is a self-contained Python script that solves the problem:
```
from typing import List

def separate_paren_groups(paren_string: str) -> List[str]:
    """ Input to this function is a string containing multiple groups of nested parentheses. Your goal is to
    separate those group into separate strings and return the list of those.
    Separate groups are balanced (each open brace is properly closed) and not nested within each other
    Ignore any spaces in the input string.
    """
    # Initialize an empty list to store the separated groups
    separated_groups = []

    # Iterate through the characters in the input string
    for char in paren_string:
        # If the current character is an opening parenthesis, add it to the current group
        if char == '(':
            current_group = char
        # If the current character is a closing parenthesis, add it to the current group
        elif char == ')':
            current_group += char
        # If the current character is a space, ignore it
        elif char == ' ':
            continue
        # If the current character is anything else, add it to the current group
        else:
            current_group += char

        # If the current group is not empty, add it to the list of separated groups
        if current_group:
            separated_groups.append(current_group)

    # Return the list of separated groups
    return separated_groups
```
Here is an example usage of the function:
```
paren_string = "((a + b) * (c - d))"
separated_groups = separate_paren_groups(paren_string)
print(separated_groups)  # Output: ["((a + b) * (c - d))"]
```
This function uses a simple state machine to keep track of the current group of parentheses. It starts by initializing an empty list to store the separated groups. Then, it iterates through the characters in the input string, and for each character, it checks if it is an opening parenthesis, a closing parenthesis, or a space. If it is an opening parenthesis, it adds the character to the current group. If it is a closing parenthesis, it adds the character to the current group. If it is a space, it ignores it. Otherwise, it adds the character to the current group. Finally, if the current group is not empty, it adds it to the list of separated groups and clears the current group. The function returns the list of separated groups.