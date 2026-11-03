Here is a Python script that solves the problem:

```python
def match_parens(lst):
    # Initialize the count of open and close parentheses
    open_count = 0
    close_count = 0

    # Iterate over each string in the list
    for string in lst:
        # Iterate over each character in the string
        for char in string:
            # If the character is an open parenthesis, increment the count
            if char == '(':
                open_count += 1
            # If the character is a close parenthesis, increment the count
            elif char == ')':
                close_count += 1

    # If the number of open parentheses is greater than or equal to the number of close parentheses,
    # it is possible to make a good string
    if open_count >= close_count:
        return 'Yes'
    else:
        return 'No'

# Test the function
print(match_parens(['()(', ')']))  # Output: 'Yes'
print(match_parens([')', ')']))  # Output: 'No'
```

This script works by iterating over each string in the list and then iterating over each character in the string. If the character is an open parenthesis, it increments the count of open parentheses. If the character is a close parenthesis, it increments the count of close parentheses. Finally, it checks if the number of open parentheses is greater than or equal to the number of close parentheses. If it is, it returns 'Yes', indicating that it is possible to make a good string. Otherwise, it returns 'No'.
