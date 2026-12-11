from datetime import UTC, datetime

from app.constants import LEAGUES, SOURCE_TZ
from app.domain.schemas.data import FutbolGameData, FutbolTeam
from app.domain.schemas.match import FutbolMatch
from app.domain.schemas.response_models import FutbolMatchesResponse
from app.helpers import to_int_pair


def map_futbol_matches(data: FutbolMatchesResponse) -> list[FutbolMatch]:
    return [
        map_futbol_match(game, league.url_name)
        for league in data.leagues
        if league.url_name in LEAGUES
        for game in league.games
    ]


def map_futbol_match(game: FutbolGameData, league_name: str) -> FutbolMatch:
    home_team, away_team = game.teams
    home_score, away_score = to_int_pair(game.scores)
    agg_home_score, agg_away_score = to_int_pair(game.agg_scores)
    home_penalties, away_penalties = to_int_pair(game.penalties)

    return FutbolMatch(
        id=game.id,
        league=format_league_name(league_name),
        home_team=home_team.name,
        away_team=away_team.name,
        home_score=home_score,
        away_score=away_score,
        status=game.status.name,
        minute=game.game_time or -1,
        kickoff=parse_futbol_kickoff(game.start_time) if game.start_time else None,
        agg_home_score=agg_home_score,
        agg_away_score=agg_away_score,
        home_penalties=home_penalties,
        away_penalties=away_penalties,
        # qualifies=game.to_qualify,
        home_scorers=format_scorers(home_team),
        away_scorers=format_scorers(away_team),
    )


def format_league_name(url_name: str) -> str:
    return url_name.replace("-", " ").title()


def parse_futbol_kickoff(value: str) -> datetime:
    return (
        datetime.strptime(value, "%d-%m-%Y %H:%M")
        .replace(tzinfo=SOURCE_TZ)
        .astimezone(UTC)
    )


def format_scorers(team: FutbolTeam) -> list[str]:
    return [
        f"{g.player_name} {g.time_to_display}"
        + (" (og)" if getattr(g, "own_goal", False) else "")
        + (" (pen" if getattr(g, "penalty", False) else "")
        for g in team.goals
    ]
