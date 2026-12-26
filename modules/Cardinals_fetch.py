# Pick up the requests from the specified date range. In this case, we are looking for yesterday's game. We can adjust the date range as needed.

import requests  # imports the requests library so we can fetch data from the web
from datetime import date, datetime, timedelta  # imports date and timedelta from Python's datetime module for working with dates
from zoneinfo import ZoneInfo  # imports ZoneInfo for timezone handling

# Define Parameters: 
#Parameter definitions begin here. We are defining the parameters for the API request to get the schedule and results for the RedBirds. Adjust the parameters as needed to get the desired results.

#Fetches yesterday's Cardinals game data from the MLB API.

def fetch_yesterday_data(url):
    # Define the date range for the API request. We are looking for yesterday's game, so we will set the start and end dates to yesterday's date. Adjust the date range as needed to get the desired results.

    yesterday = date.today() - timedelta(days=1)  # this is yesterday

    # Yesterday's Result parameters for the API request. We are looking for the Cardinals game that took place yesterday. Adjust the parameters as needed to get the desired results.

    past_params = {     # Parameters for yesterday's game.
        "teamId": 138,  # The ID for the St. Louis Cardinals
        "sportId": 1,   # The ID for the sport (MLB)
        "gameType": "R",    # The type of game (Regular Season)
        "season": yesterday.year,   # The season
        "date": str(yesterday)   # The date of the game
    }

    past_paramsresponse = requests.get(url, params=past_params, timeout=15)     # Make the API request for yesterday's game
    past_data = past_paramsresponse.json()                          # Parse the JSON response
    #print(past_data) #temporary debugging line — print to check the structure of the API response

    return past_data

#Fetches today's Cardinals game data from the MLB API.

def fetch_today_data(url):     

    # Define the date range for the API request. We are looking for today's game, so we will set the date to today. Adjust the date range as needed to get the desired results.

    today = date.today()  # this is today

    # Today's Schedule parameters for the API request. We are looking for the Cardinals game that is scheduled for today. Adjust the parameters as needed to get the desired results.

    today_params = {    # Parameters for today's game.
        "teamId": 138,  # The ID for the St. Louis Cardinals
        "sportId": 1,   # The ID for the sport (MLB)
        "gameType": "R",    # The type of game (Regular Season)
        "season": today.year,   # The season
        "date": str(today)   # The date of the game
    }

    today_paramsresponse = requests.get(url, params=today_params, timeout=15)   # Make the API request for today's game
    today_data = today_paramsresponse.json()                        # Parse the JSON response
    #print(today_data) #Use this line for debugging. print the response from the above 2 lines to check the structure of the response. see what we are getting back from the API request.

    return today_data

# Function to fetch the latest update for the St. Louis Cardinals

def get_STL_Cardinals_update(): 
    url = "https://statsapi.mlb.com/api/v1/schedule"    # The URL for the MLB API endpoint

    past_data = fetch_yesterday_data(url)   # Fetch yesterday's game data
    today_data = fetch_today_data(url)      # Fetch today's game data

