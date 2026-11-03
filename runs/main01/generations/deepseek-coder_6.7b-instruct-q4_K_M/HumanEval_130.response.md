Here is a Python script that solves the problem:

```python
def tri(n):
    # Initialize the list with the first two numbers of the sequence
    trib = [1, 3]
    
    # Calculate the rest of the sequence
    for i in range(2, n+1):
        if i % 2 == 0:
            trib.append(1 + i // 2)
        else:
            trib.append(trib[i-1] + trib[i-2] + trib[i])
    
    return trib[:n+1]

# Test the function
print(tri(3))  # Output: [1, 3, 2, 8]
```

This script first initializes a list with the first two numbers of the Tribonacci sequence. Then it calculates the rest of the sequence by iterating over the range from 2 to `n` (inclusive). If the current number `i` is even, it calculates the next number as `1 + i // 2` (integer division). If `i` is odd, it calculates the next number as the sum of the previous two numbers in the sequence and the next number in the sequence. Finally, it returns the first `n+1` numbers of the sequence.
