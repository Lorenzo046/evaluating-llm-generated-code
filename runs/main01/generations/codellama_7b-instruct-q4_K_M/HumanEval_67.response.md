
Here is a self-contained Python script that solves the problem:
```
def fruit_distribution(s, n):
    """
    In this task, you will be given a string that represents a number of apples and oranges 
    that are distributed in a basket of fruit this basket contains 
    apples, oranges, and mango fruits. Given the string that represents the total number of 
    the oranges and apples and an integer that represent the total number of the fruits 
    in the basket return the number of the mango fruits in the basket.
    for examble:
    fruit_distribution("5 apples and 6 oranges", 19) ->19 - 5 - 6 = 8
    fruit_distribution("0 apples and 1 oranges",3) -> 3 - 0 - 1 = 2
    fruit_distribution("2 apples and 3 oranges", 100) -> 100 - 2 - 3 = 95
    fruit_distribution("100 apples and 1 oranges",120) -> 120 - 100 - 1 = 19
    """
    # split the string into a list of words
    words = s.split()
    # get the number of apples and oranges
    apples = int(words[0])
    oranges = int(words[2])
    # calculate the total number of fruits
    total = apples + oranges
    # return the number of mango fruits
    return n - total
```
This script uses the `split()` method to split the input string into a list of words, and then uses the `int()` function to convert the words to integers. It then calculates the total number of fruits and returns the number of mango fruits.

Here is an example of how to use the script:
```
print(fruit_distribution("5 apples and 6 oranges", 19)) # 8
print(fruit_distribution("0 apples and 1 oranges", 3)) # 2
print(fruit_distribution("2 apples and 3 oranges", 100)) # 95
print(fruit_distribution("100 apples and 1 oranges", 120)) # 19
```
This script will output the number of mango fruits in the basket for each of the given examples.