# Build yesterday's result string. We are extracting the relevant information from the API response to create a string that summarizes yesterday's game. Adjust the information extracted as needed to get the desired summary.

    if past_data["totalGames"] == 0 and today_data["totalGames"] == 0:  # Off-season or a break in the schedule
        return None     # Nothing to report, so main.py leaves the Cardinals out

    if past_data["totalGames"] == 0:    # If there are no games for yesterday
        yesterday_result = "Ayer:\nNo Cards Game Yesterday."   # Save the message and keep going, so today's game still shows
    else:                                       # If there are games for yesterday
        game = past_data["dates"][0]["games"][0]    # Get the first game from the list of games
        game_Pk = game["gamePk"]                     # Get the game ID

        boxscore_url = f"https://statsapi.mlb.com/api/v1/game/{game_Pk}/boxscore" # Build the URL for the boxscore
        past_boxscore = requests.get(boxscore_url, timeout=15)      # Make the API request for the boxscore
        past_boxscore_data = past_boxscore.json()       # Parse the JSON response

        #print(past_boxscore_data) # Use this line for debugging. print the response from the above 2 lines to check the structure of the boxscore response. see what we are getting back from the API request.

        home = game["teams"]["home"]                    # Get the home team
        away = game["teams"]["away"]                    # Get the away team
        home_team = home["team"]["name"]            # Get the home team name
        away_team = away["team"]["name"]            # Get the away team name
        home_score = home.get("score", 0)                  # Get the home team score
        away_score = away.get("score", 0)                  # Get the away team score
        status = game["status"]["detailedState"]    # Get the game status
        past_boxscore_home = past_boxscore_data["teams"]["home"]["players"] # Get the home team's players
        past_boxscore_away = past_boxscore_data["teams"]["away"]["players"] # Get the away team's players
        all_players = {**past_boxscore_home, **past_boxscore_away}  # Combine the players from both teams
        stl_batters = []                                            # Create a list to store the Cardinals' batters
        stl_pitchers = []                                           # Create a list to store the Cardinals' pitchers

        #STL Stats.

        for players in all_players.values():  # loop over every player entry in the combined players dictionary
            if players["parentTeamId"] != 138:  # If the player is not on the Cardinals, skip them.
                continue                        # Skip to the next player

            pitching_stats = players["stats"].get("pitching", {})
            if pitching_stats.get("gamesStarted", 0) == 1:  # If the player has pitching stats
                #print(players["person"]["fullName"], pitching_stats) # Print the player's name and pitching stats
                stl_pitchers.append({
                    "name": players["person"]["fullName"],
                    "IP": pitching_stats.get("inningsPitched", 0),
                    "KO": pitching_stats.get("strikeOuts", 0),
                    "BB": pitching_stats.get("baseOnBalls", 0),
                    "H": pitching_stats.get("hits", 0),
                    "HR": pitching_stats.get("homeRuns", 0),
                    "Pitches": pitching_stats.get("numberOfPitches", 0),
                    "Strikes": pitching_stats.get("strikes", 0),
                    "Balls": pitching_stats.get("balls", 0),
                    "wins": pitching_stats.get("wins", 0),
                    "losses": pitching_stats.get("losses", 0),
                })

            batting_stats = players["stats"].get("batting", {})
            if batting_stats.get("hits", 0) > 0 or batting_stats.get("atBats", 0) > 0:
                stl_batters.append({
                    "name": players["person"]["fullName"],
                    "hits": batting_stats.get("hits", 0),
                    "atBats": batting_stats.get("atBats", 0),
                    "rbi": batting_stats.get("rbi", 0),
                    "runs": batting_stats.get("runs", 0),
                    "homeRuns": batting_stats.get("homeRuns", 0),
                    "strikeOuts": batting_stats.get("strikeOuts", 0),
                    "totalBases": batting_stats.get("totalBases", 0),
                })

        star_stats = ""
        starter = stl_pitchers[0] if stl_pitchers else None
        if starter:
            star_stats = f"SP: {starter['name']}, IP: {starter['IP']}, H: {starter['H']}, KO: {starter['KO']}, BB: {starter['BB']}, HR: {starter['HR']}, P: {starter['Pitches']}, S: {starter['Strikes']}, B: {starter['Balls']}, W: {starter['wins']}, L: {starter['losses']}"

        sorted_batters = sorted(stl_batters, key=lambda x: (x["rbi"], x["hits"]), reverse=True)
        top_3_batters = sorted_batters[:3]
        top_performers = ""
        rank = 1
        #print(top_3_batters) debugging line

        for batter in top_3_batters:
            top_performers += f"{rank}: {batter['name']}, RBI: {batter['rbi']}, H: {batter['hits']}, AB: {batter['atBats']}, R: {batter['runs']}, HR: {batter['homeRuns']}, SO: {batter['strikeOuts']}, TB: {batter['totalBases']}\n"
            rank += 1

        #print(stl_pitchers) debug line
        #print(sorted_batters) debug line
        #print(stl_batters)  # show the collected Cardinals batter data in the console for debugging

        if "Cardinals" in home_team: # Check to see if Cards were the home or away team
            cards_score = home_score # If Cards @ home
            opp_score = away_score # Opps have to be away
        else:  # if the Cardinals were not the home team
            cards_score = away_score  # use the away team score for the Cardinals
            opp_score = home_score  # use the home score for the opponent

        if cards_score > opp_score:  # compare the two team scores
            W_L = "That's A RedBird Winner!♥️🙌🏾"  # set the win message
        else:  # when the Cardinals did not score more runs than the opponent
            W_L = "Birds Took a L ☹️"  # set the loss message
        if "Postponed" in status:   # No score or stats to show if they didn't play
            yesterday_result = f"Ayer:\n{away_team} @ {home_team}\n{status} ☔️"
        else:
            yesterday_result = f"Ayer:\n{away_team} @ {home_team}\n{status}: {away_score}-{home_score} {W_L}\n🔥Top Performances:\n{top_performers}{star_stats}"  # build the yesterday summary string

