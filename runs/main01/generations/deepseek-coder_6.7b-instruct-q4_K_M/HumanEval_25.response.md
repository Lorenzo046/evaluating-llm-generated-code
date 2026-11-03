Here is a Python script that solves the problem:

```python
from typing import List

def factorize(n: int) -> List[int]:
    factors = []
    divisor = 2
    while divisor <= n:
        if n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        else:
            divisor += 1
    return factors

print(factorize(8))  # Output: [2, 2, 2]
print(factorize(25))  # Output: [5, 5]
print(factorize(70))  # Output: [2, 5, 7]
```

This script works by continuously dividing the input number by a divisor starting from 2. If the number is divisible, the divisor is appended to the list of factors and the number is updated to be the result of the division. If the number is not divisible, the divisor is incremented and the process is repeated. The script continues until the number is reduced to 1, at which point all prime factors have been found.
