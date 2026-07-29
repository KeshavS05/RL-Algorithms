# RL-Algorithms

From-scratch implementations of every algorithm in Sutton & Barto, *Reinforcement
Learning: An Introduction* (2nd edition, 2018), with the book's figures reproduced
from my own code.

**Definition of done for each algorithm: the figure matches.** Not "I read the
section and it made sense" — a curve on my screen that lands on top of the one in
the book. If it doesn't match, I didn't understand it.

---

## The organizing idea

These are not 40 unrelated algorithms. They are points in a product space, and
almost all of them are the same update rule

```
NewEstimate  <-  OldEstimate + StepSize * [ Target - OldEstimate ]
```

with a different choice of **Target**. The axes:

| Axis | Range |
|---|---|
| Backup **depth** | 1-step ←→ *n*-step ←→ Monte Carlo (λ interpolates continuously) |
| Backup **width** | sample ←→ expected / full (DP) |
| **Representation** | tabular ←→ linear FA ←→ nonlinear |
| **Task** | prediction ←→ control |
| **Policy** | on-policy ←→ off-policy |

| Algorithm | Depth | Width | Repr. | Task | Policy | Model? |
|---|---|---|---|---|---|---|
| Policy Evaluation | 1 | expected | tabular | pred | on | yes |
| Value Iteration | 1 | expected | tabular | ctrl | — | yes |
| First-visit MC | ∞ | sample | tabular | pred | on | no |
| Off-policy MC (WIS) | ∞ | sample | tabular | ctrl | off | no |
| TD(0) | 1 | sample | tabular | pred | on | no |
| Sarsa | 1 | sample | tabular | ctrl | on | no |
| Q-learning | 1 | sample | tabular | ctrl | off | no |
| Expected Sarsa | 1 | expected | tabular | ctrl | either | no |
| *n*-step Sarsa | *n* | sample | tabular | ctrl | on | no |
| Tree Backup | *n* | expected | tabular | ctrl | off | no |
| Dyna-Q | 1 | sample | tabular | ctrl | off | learned |
| Semi-gradient TD(0) | 1 | sample | linear | pred | on | no |
| Semi-gradient Sarsa | 1 | sample | linear | ctrl | on | no |
| Differential Sarsa | 1 | sample | linear | ctrl | on | no |
| TDC / GTD2 | 1 | sample | linear | pred | off | no |
| TD(λ) | λ | sample | linear | pred | on | no |
| True online TD(λ) | λ | sample | linear | pred | on | no |
| Sarsa(λ) | λ | sample | linear | ctrl | on | no |
| REINFORCE | ∞ | sample | linear π | ctrl | on | no |
| Actor–Critic | 1 | sample | linear π+v | ctrl | on | no |

*(Fill in the remaining rows as you go — completing this table is itself a
retrieval exercise.)*

---

## Layout

```
rlsb/envs/        environments, written once, imported everywhere
rlsb/common/      tile coding, feature bases, policies, plotting style
notebooks/chNN_*/ one notebook per algorithm — implementation + figures
notes/            derivations, the equation deck, per-chapter reflections
tests/            numerical regression tests against known values
assets/           generated figures (committed, linked from this README)
```

Two conventions worth stating, because they're the ones that pay off later:

**Environments are shared, algorithms are self-contained.** No `BaseAgent`, no
config system, no inheritance between algorithms. Each notebook contains its
entire learning loop so a reader can understand it in one screen. Environments
and tile coding are shared because otherwise the tile coder gets copy-pasted ten
times and the tenth copy has a bug.

**Environments expose two interfaces.** `reset()`/`step(a)` for sample-based
methods, and `dynamics()` returning the full `p(s',r|s,a)` for the DP chapter.
Decided on day one; retrofitting an exact model to five environments in week six
is miserable.

---

## Setup

```bash
pip install -e .
jupyter lab
```

Tile coding is vendored, not written: download `tiles3.py` from
[incompleteideas.net/tiles/tiles3.html](http://incompleteideas.net/tiles/tiles3.html)
into `rlsb/common/`.

---

## Progress

| Ch | Topic | Days | Notebooks | Figures | Status |
|---|---|---|---|---|---|
| 1 | Introduction | 0.5 | — | — | ⬜ |
| 2 | Multi-armed Bandits | 4 | 4 | 2.1–2.6, Ex 2.5, 2.11 | ⬜ |
| 3 | Finite MDPs | 2 | — (theory) | — | ⬜ |
| 4 | Dynamic Programming | 3 | 3 | 4.1–4.3 | ⬜ |
| 5 | Monte Carlo | 5 | 5 | 5.1–5.4, Ex 5.12 | ⬜ |
| 6 | Temporal-Difference | 4 | 5 | 6.2, 6.3, 6.5 | ⬜ |
| 7 | *n*-step Bootstrapping | 4 | 5 | 7.2, 7.4 | ⬜ |
| 8 | Planning & Learning | 5 | 5 | 8.2–8.5, 8.7 | ⬜ |
| 9 | On-policy Prediction w/ Approx | 7 | 4 | 9.1, 9.2, 9.5, 9.10 | ⬜ |
| 10 | On-policy Control w/ Approx | 5 | 3 | 10.1–10.5 | ⬜ |
| 11 | Off-policy Methods w/ Approx | 5 | 3 | 11.2, 11.5–11.7 | ⬜ |
| 12 | Eligibility Traces | 8 | 5 | 12.3, 12.6, 12.8, 12.10, 12.11 | ⬜ |
| 13 | Policy Gradient Methods | 5 | 3 | 13.1, 13.2 | ⬜ |
| 14–17 | Psych / neuro / apps | read | — | — | ⬜ |

~57 working days. Chapters 9 and 12 are where people quit — 9 because tile coding
is unglamorous, 12 because trace bugs are silent. The schedule reflects that.

---

## Figure gallery

*(populate as you go: image + link to the notebook that generated it)*

---

## Coverage

Every boxed pseudocode algorithm in the 2018 edition has a notebook. Five boxes
are folded into a sibling notebook rather than given their own file, because
they are a few lines' delta on the algorithm above them:

| Folded box | Lives in |
|---|---|
| *n*-step semi-gradient TD | `ch09/02_semigrad_td0` |
| Differential semi-gradient *n*-step Sarsa | `ch10/03_differential_sarsa` |
| True online Sarsa(λ) | `ch12/04_sarsa_lambda` |
| Actor–Critic w/ traces (episodic) | `ch13/03_actor_critic` |
| Actor–Critic w/ traces (continuing) | `ch13/03_actor_critic` |

Chapter 11's methods (TDC, GTD2, emphatic-TD) have no pseudocode boxes in the
book — they are given as equations only.
