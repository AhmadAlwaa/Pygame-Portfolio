# Falling Sand Simulator

![Sand Simulation Gameplay](../media/sand.gif)
## Overview
A high-performance falling sand physics simulator built in Python using Pygame. This project implements cellular automata principles to simulate particle physics and gravity within a 2D grid environment. The engine evaluates matrix-based collisions, particle displacement, and state changes in real-time at a smooth 120 FPS.

## Key Features
* **Cellular Automata Engine:** Utilizes grid-based state evaluations to simulate fluid-like physics and granular accumulation.
* **Algorithmic Unbiasing:** The simulation matrix intentionally alternates its column iteration direction every other row. This prevents the "directional bias" common in cellular automata, ensuring sand particles pile up naturally rather than sliding uniformly to one side.
* **Dynamic Color Generation:** Uses `colorsys.hsv_to_rgb` to procedurally generate unique hue, saturation, and value ranges for every individual sand and rock particle, creating a textured, realistic look.
* **Multiple Brush Modes:** Includes dynamic Sand (affected by gravity), static Rock (acts as an immutable collision boundary), and an Eraser tool, complete with a color-coded visual brush indicator.

## Technical Architecture (OOP)
This simulation abstracts its heavy data structures away from the main application loop, relying on Object-Oriented patterns to manage the state of the sandbox cleanly.

* `Grid` **Class:** The core data structure. It encapsulates a 2D matrix (`self.cells`) that maps the entire display. It exposes robust, boundary-protected methods like `add_particle()`, `remove_particle()`, and `is_cell_empty()` to ensure safe manipulation of the active particle data.
* `Simulation` **Class:** Acts as the primary controller. It cleanly separates the game loop's responsibilities by handling input processing, cascading the physics logic across the grid, and managing the rendering pipeline.
* `Particle` **Classes:** Individual sand and rock grains are instantiated as standalone objects (`SandParticle`, `RockParticle`). The `SandParticle` class fully encapsulates its own gravity logic, checking the grid state below it to determine whether to fall straight down or slide diagonally.

## Controls
* **[ Mouse Click & Drag ]** - Draw / Erase particles
* **[ S ]** - Equip Sand Brush
* **[ R ]** - Equip Rock Brush
* **[ E ]** - Equip Eraser
* **[ SPACE ]** - Clear the entire board

## How to Run
1. Ensure you have Python 3.x installed.
2. Install Pygame:
   ```bash
   pip install pygame