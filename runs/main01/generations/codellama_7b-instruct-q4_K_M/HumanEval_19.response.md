
Here is a self-contained Python script that solves the problem:
```
from typing import List

def sort_numbers(numbers: str) -> str:
    """ Input is a space-delimited string of numberals from 'zero' to 'nine'.
    Valid choices are 'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight' and 'nine'.
    Return the string with numbers sorted from smallest to largest
    >>> sort_numbers('three one five')
    'one three five'
    """
    number_list = numbers.split()
    number_list.sort(key=int)
    return ' '.join(number_list)
```
Explanation:

* The `from typing import List` statement imports the `List` type from the `typing` module.
* The `def sort_numbers(numbers: str) -> str` function definition specifies that the function takes a string `numbers` as input and returns a string.
* The function first splits the input string into a list of number strings using the `split()` method.
* The list of number strings is then sorted using the `sort()` method, with the `key` parameter set to `int` to sort the numbers based on their numerical value.
* Finally, the sorted list of number strings is joined back into a single string using the `join()` method and returned as the output of the function.

Note that this script assumes that the input string contains only valid number strings from 'zero' to 'nine'. If the input string contains other characters, the script will raise a `ValueError`.