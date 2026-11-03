
Here is a self-contained Python script that solves the problem:
```
def rounded_avg(n, m):
    if n > m:
        return -1
    sum = 0
    for i in range(n, m+1):
        sum += i
    avg = sum / (m-n+1)
    return format(round(avg), 'b')
```
Explanation:

* The function first checks if `n` is greater than `m`. If it is, it returns `-1` immediately.
* Otherwise, it initializes a variable `sum` to 0 and starts a `for` loop that iterates from `n` to `m+1`.
* In each iteration, it adds the current value of `i` to `sum`.
* After the loop, it computes the average of the numbers from `n` to `m` by dividing `sum` by the number of iterations (`m-n+1`).
* Finally, it rounds the average to the nearest integer using the `round()` function and converts it to binary using the `format()` function with the `'b'` format specifier.

Note that this script assumes that `n` and `m` are both positive integers. If they can be negative or zero, you may need to modify the script accordingly.