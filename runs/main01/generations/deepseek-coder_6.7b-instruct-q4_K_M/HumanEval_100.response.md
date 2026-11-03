Here is a Python script that solves the problem:

```python
def make_a_pile(n):
    pile = []
    for i in range(n):
        if n % 2 == 0:
            pile.append(n + 2*i)
        else:
            pile.append(n + 2*i)
    return pile

print(make_a_pile(3))  # Output: [3, 5, 7]
```

This script creates an empty list `pile` and then populates it with the number of stones at each level. The number of stones at each level is calculated by adding `n` to `2*i`, where `i` is the level number (0-indexed). If `n` is even, the number of stones is increased by an even number, and if `n` is odd, the number of stones is increased by an odd number. The function then returns the list of stones at each level.
