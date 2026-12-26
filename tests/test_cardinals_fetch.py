import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from unittest.mock import patch, MagicMock
import pytest

from modules.Cardinals_fetch import get_STL_Cardinals_update, fetch_yesterday_data, fetch_today_data


# --- Helpers ------------------------------------------------------------------

def make_schedule(total_games=1, home_name="St. Louis Cardinals", away_name="Chicago Cubs",
                  home_score=5, away_score=3, state="Final",
                  game_date="2026-05-31T18:10:00Z", game_pk=700001):
    if total_games == 0:
        return {"totalGames": 0, "dates": []}
    return {
        "totalGames": total_games,
        "dates": [{
            "games": [{
                "gamePk": game_pk,
                "teams": {
                    "home": {"team": {"name": home_name}, "score": home_score},
                    "away": {"team": {"name": away_name}, "score": away_score},
                },
                "status": {"detailedState": state},
                "gameDate": game_date,
            }]
        }]
    }


def make_boxscore(stl_hits=2, stl_rbi=1, stl_ab=4):
    return {
        "teams": {
            "home": {
                "players": {
                    "ID111": {
                        "parentTeamId": 138,
                        "person": {"fullName": "Nolan Arenado"},
                        "stats": {
                            "batting": {"hits": stl_hits, "atBats": stl_ab, "rbi": stl_rbi,
                                        "runs": 1, "homeRuns": 0, "strikeOuts": 1, "totalBases": 3},
                            "pitching": {}
                        }
                    },
                    "ID222": {
                        "parentTeamId": 138,
                        "person": {"fullName": "Miles Mikolas"},
                        "stats": {
                            "batting": {},
                            "pitching": {"gamesStarted": 1, "inningsPitched": "6.0",
                                         "strikeOuts": 7, "baseOnBalls": 2, "hits": 5,
                                         "homeRuns": 0, "numberOfPitches": 95,
                                         "strikes": 63, "balls": 32, "wins": 1, "losses": 0}
                        }
                    },
                }
            },
            "away": {
                "players": {
                    "ID333": {
                        "parentTeamId": 112,  # Cubs, not Cardinals
                        "person": {"fullName": "Seiya Suzuki"},
                        "stats": {
                            "batting": {"hits": 1, "atBats": 3, "rbi": 0,
                                        "runs": 0, "homeRuns": 0, "strikeOuts": 0, "totalBases": 1},
                            "pitching": {}
                        }
                    }
                }
            }
        }
    }


# --- Tests: no games ----------------------------------------------------------

def test_no_games_either_day_returns_none():
    past = make_schedule(total_games=0)
    today = make_schedule(total_games=0)
    boxscore = make_boxscore()

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = boxscore
        result = get_STL_Cardinals_update()

    assert result is None


def test_opening_day_shows_today_even_with_no_game_yesterday():
    past = make_schedule(total_games=0)
    today = make_schedule(state="Scheduled", home_score=0, away_score=0)

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today):
        result = get_STL_Cardinals_update()

    assert "No Cards Game Yesterday." in result
    assert "Fly High RedBirds" in result


def test_postponed_yesterday_is_not_a_loss():
    past = make_schedule(home_score=0, away_score=0, state="Postponed")
    today = make_schedule(total_games=0)

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = make_boxscore()
        result = get_STL_Cardinals_update()

    assert "Postponed" in result
    assert "Took a L" not in result


def test_no_game_today():
    past = make_schedule(home_name="St. Louis Cardinals", home_score=7, away_score=2, state="Final")
    today = make_schedule(total_games=0)
    boxscore = make_boxscore()

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = boxscore
        result = get_STL_Cardinals_update()

    assert "No Cards Game Today." in result
    assert "Ayer:" in result


# --- Tests: Cardinals win/loss ------------------------------------------------

def test_cardinals_win_as_home():
    past = make_schedule(home_name="St. Louis Cardinals", away_name="Chicago Cubs",
                         home_score=5, away_score=3, state="Final")
    today = make_schedule(total_games=0)
    boxscore = make_boxscore()

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = boxscore
        result = get_STL_Cardinals_update()

    assert "RedBird Winner" in result


def test_cardinals_loss_as_home():
    past = make_schedule(home_name="St. Louis Cardinals", away_name="Chicago Cubs",
                         home_score=1, away_score=6, state="Final")
    today = make_schedule(total_games=0)
    boxscore = make_boxscore()

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = boxscore
        result = get_STL_Cardinals_update()

    assert "Birds Took a L" in result


