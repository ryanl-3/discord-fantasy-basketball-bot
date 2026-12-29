import requests
from functools import cache

URL = "https://site.api.espn.com/apis/v2/sports/basketball/nba/standings"

SCOREBOARD_URL = (
    "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard"
)


def get_standings():
    response = requests.get(URL, timeout=10)

    print(response.status_code)

    #Http error handling
    response.raise_for_status()

    data = response.json()

    team_records = {}
    for conference in data["children"]:
        for entry in conference["standings"]["entries"]:
            team = entry["team"]["displayName"]
            wins = None
            losses = None
            
            for stat in entry["stats"]:
                if stat["name"] == "wins":
                    wins = int(stat["value"])
                
                if stat["name"] == "losses":
                    losses = int(stat["value"])   
                    
            if wins is None or losses is None:
                raise ValueError(f"Missing statistics for {team}") 
            
            team_records[team] = {"wins": wins, "losses": losses}

    # print(team_records)
    return team_records

def get_scoreboard(date: str) -> dict:
    params = {"dates": date}

    response = requests.get(
        SCOREBOARD_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    return response.json()

@cache
def get_cup_winner() -> str | None:
    scoreboard = get_scoreboard("20261211")

    for event in scoreboard["events"]:
        if not event["status"]["type"]["completed"]:
            continue

        for competition in event["competitions"]:
            is_championship = any(
                note.get("headline") == "NBA Cup Championship"
                for note in competition.get("notes", [])
            )

            if not is_championship:
                continue

            for competitor in competition["competitors"]:
                if competitor.get("winner"):
                    return competitor["team"]["displayName"]

    return None

if __name__ == "__main__":
    print(get_cup_winner())
    print(get_cup_winner())
    print(get_cup_winner())

    print(get_cup_winner.cache_info())