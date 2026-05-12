# Tetris Game
![Tetris Gameplay](../media/tetris.gif)

A fully featured, Object-Oriented implementation of Tetris, built entirely in Python using the Pygame library.
## Key Features
* **Classic Mechanics:** Full shape rotation, wall-kick logic, and soft-dropping.
* **Ghost Block System:** Projects a translucent outline of where the active piece will land.
* **Custom Power-ups:** * *Clear Powerup:* Instantly clears the board when triggered.
    * *Slow Powerup:* Temporarily reduces the gravity speed multiplier.
* **Dynamic Difficulty:** Gravity speed incrementally increases as the game progresses via a custom `pygame.USEREVENT` timer.
* **Local Leaderboard:** Implements file I/O to save and sort high scores in `tetrisLeaderBoard.txt`.


## Technical Architecture (OOP)
This game was designed from the ground up using Object-Oriented Programming (OOP) principles to ensure scalable and organized code. 

* `Grid` **Class:** Encapsulates the 2D array matrix that represents the game board. Manages its own state, cell colors, power-up spawning logic, and row-clearing algorithms.
* `Blocks` **Class:** A robust class handling the instantiation of 9 different block types. It manages state attributes like rotation coordinates, collision detection, and offset logic.
* `Next_block_display` **Class:** A dedicated UI class that peeks at the upcoming block queue and renders it in a separate viewport.

## Controls
* **[ W ]** - Rotate Block
* **[ A ]** - Move Left
* **[ D ]** - Move Right
* **[ S ]** - Soft Drop

## How to Run
1. Ensure you have Python 3.x installed.
2. Install Pygame:
   ```bash
   pip install pygame