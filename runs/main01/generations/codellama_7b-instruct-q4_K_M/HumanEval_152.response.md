
Here is a self-contained Python script that solves the problem:
```
def compare(game, guess):
    return [abs(g - s) for g, s in zip(guess, game)]
```
This script uses list comprehension to iterate over the elements of the `guess` and `game` lists simultaneously, and calculates the absolute difference between each element. The resulting list is then returned.

Here is an example usage of the script:
```
game = [1, 2, 3, 4, 5, 1]
guess = [1, 2, 3, 4, 2, -2]
result = compare(game, guess)
print(result)  # [0, 0, 0, 0, 3, 3]
```
This script can be run in a Python interpreter or in a Python script file.