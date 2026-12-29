WIN_THRESHOLDS = [
    (60, 15),
    (55, 12),
    (50, 10),
    (45, 8),
    (40, 6),
    (35, 4),
    (30, 3),
    (25, 2),
    (20, 1),
    (0, 0),
]

def regular_season_points(wins: int) -> int:
    for num_wins, points in WIN_THRESHOLDS:
        if wins >= num_wins:
            return points
    return 0

if __name__ == "__main__":
    assert regular_season_points(60) == 15
    assert regular_season_points(59) == 12
    assert regular_season_points(45) == 8
    assert regular_season_points(20) == 1
    assert regular_season_points(19) == 0

    print("All tests passed!")