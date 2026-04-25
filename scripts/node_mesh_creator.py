from dataclasses import dataclass
from typing import Iterable
import numpy as np

@dataclass
class DataNode:
    """
    The DataNode class holds information about a single node.
    It holds information like:

    number -  the number or ID of the node.
    coordinates -  the coordinate of the node in cartesian coordinates.
    field -  the field at the node.

    number:
        -   the ID or number of the Node

    coordinates:
        -   Must be a tuple of (X coordinate, Y coordinate, Z coordinate) in m

    field
        -   Must be a tuple of the field in vecor qantities in cartesian coordinates.
            (X vector, Y vector, Z vector) in
    """
    number: int
    coordinates: tuple
    field: tuple

    """
    Verify that provided coordinates and fields are a tuple with length of 3 and are floats
    """
    def __post_init__(self):
        for name, value in [("coordinates", self.coordinates), ("field", self.field)]:
            if not isinstance(value, tuple):
                raise TypeError(f"{name} must be a tuple")
            
            if len(value) != 3:
                raise ValueError(f"{name} must contain exactly 3 elements")
            
            if not all(isinstance(x, (int, float)) for x in value):
                    raise TypeError(f"All elements in {name} must be numbers")

@dataclass
class Mesh:
     
    name: str
    nodes: Iterable

    @property
    def coordinates(self):
        return np.array([node.coordinates for node in self.nodes])

    @property
    def field(self):
        return np.array([node.field for node in self.nodes])
    
    
    # def plot_nodes(self):
        





