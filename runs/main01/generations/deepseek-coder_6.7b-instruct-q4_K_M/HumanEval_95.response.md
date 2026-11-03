Here is a Python script that solves the problem:

```python
def check_dict_case(dict):
    if not dict:
        return False
    keys_lower = [k for k in dict.keys() if isinstance(k, str) and k.islower()]
    keys_upper = [k for k in dict.keys() if isinstance(k, str) and k.isupper()]
    return len(keys_lower) == len(dict) or len(keys_upper) == len(dict)

# Test cases
print(check_dict_case({"a":"apple", "b":"banana"}))  # should return True
print(check_dict_case({"a":"apple", "A":"banana", "B":"banana"}))  # should return False
print(check_dict_case({"a":"apple", 8:"banana", "a":"apple"}))  # should return False
print(check_dict_case({"Name":"John", "Age":"36", "City":"Houston"}))  # should return False
print(check_dict_case({"STATE":"NC", "ZIP":"12345"}))  # should return True
```

This script works by first checking if the dictionary is empty. If it is, the function returns False. Then it creates two lists, keys_lower and keys_upper, that contain all the keys in the dictionary that are strings in lower case and upper case respectively. It then checks if the length of either of these lists is equal to the length of the dictionary. If it is, that means all keys in the dictionary are either all lower case or all upper case, so the function returns True. Otherwise, it returns False.
