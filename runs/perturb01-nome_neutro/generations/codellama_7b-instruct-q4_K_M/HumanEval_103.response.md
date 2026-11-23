
Here is a self-contained Python script that solves the problem:
```
def func(n, m):
    if n > m:
        return -1
    else:
        sum = 0
        for i in range(n, m+1):
            sum += i
        average = sum / (m-n+1)
        return format(average, 'b')
```
Explanation:

* The function first checks if `n` is greater than `m`. If it is, it returns `-1`.
* Otherwise, it initializes a variable `sum` to 0 and starts a `for` loop that iterates from `n` to `m+1`.
* In each iteration, it adds the current value of `i` to `sum`.
* After the loop is finished, it calculates the average of the integers from `n` to `m` by dividing `sum` by the number of integers (`m-n+1`).
* Finally, it converts the average to binary using the `format` function and returns the result.

Note that this script assumes that `n` and `m` are both positive integers. If they can be negative or zero, you may need to modify the script accordingly.