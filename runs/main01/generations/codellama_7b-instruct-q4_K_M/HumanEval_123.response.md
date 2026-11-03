
Here is a self-contained Python script that solves the problem:
```
def get_odd_collatz(n):
    """
    Given a positive integer n, return a sorted list that has the odd numbers in collatz sequence.

    The Collatz conjecture is a conjecture in mathematics that concerns a sequence defined
    as follows: start with any positive integer n. Then each term is obtained from the 
    previous term as follows: if the previous term is even, the next term is one half of 
    the previous term. If the previous term is odd, the next term is 3 times the previous
    term plus 1. The conjecture is that no matter what value of n, the sequence will always reach 1.

    Note: 
        1. Collatz(1) is [1].
        2. returned list sorted in increasing order.

    For example:
    get_odd_collatz(5) returns [1, 5] # The collatz sequence for 5 is [5, 16, 8, 4, 2, 1], so the odd numbers are only 1, and 5.
    """

    # Initialize an empty list to store the odd numbers in the collatz sequence
    odd_numbers = []

    # Start with the given positive integer n
    current_number = n

    # Loop until the current number is 1
    while current_number != 1:
        # If the current number is even, divide it by 2
        if current_number % 2 == 0:
            current_number //= 2
        # If the current number is odd, multiply it by 3 and add 1
        else:
            current_number = 3 * current_number + 1

        # Add the current number to the list of odd numbers
        odd_numbers.append(current_number)

    # Return the list of odd numbers in sorted order
    return sorted(odd_numbers)
```
This script defines a function `get_odd_collatz` that takes a positive integer `n` as input and returns a sorted list of the odd numbers in the Collatz sequence starting from `n`. The function uses a while loop to iterate until the current number is 1, and it uses the Collatz conjecture to generate the next number in the sequence. The list of odd numbers is initialized as an empty list and is populated with each odd number in the sequence. Finally, the function returns the sorted list of odd numbers.