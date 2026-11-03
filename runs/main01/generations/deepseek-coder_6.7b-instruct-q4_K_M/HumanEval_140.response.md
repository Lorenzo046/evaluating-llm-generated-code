Here is a Python script that solves the problem:

```python
import re

def fix_spaces(text):
    # Replace all spaces with underscores
    text = text.replace(' ', '_')
    
    # Replace all consecutive underscores with -
    text = re.sub(r'_{2,}', '-', text)
    
    # Remove leading and trailing underscores
    text = text.strip('_')
    
    return text

# Test cases
print(fix_spaces("Example"))  # "Example"
print(fix_spaces("Example 1"))  # "Example_1"
print(fix_spaces(" Example 2"))  # "_Example_2"
print(fix_spaces(" Example  3"))  # "_Example-3"
```

This script uses the `re` module to replace all consecutive underscores with a single dash. The `{2,}` in the regular expression means "match two or more of the preceding character". The `strip` method is used to remove any leading or trailing underscores.
