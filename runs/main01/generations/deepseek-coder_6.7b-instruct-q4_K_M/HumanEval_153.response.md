Here is a Python script that solves the problem:

```python
def Strongest_Extension(class_name, extensions):
    strongest_extension = extensions[0]
    strongest_strength = sum([1 for c in strongest_extension if c.isupper()]) - sum([1 for c in strongest_extension if c.islower()])

    for extension in extensions[1:]:
        strength = sum([1 for c in extension if c.isupper()]) - sum([1 for c in extension if c.islower()])
        if strength > strongest_strength:
            strongest_extension = extension
            strongest_strength = strength

    return f"{class_name}.{strongest_extension}"

# Test the function
print(Strongest_Extension('my_class', ['AA', 'Be', 'CC']))  # Output: 'my_class.AA'
print(Strongest_Extension('Slices', ['SErviNGSliCes', 'Cheese', 'StuFfed']))  # Output: 'Slices.SErviNGSliCes'
```

This script defines a function `Strongest_Extension` that takes a class name and a list of extensions as input. It then iterates over the list of extensions, calculating the strength of each extension by counting the number of uppercase and lowercase letters. The extension with the highest strength is then returned along with the class name.
