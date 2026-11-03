Here is a Python script that solves the problem:

```python
def how_many_times(string: str, substring: str) -> int:
    count = start = 0
    while start < len(string):
        pos = string.find(substring, start)
        if pos != -1:
            start = pos + 1
            count += 1
        else:
            break
    return count

# Test cases
print(how_many_times('', 'a'))  # 0
print(how_many_times('aaa', 'a'))  # 3
print(how_many_times('aaaa', 'aa'))  # 3
```

This script defines a function `how_many_times` that takes a string and a substring as input and returns the number of times the substring appears in the string. The function uses a while loop to find the position of the substring in the string starting from the current position `start`. If the substring is found, the function increments the count and moves the start position to the next character. If the substring is not found, the loop breaks and the function returns the count.

The test cases at the end of the script demonstrate the function with various inputs.
