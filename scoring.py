NBA_CUP_POINTS = 5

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


def calculate_leaderboard(
    standings: dict,
    ownership: dict,
    cup_winner: str | None = None
) -> dict:

    leaderboard = {}

    for owner, teams in ownership.items():
        points = 0

        for team in teams:
            points += regular_season_points(standings[team]["wins"])

        if cup_winner in teams:
            points += NBA_CUP_POINTS

        leaderboard[owner] = points

    return leaderboard

def calculate_breakdown(
    standings: dict,
    teams: list,
    cup_winner: str | None = None
) -> dict:

    breakdown = {}

    for team in teams:
        wins = standings[team]["wins"]
        losses = standings[team]["losses"]

        breakdown[team] = {
            "wins": wins,
            "losses": losses,
            "points": regular_season_points(wins),
            "cup_points": NBA_CUP_POINTS if team == cup_winner else 0
        }

    return breakdown

def project_standings(standings: dict) -> dict:
    projected = {}

    for team, record in standings.items():
        wins = record["wins"]
        losses = record["losses"]
        games_played = wins + losses

        if games_played == 0:
            projected_wins = 41
        else:
            projected_wins = round((wins / games_played) * 82)

        projected[team] = {
            "wins": projected_wins,
            "losses": 82 - projected_wins
        }

    return projected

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
    
    standings = get_standings()
    projected = project_standings(standings)

    print(calculate_leaderboard(standings, TEAM_OWNERSHIP))
    print(calculate_leaderboard(projected, TEAM_OWNERSHIP))

    print("All tests passed!")