
Here is a self-contained Python script that solves the problem:
```
import re

def valid_date(date):
    """
    Validates a given date string and returns True if the date is valid,
    otherwise False.
    """
    # Check if the date string is not empty
    if not date:
        return False

    # Check if the date string is in the correct format
    if not re.match(r'^\d{2}-\d{2}-\d{4}$', date):
        return False

    # Extract the month, day, and year from the date string
    month, day, year = date.split('-')

    # Check if the month is valid
    if not (1 <= int(month) <= 12):
        return False

    # Check if the day is valid for the given month
    if int(month) in [1, 3, 5, 7, 8, 10, 12]:
        if not (1 <= int(day) <= 31):
            return False
    elif int(month) in [4, 6, 9, 11]:
        if not (1 <= int(day) <= 30):
            return False
    elif int(month) == 2:
        if not (1 <= int(day) <= 29):
            return False

    # Check if the year is valid
    if not (1900 <= int(year) <= 2100):
        return False

    return True

# Test the function with some examples
print(valid_date('03-11-2000'))  # True
print(valid_date('15-01-2012'))  # False
print(valid_date('04-0-2040'))  # False
print(valid_date('06-04-2020'))  # True
print(valid_date('06/04/2020'))  # False
```
The script uses the `re` module to check if the date string is in the correct format, and then extracts the month, day, and year from the date string using the `split()` method. It then checks if the month, day, and year are valid using various conditions. Finally, it returns `True` if the date is valid, and `False` otherwise.