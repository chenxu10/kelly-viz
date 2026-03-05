"""Tests for Kelly growth rate module."""

import numpy as np
from kelly_growth import kelly_growth, kelly_optimal


def test_kelly_growth_at_zero():
    """G(0) should be 0 for all p."""
    for p in [0, 0.3, 0.5]:
        g = kelly_growth(0, p)
        assert abs(g) < 0.01  # Allow small tolerance due to clipping


def test_kelly_optimal_no_edge():
    """When p=0.5 (fair game), Kelly = 0."""
    assert kelly_optimal(0.5) == 0


def test_kelly_optimal_sure_win():
    """When p=0 (always win), Kelly = 1 (bet everything)."""
    assert kelly_optimal(0) == 1


def test_kelly_optimal_formula():
    """Kelly optimal should be 1-2p."""
    for p in [0, 0.1, 0.2, 0.3, 0.4]:
        assert abs(kelly_optimal(p) - (1 - 2*p)) < 1e-10


def test_growth_max_at_kelly():
    """Growth rate should be maximized at Kelly optimal."""
    p = 0.3
    l_star = kelly_optimal(p)
    g_star = kelly_growth(l_star, p)
    
    # Check nearby points are lower
    for dl in [-0.1, -0.05, 0.05, 0.1]:
        if 0 < l_star + dl < 1:
            g_near = kelly_growth(l_star + dl, p)
            assert g_near <= g_star + 1e-6


def test_negative_growth_when_overbet():
    """When betting beyond Kelly, growth becomes negative."""
    p = 0.3
    l_over = 0.9  # Way over Kelly (which is 0.4)
    g = kelly_growth(l_over, p)
    assert g < 0


def test_fair_coin_zero_growth():
    """p=0.5 (fair coin) should have G(l) ≤ 0 for all l."""
    l_test = np.linspace(0.1, 0.9, 9)
    for l in l_test:
        assert kelly_growth(l, 0.5) <= 1e-10

