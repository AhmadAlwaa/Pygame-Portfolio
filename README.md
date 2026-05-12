# Python OOP Portfolio: Games & Physics Simulations

Welcome to my Python interactive software portfolio! This repository contains a collection of 7 independent projects built from scratch using Python and the Pygame library. 

These projects were developed to practically apply **Object-Oriented Programming (OOP)** principles, discrete mathematics, and kinematics to interactive game loops and simulation engines.

### Physics & Simulation Engines
* ** [ Gravity Simulator](./Gravity_Simulator):** A Newtonian physics engine utilizing vector mathematics and trigonometry to simulate the gravitational pull between a massive central body and user-spawned spacecraft.
* ** [2D Elastic Collision Engine](./Ball_Collision_Simulator):** A rigid-body sandbox featuring real-time impulse resolution, penetration prevention, and a dynamic mass-merging mechanic for colliding entities.
* ** [Cellular Automata (Falling Sand)](./Sand_Simulator):** A high-performance 120 FPS fluid/granular physics simulator that uses 2D matrix evaluations and alternating algorithmic grid traversal to simulate sand and rock.

### Object-Oriented Games
* ** [Tetris](./Tetris):** A fully-featured clone featuring custom piece-rotation matrices, ghost-block prediction, dynamic difficulty scaling, and a local leaderboard system.
* ** [Minesweeper](./Mine_Sweeper):** A logic puzzle utilizing complex 2D array state management, an $8$-way Moore neighborhood adjacency algorithm, and rendering memoization for performance.
* ** [Tank Artillery](./Tank_Artillery):** A 2-player turn-based combat game that calculates parabolic projectile trajectories using dynamic firing angles, velocity vectors, and a constant gravity variable.
* ** [Flappy Bird](./Flappy_Bird):** An endless runner that leverages Pygame's native `Sprite` and `Group` architecture for efficient Axis-Aligned Bounding Box (AABB) collision detection and automated memory culling.

## Core Technical Skills Demonstrated

* **Software Architecture:** Extensive use of Object-Oriented Programming (Encapsulation, Composition) and Simple Factory patterns to manage complex entity states and separate rendering logic from physics calculations.
* **Applied Mathematics:** Implementation of trigonometry (`math.atan2`, `cos`, `sin`) for vector normalization, Pythagorean theorem for distance/impulse calculations, and discrete grid mathematics.
* **Data Structures & Algorithms:** Robust management of 2D arrays (matrices), Python sets for safe memory iteration, and recursive/iterative state checks.
* **Performance Optimization:** Techniques such as UI caching, off-screen entity culling, and state-driven rendering to maintain high framerates across complex simulations.
