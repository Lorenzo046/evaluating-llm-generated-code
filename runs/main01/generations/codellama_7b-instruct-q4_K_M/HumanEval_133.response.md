
Here is a self-contained Python script that solves the problem:
```
def sum_squares(lst):
    """
    You are given a list of numbers.
    You need to return the sum of squared numbers in the given list,
    round each element in the list to the upper int(Ceiling) first.
    Examples:
    For lst = [1,2,3] the output should be 14
    For lst = [1,4,9] the output should be 98
    For lst = [1,3,5,7] the output should be 84
    For lst = [1.4,4.2,0] the output should be 29
    For lst = [-2.4,1,1] the output should be 6
    """
    # Round each element in the list to the upper int(Ceiling) first
    rounded_lst = [int(math.ceil(x)) for x in lst]
    # Calculate the sum of squared numbers in the rounded list
    sum_of_squares = sum([x**2 for x in rounded_lst])
    return sum_of_squares
```
This script uses the `math.ceil()` function to round each element in the list to the upper integer, and then calculates the sum of the squared numbers in the rounded list using a list comprehension.

You can test the script by calling the `sum_squares()` function with different lists as arguments, and it should produce the correct output for each case.

For example:
```
print(sum_squares([1, 2, 3])) # Output: 14
print(sum_squares([1, 4, 9])) # Output: 98
print(sum_squares([1, 3, 5, 7])) # Output: 84
print(sum_squares([1.4, 4.2, 0])) # Output: 29
print(sum_squares([-2.4, 1, 1])) # Output: 6
```