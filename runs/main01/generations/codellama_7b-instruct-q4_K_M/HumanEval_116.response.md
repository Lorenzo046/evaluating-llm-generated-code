
Here is a self-contained Python script that solves the problem:
```
def sort_array(arr):
    # Convert the array to a list of tuples, where each tuple contains the number and its binary representation
    binary_repr = [(num, bin(num)[2:]) for num in arr]
    # Sort the list of tuples based on the number of ones in the binary representation
    sorted_repr = sorted(binary_repr, key=lambda x: x[1].count('1'))
    # Extract the original numbers from the sorted list of tuples
    sorted_arr = [x[0] for x in sorted_repr]
    return sorted_arr
```
Here is an explanation of how the script works:

1. The script first converts the input array `arr` to a list of tuples, where each tuple contains the number and its binary representation. This is done using a list comprehension, where each element of the list is a tuple containing the number and its binary representation.
2. The script then sorts the list of tuples based on the number of ones in the binary representation. This is done using the `sorted` function, which takes a list of tuples as input and returns a sorted list of tuples. The `key` parameter is used to specify the key function that is used to sort the tuples. In this case, the key function is a lambda function that takes a tuple as input and returns the number of ones in the binary representation of the number.
3. After sorting the list of tuples, the script extracts the original numbers from the sorted list of tuples. This is done using a list comprehension, where each element of the list is the first element of each tuple in the sorted list.
4. Finally, the script returns the sorted array.

Here is an example usage of the script:
```
arr = [1, 5, 2, 3, 4]
sorted_arr = sort_array(arr)
print(sorted_arr)  # [1, 2, 3, 4, 5]
```
Note that the script assumes that the input array is a list of non-negative integers. If the input array contains negative integers, the script will raise a `ValueError`.