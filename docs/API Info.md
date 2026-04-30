# API Necessities

[APIs Explained Clearly](https://youtu.be/bxuYDT-BWaI?si=vfE_p4rF_GBD6hQN)

#Example from Cardinals_fetch.py:
boxscore_url = f"https://statsapi.mlb.com/api/v1/game/{game_pk}/boxscore"
past_boxscore = requests.get(boxscore_url)
past_boxscore_data = past_boxscore.json()

so basically if i want to tell the website to send some specific data, i need to do the following: 
1. find what im interested in  (right now its the game id via gamePk) and get the api url
2. create a variable for the url and  put it in an f string  with whatever API id embedded
3. request.get to the variable of the url we just made
4. create variable to collect JSON output from API
5. done :)

Exactly right. That's the pattern for every single API call you'll ever make. You just internalized something really fundamental.
Add those three lines to your code now, right after the game_pk = game["gamePk"] line.
Then add a temporary debug line underneath:
pythonprint(past_boxscore_data)