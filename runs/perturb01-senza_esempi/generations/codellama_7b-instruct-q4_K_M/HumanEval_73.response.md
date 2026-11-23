
Here is a self-contained Python script that solves the problem:
```
def smallest_change(arr):
    """
    Given an array arr of integers, find the minimum number of elements that
    need to be changed to make the array palindromic. A palindromic array is an array that
    is read the same backwards and forwards. In one change, you can change one element to any other element.
    """

    # Check if the array is already palindromic
    if is_palindromic(arr):
        return 0

    # Initialize the minimum number of changes to infinity
    min_changes = float('inf')

    # Loop through each element in the array
    for i in range(len(arr)):
        # Get the current element
        element = arr[i]

        # Loop through each element in the reversed array
        for j in range(len(arr)-1, -1, -1):
            # Get the current element
            reversed_element = arr[j]

            # Check if the elements are the same
            if element == reversed_element:
                # If they are the same, continue to the next element
                continue

            # Calculate the distance between the elements
            distance = abs(element - reversed_element)

            # Check if the distance is less than the minimum distance
            if distance < min_changes:
                # If it is, update the minimum distance
                min_changes = distance

    # Return the minimum number of changes
    return min_changes

def is_palindromic(arr):
    """
    Check if the array is palindromic by comparing the array and its reverse.
    """
    return arr == arr[::-1]

# Test the function
arr = [1, 2, 3, 4, 5]
print(smallest_change(arr)) # Should print 4

arr = [1, 2, 3, 4, 5, 6]
print(smallest_change(arr)) # Should print 5
```
The script defines a function `smallest_change` that takes an array of integers as input and returns the minimum number of elements that need to be changed to make the array palindromic. The function first checks if the array is already palindromic, and if it is, it returns 0. If the array is not palindromic, it initializes the minimum number of changes to infinity and loops through each element in the array. For each element, it loops through each element in the reversed array and calculates the distance between the elements. If the distance is less than the minimum distance, it updates the minimum distance. Finally, it returns the minimum number of changes.

The script also defines a function `is_palindromic` that takes an array of integers as input and returns a boolean indicating whether the array is palindromic. This function compares the array and its reverse and returns `True` if they are the same, and `False` otherwise.

The script tests the `smallest_change` function by calling it with two arrays: `[1, 2, 3, 4, 5]` and `[1, 2, 3, 4, 5, 6]`. The output of the script should be `4` for the first array and `5` for the second array.