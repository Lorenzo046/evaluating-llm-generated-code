import operator

def evaluate_expression(expr: str) -> str:
    '''
    Evaluate a user-requested arithmetic expression and return the result. If the expression is invalid or any error occurs during the evaluation, return an empty string.

    Args:
        expr (str): The user-requested arithmetic expression to evaluate.

    Returns:
        str: The result of the arithmetic expression, or an empty string if the any error occurs.
    '''
    operators = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv,
    }

    try:
        # Split the expression into tokens
        tokens = expr.split()
        if len(tokens) != 3:
            return ""

        # Extract the operands and operator
        left = float(tokens[0])
        op = tokens[1]
        right = float(tokens[2])

        # Perform the operation
        if op in operators:
            result = operators[op](left, right)
            return str(result)
        else:
            return ""

    except (ValueError, ZeroDivisionError):
        return ""
