import requests 
from datetime import date, timedelta

def get_Arsenal_update():
    url = "https://api.football-data.org/v4/teams/57/matches?limit=5"


    yesterday = date.tpday() - timedelta(days=1)
    today = date.today()

    print(get_Arsenal_update)
