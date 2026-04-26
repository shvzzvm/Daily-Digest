import requests 
from datetime import date, timedelta # Pick up the requests from the specified date range. In this case, we are looking for yesterday's game. We can adjust the date range as needed.

def get_STL_Cardinals_update():
    url = "https://statsapi.mlb.com/api/v1/schedule"

    yesterday = date.today() - timedelta(days=1)

    params = {
        
        "teamId": 138,
        "sportId": 1,
        "gameType": "R",
        "season": yesterday.year,
        "date":str(yesterday)

    }

    response = requests.get(url, params=params)
    data = response.json()
    # print(data) # Use this for debugging. print the response from the above 2 lines to check the structure of the response. see what we are getting back from the API request.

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
