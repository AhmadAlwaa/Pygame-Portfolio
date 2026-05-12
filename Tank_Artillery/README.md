# Tank Artillery (2D Physics Engine)
![Tank Artillery Gameplay](../media/tank_artillery.gif)

## Overview
A 2-player, turn-based artillery combat game built in Python using Pygame. This project focuses heavily on rigid-body physics, utilizing vector mathematics and simulated gravity to calculate projectile trajectories. Players must adjust their aim and power to arc shots over a central obstacle and hit their opponent.

## Key Features
* **Trajectory Physics:** Calculates firing angles and velocity vectors in real-time based on mouse drag distance and position.
* **Simulated Gravity:** Implements a constant gravity variable (`G = 0.17`) that dynamically alters the Y-velocity of projectiles frame-by-frame.
* **Turn-Based Combat:** State-driven logic that restricts movement and firing to the active player.
* **Dynamic HUD:** Real-time visual tracking of remaining health, current firing angle, and shot power.
* **Audio Integration:** Utilizes `pygame.mixer` to manage background tracks and trigger localized sound effects for movement and firing.

## Technical Architecture (OOP & Math)
This project was designed using Object-Oriented Programming to cleanly separate the game entities from the complex physics calculations occurring in the main loop.

* `Tank` **Class:** Encapsulates player data including coordinates, dimensions, and health. Manages independent boundary-collision logic to prevent players from driving off-screen or through the central wall.
* `Bullet` **Class:** Represents a projectile entity. It encapsulates its own X and Y velocity vectors and applies gravity to itself during its `move()` method, allowing multiple bullets to be simulated independently if needed.
* **Vector Mathematics:** The game loop utilizes `math.atan2` to calculate the precise angle between the tank's barrel and the user's cursor, and applies the Pythagorean theorem (distance formula) to calculate the initial power/velocity of the shot.

## Controls
**Player 1 (Left):**
* **[ A ] / [ D ]** - Move Left / Right
* **[ Mouse Click & Drag ]** - Aim and set power
* **[ Mouse Release ]** - Fire

**Player 2 (Right):**
* **[ Left Arrow ] / [ Right Arrow ]** - Move Left / Right
* **[ Mouse Click & Drag ]** - Aim and set power
* **[ Mouse Release ]** - Fire

## How to Run
1. Ensure you have Python 3.x installed.
2. Install Pygame:
   ```bash
   pip install pygame