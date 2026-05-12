# 2D Elastic Physics & Collision Engine

![Physics Simulation Gameplay](../media/ball.gif) 

## Overview
An interactive 2D physics sandbox built in Python using Pygame. This project simulates rigid-body dynamics, kinematic motion, and elastic object-to-object collisions. Users can dynamically spawn objects of varying sizes into the environment to observe real-time impulse resolution, velocity dampening, and a unique mass-merging mechanic.

## Key Features
* **Kinematic Motion:** Applies a constant gravity vector to all active objects, updating velocities and positions frame-by-frame.
* **Elastic Collisions:** Calculates the exact moment of impact between multiple moving bodies and applies impulse forces to realistically bounce them apart based on a defined `ELASTICITY` coefficient.
* **Penetration Resolution:** Prevents objects from clipping or getting stuck inside each other by calculating the overlap distance and pushing bodies apart along their normal vectors prior to adjusting velocities.
* **Dynamic Merging:** Includes a custom mechanic where objects of identical radii merge upon impact, transferring mass and dynamically updating the remaining entity's radius.
* **Boundary Dampening:** Screen edges act as solid boundaries that invert and dampen velocity to simulate energy loss upon impact.

## Technical Architecture (OOP & Vector Math)
This engine abstracts the rendering loop away from the raw physics calculations, utilizing Object-Oriented principles and advanced vector mathematics.

* `Ball` **Class:** Encapsulates the state of each physical entity, including its $(X, Y)$ coordinates, $X/Y$ velocity vectors, radius, and color. It manages its own movement and boundary collision checks internally.
* **Vector Normalization & Impulse Calculation:** The `resolve_collision(ball1, ball2)` function handles the heavy mathematical lifting. 
    * It utilizes the Pythagorean theorem (`math.hypot`) to determine exact distances between object centers.
    * It calculates the normalized direction vectors (`nx`, `ny`) to determine the exact angle of impact.
    * It calculates the relative velocity along the normal to apply a precise impulse response (modifying the $X$ and $Y$ velocities of both objects in opposite directions).
* **Set-Based Memory Management:** The main loop utilizes a Python `set()` to queue merged entities for deletion, safely preventing index errors while iterating through the active array of physics objects.

## Controls
* **[ Mouse Left Click ]** - Spawn a new physics object with a randomized size and color at the cursor's location.

## How to Run
1. Ensure you have Python 3.x installed.
2. Install Pygame:
   ```bash
   pip install pygam