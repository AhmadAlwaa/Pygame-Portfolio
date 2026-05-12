# Minesweeper (OOP Grid Engine)

![Minesweeper Gameplay](../media/minesweeper.gif) 

## Overview
A custom, Object-Oriented implementation of the classic logic puzzle game Minesweeper, built in Python using Pygame. This project focuses on 2D array state management, adjacency algorithms, and rendering optimization. It features a complete gameplay loop including bomb generation, cell flagging, win-state detection, and a built-in debugging "cheat" mode.

## Key Features
* **Dynamic Grid Generation:** Automatically scales the grid dimensions based on the window size and cell resolution, populating a randomized ratio of mines (10% to 20% of total cells).
* **Adjacency Algorithm:** Dynamically calculates the number of neighboring mines for any safe cell clicked by iterating through an $8$-way directional check (Moore neighborhood).
* **Render Optimization (Caching):** Utilizes a memoization technique (`checked_squares` list) to store the calculated mine counts for revealed cells. This prevents the game from wastefully recalculating adjacency mathematics every single frame.
* **Flagging & Win Detection:** Players can place visual flags (magenta squares) to mark suspected mines. The game continuously validates the grid state to trigger a win condition only when all mines are successfully flagged.
* **X-Ray Vision:** Includes a developer/debug mechanic tied to the middle mouse button that temporarily reveals all hidden mines on the board while held.

## Technical Architecture
This project relies heavily on 2D matrix manipulation and encapsulated state logic.

* `Grid` **Class:** The core architectural component. It completely encapsulates the 2D array matrix (`self.cells`), managing the internal state of every coordinate (e.g., `None`, `'Empty'`, `'Mine'`).
* **State Mapping:** The rendering loop is completely decoupled from player input. The `draw()` method simply reads the current state of the 2D array and paints the corresponding UI elements (hidden grey tiles, revealed white tiles, red mines, or blue numbers) based strictly on that data.
* **Guaranteed Start:** Implements an initialization function (`first_move()`) that automatically clears a safe path at the start of the game, ensuring the player never clicks a mine on frame one.

## Controls
* **[ Left Mouse Click ]** - Reveal a cell
* **[ Right Mouse Click ]** - Place or remove a flag
* **[ Middle Mouse Hold ]** - X-Ray vision (Reveal all mines)

## How to Run
1. Ensure you have Python 3.x installed.
2. Install Pygame:
   ```bash
   pip install pygame