import pytest

from formula_solver import solve_linear, calculate_mean, calculate_sum_from_mean, calculate_time

def test_solve_linear():
    assert solve_linear(2, -4) == 2
    assert solve_linear(0, 0) == "Infinite solutions"
    assert solve_linear(0, 5) == "No solution"

def test_calculate_mean():
    assert calculate_mean([1, 2, 3, 4]) == 2.5
    assert calculate_mean([]) is None

def test_calculate_sum_from_mean():
    assert calculate_sum_from_mean(2.5, 4) == 10
    assert calculate_sum_from_mean(None, 4) is None
    assert calculate_sum_from_mean(2.5, 0) is None

def test_calculate_time():
    assert calculate_time(100, 20) == 5
    assert calculate_time(100, 0) is None
    assert calculate_time(100, -5) is None