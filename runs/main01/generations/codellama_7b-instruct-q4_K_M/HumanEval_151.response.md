
Here is a self-contained Python script that solves the problem:
```
def double_the_difference(lst):
    """
    Given a list of numbers, return the sum of squares of the numbers
    in the list that are odd. Ignore numbers that are negative or not integers.
    
    double_the_difference([1, 3, 2, 0]) == 1 + 9 + 0 + 0 = 10
    double_the_difference([-1, -2, 0]) == 0
    double_the_difference([9, -2]) == 81
    double_the_difference([0]) == 0  
    
    If the input list is empty, return 0.
    """
    # Check if the input list is empty
    if not lst:
        return 0
    
    # Initialize the sum to 0
    sum = 0
    
    # Iterate over the list and calculate the squares of the odd numbers
    for num in lst:
        if num % 2 == 1 and num >= 0:
            sum += num ** 2
    
    # Return the sum
    return sum
```
Explanation:

* The function first checks if the input list is empty. If it is, it returns 0.
* Otherwise, it initializes the sum to 0.
* It then iterates over the list and calculates the squares of the odd numbers.
* If a number is odd and non-negative, it is added to the sum.
* Finally, the function returns the sum.

Note: The function uses the modulo operator (`%`) to check if a number is odd. If the result of the modulo operation is 1, the number is odd.