"""Gridworld family (S&B Chapters 3, 4, 6, 7, 8).

One class, several configs. Build it once and it carries you through
half the book:
    - 4x4 undiscounted gridworld       (Example 4.1, Fig 4.1)
    - 5x5 with special states A, B     (Example 3.5, Fig 3.2)
    - Windy gridworld 7x10             (Example 6.5)
    - Cliff walking 4x12               (Example 6.6)
    - Dyna maze 6x9 + blocking/shortcut variants (Ch 8)

TWO INTERFACES ARE REQUIRED
    step(a) / reset()  -- for MC, TD, n-step, planning
    dynamics()         -- full p(s', r | s, a) for the DP chapter

Decide this on day one. Retrofitting an exact model to five environments
in week six is miserable.
"""

# TODO
