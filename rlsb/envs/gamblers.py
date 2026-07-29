"""Gambler's Problem (S&B Example 4.3, Exercise 4.9).

States 1..99 (capital), actions 0..min(s, 100-s) (stake).
Reward 1 on reaching 100, 0 otherwise. Undiscounted.
p_h configurable (0.4 in the book; 0.25 and 0.55 in Ex 4.9).

The optimal policy figure is famously sensitive to argmax tie-breaking.
Document which convention you use.
"""

# TODO
