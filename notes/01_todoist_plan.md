# Todoist Plan — Sutton & Barto

**Project:** `RL / Sutton & Barto`
**Sections:** one per chapter.
**Labels:** `@read` `@derive` `@code` `@figure` `@review`
**Priority:** p1 = the thing that must not slip, p3 = default, p4 = optional.

Day numbers are *working days from start*, not calendar days. Anchor Day 1 to
whenever you begin and let Todoist's dates follow.

**Load one chapter at a time.** A 13-chapter task tree goes stale by week three
and then you are managing a plan instead of executing one.

---

## Recurring (create these first)

- [ ] **Blank-page warm-up** — write Tier 1 + the target table so far from memory, then check @review p1 — *every weekday*
- [ ] **Weekly reconstruction** — rebuild the full target table, clear Anki backlog, backfill `notes/00_equation_deck.md` @review p1 — *every Sunday*
- [ ] **Generate next chapter's tasks** @review p2 — *every Sunday*

---

## Ch 1 — Introduction (0.5 d) · Day 1

- [ ] Read §1.5 (tic-tac-toe) and §1.7 (history) only @read p3
- [ ] Copy the *Summary of Notation* table out by hand @derive p1
- [ ] Skim §1.1–1.4, §1.6. Do **not** implement tic-tac-toe @read p4

---

## Ch 2 — Multi-armed Bandits (4 d) · Days 1–5

- [ ] **Read Ch 2** §2.1–2.10, skip the pseudocode box on first pass @read p2 — Day 1
- [ ] Derive: incremental sample mean → update rule (2.3 → 2.4) @derive p1
- [ ] Derive: constant α as exponential recency-weighted average (2.6) @derive p1
- [ ] Derive: **gradient bandit = exact stochastic gradient ascent** (end §2.8) @derive p1
- [ ] Build `envs/bandit.py` — vectorize the *runs* axis @code p1 — Day 2
- [ ] `ch02/01` ε-greedy — Fig 2.1 (env smoke test) @figure p2
- [ ] `ch02/01` Fig 2.2 — ε ∈ {0, 0.01, 0.1}, 2000×1000 @figure p1
- [ ] `ch02/01` Fig 2.3 — optimistic init @figure p2
- [ ] `ch02/01` **Ex 2.5** — nonstationary, sample-avg vs α=0.1 @figure p1 — Day 3
- [ ] `ch02/02` UCB — Fig 2.4 (watch the t=k+1 spike) @figure p2
- [ ] `ch02/03` gradient bandit — Fig 2.5, q*~N(4,1) @figure p2 — Day 4
- [ ] `ch02/04` **Fig 2.6** parameter study — write it as a reusable sweep harness @figure p1 — Day 5
- [ ] `ch02/04` **Ex 2.11** nonstationary parameter study, 200k steps @figure p1
- [ ] Close chapter: `notes/ch02.md` — one sentence, what I got wrong, what connects @review p1

---

## Ch 3 — Finite MDPs (2 d) · Days 6–7 · *no code*

