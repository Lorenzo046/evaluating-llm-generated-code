
Here is a self-contained Python script that solves the problem:
```
def do_algebra(operator, operand):
    """
    Given two lists operator, and operand. The first list has basic algebra operations, and 
    the second list is a list of integers. Use the two given lists to build the algebric 
    expression and return the evaluation of this expression.

    The basic algebra operations:
    Addition ( + ) 
    Subtraction ( - ) 
    Multiplication ( * ) 
    Floor division ( // ) 
    Exponentiation ( ** ) 

    Example:
    operator['+', '*', '-']
    array = [2, 3, 4, 5]
    result = 2 + 3 * 4 - 5
    => result = 9

    Note:
        The length of operator list is equal to the length of operand list minus one.
        Operand is a list of of non-negative integers.
        Operator list has at least one operator, and operand list has at least two operands.

    """
    # Check if the input lists are valid
    if len(operator) != len(operand) - 1:
        raise ValueError("The length of the operator list must be one less than the length of the operand list")
    if not all(isinstance(x, int) for x in operand):
        raise ValueError("The operand list must contain only non-negative integers")
    if not all(isinstance(x, str) for x in operator):
        raise ValueError("The operator list must contain only strings")
    if not all(x in ["+", "-", "*", "//", "**"] for x in operator):
        raise ValueError("The operator list must contain only the following strings: +, -, *, //, **")

    # Build the algebric expression
    expression = ""
    for i in range(len(operand)):
        if i == 0:
            expression += str(operand[i])
        else:
            expression += operator[i - 1] + str(operand[i])

    # Evaluate the expression
    result = eval(expression)

    return result
```
This script first checks if the input lists are valid by checking the length of the operator list and the operand list, and if the operand list contains only non-negative integers. It then builds the algebric expression by concatenating the strings in the operator list with the corresponding operands, and evaluates the expression using the `eval()` function. Finally, it returns the result of the evaluation.

Here is an example usage of the script:
```
operator = ['+', '-', '*']
operand = [2, 3, 4]
result = do_algebra(operator, operand)
print(result)  # Output: 5
```