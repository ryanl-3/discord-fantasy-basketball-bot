import requests

URL = "https://site.api.espn.com/apis/v2/sports/basketball/nba/standings"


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

if __name__ == "__main__":
    standings = get_standings()
    print(len(standings))
    print(standings)