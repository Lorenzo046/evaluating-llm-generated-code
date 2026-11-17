def derivative(xs: list):
    """ xs represent coefficients of a polynomial.
    xs[0] + xs[1] * x + xs[2] * x^2 + ....
     Return derivative of this polynomial in the same form.
    >>> derivative([3, 1, 2, 4, 5])
    [1, 4, 12, 20]
    >>> derivative([1, 2, 3])
    [2, 6]
    """
    if len(xs) <= 1:
        return []
    
    derivative_coeffs = []
    for power, coeff in enumerate(xs[1:], start=1):
        derivative_coeffs.append(power * coeff)
    
    return derivative_coeffs
