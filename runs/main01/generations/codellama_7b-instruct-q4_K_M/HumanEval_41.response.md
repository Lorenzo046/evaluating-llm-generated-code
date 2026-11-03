
Here is a self-contained Python script that solves the problem:
```
def car_race_collision(n: int):
    """
    Imagine a road that's a perfectly straight infinitely long line.
    n cars are driving left to right;  simultaneously, a different set of n cars
    are driving right to left.   The two sets of cars start out being very far from
    each other.  All cars move in the same speed.  Two cars are said to collide
    when a car that's moving left to right hits a car that's moving right to left.
    However, the cars are infinitely sturdy and strong; as a result, they continue moving
    in their trajectory as if they did not collide.

    This function outputs the number of such collisions.
    """

    # Initialize the number of collisions to 0
    collisions = 0

    # Calculate the distance between the two sets of cars
    distance = n * 2

    # Calculate the time it takes for the two sets of cars to meet
    time = distance / (2 * n)

    # Calculate the number of collisions
    collisions = time * (n * (n - 1)) / 2

    return collisions
```
This script uses the formula for the number of collisions in a car race, which is given by the formula:

$$\text{number of collisions} = \frac{1}{2} \cdot \text{number of cars} \cdot \left( \text{number of cars} - 1 \right)$$

This formula is based on the fact that each car has a unique position on the road, and the number of collisions is equal to the number of pairs of cars that collide. The formula is also independent of the speed of the cars, since the cars are assumed to move at the same speed.

The script first calculates the distance between the two sets of cars, which is equal to the number of cars times 2. It then calculates the time it takes for the two sets of cars to meet, which is equal to the distance divided by the speed of the cars. Finally, the script calculates the number of collisions, which is equal to the number of cars times the number of cars minus 1, divided by 2.

The script returns the number of collisions as an integer.