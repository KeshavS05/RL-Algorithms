"""Short Corridor with Switched Actions (S&B Example 13.1).

Four states. Actions are right/left, but in the second state their
effects are reversed. All states look identical to the agent, so the
policy must be a single stochastic action distribution.
Reward -1 per step.

Ground truth: the best stochastic policy takes 'right' with probability
~0.59 and achieves a value of about -11.6. Assert against that.
"""

# TODO
