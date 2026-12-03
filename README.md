# Traffic Lights

A centrally-controlled traffic light simulation for a 4-way intersection, written in Python.

Instead of letting each light run on its own timer (and hoping they stay in sync), a single `TrafficLightController` owns every light and cycles them one at a time — so only one direction is ever green. The intersection is rendered live in the terminal as a compass with emoji lights.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Demo

```
        🔴 N
  🔴 W       E 🟢
        🔴 S
```

The display clears and redraws on every state change, cycling through each direction in turn:

```
GREEN (5s) → YELLOW (3s) → RED → next light
```

---

## Features

- **Centralized control** — one controller drives all lights; lights never change on their own
- **Safety-first sequencing** — only one light is green at a time, with a configurable buffer between switches
- **Per-light configuration** — set green/yellow durations independently for each light
- **Live terminal rendering** — compass-style display (N / E / S / W) using 🔴 🟡 🟢
- **Zero dependencies** — pure standard library, nothing to install

---

## Project Structure

| File | Description |
|---|---|
| [run.py](run.py) | Entry point — creates 4 lights and starts the controller |
| [controller.py](controller.py) | `TrafficLightController` — sequencing, timing, and configuration |
| [light.py](light.py) | `TrafficLight` and `Color` — individual light state |
| [render.py](render.py) | `Renderer` — terminal compass display |

### How it works

```
┌──────────────────────────────┐
│   TrafficLightController     │
│                              │
│   for each light in order:   │
│     GREEN  → sleep(duration) │
│     YELLOW → sleep(duration) │
│     RED    → sleep(buffer)   │
│   (repeat forever)           │
└──────────────┬───────────────┘
               │ change_color()
       ┌───────┴────────────────────────┐
       ▼        ▼        ▼        ▼
    Light 1  Light 2  Light 3  Light 4
      (N)      (E)      (S)      (W)
               │
               ▼
          Renderer.render()
          (terminal compass)
```

All lights start `RED` (enforced by `validate_config()` on startup). The controller then walks the lights in order, giving each a green → yellow → red cycle while the rest stay red.

---

## Getting Started

### Prerequisites

- Python 3.10 or higher

### Run it

```bash
git clone https://github.com/nandarahul/traffic-lights.git
cd traffic-lights
python run.py
```

Press `Ctrl+C` to stop.

---

## Usage

### Basic

```python
from controller import TrafficLightController
from light import TrafficLight

controller = TrafficLightController([
    TrafficLight(1),  # North
    TrafficLight(2),  # East
    TrafficLight(3),  # South
    TrafficLight(4),  # West
])
controller.start()
```

### Custom timing

Durations are in seconds. Defaults are **5s green** and **3s yellow** per light, with a **1s buffer** between lights.

```python
from controller import TrafficLightController
from light import TrafficLight, Color

controller = TrafficLightController(
    [TrafficLight(1), TrafficLight(2), TrafficLight(3), TrafficLight(4)],
    light_switch_buffer=2,  # pause between different lights switching
)

# Make the northbound light stay green longer
controller.configure_light(1, Color.GREEN, 10)
controller.configure_light(1, Color.YELLOW, 4)

controller.start()
```

### Adding a light

```python
controller.add_light(TrafficLight(5))
```

New lights get the default timing and can be reconfigured with `configure_light()`.

---

## Configuration

| Option | Default | Description |
|---|---|---|
| `Color.GREEN` duration | `5` | Seconds a light stays green |
| `Color.YELLOW` duration | `3` | Seconds a light stays yellow |
| `light_switch_buffer` | `1` | Seconds to wait after a light turns red before the next goes green |

Configure per light via `controller.configure_light(light_id, color, duration)`.

---

## Design Notes

This project follows the design in [design.txt](design.txt):

- A central system has complete control over the lights — no independent per-light timers
- Every light has a unique `id`
- At any given time, **only one traffic light is green**
- All lights are validated to start on `RED` before the cycle begins

Each `TrafficLight` also tracks `last_change_time`, so `get_time_since_last_change()` can report how long it has been in its current state.

---

## Roadmap

- [ ] Simulate traffic flowing through the intersection
- [ ] Stronger validation and fallbacks (e.g. blinking-red failsafe)
- [ ] Turn arrows / pedestrian signals
- [ ] Adjustable cycle patterns (rush hour, night mode)

---

## License

MIT
