```
python
def func(a):
    '''
    Write a function that takes an integer a and returns True 
    if this integer is a cube of some integer number.
    Note: you may assume the input is always valid.
    Examples:
    func(1) ==> True
    func(2) ==> False
    func(-1) ==> True
    func(64) ==> True
    func(0) ==> True
    func(180) ==> False
    '''
    # Calculate the cube root of the absolute value of a
    cube_root = round(abs(a) ** (1/3))
    # Check if the cube of the cube root equals the absolute value of a
    return cube_root ** 3 == abs(a)

# Test cases
print(func(1))   # True
print(func(2))   # False
print(func(-1))  # True
print(func(64))  # True
print(func(0))   # True
print(func(180)) # False
```