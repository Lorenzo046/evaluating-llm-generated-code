Here is a Python script that solves the problem:

```python
def get_max_triples(n):
    a = [i * i - i + 1 for i in range(1, n + 1)]
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if (a[i] + a[j] + a[k]) % 3 == 0:
                    count += 1
    return count
```

This script first generates the array `a` as per the given formula. Then it iterates over all possible triples of indices `i`, `j`, and `k`, and checks if the sum of the elements at these indices is a multiple of 3. If it is, it increments the count. Finally, it returns the count.
