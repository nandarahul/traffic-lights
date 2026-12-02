from enum import Enum
import time
from typing import List

class Color(Enum):
    RED = "red"
    GREEN = "green"
    YELLOW = "yellow"

class TrafficLight:
    def __init__(self, id: int):
        self.id = id
        self.color = Color.RED
        self.last_change_time = time.time()

    def change_color(self, color: Color) -> None:
        self.color = color
        self.last_change_time = time.time()

    def get_color(self) -> Color:
        return self.color

    def get_time_since_last_change(self) -> float:
        return time.time() - self.last_change_time

