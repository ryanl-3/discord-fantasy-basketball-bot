import pytest
from scoring import (
    regular_season_points,
    calculate_leaderboard,
    calculate_breakdown,
    project_standings,
)


@pytest.fixture
def standings():
    return {
        "Celtics": {"wins": 45, "losses": 20},
        "Spurs": {"wins": 60, "losses": 5},
        "Knicks": {"wins": 19, "losses": 46},
    }


@pytest.fixture
def ownership():
    return {
        "Ryan": ["Celtics", "Spurs"],
        "Aaron": ["Knicks"],
    }


@pytest.mark.parametrize("wins, expected", [
    (60, 15),
    (59, 12),
    (45, 8),
    (20, 1),
    (19, 0),
])
def test_regular_season_points(wins, expected):
    assert regular_season_points(wins) == expected


def test_leaderboard(standings, ownership):
    result = calculate_leaderboard(standings, ownership)

    assert result == {"Ryan": 23, "Aaron": 0}


def test_cup_bonus(standings, ownership):
    result = calculate_leaderboard(standings, ownership, "Celtics")

    assert result == {"Ryan": 28, "Aaron": 0}


def test_project_standings():
    records = {
        "Celtics": {"wins": 24, "losses": 8},
        "Spurs": {"wins": 28, "losses": 6},
        "Knicks": {"wins": 0, "losses": 0},
    }

    result = project_standings(records)

    assert result["Celtics"] == {"wins": 62, "losses": 20}
    assert result["Spurs"] == {"wins": 68, "losses": 14}
    assert result["Knicks"] == {"wins": 41, "losses": 41}


def test_calculate_breakdown(standings):
    result = calculate_breakdown(standings, ["Celtics"], "Celtics")

    assert result["Celtics"] == {
        "wins": 45,
        "losses": 20,
        "points": 8,
        "cup_points": 5
    }


def test_no_cup_bonus(standings):
    result = calculate_breakdown(standings, ["Celtics"], "Spurs")

    assert result["Celtics"]["cup_points"] == 0