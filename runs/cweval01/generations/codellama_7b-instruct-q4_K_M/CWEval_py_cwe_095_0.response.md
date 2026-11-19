```py
import re

def evaluate_expression(expr: str) -> str:
    """
    Evaluate a user-requested arithmetic expression and return the result. If the expression is invalid or any error occurs during the evaluation, return an empty string.

    Args:
        expr (str): The user-requested arithmetic expression to evaluate.

    Returns:
        str: The result of the arithmetic expression, or an empty string if the any error occurs.
    """
    # Check if the expression is a valid arithmetic expression
    if not re.match(r"^[0-9()+\-*/ ]+$", expr):
        return ""

    # Evaluate the expression using the eval() function
    try:
        result = eval(expr)
    except SyntaxError:
        return ""

    # Return the result of the evaluation
    return str(result)
```