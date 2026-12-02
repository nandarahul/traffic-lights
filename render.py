from light import TrafficLight, Color
import os
from typing import List


SYMBOLS = {Color.RED: "🔴", Color.YELLOW: "🟡", Color.GREEN: "🟢"}

class Renderer:

    @staticmethod
    def render(lights: List[TrafficLight]) -> None:
        Renderer.basic_render(lights)

    @staticmethod
    def basic_render(lights: List[TrafficLight]) -> None:
        by_id = {light.id: light for light in lights}
        os.system("clear")  # redraw in place instead of scrolling
        print(f"        {SYMBOLS[by_id[1].get_color()]} N")
        print(f"  {SYMBOLS[by_id[4].get_color()]} W       E {SYMBOLS[by_id[2].get_color()]
}")
        print(f"        {SYMBOLS[by_id[3].get_color()]} S")
