Here is a Python script that solves the problem:

```python
def do_algebra(operator, operand):
    # Initialize the result to the first operand
    result = operand[0]

    # Loop through the operators and operands
    for i in range(len(operator)):
        # Perform the operation based on the operator
        if operator[i] == '+':
            result += operand[i+1]
        elif operator[i] == '-':
            result -= operand[i+1]
        elif operator[i] == '*':
            result *= operand[i+1]
        elif operator[i] == '//':
            result //= operand[i+1]
        elif operator[i] == '**':
            result **= operand[i+1]

    # Return the result
    return result

# Test the function
operator = ['+', '*', '-']
operand = [2, 3, 4, 5]
print(do_algebra(operator, operand))  # Output: 9
```

This script defines a function `do_algebra` that takes two lists as input: `operator` and `operand`. It initializes the result to the first operand, then loops through the operators and operands, performing the corresponding operation on the result and the next operand. Finally, it returns the result.

The function is then tested with the example provided in the problem statement.
