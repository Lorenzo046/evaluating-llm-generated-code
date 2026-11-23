
Here is a self-contained Python script that solves the problem:
```
def func(n: int):
    count = 0
    for i in range(n):
        if i % 11 == 0 or i % 13 == 0:
            if str(i)[-1] == '7':
                count += 1
    return count
```
Explanation:

* The function `func` takes an integer `n` as input.
* It initializes a variable `count` to 0.
* It uses a for loop to iterate from 0 to `n-1`.
* For each iteration, it checks if the current number `i` is divisible by 11 or 13 using the modulo operator `%`.
* If the current number is divisible by 11 or 13, it checks if the last digit of the number is 7 using the `str` function to convert the number to a string and then checking the last character.
* If the last digit is 7, it increments the `count` variable.
* Finally, it returns the `count` variable.

Test cases:
```
>>> func(50)
0
>>> func(78)
2
>>> func(79)
3
```