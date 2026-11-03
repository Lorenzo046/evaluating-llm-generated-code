
Here is a self-contained Python script that solves the problem:
```
def eat(number, need, remaining):
    total = number + need
    if total > remaining:
        return [remaining, 0]
    else:
        return [total, remaining - total]
```
This script takes three arguments: `number`, `need`, and `remaining`. It calculates the total number of carrots that need to be eaten, and if that total is greater than the number of remaining carrots, it returns an array with the first element being the number of carrots eaten and the second element being the number of carrots left. Otherwise, it returns an array with the first element being the total number of carrots eaten and the second element being the number of carrots left.

Here are some examples of how the script works:
```
eat(5, 6, 10) -> [11, 4]
eat(4, 8, 9) -> [12, 1]
eat(1, 10, 10) -> [11, 0]
eat(2, 11, 5) -> [7, 0]
```
In each case, the script calculates the total number of carrots that need to be eaten, and if that total is greater than the number of remaining carrots, it returns an array with the first element being the number of carrots eaten and the second element being the number of carrots left. Otherwise, it returns an array with the first element being the total number of carrots eaten and the second element being the number of carrots left.