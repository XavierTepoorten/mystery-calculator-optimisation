# Mystery Calculator Puzzle – Optimization Model
This project models a classic "mystery calculator" card trick as an optimization problem.
Given a set of cards with fixed corner values, the goal is to determine which numbers
should appear on each card so that the trick works correctly.

The puzzle is formulated as a constraint satisfaction problem and solved using
a Mixed Integer Linear Program (MILP) in Gurobi.

## The Puzzle
A set of cards each has a number printed in the corner. A participant chooses
a number and indicates which cards contain that number. The performer then
adds the corner numbers of those cards to determine the chosen number.

The challenge is to construct the cards so that this process always works.

## Optimization Model
The puzzle can be formulated as a binary integer program.

Decision variables determine whether a number appears on a particular card.

Constraints enforce that the sum of the selected card values corresponds to
the chosen number.

The solver finds a feasible configuration of numbers across the cards that
satisfies all puzzle rules.

## Implementation
The model is implemented in Python using Gurobi.

Steps:
1. Define binary variables for number-card assignments
2. Add constraints representing the puzzle rules
3. Solve the feasibility model using Gurobi
4. Extract the resulting card layouts

## Results
The solver successfully generates a valid configuration of cards that allows
the mystery calculator trick to work for all possible numbers.

## Repository Structure
model/
    mystery_calculator_model.py
images/
    cards.png
README.md
