from controller import TrafficLightController
from light import TrafficLight, Color
import os
from typing import List

def main():
    # initialize the traffic light controller with 4
    controller = TrafficLightController([TrafficLight(1), TrafficLight(2), TrafficLight(3), TrafficLight(4)])
    print(controller.get_lights())
    controller.start()

if __name__ == "__main__":
    main()