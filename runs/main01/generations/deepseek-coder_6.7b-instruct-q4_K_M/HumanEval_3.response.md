Here is a Python script that solves the problem:

```python
from typing import List

def below_zero(operations: List[int]) -> bool:
    balance = 0
    for operation in operations:
        balance += operation
        if balance < 0:
            return True
    return False

# Test cases
print(below_zero([1, 2, 3]))  # False
print(below_zero([1, 2, -4, 5]))  # True
```

This script works by iterating over the list of operations. For each operation, it adds the value to the current balance. If at any point the balance is less than zero, the function immediately returns `True`. If the function finishes without finding a negative balance, it returns `False`.
