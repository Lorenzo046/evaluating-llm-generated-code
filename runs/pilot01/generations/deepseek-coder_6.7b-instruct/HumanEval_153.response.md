Here is a Python script that solves the problem:

```python
def Strongest_Extension(class_name, extensions):
    strongest_extension = None
    max_strength = float('-inf')
    for extension in extensions:
        cap = sum(1 for c in extension if c.isupper())
        sm = sum(1 for c in extension if c.islower())
        strength = cap - sm
        if strength > max_strength:
            max_strength = strength
            strongest_extension = extension
    return f"{class_name}.{strongest_extension}"

# Test the function
print(Strongest_Extension('my_class', ['AA', 'Be', 'CC']))  # Output: 'my_class.AA'
print(Strongest_Extension('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed']))  # Output: 'Slices.SErviNGSliCes'
```

This script defines a function `Strongest_Extension` that takes a class name and a list of extensions as input. It iterates over each extension in the list, calculates its strength by subtracting the number of lowercase letters from the number of uppercase letters, and keeps track of the extension with the highest strength. If there are multiple extensions with the same highest strength, the one that comes first in the list is kept. The function returns a string in the format "ClassName.StrongestExtensionName".
