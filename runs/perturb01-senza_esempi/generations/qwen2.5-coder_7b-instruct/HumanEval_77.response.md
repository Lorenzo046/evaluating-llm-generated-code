```
python
def iscube(a):
    '''
    Write a function that takes an integer a and returns True 
    if this integer is a cube of some integer number.
    Note: you may assume the input is always valid.
    '''
    # Calculate the cube root of the absolute value of 'a'
    cube_root = abs(a) ** (1/3)
    
    # Check if the cube root is an integer by comparing it to its rounded value
    return round(cube_root) ** 3 == abs(a)
```