# The Equation Deck

**Do not memorize this book.** There are roughly six load-bearing equations and
about a dozen derivations. Everything else is a variant that you can *rebuild* in
under a minute if you hold the skeleton. Memorizing 200 numbered equations is
both impossible and useless; reconstructing any of them from six is the actual
skill, and it is the skill you need in a paper-reading and paper-writing career.

---

## Tier 1 — The skeleton (six things, know cold, forever)

Everything else in the book hangs off these. You should be able to write all six
on a blank page in under three minutes, at any time, for the rest of your life.

1. **Return.** `G_t = R_{t+1} + γ R_{t+2} + γ² R_{t+3} + ...`  and the recursion
   `G_t = R_{t+1} + γ G_{t+1}`. (3.8, 3.9)
2. **Value functions.** `v_π(s) = E_π[G_t | S_t = s]`, `q_π(s,a) = E_π[G_t | S_t=s, A_t=a]`. (3.12, 3.13)
3. **Bellman expectation.** `v_π(s) = Σ_a π(a|s) Σ_{s',r} p(s',r|s,a)[r + γ v_π(s')]`. (3.14)
4. **Bellman optimality.** `v_*(s) = max_a Σ_{s',r} p(s',r|s,a)[r + γ v_*(s')]`. (3.19)
5. **The generic update.** `NewEstimate ← OldEstimate + StepSize [Target − OldEstimate]`. (2.4)
6. **The gradient form.** `w ← w + α [U_t − v̂(S_t,w)] ∇v̂(S_t,w)`. (9.7)

Numbers 5 and 6 are the whole book. Every tabular algorithm is a choice of
`Target` in (5); every approximate algorithm is a choice of `U_t` in (6).

---

## Tier 2 — The target table (the single most valuable page you will write)

One row per algorithm. Fill it in as you go; rebuild it from memory weekly. When
this table is complete and you can reproduce it blank, you know the book.

| Algorithm | Target `U_t` | Bootstraps | Needs model | On/off |
|---|---|---|---|---|
| MC | `G_t` | no | no | on |
| TD(0) | `R_{t+1} + γ V(S_{t+1})` | yes | no | on |
| *n*-step TD | `G_{t:t+n}` | yes | no | on |
| DP / expected | `Σ_{s',r} p(·)[r + γ V(s')]` | yes | yes | — |
| Sarsa | `R + γ Q(S',A')` | yes | no | on |
| Q-learning | `R + γ max_a Q(S',a)` | yes | no | off |
| Expected Sarsa | `R + γ Σ_a π(a|S') Q(S',a)` | yes | no | either |
| Tree Backup | *(fill in — 7.16)* | | | |
| λ-return | `G_t^λ` (12.2) | yes | no | on |
| TDC | *(fill in — 11.7)* | | | |
| REINFORCE | *(policy gradient, not a value target — note why this row breaks the pattern)* | | | |

The last row is important: Chapter 13 is where the "choose a target" frame stops
working, and noticing that is more valuable than any individual equation.

---

## Tier 3 — Derivations (do them on paper, once, properly)

These are not memorization targets. They are *reconstruction* targets: given the
setup, you should be able to rederive the result. Tick them off.

- [ ] Incremental sample mean → the update rule (2.3 → 2.4)
- [ ] Constant α as an exponential recency-weighted average (2.6)
- [ ] **Gradient bandit = exact stochastic gradient ascent** (end of 2.8) — the
      baseline-as-variance-reduction argument, which returns in 13.4
- [ ] Bellman expectation equation from the definition of `v_π` (3.14)
- [ ] Policy improvement theorem (4.7–4.9)
- [ ] Importance-sampling ratio: why the environment dynamics cancel (5.3)
- [ ] Why ordinary IS has unbounded variance on the Fig 5.4 MDP
- [ ] `E[max] ≥ max E[]` → maximization bias (6.7)
- [ ] Error-reduction property of the *n*-step return (7.3)
- [ ] Why semi-gradient TD is *semi*: which term is dropped, and (9.14)
- [ ] λ-return weighting sums to 1 (12.2) — and draw Fig 12.2 from memory
- [ ] Forward/backward view equivalence, and precisely how "approximate" it is
- [ ] **The policy gradient theorem** (13.5) — the most important derivation in
      the second half of the book, and the foundation of everything you use in
      your own work
- [ ] Any state-dependent baseline leaves the policy gradient unbiased (13.10–13.11)

---

## The method (what actually works)

**Retrieval, not review.** Rereading a derivation feels like learning and is
almost worthless. The operation that builds durable memory is *pulling the thing
out of your head onto a blank page and finding out where it breaks.* Rereading
tells you "yes, that looks right." Blank-page reconstruction tells you the truth.

Concretely, four habits:

**1. Blank-page warm-up, 10 minutes, before you read.**
Before opening the book each day, write Tier 1 from memory, plus every Tier 2 row
you have covered so far. Then check. This costs 10 minutes and is the single
highest-leverage thing on this page. Do not skip it on days you feel confident —
those are the days it tells you the most.

**2. The notebooks are the exam.**
Each notebook starts with a *Derive first* checklist for exactly this reason. If
you cannot write the update rule before looking at the pseudocode box, you are
not ready to implement it. Reading the box first and typing it in produces
working code and zero memory — this is the main way people finish this book
having learned nothing.

**3. Spaced repetition, but only for what you cannot derive.**
Anki, ~15 cards per chapter, no more. The card format matters:

- ❌ *"What is the Q-learning update?"* — recognition, low value
- ✅ *"Derive the exponential recency-weighting from a constant step size."*
- ✅ *"Sarsa and Q-learning differ in one symbol. Which, and why does it flip on/off-policy?"*
- ✅ *"Sketch the λ-return weighting decay and label the areas."*

If you can derive something in under 60 seconds, it does not need a card. Cards
are for the arbitrary bits: notation conventions, the exact form of the dutch
trace, the UCB constant's role. Roughly 150 cards for the whole book, not 800.

**4. Notation drills — the highest-yield 30 minutes in the entire book.**
S&B's notation is unusually consistent, and confusion here causes most
implementation bugs. Drill until automatic:

- `R_{t+1}` is the reward for action `A_t` — **not** `R_t`. Nearly every
  off-by-one bug in your Chapter 6 and 7 code will trace to this.
- Capital `S_t, A_t, R_t` are random variables; lowercase `s, a, r` are
  instances. Sums run over lowercase.
- `π(a|s)` is the policy; `p(s',r|s,a)` is the dynamics. Both are conditional
  distributions and it is easy to conflate them under the summation sign.
- `v` vs `V` vs `v̂`: true value, tabular estimate, parameterized approximation.
- Subscript `π` means "under policy π"; asterisk means optimal.

Read the *Summary of Notation* table at the front of the book properly, once,
and copy it out by hand. It feels like a waste of an hour. It is not.

---

## Per-chapter reflection

At the end of each chapter, in `notes/chNN.md`, write three things:

1. **The one sentence.** If you could keep only one idea from this chapter, what
   is it? (Ch 6: "you can learn from an estimate before you know the outcome.")
2. **What I got wrong.** Bugs, misread equations, wrong intuitions. This is the
   part you will actually reread.
3. **What connects backward.** Every chapter is a generalization of an earlier
   one. Name it explicitly. (Ch 13's baseline *is* Ch 2's baseline. Ch 12's λ
   *is* Ch 7's *n*, made continuous. Ch 9's semi-gradient TD *is* Ch 6's TD(0)
   with a parameterized value function.)

The third one is what turns a stack of 43 notebooks into understanding.
