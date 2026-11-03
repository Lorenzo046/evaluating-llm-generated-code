Here is a Python script that solves the problem:

```python
def pluck(arr):
    even_nodes = [(i, val) for i, val in enumerate(arr) if val % 2 == 0]
    if not even_nodes:
        return []
    smallest_even_node = min(even_nodes, key=lambda x: (x[1], x[0]))
    return [smallest_even_node[1], smallest_even_node[0]]
```

This script first creates a list of tuples, where each tuple contains the index and value of each even node in the input array. If there are no even nodes, it returns an empty list. Otherwise, it finds the tuple with the smallest value and returns it as a list.

The `min` function is used with a key argument that specifies that the smallest tuple should be the one with the smallest value first, and the smallest index second. This is achieved by returning a tuple `(x[1], x[0])` from the `key` function, which represents the value and index of each node.

The time complexity of this script is O(n), where n is the length of the input array, because it scans the array twice: once to create the list of even nodes, and once to find the smallest node. The space complexity is also O(n), because in the worst case (when all nodes are even) the list of even nodes will have the same length as the input array.
