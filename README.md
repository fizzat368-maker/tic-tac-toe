# 🎮 Tic-Tac-Toe AI using Minimax & Alpha-Beta Pruning

A **console-based Tic-Tac-Toe game** implemented in **Python**, where a human player competes against an **intelligent AI agent**.  
The AI makes optimal decisions using **Minimax** and an optimized version with **Alpha-Beta Pruning**.

This project demonstrates **game-tree search, recursion, and AI optimization techniques** in a simple yet effective game environment.

---

## 📌 Features

- Human vs AI gameplay
- Two AI algorithms:
  - Minimax Algorithm
  - Alpha-Beta Pruning
- Runtime selection of AI strategy
- Optimal and unbeatable AI
- Pruning count to visualize optimization
- Clean console-based board display
- Proper move validation and game state checking

---

## 🧠 Algorithms Used

### 🔹 Minimax Algorithm
- Explores **all possible game states**
- AI (X) tries to **maximize** the score
- Human (O) tries to **minimize** the score
- Guarantees the best possible outcome for the AI

**Drawback:** High computational cost due to full tree exploration.

---

### 🔹 Alpha-Beta Pruning
- Optimized version of Minimax
- Uses **alpha** (best maximizer value) and **beta** (best minimizer value)
- Skips evaluating branches that cannot affect the final result
- Tracks and displays the number of **pruned branches**

**Advantage:** Faster execution with the same optimal results.

---

## 🕹️ Game Representation

- The board is represented as a **3×3 matrix**
- Symbols:
  - `X` → AI Player
  - `O` → Human Player
  - `' '` → Empty Cell

---

## 🏆 Game State Evaluation

The game checks for:
- All rows
- All columns
- Both diagonals

Evaluation values:
- `+1` → AI wins
- `-1` → Human wins
- `0` → Draw or game ongoing

---

## 📂 Project Structure


This project is implemented in a single Python file containing:
- Board display logic
- Winner and draw detection
- Minimax algorithm
- Alpha-Beta pruning algorithm
- AI move selection
- Human input handling
- Main game loop
