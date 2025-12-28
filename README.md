# Algorithm and Data Structures - Final Project

This repository contains implementations of various algorithms and data structures in Python.

## Installation

```bash
pip install -r requirements.txt
```

## Tasks Overview

### Task 1: Singly Linked List Operations
Implementation of a singly linked list with three key operations:
- **Reverse**: Reverses the list by changing node references
- **Sort**: Sorts the list using insertion sort algorithm
- **Merge**: Merges two sorted lists into one sorted list

```bash
python task1.py
```

### Task 2: Pythagoras Tree Fractal
Recursive visualization of the Pythagoras tree fractal using turtle graphics.
User can specify the recursion level (recommended 5-15).

```bash
python task2.py [level]
# Example: python task2.py 10
```

### Task 3: Dijkstra's Algorithm
Implementation of Dijkstra's shortest path algorithm using Python's heapq module (binary heap) for optimal vertex selection.

```bash
python task3.py
```

### Task 4: Binary Heap Visualization
Visualizes a binary heap as a tree structure using networkx and matplotlib.
Converts array representation to tree nodes.

```bash
python task4.py
```

### Task 5: Tree Traversal Visualization
Visualizes BFS (Breadth-First Search) and DFS (Depth-First Search) tree traversals.
- Uses queue for BFS, stack for DFS (no recursion)
- Color gradient from dark to light shows traversal order

```bash
python task5.py
```

### Task 6: Greedy vs Dynamic Programming
Compares two approaches for the food selection problem (maximize calories within budget):
- **Greedy**: Selects items by best calories/cost ratio
- **Dynamic Programming**: Finds optimal solution using 0/1 knapsack approach

```bash
python task6.py
```

### Task 7: Monte Carlo Dice Simulation
Simulates rolling two dice and compares empirical probabilities with analytical calculations.

```bash
python task7.py
```

---

## Task 7: Conclusions - Monte Carlo vs Analytical Probabilities

### Analytical Probabilities for Two Dice

When rolling two fair six-sided dice, the possible sums range from 2 to 12. The analytical probabilities are:

| Sum | Combinations | Probability | Percentage |
|-----|-------------|-------------|------------|
| 2   | 1           | 1/36        | 2.78%      |
| 3   | 2           | 2/36        | 5.56%      |
| 4   | 3           | 3/36        | 8.33%      |
| 5   | 4           | 4/36        | 11.11%     |
| 6   | 5           | 5/36        | 13.89%     |
| 7   | 6           | 6/36        | 16.67%     |
| 8   | 5           | 5/36        | 13.89%     |
| 9   | 4           | 4/36        | 11.11%     |
| 10  | 3           | 3/36        | 8.33%      |
| 11  | 2           | 2/36        | 5.56%      |
| 12  | 1           | 1/36        | 2.78%      |

### Monte Carlo Results Analysis

The Monte Carlo simulation with 1,000,000 dice rolls produces results that closely match the analytical probabilities. Key findings:

1. **Accuracy**: The difference between Monte Carlo and analytical probabilities is typically less than 0.1% for each sum value with 1 million simulations.

2. **Distribution Shape**: The empirical distribution correctly shows:
   - Sum 7 has the highest probability (~16.67%) with 6 possible combinations
   - Sums 2 and 12 have the lowest probability (~2.78%) with only 1 combination each
   - The distribution is symmetric around sum 7

3. **Convergence**: As the number of simulations increases, Monte Carlo results converge to analytical values according to the Law of Large Numbers.

4. **Validation**: The Monte Carlo method successfully validates the theoretical probability calculations, demonstrating its effectiveness for estimating probabilities in scenarios where analytical solutions may be difficult to derive.

### Conclusion

The Monte Carlo simulation confirms the validity of analytical probability calculations for dice rolling. This method is particularly valuable when:
- Analytical solutions are complex or unavailable
- Validating theoretical calculations
- Exploring probabilistic behavior of systems

The close match between simulated and theoretical results demonstrates that Monte Carlo methods are reliable tools for probability estimation when sufficient samples are used.

