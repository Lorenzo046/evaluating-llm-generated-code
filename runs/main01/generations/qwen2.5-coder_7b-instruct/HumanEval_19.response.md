```
python
from typing import List


def sort_numbers(numbers: str) -> str:
    """ Input is a space-delimited string of numberals from 'zero' to 'nine'.
    Valid choices are 'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight' and 'nine'.
    Return the string with numbers sorted from smallest to largest
    >>> sort_numbers('three one five')
    'one three five'
    """
    num_map = {
        'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4,
        'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9
    }
    sorted_numbers = sorted(numbers.split(), key=lambda x: num_map[x])
    return ' '.join(sorted_numbers)


# Check function to verify the correctness of the solution
def check():
    assert sort_numbers('three one five') == 'one three five'
    assert sort_numbers('nine eight seven') == 'seven eight nine'
    assert sort_numbers('zero four two') == 'zero two four'
    assert sort_numbers('six three nine one') == 'one three six nine'
    print("All tests passed!")


check()
```