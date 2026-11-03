
Here is a self-contained Python script that solves the problem:
```
def bf(planet1, planet2):
    """
    There are eight planets in our solar system: the closest to the Sun is Mercury,
    the next one is Venus, then Earth, Mars, Jupiter, Saturn, Uranus, Neptune.
    Write a function that takes two planet names as strings planet1 and planet2.
    The function should return a tuple containing all planets whose orbits are
    located between the orbit of planet1 and the orbit of planet2, sorted by
    the proximity to the sun.
    The function should return an empty tuple if planet1 or planet2
    are not correct planet names.
    Examples
    bf("Jupiter", "Neptune") ==> ("Saturn", "Uranus")
    bf("Earth", "Mercury") ==> ("Venus")
    bf("Mercury", "Uranus") ==> ("Venus", "Earth", "Mars", "Jupiter", "Saturn")
    """
    # Define the list of planets and their orbits
    planets = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
    orbits = [
        "Mercury",
        "Venus",
        "Earth",
        "Mars",
        "Jupiter",
        "Saturn",
        "Uranus",
        "Neptune"
    ]

    # Check if the planet names are valid
    if planet1 not in planets or planet2 not in planets:
        return ()

    # Find the indices of the planet names in the list of planets
    index1 = planets.index(planet1)
    index2 = planets.index(planet2)

    # Find the range of indices between the two planet names
    range_indices = range(index1, index2 + 1)

    # Create a list of planets whose orbits are located between the two planet names
    planets_between = [planets[i] for i in range_indices]

    # Sort the list of planets by proximity to the sun
    planets_between.sort(key=orbits.index)

    # Return the list of planets
    return tuple(planets_between)
```
This script defines a function `bf` that takes two planet names as strings `planet1` and `planet2`. The function first defines a list of all planets in our solar system and their corresponding orbits. It then checks if the planet names are valid by checking if they are in the list of planets. If the planet names are not valid, the function returns an empty tuple.

If the planet names are valid, the function finds the indices of the planet names in the list of planets and the range of indices between the two planet names. It then creates a list of planets whose orbits are located between the two planet names and sorts the list by proximity to the sun using the indices of the orbits. Finally, the function returns the list of planets as a tuple.

Note that this script assumes that the planet names are case-sensitive and that the planet names are spelled correctly. If the planet names are not case-sensitive or if there are typos in the planet names, the script may not work correctly.