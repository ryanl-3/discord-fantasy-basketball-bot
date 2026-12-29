TEAM_OWNERSHIP = {
    "Ryan": [
        "San Antonio Spurs",
        "Philadelphia 76ers",
        "Toronto Raptors",
        "Boston Celtics",
        "Cleveland Cavaliers",
        "Atlanta Hawks",
        "Portland Trail Blazers",
        "Phoenix Suns",
        "New Orleans Pelicans",
        "Milwaukee Bucks",
    ],
    "Baron": [
        "Oklahoma City Thunder",
        "Indiana Pacers",
        "Miami Heat",
        "Houston Rockets",
        "Los Angeles Lakers",
        "Washington Wizards",
        "Utah Jazz",
        "Memphis Grizzlies",
        "Brooklyn Nets",
        "Sacramento Kings",
    ],
    "Aaron": [
        "New York Knicks",
        "Minnesota Timberwolves",
        "Detroit Pistons",
        "Denver Nuggets",
        "Dallas Mavericks",
        "Orlando Magic",
        "Golden State Warriors",
        "Charlotte Hornets",
        "LA Clippers",
        "Chicago Bulls",
    ],
}


if __name__ == "__main__":
    from nba import get_standings

    standings = get_standings()
    
    owned_teams = [
        team
        for teams in TEAM_OWNERSHIP.values()
        for team in teams
    ]

    assert len(owned_teams) == 30
    assert len(set(owned_teams)) == 30
    assert set(owned_teams) == set(standings)
    assert all(len(teams) == 10 for teams in TEAM_OWNERSHIP.values())