import requests 

def get_STL_Cardinals_update():
    url = "https://statsapi.mlb.com/api/v1/schedule"
    
    params = {
        
        "teamId": 138,
        "sportId": 1,
        "gameType": "R",
        "season": 2026,
        "date": "2026-04-25"

    }

    response = requests.get(url, params=params)
    data = response.json()
    # print(data) # Debugging line to check the structure of the response. see what we are getting back from the API request.

    if data["totalGames"] == 0:
        return "No Cards Game Yesterday."
    
    game = data["dates"][0]["games"][0]
    home = game["teams"]["home"]
    away = game["teams"]["away"]
    home_team = home["team"]["name"]
    away_team = away["team"]["name"]
    home_score = home["score"]
    away_score = away["score"]
    status = game["status"]["detailedState"]

    result = f"{away_team} @ {home_team}: {away_score}-{home_score} ({status})"
    return result
