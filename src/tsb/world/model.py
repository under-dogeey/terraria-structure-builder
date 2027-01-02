from dataclasses import dataclass

import numpy as np


@dataclass
class World:
    version: int
    name: str
    seed: str
    world_id: int
    height: int
    width: int
    spawn_x: int
    spawn_y: int
    ground: float
    rock: float
    grids: dict[str, np.ndarray]
