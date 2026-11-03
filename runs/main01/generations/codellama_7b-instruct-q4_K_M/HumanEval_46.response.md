
Here is a self-contained Python script that solves the problem:
```
def fib4(n: int):
    """The Fib4 number sequence is a sequence similar to the Fibbonacci sequnece that's defined as follows:
    fib4(0) -> 0
    fib4(1) -> 0
    fib4(2) -> 2
    fib4(3) -> 0
    fib4(n) -> fib4(n-1) + fib4(n-2) + fib4(n-3) + fib4(n-4).
    Please write a function to efficiently compute the n-th element of the fib4 number sequence.  Do not use recursion.
    >>> fib4(5)
    4
    >>> fib4(6)
    8
    >>> fib4(7)
    14
    """

    # Initialize the sequence with the first four elements
    fib4_seq = [0, 0, 2, 0]

    # Compute the remaining elements of the sequence using the recurrence relation
    for i in range(4, n):
        fib4_seq.append(fib4_seq[i-1] + fib4_seq[i-2] + fib4_seq[i-3] + fib4_seq[i-4])

    # Return the n-th element of the sequence
    return fib4_seq[n-1]
```
This script defines a function `fib4` that takes an integer `n` as input and returns the `n-th` element of the Fib4 number sequence. The function uses a loop to compute the remaining elements of the sequence using the recurrence relation, and stores the result in a list `fib4_seq`. The list is initialized with the first four elements of the sequence, and the remaining elements are computed using the recurrence relation. The function returns the `n-th` element of the sequence.

Note that this script does not use recursion, as requested in the problem statement.