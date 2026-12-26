# Fetches St. Louis Blues games from the NHL API: yesterday's result, plus today's game or the next one coming up.
# No API key needed. Same idea as Cardinals_fetch.py: ask for data -> find our games -> build a string.

import requests
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

# One request returns the whole season. "now" makes the API pick the current season for us.
URL = "https://api-web.nhle.com/v1/club-schedule-season/STL/now"
EASTERN = ZoneInfo("America/New_York")
NEXT_GAME_WINDOW = 7    # only mention the next game if it is within this many days (keeps the off-season quiet)

FINISHED = ("OFF", "FINAL")     # the NHL marks a finished game FINAL first, then OFF once it is official
LIVE = ("LIVE", "CRIT")         # CRIT = the last few minutes of a close game


def fetch_schedule():
    response = requests.get(URL, timeout=15)
    response.raise_for_status()     # turns a bad response (404, 500...) into an error main.py can catch
    return response.json()["games"]


def matchup(game):
    # "St. Louis Blues @ Florida Panthers"
    names = []
    for side in ("awayTeam", "homeTeam"):
        team = game[side]
        names.append(f"{team['placeName']['default']} {team['commonName']['default']}")
    return " @ ".join(names)


def start_time(game):
    # The trailing Z means UTC. Convert it to Eastern time.
    utc = datetime.strptime(game["startTimeUTC"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=ZoneInfo("UTC"))
    return utc.astimezone(EASTERN)


def scores(game):
    # Returns (blues, opponent) no matter which side the Blues are on
    away, home = game["awayTeam"], game["homeTeam"]
    if home["abbrev"] == "STL":
        return home.get("score", 0), away.get("score", 0)
    return away.get("score", 0), home.get("score", 0)


def describe_game(game):
    # Turns one game into text, depending on what state it is in
    state = game["gameState"]
    score = f"{game['awayTeam'].get('score', 0)}-{game['homeTeam'].get('score', 0)}"

    if game["gameScheduleState"] != "OK":       # postponed, cancelled, etc.
        return f"{matchup(game)}\nNot played as scheduled ({game['gameScheduleState']})"

    if state in FINISHED:
        blues, opponent = scores(game)
        ending = game.get("gameOutcome", {}).get("lastPeriodType", "REG")   # REG, OT or SO (shootout)
        final = "Final" if ending == "REG" else f"Final/{ending}"
        if blues > opponent:
            message = "Let's Go Blues!💙🎶"
        elif ending == "REG":
            message = "Blues Took a L ☹️"
        else:
            message = "Blues Took a L, but got a point 😮‍💨"   # overtime and shootout losses earn 1 point
        text = f"{matchup(game)}\n{final}: {score} {message}"
        goalie = game.get("winningGoalie")
        if goalie:
            text += f"\nWinning goalie: {goalie['firstInitial']['default']} {goalie['lastName']['default']}"
        return text

    if state in LIVE:
        return f"{matchup(game)}\nIn Progress: {score} Let's Go Blues!💙"

    return f"{matchup(game)}\n@ {start_time(game).strftime('%H:%M')} Let's Go Blues!💙"


def get_Blues_update():
    today = datetime.now(EASTERN).date()
    yesterday = today - timedelta(days=1)

    past, current, upcoming = [], [], []
    for game in fetch_schedule():
        game_day = datetime.strptime(game["gameDate"], "%Y-%m-%d").date()
        if game_day == yesterday:
            past.append(game)
        elif game_day == today:
            current.append(game)
        elif today < game_day <= today + timedelta(days=NEXT_GAME_WINDOW):
            upcoming.append(game)

    sections = [f"Ayer:\n{describe_game(game)}" for game in past]
    sections += [f"Hoy:\n{describe_game(game)}" for game in current]

    if not current and upcoming:
        next_game = min(upcoming, key=start_time)
        sections.append(f"Next: {matchup(next_game)}, {start_time(next_game).strftime('%a %b %d @ %H:%M')}")

    if not sections:
        return None     # nothing to report, so main.py leaves the Blues out
    return "\n\n".join(sections)


if __name__ == "__main__":      # only runs when you run this file directly, not when main.py imports it
    print(get_Blues_update())
