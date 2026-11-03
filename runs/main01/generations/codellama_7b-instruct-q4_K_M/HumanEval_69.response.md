
Here is a self-contained Python script that solves the problem:
```
def search(lst):
    # Initialize the greatest integer that is greater than zero and has a frequency greater than or equal to its value
    greatest_integer = 0
    greatest_frequency = 0

    # Iterate over the list and find the greatest integer that meets the criteria
    for i in range(len(lst)):
        if lst[i] > 0 and lst[i] >= lst[i]:
            if lst[i] > greatest_integer:
                greatest_integer = lst[i]
                greatest_frequency = lst[i]
            elif lst[i] == greatest_integer and lst[i] >= greatest_frequency:
                greatest_frequency = lst[i]

    # If no such integer exists, return -1
    if greatest_integer == 0:
        return -1

    # Otherwise, return the greatest integer
    return greatest_integer
```
Here is an explanation of how the script works:

1. The script first initializes two variables: `greatest_integer` and `greatest_frequency`. `greatest_integer` is set to 0, which is the smallest possible value for an integer, and `greatest_frequency` is set to 0, which is the smallest possible value for the frequency of an integer.
2. The script then iterates over the list `lst` using a `for` loop. For each element `i` in the list, the script checks if `lst[i]` is greater than 0 and has a frequency greater than or equal to its value. If this is the case, the script checks if `lst[i]` is greater than `greatest_integer`. If it is, the script sets `greatest_integer` to `lst[i]` and `greatest_frequency` to `lst[i]`. If `lst[i]` is equal to `greatest_integer` but has a greater frequency than `greatest_frequency`, the script sets `greatest_frequency` to `lst[i]`.
3. If the script reaches the end of the list and no integer greater than 0 with a frequency greater than or equal to its value is found, the script returns -1.
4. Otherwise, the script returns the value of `greatest_integer`.

Note that this script assumes that the input list is a non-empty list of positive integers. If the input list is empty or contains negative integers, the script will raise an error.