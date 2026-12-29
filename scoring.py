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


def calculate_leaderboard(standings: dict, ownership: dict) -> dict:
    leaderboard = {}
    for owner, teams in ownership.items():
        points = 0

        for team in teams:
            points += regular_season_points(standings[team]["wins"])

        leaderboard[owner] = points
    
    return leaderboard

def calculate_breakdown(standings: dict, teams: list) -> dict:
    breakdown = {}

    for team in teams:
        wins = standings[team]["wins"]
        losses = standings[team]["losses"]

        breakdown[team] = {
            "wins": wins,
            "losses": losses,
            "points": regular_season_points(wins)
        }

    return breakdown

if __name__ == "__main__":
    from nba import get_standings
    from teams import TEAM_OWNERSHIP
    
    assert regular_season_points(60) == 15
    assert regular_season_points(59) == 12
    assert regular_season_points(45) == 8
    assert regular_season_points(20) == 1
    assert regular_season_points(19) == 0
    
    test_standings = {
        "Celtics": {"wins": 45},
        "Spurs": {"wins": 60},
        "Knicks": {"wins": 19}
    }

    test_ownership = {
        "Ryan": ["Celtics", "Spurs"],
        "Aaron": ["Knicks"]
    }

    assert calculate_leaderboard(test_standings, test_ownership) == {
        "Ryan": 23,
        "Aaron": 0
    }
    
    standings = get_standings()
    print(calculate_breakdown(standings, TEAM_OWNERSHIP["Ryan"]))

    print("All tests passed!")