#Build today's game string. We are extracting the relevant information from the API response to create a string that summarizes today's scheduled game. Adjust the information extracted as needed to get the desired summary.

    if today_data["totalGames"] == 0:  # check whether there are no games scheduled for today
        return yesterday_result + "\n\nHoy:\nNo Cards Game Today."  # if none, return yesterday's result plus a no-game message
    elif today_data["totalGames"] > 1:  # if there are multiple games scheduled for today
        return yesterday_result + "\n\nHoy:\nDouble Header Today 😌"  # return yesterday's result plus a message about multiple games

    else:  # if there is at least one game today
        game = today_data["dates"][0]["games"][0]  # get the first game from today's schedule
        home = game["teams"]["home"]  # get today's home team details
        away = game["teams"]["away"]  # get today's away team details
        today_home_team = home["team"]["name"]  # get the name of today's home team
        today_away_team = away["team"]["name"]  # get the name of today's away team
        today_home_score = home.get("score", 0)  # get the home team's score today
        today_away_score = away.get("score", 0)  # get the away team's score today
        game_time = game["gameDate"]  # get the scheduled start time for today's game
        game_time_utc = datetime.strptime(game_time, "%Y-%m-%dT%H:%M:%SZ")
        # Convert UTC to EST timezone
        game_time_utc = game_time_utc.replace(tzinfo=ZoneInfo('UTC')).astimezone(ZoneInfo('US/Eastern'))
        status = game["status"]["detailedState"]  # get the status text for today's game
        today_status = status  # initialize a variable to hold today's status message
        message = "Go RedBirds!❤️‍🔥🙌🏾" #custom message for in progress games
        message_scheduled = "Fly High RedBirds🙌🏾" #custom message for scheduled games

        if "Cardinals" in today_home_team: # Check to see if Cards were the home or away team
            cards_score = today_home_score # If Cards @ home
            opp_score = today_away_score # Opps have to be away
        else:  # if the Cardinals are not the home team for today's game
            cards_score = today_away_score  # use the away score for the Cardinals
            opp_score = today_home_score  # use the home score for the opponent

        if cards_score > opp_score:  # compare today's Cardinals score with opponent score
            today_W_L = "That's A RedBird Winner!♥️🙌🏾"  # set today's win message
        elif cards_score == 0 and opp_score == 0:
            today_W_L = "Rain Rain Go Away Let The Cardinals Play Today! ☔️"  # set today's rain out message
        else:  # if the Cardinals did not have more runs today
            today_W_L = "Birds Took a L ☹️"  # set today's loss message


        if "In Progress" in status: # Change message and output format depending on game status
            today_status = f"Hoy: {today_away_team} @ {today_home_team}\n{today_status}: {today_away_score}-{today_home_score}: {message}"  # format message for an in-progress game
        elif "Pre-Game" in status or "Scheduled" in status:  # if the game is scheduled but not started yet
            today_status = f"Hoy:\n{today_away_team} @ {today_home_team}\n@ {game_time_utc.strftime('%H:%M')} {message_scheduled}"  # format message for a scheduled game
        elif "Postponed" in status:
            today_status = f"Hoy:\n{today_away_team} @ {today_home_team}\n{today_status}: {today_W_L}"  # format message for a postponed game
        else:
            today_status = f"Hoy: {today_away_team} @ {today_home_team}\n{today_status}: {today_away_score}-{today_home_score} {today_W_L}"  # format message for any other game status
        return(today_status + "\n\n" + yesterday_result)

if __name__ == "__main__":  # only runs when you run this file directly, not when main.py imports it
    print(get_STL_Cardinals_update()) # Call the function and print the result to the console for testing purposes.
