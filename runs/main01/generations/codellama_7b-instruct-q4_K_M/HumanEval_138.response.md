
Here is a self-contained Python script that solves the problem:
```
def is_equal_to_sum_even(n):
    """Evaluate whether the given number n can be written as the sum of exactly 4 positive even numbers"""
    # Check if n is a positive even number
    if n % 2 != 0 or n < 0:
        return False
    # Check if n can be written as the sum of 4 positive even numbers
    for i in range(1, n+1):
        if i % 2 != 0:
            continue
        for j in range(1, n+1):
            if j % 2 != 0:
                continue
            for k in range(1, n+1):
                if k % 2 != 0:
                    continue
                for l in range(1, n+1):
                    if l % 2 != 0:
                        continue
                    if i + j + k + l == n:
                        return True
    return False
```
This script uses a nested loop to iterate over all possible combinations of 4 positive even numbers that can be added up to the given number `n`. The loop checks if each combination is valid by checking if the sum of the 4 numbers is equal to `n`. If a valid combination is found, the function returns `True`. If no valid combination is found, the function returns `False`.

Here is an example usage of the script:
```
print(is_equal_to_sum_even(4))  # Output: False
print(is_equal_to_sum_even(6))  # Output: False
print(is_equal_to_sum_even(8))  # Output: True
```
This script is a self-contained solution to the problem, as it does not rely on any external libraries or functions.