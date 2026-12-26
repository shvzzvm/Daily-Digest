# Fetches Arsenal matches from football-data.org: yesterday's result, plus today's match or the next one coming up.
# Needs a free API key saved in .env as FOOTBALL_API_KEY (sign up at https://www.football-data.org/client/register)
# The free plan covers the Premier League and Champions League. FA Cup / League Cup matches may not show up.

import os
import requests
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

ARSENAL_ID = 57
URL = f"https://api.football-data.org/v4/teams/{ARSENAL_ID}/matches"
EASTERN = ZoneInfo("America/New_York")
NEXT_MATCH_WINDOW = 7   # only mention the next match if it is within this many days


def fetch_matches(api_key, start, end):
    response = requests.get(
        URL,
        headers={"X-Auth-Token": api_key},      # the key goes in a header, so it never appears in the URL
        params={"dateFrom": str(start), "dateTo": str(end)},
        timeout=15,
    )
    response.raise_for_status()
    return response.json()["matches"]


def kickoff(match):
    # The trailing Z means UTC. Convert it to Eastern time.
    utc = datetime.strptime(match["utcDate"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=ZoneInfo("UTC"))
    return utc.astimezone(EASTERN)


def matchup(match):
    # Soccer lists the home team first, so this is "home vs away" (US sports use "away @ home")
    return f"{match['homeTeam']['name']} vs {match['awayTeam']['name']}"


def describe_match(match):
    status = match["status"]
    title = f"{matchup(match)} ({match['competition']['name']})"
    full_time = match["score"]["fullTime"]
    score = f"{full_time['home']}-{full_time['away']}"

    if status == "FINISHED":
        arsenal_side = "HOME_TEAM" if match["homeTeam"]["id"] == ARSENAL_ID else "AWAY_TEAM"
        winner = match["score"]["winner"]       # HOME_TEAM, AWAY_TEAM or DRAW
        if winner == arsenal_side:
            message = "Gunners Win!🔴⚪️"
        elif winner == "DRAW":
            message = "Draw 😐"
        else:
            message = "Gunners Took a L ☹️"
        return f"{title}\nFinal: {score} {message}"

    if status in ("IN_PLAY", "PAUSED"):         # PAUSED = half-time
        return f"{title}\nIn Progress: {score} COYG!🔴"

    if status in ("SCHEDULED", "TIMED"):
        return f"{title}\n@ {kickoff(match).strftime('%H:%M')} COYG!🔴"

    return f"{title}\n{status.title()}"         # Postponed, Suspended, Cancelled...


def get_Arsenal_update():
    api_key = os.getenv("FOOTBALL_API_KEY")
    if not api_key:
        print("Arsenal skipped: add FOOTBALL_API_KEY to your .env file")
        return None

    today = datetime.now(EASTERN).date()
    yesterday = today - timedelta(days=1)
    last_day = today + timedelta(days=NEXT_MATCH_WINDOW)

    past, current, upcoming = [], [], []
    # Ask for one extra day because the API counts days in UTC and we count them in Eastern
    for match in fetch_matches(api_key, yesterday, last_day + timedelta(days=1)):
        match_day = kickoff(match).date()
        if match_day == yesterday:
            past.append(match)
        elif match_day == today:
            current.append(match)
        elif today < match_day <= last_day and match["status"] in ("SCHEDULED", "TIMED"):
            upcoming.append(match)

    sections = [f"Ayer:\n{describe_match(match)}" for match in past]
    sections += [f"Hoy:\n{describe_match(match)}" for match in current]

    if not current and upcoming:
        next_match = min(upcoming, key=kickoff)
        sections.append(f"Next: {matchup(next_match)}, {kickoff(next_match).strftime('%a %b %d @ %H:%M')}")

    if not sections:
        return None
    return "\n\n".join(sections)


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()       # main.py does this for us normally
    print(get_Arsenal_update())
