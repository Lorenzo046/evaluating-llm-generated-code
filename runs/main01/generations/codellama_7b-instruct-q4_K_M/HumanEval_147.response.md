
Here is a self-contained Python script that solves the problem:
```
def get_max_triples(n):
    a = [i * i - i + 1 for i in range(1, n + 1)]
    count = 0
    for i in range(n - 2):
        for j in range(i + 1, n - 1):
            for k in range(j + 1, n):
                if a[i] + a[j] + a[k] % 3 == 0:
                    count += 1
    return count
```
This script first creates an array `a` of length `n` using a list comprehension, where each element is the value of `i * i - i + 1` for `i` in the range `1` to `n`.

Then, it iterates over the elements of `a` in a nested loop, checking if the sum of three elements is a multiple of 3. If it is, the count is incremented.

Finally, the function returns the count.

Note that this script assumes that `n` is a positive integer. If `n` can be zero or negative, you may need to modify the script accordingly.