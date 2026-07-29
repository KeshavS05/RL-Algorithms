"""Jack's Car Rental (S&B Example 4.2, Exercise 4.7).

Poisson request/return rates (3,4) at location 1 and (4,2) at location 2.
Max 20 cars per location, max 5 moved overnight at $2 each, $10 per rental.

The transition model is expensive -- precompute p(s',r|s,a) once and
cache it, or policy iteration will take minutes per sweep.
Truncate the Poisson somewhere sensible (~11) and document where.

Exercise 4.7 adds a free shuttle from location 1 and an overnight
parking cost. Implement it as a flag, not a second file.
"""

# TODO
