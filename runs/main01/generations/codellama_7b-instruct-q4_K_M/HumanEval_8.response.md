
Here is a self-contained Python script that solves the problem:
```
from typing import List, Tuple

def sum_product(numbers: List[int]) -> Tuple[int, int]:
    """ For a given list of integers, return a tuple consisting of a sum and a product of all the integers in a list.
    Empty sum should be equal to 0 and empty product should be equal to 1.
    """
    sum = 0
    product = 1
    for num in numbers:
        sum += num
        product *= num
    return (sum, product)
```
This script defines a function `sum_product` that takes a list of integers as input and returns a tuple consisting of the sum and product of all the integers in the list. If the list is empty, the sum should be equal to 0 and the product should be equal to 1.

The function uses a loop to iterate over the list of integers and calculates the sum and product of all the integers. The loop starts with an initial value of 0 for the sum and 1 for the product, and then updates these values for each iteration by adding the current integer to the sum and multiplying it by the current product.

The function returns a tuple consisting of the sum and product, which can be used to access the sum and product values separately.

Here is an example of how to use the function:
```
>>> sum_product([])
(0, 1)
>>> sum_product([1, 2, 3, 4])
(10, 24)
```
This script is self-contained and does not rely on any external libraries or modules. It can be run directly in a Python interpreter or in a Python script.