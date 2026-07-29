"""Baird's Counterexample (S&B Example 11.1, Fig 11.1).

7 states, 8 features, a specific over-parameterized linear
representation. Behaviour policy picks the dashed action 6/7 of the
time; target policy always takes the solid action.

The point of this environment is that correct implementations DIVERGE.
If your weights converge, something is wrong. Keep the exact feature
matrix from Figure 11.1 in a comment.
"""

# TODO
