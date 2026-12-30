import pytest

from embeds import create_standings_embed, create_breakdown_embed


@pytest.fixture
def breakdown():
    return {
        "Celtics": {
            "wins": 45,
            "losses": 20,
            "points": 8,
            "cup_points": 5
        },
        "Spurs": {
            "wins": 60,
            "losses": 5,
            "points": 15,
            "cup_points": 0
        }
    }


# Standings tests

def test_standings_order():
    leaderboard = {
        "Ryan": 10,
        "Baron": 15,
        "Aaron": 5
    }

    embed = create_standings_embed(leaderboard)

    assert embed.fields[0].name == "🥇 Baron"
    assert embed.fields[1].name == "🥈 Ryan"
    assert embed.fields[2].name == "🥉 Aaron"


def test_standings_tie_first():
    leaderboard = {
        "Ryan": 10,
        "Baron": 10,
        "Aaron": 5
    }

    embed = create_standings_embed(leaderboard)

    assert embed.fields[0].name == "🥇 Ryan"
    assert embed.fields[1].name == "🥇 Baron"
    assert embed.fields[2].name == "🥉 Aaron"


def test_standings_tie_second():
    leaderboard = {
        "Ryan": 15,
        "Baron": 10,
        "Aaron": 10
    }

    embed = create_standings_embed(leaderboard)

    assert embed.fields[0].name == "🥇 Ryan"
    assert embed.fields[1].name == "🥈 Baron"
    assert embed.fields[2].name == "🥈 Aaron"


def test_standings_all_tied():
    leaderboard = {
        "Ryan": 10,
        "Baron": 10,
        "Aaron": 10
    }

    embed = create_standings_embed(leaderboard)

    assert embed.fields[0].name == "🥇 Ryan"
    assert embed.fields[1].name == "🥇 Baron"
    assert embed.fields[2].name == "🥇 Aaron"


def test_projected_standings():
    current = {
        "Ryan": 5,
        "Baron": 3,
        "Aaron": 1
    }

    projected = {
        "Ryan": 20,
        "Baron": 15,
        "Aaron": 10
    }

    embed = create_standings_embed(projected, current)

    assert embed.fields[0].value == "**20 pts** (+15)"
    assert embed.fields[1].value == "**15 pts** (+12)"
    assert embed.fields[2].value == "**10 pts** (+9)"


# Breakdown tests

def test_breakdown_total(breakdown):
    embed = create_breakdown_embed("Ryan", breakdown)

    assert embed.footer.text == "Total: 28 points"


def test_breakdown_order(breakdown):
    embed = create_breakdown_embed("Ryan", breakdown)

    assert embed.description.index("Spurs") < embed.description.index("Celtics")


def test_breakdown_cup_bonus(breakdown):
    embed = create_breakdown_embed("Ryan", breakdown)

    assert len(embed.fields) == 1
    assert embed.fields[0].name == "Bonuses"
    assert "Celtics" in embed.fields[0].value
    assert "+5 pts" in embed.fields[0].value


def test_breakdown_no_bonus(breakdown):
    breakdown["Celtics"]["cup_points"] = 0

    embed = create_breakdown_embed("Ryan", breakdown)

    assert len(embed.fields) == 0
    assert embed.footer.text == "Total: 23 points"


def test_projected_breakdown(breakdown):
    projected = {
        "Celtics": {
            "wins": 57,
            "losses": 25,
            "points": 12,
            "cup_points": 5
        },
        "Spurs": {
            "wins": 76,
            "losses": 6,
            "points": 15,
            "cup_points": 0
        }
    }

    embed = create_breakdown_embed("Ryan", projected, breakdown)

    assert "57 projected wins" in embed.description
    assert "76 projected wins" in embed.description
    assert "+4" in embed.description
    assert embed.footer.text == "Projected total: 32 pts (+4)"