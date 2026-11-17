def sort_even(l: list):
    """This function takes a list l and returns a list l' such that
    l' is identical to l in the odd indicies, while its values at the even indicies are equal
    to the values of the even indicies of l, but sorted.
    >>> sort_even([1, 2, 3])
    [1, 2, 3]
    >>> sort_even([5, 6, 3, 4])
    [3, 6, 5, 4]
    """
    # Extract the even-indexed elements and sort them
    even_elements = sorted(l[::2])
    
    # Create a new list to store the result
    l_prime = l[:]
    
    # Replace the even-indexed elements in l_prime with the sorted elements
    even_index = 0
    for i in range(0, len(l), 2):
        l_prime[i] = even_elements[even_index]
        even_index += 1
    
    return l_prime
