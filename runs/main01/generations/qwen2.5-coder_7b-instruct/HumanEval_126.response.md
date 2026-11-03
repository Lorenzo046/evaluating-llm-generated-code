```
python
def is_sorted(lst):
    # Check if the list is empty or has one element, which is trivially sorted
    if len(lst) <= 1:
        return True
    
    # Initialize a variable to keep track of the previous element
    prev = lst[0]
    
    # Iterate through the list starting from the second element
    for i in range(1, len(lst)):
        # Check if the current element is less than the previous element
        if lst[i] < prev:
            return False
        # Check for more than one duplicate of the same number
        if i > 1 and lst[i] == lst[i-1] == lst[i-2]:
            return False
        # Update the previous element to the current element
        prev = lst[i]
    
    # If no violations were found, the list is sorted
    return True
```