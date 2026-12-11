from datetime import UTC, datetime
from typing import cast

from app.domain.schemas.game import ExternalNBAGame
from app.domain.schemas.match import NBAMatch
from app.helpers import as_dict, score_to_int


def map_nba_matches(games: list[ExternalNBAGame]) -> list[NBAMatch]:
    return [map_nba_match(game) for game in games]


def map_nba_match(game: ExternalNBAGame) -> NBAMatch:
    competition = game.competitions[0]
    competitors = cast(list[dict[str, object]], competition["competitors"])

    home = next(c for c in competitors if c.get("homeAway") == "home")
    away = next(c for c in competitors if c.get("homeAway") == "away")
    home_team = as_dict(home["team"])
    away_team = as_dict(away["team"])
    status = as_dict(as_dict(competition["status"])["type"])

    return NBAMatch(
        id=game.id,
        home_team=str(home_team["displayName"]),
        away_team=str(away_team["displayName"]),
        home_score=score_to_int(home.get("score")),
        away_score=score_to_int(away.get("score")),
        status=str(status["name"]),
        kickoff=parse_nba_kickoff(game.date),
        clock=str(as_dict(competition["status"]).get("displayClock", "")),
        season_status=None,
        overtime=False,
        quarter=None,
    )


def parse_nba_kickoff(value: str) -> datetime:
    return datetime.fromisoformat(value).astimezone(UTC)
