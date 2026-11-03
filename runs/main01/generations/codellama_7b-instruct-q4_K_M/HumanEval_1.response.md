
Here is a self-contained Python script that solves the problem:
```
from typing import List

def separate_paren_groups(paren_string: str) -> List[str]:
    """ Input to this function is a string containing multiple groups of nested parentheses. Your goal is to
    separate those group into separate strings and return the list of those.
    Separate groups are balanced (each open brace is properly closed) and not nested within each other
    Ignore any spaces in the input string.
    >>> separate_paren_groups('( ) (( )) (( )( ))')
    ['()', '(())', '(()())']
    """

    # Initialize an empty list to store the separated groups
    separated_groups = []

    # Iterate through the characters in the input string
    for char in paren_string:
        # If the current character is an opening parenthesis, add it to the current group
        if char == '(':
            current_group += char
        # If the current character is a closing parenthesis, add it to the current group and append the group to the list of separated groups
        elif char == ')':
            current_group += char
            separated_groups.append(current_group)
            current_group = ''
        # If the current character is a space, ignore it
        elif char == ' ':
            continue
        # If the current character is anything else, raise an error
        else:
            raise ValueError(f'Invalid character {char} in input string')

    # Return the list of separated groups
    return separated_groups
```
This script uses a simple state machine to keep track of the current group of parentheses being parsed. It starts by initializing an empty list to store the separated groups, and then iterates through the characters in the input string.

For each character, the script checks if it is an opening parenthesis, a closing parenthesis, or a space. If it is an opening parenthesis, it adds the character to the current group. If it is a closing parenthesis, it adds the character to the current group and appends the group to the list of separated groups. If it is a space, it ignores it. If it is anything else, it raises an error.

Finally, the script returns the list of separated groups.