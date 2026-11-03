Here is a Python script that solves the problem:

```python
from typing import List

def parse_nested_parens(paren_string: str) -> List[int]:
    """ Input to this function is a string represented multiple groups for nested parentheses separated by spaces.
    For each of the group, output the deepest level of nesting of parentheses.
    E.g. (()()) has maximum two levels of nesting while ((())) has three.

    >>> parse_nested_parens('(()())  ((()))  ()  ((())()())')
    [2, 3, 1, 3]
    """
    groups = paren_string.split()
    results = []
    for group in groups:
        count = 0
        max_count = 0
        for char in group:
            if char == '(':
                count += 1
                if count > max_count:
                    max_count = count
            elif char == ')':
                count -= 1
        results.append(max_count)
    return results

# Test the function
print(parse_nested_parens('(()())  ((()))  ()  ((())()())'))
```

This script splits the input string into groups of parentheses separated by spaces. It then iterates over each group and counts the number of open parentheses. The maximum count is the deepest level of nesting. The results are appended to a list which is returned at the end.
