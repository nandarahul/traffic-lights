from light import TrafficLight, Color
from typing import List
import time

from render import Renderer

# this is the central controller for the traffic light system
class TrafficLightController:
    # we only need to configure the duration of yellow and green for each light
    light_config: dict[int, dict[Color, int]]
    default_duration: dict[Color, int] = {Color.YELLOW: 3, Color.GREEN: 15}
    light_switch_buffer: int = 1 # time in seconds to wait between different TrafficLight color changes

    def __init__(self, lights: List[TrafficLight], light_switch_buffer: int = 1):
        # we assume that the light objects are sent in the correct order
        self.lights = lights
        self.light_switch_buffer = light_switch_buffer
        self.light_config = {light.id: self.default_duration.copy() for light in lights}

    def add_light(self, light: TrafficLight) -> None:
        self.lights.append(light)
        self.light_config[light.id] = self.default_duration.copy()

    def get_lights(self) -> List[TrafficLight]:
        return self.lights

    def configure_light(self, light_id: int, color: Color, duration: int) -> None:
        self.light_config[light_id][color] = duration

    def validate_config(self) -> None:
        for light in self.lights:
            # we need to ensure that all lights are set to RED initially
            light.change_color(Color.RED)
    
    def start(self) -> None:
        self.validate_config()
        while True:
            for light in self.lights:
                light.change_color(Color.GREEN)
                Renderer.render(self.lights)
                time.sleep(self.light_config[light.id][Color.GREEN])


                light.change_color(Color.YELLOW)
                Renderer.render(self.lights)
                time.sleep(self.light_config[light.id][Color.YELLOW])

                light.change_color(Color.RED)
                Renderer.render(self.lights)
                time.sleep(self.light_switch_buffer)
