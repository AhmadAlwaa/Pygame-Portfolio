# Flappy Bird (Pygame Sprite Engine)

![Flappy Bird Gameplay](../media/bird.gif) 

## Overview
An endless-runner arcade game built in Python, recreating the classic Flappy Bird mechanics. This project focuses on utilizing Pygame's built-in Sprite engine for efficient rendering, animation handling, and Axis-Aligned Bounding Box (AABB) collision detection. 

## Key Features
* **Procedural Generation:** Pipes are dynamically generated at random Y-offsets every 1.5 seconds, creating an endless, unpredictable obstacle course.
* **Sprite Animation:** The bird entity cycles through an array of images to simulate a flapping animation, which is tied to an internal frame counter.
* **Kinematic Polish:** The bird's sprite dynamically rotates based on its current $Y$ velocity vector, pointing upward when jumping and nose-diving when falling.
* **Automated Memory Management:** Pipe objects automatically call the `.kill()` method on themselves once they scroll off-screen, freeing up memory and preventing infinite array growth.

## Technical Architecture (Sprite OOP)
Unlike standard custom classes, this game leverages Pygame's native `Sprite` and `Group` architecture to manage entities and collisions highly efficiently.

* **Entity Groups:** Both the `Bird` and `Pipe` entities inherit from `pygame.sprite.Sprite`. They are managed by `pygame.sprite.Group` containers, which handle the batched updating and rendering of the entire active object pool in a single line of code.
* **Physics & Gravity:** The `Bird` class encapsulates its own gravity logic (`self.vel += 0.5`) and jump impulses (`self.vel = -10`), calculating its own terminal velocity to prevent the player from falling too fast.
* **AABB Collision:** Utilizes `pygame.sprite.groupcollide` to instantly check for overlapping rectangles between the bird group and the pipe group, alongside custom boundary checks for the floor and ceiling.

## Controls
* **[ SPACE ]** - Start Game / Flap Wings

## How to Run
1. Ensure you have Python 3.x installed.
2. Install Pygame:
   ```bash
   pip install pygame