- [ ] **Read Ch 3** §3.1–3.8, carefully. This defines every symbol for 300 pages @read p1 — Day 6
- [ ] Derive: Bellman expectation equation for v_π from the definition (3.14) @derive p1
- [ ] Derive: Bellman optimality for v* and q* (3.19, 3.20) @derive p1
- [ ] Notation drill: R_{t+1} vs R_t; S/s; π(a|s) vs p(s',r|s,a); v/V/v̂ @derive p1 — Day 7
- [ ] Ex 3.11, 3.17, 3.19 (relations between v and q) @derive p2
- [ ] Write Tier 1 of the equation deck from memory, checked @review p1
- [ ] Close chapter: `notes/ch03.md` @review p2

---

## Ch 4 — Dynamic Programming (3 d) · Days 8–10

- [ ] **Read Ch 4** §4.1–4.8 @read p2 — Day 8
- [ ] Derive: policy improvement theorem (4.7–4.9) @derive p1
- [ ] Build `envs/gridworld.py` with **both** `step()` and `dynamics()` @code p1
- [ ] `ch04/01` Fig 4.1 — policy evaluation, k = 0,1,2,3,10,∞ @figure p2 — Day 9
- [ ] Build `envs/car_rental.py` — cache the transition model @code p2
- [ ] `ch04/02` Fig 4.2 — policy iteration, π₀…π₄ + v surface @figure p2
- [ ] `ch04/02` **Ex 4.7** — free shuttle + parking cost @figure p2 — Day 10
- [ ] `ch04/03` Fig 4.3 — gambler's problem; document your tie-break @figure p2
- [ ] `ch04/03` Ex 4.9 — p_h = 0.25 and 0.55 @figure p3
- [ ] Test: 4×4 gridworld converges to −14 / −20 / −22 @code p2
- [ ] Close chapter: `notes/ch04.md` @review p1

---

## Ch 5 — Monte Carlo (5 d) · Days 11–15

- [ ] **Read Ch 5** §5.1–5.10 @read p2 — Day 11
- [ ] Derive: importance-sampling ratio, why dynamics cancel (5.3) @derive p1
- [ ] Derive: why ordinary IS has unbounded variance on the Fig 5.4 MDP @derive p1
- [ ] Build `envs/blackjack.py` @code p2 — Day 12
- [ ] `ch05/01` Fig 5.1 — v_π after 10k and 500k episodes, 4 panels @figure p2
- [ ] `ch05/02` Fig 5.2 — MC ES optimal policy + v* @figure p2 — Day 13
- [ ] `ch05/03` on-policy ε-soft control, learning curve + policy @figure p3
- [ ] `ch05/04` **Fig 5.3** — ordinary vs weighted IS, MSE @figure p1 — Day 14
- [ ] `ch05/04` **Fig 5.4** — ordinary IS must *not* converge @figure p1
- [ ] Build `envs/racetrack.py` — both layouts from Fig 5.5 @code p3 — Day 15
- [ ] `ch05/05` off-policy MC control — trajectories + episode length @figure p3
- [ ] Close chapter: `notes/ch05.md` @review p1

---

## Ch 6 — Temporal-Difference Learning (4 d) · Days 16–19

- [ ] **Read Ch 6** §6.1–6.9 @read p2 — Day 16
- [ ] Derive: E[max] ≥ max E[] → maximization bias @derive p1
- [ ] Work Example 6.4 (the A,B batch problem) by hand before coding @derive p1
- [ ] Build `envs/random_walk.py` (n=5 and n=19) + analytic true values @code p1
- [ ] `ch06/01` Fig 6.2 — TD(0) vs MC, values and RMS error @figure p1 — Day 17
- [ ] `ch06/01` Fig 6.3 — **batch updating**, TD vs MC @figure p1
- [ ] `ch06/02` Example 6.5 — windy gridworld, Sarsa @figure p2 — Day 18
- [ ] `ch06/03` Example 6.6 — cliff walking, Sarsa vs Q-learning @figure p1
- [ ] `ch06/04` Fig 6.3(b) — interim/asymptotic vs α, all three methods @figure p2 — Day 19
- [ ] `ch06/05` Fig 6.5 — Double Q-learning, 10k runs @figure p2
- [ ] Test: 5-state random walk hits 1/6 … 5/6 @code p2
- [ ] Close chapter: `notes/ch06.md` @review p1

---

## Ch 7 — n-step Bootstrapping (4 d) · Days 20–23

- [ ] **Read Ch 7** §7.1–7.7 @read p2 — Day 20
- [ ] Derive: error-reduction property of the n-step return (7.3) @derive p1
- [ ] `ch07/01` **Fig 7.2** — RMS vs α for n ∈ {1…512}, 19-state walk @figure p1 — Day 21
- [ ] `ch07/02` Fig 7.4 — n-step Sarsa credit propagation arrows @figure p2
- [ ] `ch07/03` off-policy n-step Sarsa — error + update variance vs n @figure p2 — Day 22
- [ ] `ch07/04` Tree Backup vs off-policy n-step Sarsa @figure p2
- [ ] `ch07/05` **n-step Q(σ)** — assert σ=1 ≡ Sarsa, σ=0 ≡ Tree Backup @figure p1 — Day 23
- [ ] Write the reduction table: every tabular multi-step method as a Q(σ) special case @review p2
- [ ] Close chapter: `notes/ch07.md` @review p1

---

## Ch 8 — Planning and Learning (5 d) · Days 24–28

- [ ] **Read Ch 8** §8.1–8.6 properly; §8.7–8.11 skim @read p2 — Day 24
- [ ] Add Dyna maze + blocking + shortcut configs to `gridworld.py` @code p2
- [ ] `ch08/01` Fig 8.2 — Dyna-Q, n ∈ {0, 5, 50} @figure p1 — Day 25
- [ ] `ch08/01` Fig 8.3 — policy after 2 episodes, n=0 vs n=50 @figure p2
- [ ] `ch08/02` Fig 8.4 — blocking maze @figure p2 — Day 26
- [ ] `ch08/02` **Fig 8.5** — shortcut maze; plain Dyna-Q must fail @figure p1
- [ ] `ch08/03` prioritized sweeping — updates vs maze size, log-log @figure p2 — Day 27
- [ ] `ch08/04` Fig 8.7 — expected vs sample updates @figure p3
- [ ] `ch08/05` MCTS on tic-tac-toe — optional @figure p4 — Day 28
- [ ] Close chapter + **Part I retrospective**: fill the full target table @review p1

---

## Ch 9 — On-policy Prediction with Approximation (7 d) · Days 29–35

> The first attrition point. Budget the full week; do not compress it.

- [ ] **Read** §9.1–9.5 @read p1 — Day 29
- [ ] Derive: the semi-gradient dropped term, and the bound (9.14) @derive p1
- [ ] **Read** §9.6, §9.8; skim §9.7, §9.9–9.12 @read p2 — Day 30
- [ ] Build `envs/random_walk.py` 1000-state variant + analytic solve @code p1
- [ ] `ch09/01` Fig 9.1 — gradient MC, state aggregation, + μ(s) @figure p2 — Day 31
- [ ] `ch09/02` Fig 9.2 — semi-gradient TD; note the TD ≠ MC fixed point @figure p1 — Day 32
- [ ] `ch09/02` Fig 9.2(b) — n-step semi-gradient TD, RMS vs α @figure p2
- [ ] **Vendor `tiles3.py`** from incompleteideas.net — do not rewrite @code p1 — Day 33
- [ ] `ch09/03` Fig 9.5 — Fourier vs polynomial basis @figure p2
- [ ] `ch09/03` Fig 9.10 — feature width effect @figure p3 — Day 34
- [ ] `ch09/03` Fig 9.11 — asymmetric tiling offsets, drawn @figure p3
- [ ] `ch09/04` LSTD vs semi-gradient TD — samples and wall-clock @figure p3 — Day 35
- [ ] Close chapter: `notes/ch09.md` @review p1

---

## Ch 10 — On-policy Control with Approximation (5 d) · Days 36–40

- [ ] **Read** §10.1–10.3 @read p2 — Day 36
- [ ] **Read §10.4** and write a paragraph on whether you buy the argument @read p1
- [ ] Build `envs/mountain_car.py` — book dynamics, not Gymnasium's @code p1 — Day 37
- [ ] Smoke test: verify q̂ can represent a hand-coded good policy @code p1
- [ ] `ch10/01` Fig 10.1 — cost-to-go surfaces at 5 checkpoints @figure p2 — Day 38
- [ ] `ch10/01` Fig 10.2 — learning curves, 3 α values, 100 runs @figure p1
- [ ] `ch10/02` Figs 10.3, 10.4 — 1-step vs 8-step, (n, α) sweep @figure p2 — Day 39
- [ ] Build `envs/access_control.py` @code p2 — Day 40
- [ ] `ch10/03` Fig 10.5 — differential semi-gradient Sarsa @figure p2
- [ ] Close chapter: `notes/ch10.md` @review p1

---

## Ch 11 — Off-policy Methods with Approximation (5 d) · Days 41–45

> Most theoretical chapter. Partial understanding of §11.4–11.6 on a first pass
> is the expected outcome, not a failure.

- [ ] **Read** §11.1–11.3 @read p1 — Day 41
- [ ] Derive: state the deadly triad and which two-of-three are safe @derive p1
- [ ] Build `envs/baird.py` — exact feature matrix from Fig 11.1 @code p1 — Day 42
- [ ] `ch11/01` **Fig 11.2** — weights must diverge @figure p1
- [ ] `ch11/01` Triad ablation — disable each leg in turn, confirm each fixes it @figure p1 — Day 43
- [ ] **Read** §11.4, §11.6 for the ideas; §11.5 derivations optional @read p2 — Day 44
- [ ] `ch11/02` Figs 11.5, 11.6 — TDC converges on Baird's @figure p2
- [ ] **Read** §11.7–11.10 @read p2 — Day 45
- [ ] `ch11/03` Fig 11.7 — expected emphatic-TD @figure p3
- [ ] Close chapter: `notes/ch11.md` @review p1

---

## Ch 12 — Eligibility Traces (8 d) · Days 46–53

> The second attrition point. Trace bugs are **silent** — write the tests first.

- [ ] **Read** §12.1–12.2 @read p1 — Day 46
- [ ] Draw Fig 12.2 (λ-return weighting) from memory; prove weights sum to 1 @derive p1
- [ ] `ch12/01` **Fig 12.3** — offline λ-return, RMS vs α per λ @figure p1 — Day 47
- [ ] `ch12/02` **Fig 12.6** — TD(λ); confirm it is *worse* than 12.3 @figure p1 — Day 48
- [ ] **Read** §12.3–12.5 (online λ-return, dutch traces) @read p1 — Day 49
- [ ] Derive: the dutch trace and true online TD(λ) update (12.10–12.11) @derive p1
- [ ] **Write the test first**: true online ≡ offline λ-return, numerically @code p1 — Day 50
- [ ] `ch12/03` Fig 12.8 — true online TD(λ) @figure p1
- [ ] **Read** §12.6–12.7 @read p2 — Day 51
- [ ] `ch12/04` Fig 12.10 — Sarsa(λ) on Mountain Car, (λ, α) sweep @figure p2 — Day 52
- [ ] `ch12/04` Fig 12.11 — replacing vs true online vs n-step Sarsa @figure p2
- [ ] **Read** §12.8–12.13; §12.9, §12.11 read-only @read p3 — Day 53
- [ ] `ch12/05` Watkins's Q(λ) vs Tree-Backup(λ); sweep ε @figure p3
- [ ] Close chapter: `notes/ch12.md` @review p1

---

## Ch 13 — Policy Gradient Methods (5 d) · Days 54–58

- [ ] **Read** §13.1–13.2 @read p1 — Day 54
- [ ] Derive: **the policy gradient theorem** (13.5). Non-negotiable @derive p1
- [ ] Derive: any state-dependent baseline leaves the gradient unbiased (13.10–13.11) @derive p1
- [ ] Connect explicitly back to the §2.8 gradient-bandit baseline @review p1
- [ ] Build `envs/short_corridor.py`; compute the p≈0.59 / v≈−11.6 optimum @code p1 — Day 55
- [ ] **Read** §13.3–13.4 @read p2
- [ ] `ch13/01` **Fig 13.1** — REINFORCE, 3 α values, 100 runs @figure p1 — Day 56
- [ ] `ch13/02` **Fig 13.2** — REINFORCE with baseline @figure p1 — Day 57
- [ ] **Read** §13.5–13.8 @read p2
- [ ] `ch13/03` actor–critic vs REINFORCE+baseline vs REINFORCE @figure p2 — Day 58
- [ ] `ch13/03` Write the lineage paragraph: this file + a network = A2C/PPO/SAC @review p1
- [ ] Close chapter: `notes/ch13.md` @review p1

---

## Close-out · Days 59–60

- [ ] Read Ch 14–17 (psychology, neuroscience, applications, frontiers) — no code @read p3
- [ ] Reconstruct the **complete** target table from a blank page @review p1
- [ ] Populate the README figure gallery @code p2
- [ ] Write the retrospective: which three chapters actually changed how you think @review p2
