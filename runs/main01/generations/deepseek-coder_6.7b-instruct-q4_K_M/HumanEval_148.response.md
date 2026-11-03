Here is a Python script that solves the problem:

```python
def bf(planet1, planet2):
    planets = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
    if planet1 not in planets or planet2 not in planets:
        return ()
    else:
        index1 = planets.index(planet1)
        index2 = planets.index(planet2)
        if index1 > index2:
            index1, index2 = index2, index1
        return tuple(planets[index1+1:index2])

# Test cases
print(bf("Jupiter", "Neptune"))  # ==> ("Saturn", "Uranus")
print(bf("Earth", "Mercury"))  # ==> ("Venus")
print(bf("Mercury", "Uranus"))  # ==> ("Venus", "Earth", "Mars", "Jupiter", "Saturn")
```

This script first checks if the input planet names are valid. If they are, it finds the index of the two planets in the list of planets. It then returns a tuple containing all planets whose index is between the two indices, inclusive. If the indices are not in the correct order, it swaps them. If the input planet names are not valid, it returns an empty tuple.
