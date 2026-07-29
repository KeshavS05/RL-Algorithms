"""k-armed bandit testbed (S&B Chapter 2).

SPEC
    k arms. q_star(a) ~ N(0, 1), drawn fresh per run.
    Reward for pulling arm a ~ N(q_star(a), 1).
    Nonstationary mode: each q_star(a) takes an independent random-walk
    step of N(0, 0.01^2) on every timestep.

DESIGN NOTE (do not skip)
    Put the RUNS axis inside the environment. q_star should have shape
    (n_runs, k); step() should take an action vector of shape (n_runs,)
    and return a reward vector of shape (n_runs,). Figure 2.6 is ~35
    parameter settings x 2000 runs x 1000 steps and Exercise 2.11 is
    200,000 steps -- serial Python loops will push you into cutting run
    counts, and low run counts are exactly how you draw wrong
    conclusions from noisy curves. NumPy only; torch buys nothing here.

    Also expose the optimal-action index per run. The "% optimal action"
    panel appears in four of the six Chapter 2 figures.
"""

# TODO
