import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from datetime import datetime, timedelta, timezone
from unittest.mock import patch, MagicMock

import main
from modules import Blues_fetch, Arsenal_fetch, youtube_fetch

TODAY = datetime.now(Blues_fetch.EASTERN).date()


# --- Blues --------------------------------------------------------------------

def nhl_game(days, state="FUT", blues=None, opponent=None, ending="REG", home=False, schedule="OK"):
    stl = {"abbrev": "STL", "placeName": {"default": "St. Louis"}, "commonName": {"default": "Blues"}}
    fla = {"abbrev": "FLA", "placeName": {"default": "Florida"}, "commonName": {"default": "Panthers"}}
    if blues is not None:
        stl["score"], fla["score"] = blues, opponent
    day = TODAY + timedelta(days=days)
    game = {"gameDate": str(day), "startTimeUTC": f"{day}T22:00:00Z", "gameState": state, "gameScheduleState": schedule,
            "homeTeam": stl if home else fla, "awayTeam": fla if home else stl}
    if state in ("OFF", "FINAL"):
        game["gameOutcome"] = {"lastPeriodType": ending}
    return game


def blues(*games):
    with patch("modules.Blues_fetch.fetch_schedule", return_value=list(games)):
        return Blues_fetch.get_Blues_update()


def test_blues_win_away_and_next_game():
    result = blues(nhl_game(-1, "OFF", 7, 5), nhl_game(3), nhl_game(2, home=True))
    assert "Final: 7-5 Let's Go Blues" in result
    assert "Next: Florida Panthers @ St. Louis Blues" in result     # the sooner game, not the first in the list


def test_blues_losses():
    assert "Final: 4-1 Blues Took a L ☹️" in blues(nhl_game(-1, "FINAL", 1, 4, home=True))
    assert "Final/OT: 1-2 Blues Took a L, but got a point" in blues(nhl_game(-1, "OFF", 1, 2, ending="OT"))


def test_blues_today_hides_next():
    result = blues(nhl_game(0), nhl_game(2))
    assert "Hoy:" in result and "Next:" not in result


def test_blues_postponed():
    assert "Not played as scheduled (PPD)" in blues(nhl_game(0, schedule="PPD"))


def test_blues_off_season():
    assert blues(nhl_game(-60, "OFF", 1, 2), nhl_game(60)) is None


# --- Arsenal ------------------------------------------------------------------

def match(days, status="TIMED", home=None, away=None, winner=None, arsenal_home=True):
    ars, che = {"id": 57, "name": "Arsenal FC"}, {"id": 61, "name": "Chelsea FC"}
    return {"utcDate": f"{TODAY + timedelta(days=days)}T17:30:00Z", "status": status,
            "competition": {"name": "Premier League"},
            "homeTeam": ars if arsenal_home else che, "awayTeam": che if arsenal_home else ars,
            "score": {"winner": winner, "fullTime": {"home": home, "away": away}}}


def arsenal(*matches):
    with patch.dict(os.environ, {"FOOTBALL_API_KEY": "test"}), \
         patch("modules.Arsenal_fetch.fetch_matches", return_value=list(matches)):
        return Arsenal_fetch.get_Arsenal_update()


def test_arsenal_results():
    assert "Final: 2-0 Gunners Win" in arsenal(match(-1, "FINISHED", 2, 0, "HOME_TEAM"))
    assert "Final: 1-3 Gunners Win" in arsenal(match(-1, "FINISHED", 1, 3, "AWAY_TEAM", arsenal_home=False))
    assert "Took a L" in arsenal(match(-1, "FINISHED", 0, 1, "AWAY_TEAM"))
    assert "Draw" in arsenal(match(-1, "FINISHED", 1, 1, "DRAW"))


def test_arsenal_today_next_and_nothing():
    assert "COYG" in arsenal(match(0))
    assert "Next: Arsenal FC vs Chelsea FC" in arsenal(match(4))
    assert arsenal() is None


def test_arsenal_without_key_is_skipped():
    with patch.dict(os.environ, clear=True):
        assert Arsenal_fetch.get_Arsenal_update() is None


def test_arsenal_key_goes_in_header():
    with patch("requests.get", return_value=MagicMock()) as mock_get:
        Arsenal_fetch.fetch_matches("secret", TODAY, TODAY)
    assert mock_get.call_args[1]["headers"] == {"X-Auth-Token": "secret"}
    assert "secret" not in mock_get.call_args[0][0]


# --- YouTube ------------------------------------------------------------------

def feed(*hours_ago):
    entries = ""
    for hours in hours_ago:
        published = (datetime.now(timezone.utc) - timedelta(hours=hours)).isoformat(timespec="seconds")
        entries += (f'<entry><title>Video {hours}h &amp; more</title><published>{published}</published>'
                    f'<link rel="alternate" href="https://www.youtube.com/watch?v=v{hours}"/></entry>')
    xml = f'<feed xmlns="http://www.w3.org/2005/Atom"><title>Test Channel</title>{entries}</feed>'
    return MagicMock(content=xml.encode())


def test_youtube_only_new_videos_newest_first():
    with patch("modules.youtube_fetch.load_channels", return_value=["UC1"]), \
         patch("requests.get", return_value=feed(20, 2, 30)):
        result = youtube_fetch.get_youtube_update()
    assert result.splitlines() == [
        "- Test Channel: [Video 2h & more](https://www.youtube.com/watch?v=v2)",
        "- Test Channel: [Video 20h & more](https://www.youtube.com/watch?v=v20)",
    ]


def test_youtube_one_bad_channel_keeps_the_rest():
    bad = youtube_fetch.requests.ConnectionError("down")
    with patch("modules.youtube_fetch.load_channels", return_value=["UC1", "UC2"]), \
         patch("requests.get", side_effect=[bad, feed(1)]):
        result = youtube_fetch.get_youtube_update()
    assert "Video 1h" in result and "Couldn't load 1 of 2 channels" in result


def test_channel_file_ignores_comments(tmp_path):
    path = tmp_path / "channels.txt"
    path.write_text("# note\n\nUC123   # name\n")
    with patch("modules.youtube_fetch.CHANNELS_FILE", path):
        assert youtube_fetch.load_channels() == ["UC123"]


# --- main.py ------------------------------------------------------------------

def test_digest_skips_none_and_survives_errors():
    fakes = {"A": lambda: "news", "B": lambda: None, "C": MagicMock(side_effect=ValueError("boom"))}
    with patch.object(main, "MODULES", fakes):
        assert main.build_digest() == "## A\nnews\n\n## C\n⚠️ Couldn't load this today."
