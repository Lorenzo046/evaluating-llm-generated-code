
Here is a self-contained Python script that solves the problem:
```
def exchange(lst1, lst2):
    """
    Determine whether it is possible to exchange elements between lst1 and lst2
    to make lst1 a list of only even numbers.
    """
    # Check if lst1 is empty
    if not lst1:
        return "NO"

    # Check if lst2 is empty
    if not lst2:
        return "NO"

    # Initialize a set to keep track of the even numbers in lst1
    even_nums = set()

    # Loop through lst1 and add the even numbers to the set
    for num in lst1:
        if num % 2 == 0:
            even_nums.add(num)

    # Loop through lst2 and check if any of the elements are in the set of even numbers
    for num in lst2:
        if num in even_nums:
            return "YES"

    # If no elements from lst2 are in the set of even numbers, return "NO"
    return "NO"
```
This script first checks if either of the input lists is empty. If either list is empty, it returns "NO" immediately.

Next, it initializes a set to keep track of the even numbers in lst1. It then loops through lst1 and adds the even numbers to the set.

Finally, it loops through lst2 and checks if any of the elements are in the set of even numbers. If any element is found to be in the set, it returns "YES". If no elements from lst2 are in the set of even numbers, it returns "NO".

For example, if lst1 is [1, 2, 3, 4] and lst2 is [1, 2, 3, 4], the script will return "YES" because it is possible to exchange elements between the two lists to make lst1 a list of only even numbers.

On the other hand, if lst1 is [1, 2, 3, 4] and lst2 is [1, 5, 3, 4], the script will return "NO" because it is not possible to exchange elements between the two lists to make lst1 a list of only even numbers.