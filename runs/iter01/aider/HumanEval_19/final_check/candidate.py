from typing import List


def sort_numbers(numbers: str) -> str:
    """ Input is a space-delimited string of numberals from 'zero' to 'nine'.
    Valid choices are 'zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight' and 'nine'.
    Return the string with numbers sorted from smallest to largest
    >>> sort_numbers('three one five')
    'one three five'
    """
    numeral_to_number = {
        'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4,
        'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9
    }
    
    number_to_numeral = {number: numeral for numeral, number in numeral_to_number.items()}
    
    # Split the input string into a list of numerals
    numerals = numbers.split()
    
    # Convert numerals to numbers, sort them, and then convert back to numerals
    sorted_numbers = [number_to_numeral[numeral] for numeral in sorted(numerals, key=numeral_to_number.get)]
    
    # Join the sorted numerals back into a string
    return ' '.join(sorted_numbers)


# Example usage
if __name__ == '__main__':
    print(sort_numbers('three one five'))  # Output: 'one three five'
