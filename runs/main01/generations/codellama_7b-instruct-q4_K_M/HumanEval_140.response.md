
Here is a self-contained Python script that solves the problem:
```
def fix_spaces(text):
    """
    Given a string text, replace all spaces in it with underscores, 
    and if a string has more than 2 consecutive spaces, 
    then replace all consecutive spaces with - 
    
    fix_spaces("Example") == "Example"
    fix_spaces("Example 1") == "Example_1"
    fix_spaces(" Example 2") == "_Example_2"
    fix_spaces(" Example   3") == "_Example-3"
    """
    return text.replace(" ", "_").replace("  ", "-")
```
This script uses the `replace()` method to replace all spaces in the input string with underscores, and then it uses the `replace()` method again to replace all consecutive spaces with a hyphen. The `replace()` method is called with the arguments `" "` (a single space) and `"  "` (two spaces) to replace all spaces with underscores and all consecutive spaces with hyphens.