```
python
def simplify(x, n):
    """Your task is to implement a function that will simplify the expression
    x * n. The function returns True if x * n evaluates to a whole number and False
    otherwise. Both x and n, are string representation of a fraction, and have the following format,
    <numerator>/<denominator> where both numerator and denominator are positive whole numbers.

    You can assume that x, and n are valid fractions, and do not have zero as denominator.
    """
    # Split the fractions into numerator and denominator
    x_num, x_den = map(int, x.split('/'))
    n_num, n_den = map(int, n.split('/'))
    
    # Calculate the product of the fractions
    product_num = x_num * n_num
    product_den = x_den * n_den
    
    # Simplify the fraction by dividing both numerator and denominator by their greatest common divisor
    gcd = math.gcd(product_num, product_den)
    product_num //= gcd
    product_den //= gcd
    
    # Check if the simplified fraction is a whole number
    return product_den == 1
```