
Here is a self-contained Python script that solves the problem:
```
def by_length(arr):
    """
    Given an array of integers, sort the integers that are between 1 and 9 inclusive,
    reverse the resulting array, and then replace each digit by its corresponding name from
    "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine".

    For example:
      arr = [2, 1, 1, 4, 5, 8, 2, 3]   
            -> sort arr -> [1, 1, 2, 2, 3, 4, 5, 8] 
            -> reverse arr -> [8, 5, 4, 3, 2, 2, 1, 1]
      return ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]
    
      If the array is empty, return an empty array:
      arr = []
      return []
    
      If the array has any strange number ignore it:
      arr = [1, -1 , 55] 
            -> sort arr -> [-1, 1, 55]
            -> reverse arr -> [55, 1, -1]
      return = ['One']
    """
    # Check if the array is empty
    if not arr:
        return []

    # Sort the array and reverse it
    sorted_arr = sorted(arr)
    reversed_arr = sorted_arr[::-1]

    # Replace each digit by its corresponding name
    names = []
    for digit in reversed_arr:
        if digit == 1:
            names.append("One")
        elif digit == 2:
            names.append("Two")
        elif digit == 3:
            names.append("Three")
        elif digit == 4:
            names.append("Four")
        elif digit == 5:
            names.append("Five")
        elif digit == 6:
            names.append("Six")
        elif digit == 7:
            names.append("Seven")
        elif digit == 8:
            names.append("Eight")
        elif digit == 9:
            names.append("Nine")
        else:
            names.append("")

    return names
```
This script first checks if the input array is empty. If it is, it returns an empty array.

Next, it sorts the array and reverses it using the `sorted` and `reversed` functions.

Then, it iterates over the reversed array and replaces each digit by its corresponding name using a series of `if` statements. If the digit is not between 1 and 9, it appends an empty string to the `names` list.

Finally, it returns the `names` list.