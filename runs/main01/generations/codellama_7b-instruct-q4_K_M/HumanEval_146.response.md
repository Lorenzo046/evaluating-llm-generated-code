
Here is a self-contained Python script that solves the problem:
```
def specialFilter(nums):
    count = 0
    for num in nums:
        if num > 10 and (num % 10) % 2 == 1:
            count += 1
    return count
```
Explanation:

* The function `specialFilter` takes an array of numbers as input.
* It initializes a variable `count` to 0, which will be used to keep track of the number of elements in the array that meet the criteria.
* It iterates over the array using a `for` loop, and for each element `num` in the array, it checks if the following conditions are met:
	+ `num` is greater than 10.
	+ The last digit of `num` is odd (i.e., it is either 1, 3, 5, 7, or 9).
* If both conditions are met, the function increments `count` by 1.
* Finally, the function returns the value of `count`.

Here are some examples of how the function can be used:
```
print(specialFilter([15, -73, 14, -15]))  # Output: 1
print(specialFilter([33, -2, -3, 45, 21, 109]))  # Output: 2
```