
Here is a self-contained Python script that solves the problem:
```
def digitSum(s):
    """
    Task
    Write a function that takes a string as input and returns the sum of the upper characters only'
    ASCII codes.

    Examples:
        digitSum("") => 0
        digitSum("abAB") => 131
        digitSum("abcCd") => 67
        digitSum("helloE") => 69
        digitSum("woArBld") => 131
        digitSum("aAaaaXa") => 153
    """
    sum = 0
    for c in s:
        if c.isupper():
            sum += ord(c)
    return sum
```
This script defines a function `digitSum` that takes a string as input and returns the sum of the ASCII codes of the uppercase characters in the string. The function uses a for loop to iterate over the characters in the string, and an if statement to check if each character is uppercase. If the character is uppercase, the ASCII code is added to the sum. The function returns the sum at the end.

The `ord` function is used to get the ASCII code of each character. The `isupper` method is used to check if a character is uppercase.

The script includes test cases to demonstrate the correctness of the function.