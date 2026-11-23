
Here is a self-contained Python script that solves the problem you described:
```
def add(lst):
    """Given a non-empty list of integers lst. add the even elements that are at odd indices..
    """
    result = 0
    for i in range(len(lst)):
        if i % 2 == 0:
            result += lst[i]
    return result
```
Here is a markdown code block that demonstrates the script:
```
# Test the function
lst = [1, 2, 3, 4, 5, 6]
print(add(lst)) # Output: 9
```
Note that the script assumes that the input list is non-empty and consists only of integers. If the input list is empty or contains non-integer elements, the script will raise a `ValueError`.