
Here is a self-contained Python script that solves the problem:
```
def check_dict_case(dict):
    """
    Given a dictionary, return True if all keys are strings in lower 
    case or all keys are strings in upper case, else return False.
    The function should return False is the given dictionary is empty.
    Examples:
    check_dict_case({"a":"apple", "b":"banana"}) should return True.
    check_dict_case({"a":"apple", "A":"banana", "B":"banana"}) should return False.
    check_dict_case({"a":"apple", 8:"banana", "a":"apple"}) should return False.
    check_dict_case({"Name":"John", "Age":"36", "City":"Houston"}) should return False.
    check_dict_case({"STATE":"NC", "ZIP":"12345" }) should return True.
    """
    if not dict:
        return False
    keys = dict.keys()
    if all(isinstance(key, str) and key.islower() for key in keys):
        return True
    elif all(isinstance(key, str) and key.isupper() for key in keys):
        return True
    else:
        return False
```
This script uses the `isinstance` function to check if the keys in the dictionary are strings, and then uses the `islower` and `isupper` methods to check if all the keys are in lower or upper case. If the dictionary is empty, the function returns `False`. Otherwise, it returns `True` if all the keys are in lower or upper case, and `False` otherwise.

Here is an example of how to use the script:
```
dict = {"a":"apple", "b":"banana"}
print(check_dict_case(dict)) # should print True

dict = {"a":"apple", "A":"banana", "B":"banana"}
print(check_dict_case(dict)) # should print False

dict = {"a":"apple", 8:"banana", "a":"apple"}
print(check_dict_case(dict)) # should print False

dict = {"Name":"John", "Age":"36", "City":"Houston"}
print(check_dict_case(dict)) # should print False

dict = {"STATE":"NC", "ZIP":"12345"}
print(check_dict_case(dict)) # should print True
```