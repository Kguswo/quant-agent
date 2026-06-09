import pytest

from quantagent.metrics import total_return, sharpe_ratio


def test_total_return_compounds():
    # +10% then +10% is +21%, not +20%, because gains compound.
    assert total_return([0.1, 0.1]) == pytest.approx(0.21)


def test_total_return_empty_is_zero():
    assert total_return([]) == 0.0


def test_total_return_handles_loss_asymmetry():
    # +50% then -50% leaves you down 25%, a trap worth encoding in a test.
    assert total_return([0.5, -0.5]) == pytest.approx(-0.25)


def test_sharpe_empty_is_zero():
    assert sharpe_ratio([]) == 0.0


def test_sharpe_no_variation_is_zero():
    # Constant returns mean zero volatility. Guard against divide-by-zero.
    assert sharpe_ratio([0.01, 0.01, 0.01]) == 0.0


def test_sharpe_annualized_value():
    returns = [0.01, -0.005, 0.02, 0.0, 0.015]
    assert sharpe_ratio(returns) == pytest.approx(13.694, abs=0.01)
