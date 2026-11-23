```
python
def odd_count(lst):
    """Given a list of strings, where each string consists of only digits, return a list.
    Each element i of the output should be "the number of odd elements in the
    string i of the input." where all the i's should be replaced by the number
    of odd digits in the i'th string of the input.
    """
    result = []
    for s in lst:
        odd_count = sum(1 for char in s if int(char) % 2 != 0)
        result.append(f"the number of odd elements in the {odd_count}st string of the input.")
    return result

# Example usage:
input_list = ["1234567", "3", "11111111"]
output = odd_count(input_list)
print(output)  # Output: ['the number of odd elements in the 4st string of the input.', 'the number of odd elements in the 1st string of the input.', 'the number of odd elements in the 8st string of the input.']
```