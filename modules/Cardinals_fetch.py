# Pick up the requests from the specified date range. In this case, we are looking for yesterday's game. We can adjust the date range as needed.

import requests 
from datetime import date, timedelta 

def get_STL_Cardinals_update():
    url = "https://statsapi.mlb.com/api/v1/schedule"

# Define Parameters: Parameter definitions begin here. We are defining the parameters for the API request to get the schedule and results for the RedBirds. Adjust the parameters as needed to get the desired results.
    
    # Define the date range for the API request. We are looking for yesterday's game, so we will set the start and end dates to yesterday's date. Adjust the date range as needed to get the desired results.
    
    yesterday = date.today() - timedelta(days=1) #this is yesterday
    today = date.today() #this is today

    # Yesterday's Result parameters for the API request. We are looking for the Cardinals game that took place yesterday. Adjust the parameters as needed to get the desired results.
    
    past_params = {
        "teamId": 138,
        "sportId": 1,
        "gameType": "R",
        "season": yesterday.year,
        "date":str(yesterday)
    }

    # Today's Schedule parameters for the API request. We are looking for the Cardinals game that is scheduled for today. Adjust the parameters as needed to get the desired results.

    today_params = {
        "teamId": 138,
        "sportId": 1,
        "gameType": "R",
        "season": today.year,
        "date":str(today)
    }
    
########## im gonna need to change/add some of the info i want to fetch from MLB.


    past_paramsresponse = requests.get(url, params=past_params)
    past_data = past_paramsresponse.json()

    today_paramsresponse = requests.get(url, params=today_params)
    today_data = today_paramsresponse.json()
    

    #print(past_boxscore_data) #temporary debugging line and initial informational line to see what therequest is pulling from the API and what is getting sent back so that we can attach them to variables 

    #### print(data) #### Use this line for debugging. print the response from the above 2 lines to check the structure of the response. see what we are getting back from the API request.

# Build yesterday's result string. We are extracting the relevant information from the API response to create a string that summarizes yesterday's game. Adjust the information extracted as needed to get the desired summary.

    if past_data["totalGames"] == 0:
        return "No Cards Game Yesterday."
    else:
        game = past_data["dates"][0]["games"][0]
        game_Pk = game["gamePk"]

        boxscore_url = f"https://statsapi.mlb.com/api/v1/game/{game_Pk}/boxscore" 
        past_boxscore = requests.get(boxscore_url)
        past_boxscore_data = past_boxscore.json()

        home = game["teams"]["home"]
        away = game["teams"]["away"]
        home_team = home["team"]["name"]
        away_team = away["team"]["name"]
        home_score = home["score"]
        away_score = away["score"]
        status = game["status"]["detailedState"]
        past_boxscore_home = past_boxscore_data["teams"]["home"]["players"]
        past_boxscore_away = past_boxscore_data["teams"]["away"]["players"]
        all_players = {**past_boxscore_home, **past_boxscore_away}
        stl_batters = []
        
        #for players in all_players.values():
            #if players["parentTeamId"] != 138:
                #continue
            #if "hits" in players["stats"]["batting"]:
                #stl_batters.append({"name": players["person"]["fullName"],
                                    #"hits": players["stats"]["batting"]["hits"],
                                    #"atBats": players["stats"]["batting"]["atBats"]})
                                    #"avg": players["stats"]["batting"]["avg"],
                                    #"rbi": players["stats"]["batting"]["rbi"],
                                    #"runs": players["stats"]["batting"]["runs"],
                                    #"homeRuns": players["stats"]["batting"]["homeRuns"],
                                    #"strikOuts": players["stats"]["batting"]["strikOuts"],
                                    #"totalBases": players["stats"]["batting"]["totalBases"]})
                #print(stl_batters)

        if "Cardinals" in home_team: # Check to see if Cards were the home or away team
            cards_score = home_score # If Cards @ home
            opp_score = away_score # Opps have to be away
        else:
            cards_score = away_score 
            opp_score = home_score

        if cards_score > opp_score:
            W_L = "That's A RedBird Winner!♥️🙌🏾"
        else:
            W_L = "Birds Took a L ☹️"
        yesterday_result = f"Ayer: {away_team} @ {home_team}\n{status}: {away_score}-{home_score} {W_L}"


      #Build today's game string. We are extracting the relevant information from the API response to create a string that summarizes today's scheduled game. Adjust the information extracted as needed to get the desired summary.
    if today_data["totalGames"] == 0:
        return yesterday_result + "\nNo Cards Game Today."
    else: 
        game = today_data["dates"][0]["games"][0]
        home = game["teams"]["home"]
        away = game["teams"]["away"]
        today_home_team = home["team"]["name"]
        today_away_team = away["team"]["name"]
        today_home_score = home["score"]
        today_away_score = away["score"]
        game_time = game["gameDate"]
        status = game["status"]["detailedState"]
        today_status = status
        message = "Go RedBirds!❤️‍🔥🙌🏾" #custom message for in progress games
        message_scheduled = "Fly High RedBirds🙌🏾" #custom message for scheduled games
        
        if "Cardinals" in home_team: # Check to see if Cards were the home or away team
            cards_score = home_score # If Cards @ home
            opp_score = away_score # Opps have to be away
        else:
            cards_score = away_score 
            opp_score = home_score
        
        if cards_score > opp_score:
            today_W_L = "That's A RedBird Winner!♥️🙌🏾"
        else:
            today_W_L = "Birds Took a L ☹️"

        if "In Progress" in status: # Change message and output format depending on game status
            today_status = f"Hoy: {today_away_team} @ {today_home_team}\n{today_status}: {today_away_score}-{today_home_score}: {message}"
        elif "Pre-Game" in status:
            today_status = f"Hoy: {today_away_team} @ {today_home_team}\n{game_time} {message_scheduled}"
        else: today_status = f"Hoy: {today_away_team} @ {today_home_team}\n{today_status}: {today_away_score}-{today_home_score} {today_W_L}"
        
    return f"{yesterday_result}\n\n\n{today_status}"

print(get_STL_Cardinals_update())

