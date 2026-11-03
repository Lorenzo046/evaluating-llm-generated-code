Here is a Python script that solves the problem:

```python
import re

def valid_date(date):
    """
    This function validates a given date string and
    returns True if the date is valid otherwise False.
    """
    # Check if the date string is not empty
    if not date:
        return False

    # Check if the date is in the correct format
    if not re.match(r'\d{2}-\d{2}-\d{4}', date):
        return False

    # Split the date into month, day, and year
    month, day, year = map(int, date.split('-'))

    # Check if the month is valid
    if month < 1 or month > 12:
        return False

    # Check if the day is valid for each month
    if month in [4, 6, 9, 11] and (day < 1 or day > 30):
        return False
    elif month == 2 and (day < 1 or day > 29):
        return False
    elif (day < 1 or day > 31):
        return False

    return True

# Test cases
print(valid_date('03-11-2000'))  # True
print(valid_date('15-01-2012'))  # False
print(valid_date('04-0-2040'))   # False
print(valid_date('06-04-2020'))  # True
print(valid_date('06/04/2020'))  # False
```

This script first checks if the date string is not empty and if it is in the correct format. Then it splits the date into month, day, and year and checks if the month is valid. After that, it checks if the day is valid for each month.

Please note that this script assumes that the year is always a 4-digit number and the day is always a 2-digit number. If this is not the case, you would need to adjust the regular expression and the day check accordingly.
