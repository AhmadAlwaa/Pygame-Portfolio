# Orbital Gravity Simulator

![Gravity Simulation](../media/planet.gif)

## Overview
An interactive 2D physics engine built in Python and Pygame that simulates orbital mechanics. Users can spawn spacecraft with custom starting velocities and watch them interact with the gravitational pull of a central planetary body. The simulation handles real-time velocity vector updates, rigid-body collisions, and off-screen entity culling.

## Key Features
* **Newtonian Physics:** Implements the Universal Law of Gravitation to dynamically calculate the attractive force between the central planet and spacecraft.
* **Vector Mechanics:** Calculates continuous $X$ and $Y$ acceleration vectors using trigonometric functions (`math.atan2`, `cos`, `sin`) based on the relative distance and angle of the bodies.
* **Interactive Spawning:** Users can click and drag to define the initial trajectory and velocity of a new spacecraft. A UI line renders during the drag to visualize the velocity vector.
* **Entity Management:** Automatically handles memory/performance management by culling spacecraft objects that either collide with the planet or drift off-screen.

## Technical Architecture (OOP & Design Patterns)
This project utilizes Object-Oriented Programming and a Simple Factory pattern to manage complex mathematical states cleanly.

* `Spacecraft` **Class:** Encapsulates the mass, position, and velocity vectors for each ship. Contains a highly mathematical `move(planet)` method that calculates the current gravitational force based on the equation $F = G \frac{m_1 m_2}{r^2}$, updates its acceleration, and modifies its trajectory frame-by-frame.
* `Planet` **Class:** Represents the static gravitational body.
* **Simple Factory Pattern:** Utilizes a decoupled `create_ship()` factory method to handle the complex instantiation of new spacecraft, calculating the necessary velocity scalars based on mouse-drag coordinates before returning the fully constructed object to the main game loop.

## Controls
* **[ Mouse Click & Hold ]** - Set the spawn location.
* **[ Drag ]** - Determine the initial velocity and direction (indicated by the white line).
* **[ Release ]** - Spawn the spacecraft into the simulation.

## How to Run
1. Ensure you have Python 3.x installed.
2. Install Pygame:
   ```bash
   pip install pygame