```
def Strongest_Extension(class_name, extensions):
    """
    You will be given the name of a class (a string) and a list of extensions.
    The extensions are to be used to load additional classes to the class. The
    strength of the extension is as follows: Let CAP be the number of the uppercase
    letters in the extension's name, and let SM be the number of lowercase letters 
    in the extension's name, the strength is given by the fraction CAP - SM. 
    You should find the strongest extension and return a string in this 
    format: ClassName.StrongestExtensionName.
    If there are two or more extensions with the same strength, you should
    choose the one that comes first in the list.
    For example, if you are given "Slices" as the class and a list of the
    extensions: ['SErviNGSliCes', 'Cheese', 'StuFfed'] then you should
    return 'Slices.SErviNGSliCes' since 'SErviNGSliCes' is the strongest extension 
    (its strength is -1).
    Example:
    for Strongest_Extension('my_class', ['AA', 'Be', 'CC']) == 'my_class.AA'
    """

    # Sort the extensions by their strength in descending order
    sorted_extensions = sorted(extensions, key=lambda x: (x.count(x.upper()), x.count(x.lower())), reverse=True)

    # Return the strongest extension in the format ClassName.StrongestExtensionName
    return f"{class_name}.{sorted_extensions[0]}"
```
This script takes in a class name and a list of extensions as input, and returns the strongest extension in the format `ClassName.StrongestExtensionName`. The strength of an extension is calculated by counting the number of uppercase letters and the number of lowercase letters in the extension's name, and then subtracting the number of lowercase letters from the number of uppercase letters. The extensions are sorted in descending order of their strength, and the strongest extension is chosen.