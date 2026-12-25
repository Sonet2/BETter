def calculate_points(pred_home: int, pred_away:int, home:int, away:int) -> int:

    if pred_home == home and pred_away == away: #dokładny wynik
        return 3
    pred_diff = pred_home - pred_away
    actual_diff = home - away
    same_winner = (
        (pred_diff > 0 and actual_diff > 0) or
        (pred_diff < 0 and actual_diff < 0) or
        (pred_diff == 0 and actual_diff == 0)
    )
    if same_winner: #poprawny zwycięzca
        return 1
    return 0 #niepoprawny wynik
        