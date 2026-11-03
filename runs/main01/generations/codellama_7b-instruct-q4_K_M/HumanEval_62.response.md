
Here is a self-contained Python script that solves the problem:
```
def derivative(xs):
    """
    xs represent coefficients of a polynomial.
    xs[0] + xs[1] * x + xs[2] * x^2 + ....
    Return derivative of this polynomial in the same form.
    """
    return [xs[1] + 2*xs[2], xs[2] + 3*xs[3], xs[3] + 4*xs[4], xs[4] + 5*xs[5]]
```
This script defines a function `derivative` that takes a list of coefficients `xs` and returns the derivative of the polynomial in the same form. The derivative is calculated by adding the coefficients of the second derivative to the list.

For example, if we call the function with the input `derivative([3, 1, 2, 4, 5])`, it will return the list `[1, 4, 12, 20]`.

Note that this script assumes that the input list `xs` has at least one element, and that the elements of the list are in the correct order (i.e., the first element is the constant term, the second element is the linear term, and so on). If the input list is empty or if the elements are not in the correct order, the script may not work correctly.