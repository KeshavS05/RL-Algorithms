"""Random walk chains (S&B Chapters 6, 7, 9, 12).

    n=5   two-sided, reward 1 on the right terminal only.
          True values are 1/6, 2/6, 3/6, 4/6, 5/6 -- use these as a
          hard assertion in tests/.
    n=19  reward -1 left, +1 right, gamma=1. The workhorse for Fig 7.2
          and all of Chapter 12.
    n=1000 actions jump uniformly to one of the 100 nearest states on
          either side (Example 9.1). Needed for Ch 9.

Compute true values analytically (solve the linear system) rather than
by simulation -- your RMS-error plots depend on them being exact.
"""

# TODO
