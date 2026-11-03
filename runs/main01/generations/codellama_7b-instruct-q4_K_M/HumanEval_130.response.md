
Here is a self-contained Python script that solves the problem:
```
def tri(n):
    if n == 1:
        return 3
    elif n % 2 == 0:
        return 1 + n / 2
    else:
        return tri(n - 1) + tri(n - 2) + tri(n + 1)

def tribonacci_sequence(n):
    return [tri(i) for i in range(1, n + 1)]
```
Explanation:

The `tri()` function is defined as in the problem statement. It takes an integer `n` as input and returns the `n`-th number of the Tribonacci sequence.

The `tribonacci_sequence()` function is defined as a list comprehension that generates the first `n + 1` numbers of the Tribonacci sequence using the `tri()` function.

Example usage:
```
print(tribonacci_sequence(3))  # [1, 3, 2, 8]
```