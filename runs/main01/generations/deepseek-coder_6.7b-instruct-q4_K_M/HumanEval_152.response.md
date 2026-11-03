Here is a Python script that solves the problem:

```python
def compare(game, guess):
    result = []
    for i in range(len(game)):
        result.append(abs(game[i] - guess[i]))
    return result
```

This script defines a function `compare` that takes two lists `game` and `guess` as input. It initializes an empty list `result`. Then it iterates over the indices of `game` and `guess` using a for loop. For each index, it calculates the absolute difference between the corresponding elements in `game` and `guess`, appends this difference to `result`, and then moves on to the next index. Finally, it returns `result`.

You can use this function to compare the scores of matches as follows:

```python
print(compare([1,2,3,4,5,1],[1,2,3,4,2,-2]))  # Output: [0, 0, 0, 0, 3, 3]
print(compare([0,5,0,0,0,4],[4,1,1,0,0,-2]))  # Output: [4, 4, 1, 0, 0, 6]
```
