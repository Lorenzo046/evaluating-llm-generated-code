```
python
def correct_bracketing(brackets: str) -> bool:
    balance = 0
    for bracket in brackets:
        if bracket == '(':
            balance += 1
        elif bracket == ')':
            balance -= 1
        if balance < 0:
            return False
    return balance == 0

# Test cases
print(correct_bracketing("("))    # Expected output: False
print(correct_bracketing("()"))   # Expected output: True
print(correct_bracketing("(()())")) # Expected output: True
print(correct_bracketing(")(()"))  # Expected output: False
```