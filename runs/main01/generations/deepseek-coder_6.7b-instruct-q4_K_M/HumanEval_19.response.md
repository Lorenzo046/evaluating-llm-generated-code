Here is a Python script that solves the problem:

```python
from typing import List

# Define a dictionary to map the words to their corresponding numbers
num_dict = {
    'zero': 0,
    'one': 1,
    'two': 2,
    'three': 3,
    'four': 4,
    'five': 5,
    'six': 6,
    'seven': 7,
    'eight': 8,
    'nine': 9
}

def sort_numbers(numbers: str) -> str:
    """ Input is a space-delimited string of numberals from 'zero' to 'nine'.
    Valid choices are  'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight' and 'nine'.
    Return the string with numbers sorted from smallest to largest
    >>> sort_numbers('three one five')
    'one three five'
    """
    # Split the input string into a list of words
    words = numbers.split()
    
    # Convert the words to numbers using the num_dict and sort them
    sorted_nums = sorted([num_dict[word] for word in words])
    
    # Convert the sorted numbers back to words using the num_dict
    sorted_words = [list(num_dict.keys())[list(num_dict.values()).index(num)] for num in sorted_nums]
    
    # Join the sorted words into a string and return it
    return ' '.join(sorted_words)

# Test the function
print(sort_numbers('three one five'))  # Output: 'one three five'
```

This script first maps the input string of words to a list of numbers using a dictionary. It then sorts the numbers and converts them back to words using the same dictionary. The sorted words are then joined into a string and returned.
