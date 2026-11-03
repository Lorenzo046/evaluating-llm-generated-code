```
python
def check_dict_case(dictionary):
    if not dictionary:
        return False

    lower_case = upper_case = None

    for key in dictionary.keys():
        if not isinstance(key, str):
            return False

        if lower_case is None and upper_case is None:
            lower_case = key.islower()
            upper_case = key.isupper()
        elif (lower_case and not key.islower()) or (upper_case and not key.isupper()):
            return False

    return True

# Test cases
print(check_dict_case({"a":"apple", "b":"banana"}))  # True
print(check_dict_case({"a":"apple", "A":"banana", "B":"banana"}))  # False
print(check_dict_case({"a":"apple", 8:"banana", "a":"apple"}))  # False
print(check_dict_case({"Name":"John", "Age":"36", "City":"Houston"}))  # False
print(check_dict_case({"STATE":"NC", "ZIP":"12345" }))  # True
```