def test_cardinals_win_as_away():
    past = make_schedule(home_name="Chicago Cubs", away_name="St. Louis Cardinals",
                         home_score=2, away_score=8, state="Final")
    today = make_schedule(total_games=0)
    boxscore = make_boxscore()

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = boxscore
        result = get_STL_Cardinals_update()

    assert "RedBird Winner" in result


# --- Tests: today's game status -----------------------------------------------

def test_today_scheduled_game():
    past = make_schedule(home_name="St. Louis Cardinals", home_score=5, away_score=1, state="Final")
    today = make_schedule(home_name="St. Louis Cardinals", away_name="Pittsburgh Pirates",
                          home_score=0, away_score=0, state="Scheduled",
                          game_date="2026-05-31T18:10:00Z")
    boxscore = make_boxscore()

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = boxscore
        result = get_STL_Cardinals_update()

    assert "Hoy:" in result
    assert "Fly High RedBirds" in result


def test_today_in_progress():
    past = make_schedule(home_name="St. Louis Cardinals", home_score=3, away_score=1, state="Final")
    today = make_schedule(home_name="St. Louis Cardinals", away_name="Pittsburgh Pirates",
                          home_score=2, away_score=1, state="In Progress",
                          game_date="2026-05-31T18:10:00Z")
    boxscore = make_boxscore()

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = boxscore
        result = get_STL_Cardinals_update()

    assert "In Progress" in result
    assert "Go RedBirds" in result


def test_today_postponed():
    past = make_schedule(home_name="St. Louis Cardinals", home_score=4, away_score=2, state="Final")
    today = make_schedule(home_name="St. Louis Cardinals", away_name="Pittsburgh Pirates",
                          home_score=0, away_score=0, state="Postponed",
                          game_date="2026-05-31T18:10:00Z")
    boxscore = make_boxscore()

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = boxscore
        result = get_STL_Cardinals_update()

    assert "Postponed" in result
    assert "Rain Rain Go Away" in result


# --- Tests: output contains expected sections ---------------------------------

def test_output_contains_top_performances():
    past = make_schedule(home_name="St. Louis Cardinals", home_score=5, away_score=2, state="Final")
    today = make_schedule(total_games=0)
    boxscore = make_boxscore(stl_hits=3, stl_rbi=2)

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = boxscore
        result = get_STL_Cardinals_update()

    assert "Top Performances" in result
    assert "Nolan Arenado" in result


def test_output_contains_pitcher_stats():
    past = make_schedule(home_name="St. Louis Cardinals", home_score=5, away_score=2, state="Final")
    today = make_schedule(total_games=0)
    boxscore = make_boxscore()

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = boxscore
        result = get_STL_Cardinals_update()

    assert "SP:" in result
    assert "Miles Mikolas" in result


def test_only_cardinals_players_in_stats():
    past = make_schedule(home_name="St. Louis Cardinals", home_score=5, away_score=2, state="Final")
    today = make_schedule(total_games=0)
    boxscore = make_boxscore()

    with patch("modules.Cardinals_fetch.fetch_yesterday_data", return_value=past), \
         patch("modules.Cardinals_fetch.fetch_today_data", return_value=today), \
         patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = boxscore
        result = get_STL_Cardinals_update()

    assert "Seiya Suzuki" not in result


# --- Tests: fetch helper functions --------------------------------------------

def test_fetch_yesterday_data_builds_correct_params():
    mock_response = MagicMock()
    mock_response.json.return_value = {"totalGames": 0, "dates": []}

    with patch("requests.get", return_value=mock_response) as mock_get:
        fetch_yesterday_data("https://example.com/api")
        call_kwargs = mock_get.call_args[1]["params"]

    assert call_kwargs["teamId"] == 138
    assert call_kwargs["sportId"] == 1
    assert call_kwargs["gameType"] == "R"


def test_fetch_today_data_builds_correct_params():
    mock_response = MagicMock()
    mock_response.json.return_value = {"totalGames": 0, "dates": []}

    with patch("requests.get", return_value=mock_response) as mock_get:
        fetch_today_data("https://example.com/api")
        call_kwargs = mock_get.call_args[1]["params"]

    assert call_kwargs["teamId"] == 138
    assert call_kwargs["sportId"] == 1
    assert call_kwargs["gameType"] == "R"
