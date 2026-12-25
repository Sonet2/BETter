import pytest
from scoring import calculate_points


@pytest.mark.parametrize("pred_home, pred_away, home, away, expected", [
    (2, 1, 2, 1, 3),  # dokładny wynik
    (1, 0, 2, 1, 1), # poprawny zwycięzca
    (0, 1, 2, 1, 0), # niepoprawny wynik
    (1,1,2,2,1) # remis
])
def test_calculate_points(pred_home, pred_away, home, away, expected):
    assert calculate_points(pred_home, pred_away, home, away) == expected