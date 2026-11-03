Here is a Python script that solves the problem:

```python
def by_length(arr):
    # Define the mapping from numbers to their names
    num_to_name = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine"}

    # Filter the array to only include numbers between 1 and 9
    arr = [num for num in arr if 1 <= num <= 9]

    # Sort the array in descending order
    arr.sort(reverse=True)

    # Replace each number in the array with its corresponding name
    arr = [num_to_name[num] for num in arr]

    return arr
```

This script first defines a dictionary that maps each number between 1 and 9 to its corresponding name. It then filters the input array to only include numbers between 1 and 9. The array is sorted in descending order, and then each number in the array is replaced with its corresponding name. The resulting array of names is then returned.
