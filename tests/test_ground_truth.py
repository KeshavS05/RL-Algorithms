"""Numerical regression tests.

One assertion per chapter against a value you can verify independently of
your own code. Ten cheap assertions catch the sign errors that otherwise
cost an afternoon -- and they are the difference between a repo that looks
rigorous and one that is.

Fill these in as you complete each chapter.
"""
import numpy as np
import pytest


@pytest.mark.skip(reason="ch04")
def test_gridworld_4x4_policy_evaluation():
    """Fig 4.1: under the equiprobable random policy, the states adjacent to
    the corners converge to -14 and the centre states to -20 and -22."""


@pytest.mark.skip(reason="ch06")
def test_random_walk_5_true_values():
    """The 5-state random walk has true values 1/6 .. 5/6. Any prediction
    method should approach these; the analytic solver must hit them exactly."""


@pytest.mark.skip(reason="ch09")
def test_random_walk_1000_true_values_solve():
    """Solve the linear system rather than simulating -- the RMS-error plots
    in Ch 9 and 12 are only meaningful if the targets are exact."""


@pytest.mark.skip(reason="ch11")
def test_baird_diverges():
    """Baird's counterexample MUST diverge under semi-gradient off-policy TD.
    Assert that ||w|| exceeds some large threshold within N sweeps. A passing
    'convergence' here means the implementation is wrong."""


@pytest.mark.skip(reason="ch12")
def test_true_online_matches_offline_lambda_return():
    """The load-bearing test of Chapter 12. True online TD(lambda) must match
    the offline lambda-return algorithm's weight vector exactly in the offline
    case. Write this test BEFORE the implementation -- traces fail silently."""


@pytest.mark.skip(reason="ch13")
def test_short_corridor_optimal_stochastic_value():
    """The best stochastic policy on the short corridor takes 'right' with
    probability ~0.59 for a value of about -11.6. Verify by direct evaluation
    over a grid of p, independently of REINFORCE."""
