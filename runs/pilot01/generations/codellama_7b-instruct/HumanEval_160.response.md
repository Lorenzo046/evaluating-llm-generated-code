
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
    if len(operator) == 0:
        raise ValueError("The operator list must have at least one operator")
    if len(operand) < 2:
        raise ValueError("The operand list must have at least two operands")

    # Evaluate the expression
    result = operand[0]
    for i in range(1, len(operand)):
        result = eval(operator[i - 1] + "(" + str(result) + ", " + str(operand[i]) + ")")
    return result
```
This script defines a function `do_algebra` that takes two lists as input: `operator` and `operand`. The `operator` list contains the basic algebra operations (e.g. `+`, `-`, `*`, `//`, `**`) that are used to build the expression, and the `operand` list contains the integers that are used as operands in the expression. The function returns the evaluation of the expression.

The function first checks if the input lists are valid by checking the length of the `operator` list and the `operand` list, and if the `operand` list contains only non-negative integers. If the input lists are not valid, the function raises a `ValueError`.

Once the input lists are valid, the function evaluates the expression by iterating over the elements of the `operand` list and applying the corresponding operation from the `operator` list to the previous result. The `eval` function is used to evaluate the expression.

For example, if the `operator` list is `['+', '*', '-']` and the `operand` list is `[2, 3, 4, 5]`, the function will return the result of