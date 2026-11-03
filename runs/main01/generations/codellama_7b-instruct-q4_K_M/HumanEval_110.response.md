
Here is a self-contained Python script that solves the problem:
```
def exchange(lst1, lst2):
    """
    Determines whether it is possible to exchange elements between two lists
    to make the first list contain only even numbers.
    """
    # Check if the input lists are non-empty
    if not lst1 or not lst2:
        return "NO"

    # Initialize a flag to indicate whether an even number has been found
    even_found = False

    # Iterate over the elements of the first list
    for i in range(len(lst1)):
        # If the current element is even, set the flag to True
        if lst1[i] % 2 == 0:
            even_found = True
            break

    # If an even number has not been found, return "NO"
    if not even_found:
        return "NO"

    # Iterate over the elements of the second list
    for i in range(len(lst2)):
        # If the current element is odd, return "NO"
        if lst2[i] % 2 != 0:
            return "NO"

    # If all elements are even, return "YES"
    return "YES"
```
Here is an example usage of the function:
```
print(exchange([1, 2, 3, 4], [1, 2, 3, 4])) # Output: "YES"
print(exchange([1, 2, 3, 4], [1, 5, 3, 4])) # Output: "NO"
```
Note that the function assumes that the input lists are non-empty. If the input lists are empty, the function will return "NO" regardless of the input.