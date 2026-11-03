
Here is a self-contained Python script that solves the problem:
```
from typing import List

def parse_nested_parens(paren_string: str) -> List[int]:
    """ Input to this function is a string represented multiple groups for nested parentheses separated by spaces.
    For each of the group, output the deepest level of nesting of parentheses.
    E.g. (()()) has maximum two levels of nesting while ((())) has three.

    >>> parse_nested_parens('(()()) ((())) () ((())()())')
    [2, 3, 1, 3]
    """

    # Initialize a list to store the results
    results = []

    # Iterate over the groups of parentheses in the input string
    for group in paren_string.split(' '):
        # Initialize a counter to keep track of the current level of nesting
        level = 0

        # Iterate over the characters in the current group
        for char in group:
            # If the character is an opening parenthesis, increase the level of nesting
            if char == '(':
                level += 1
            # If the character is a closing parenthesis, decrease the level of nesting
            elif char == ')':
                level -= 1

        # Add the current level of nesting to the results list
        results.append(level)

    # Return the results list
    return results
```
This script uses a simple state machine to parse the input string and determine the deepest level of nesting for each group of parentheses. The state machine starts in the initial state, which is not in a nested parentheses group. When it encounters an opening parenthesis, it moves to the nested state, which is in a nested parentheses group. When it encounters a closing parenthesis, it moves back to the initial state. The level of nesting is increased or decreased accordingly. The script uses a list to store the results, which is returned at the end.