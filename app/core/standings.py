from app.core.adapters import nba_standings_adapter
from app.core.utils import FUTBOL_LEADERBOARD_URL, NBA_LEADERBOARD_URL, fetch_json
from app.domain.schemas.futbol_standing import FutbolStandings
from app.domain.schemas.nba_standing import NBAStandings
from app.domain.schemas.response_models import FutbolStandingsResponse
from app.services.mappers.futbol_standings import map_futbol_standings
from app.services.mappers.nba_standings import map_nba_standings

IGNORE_TABLES = {"Zona A", "Zona B", "Promedios - Relegation"}


def fetch_futbol_standings(league_id: str) -> list[FutbolStandings]:
    raw = fetch_json(f"{FUTBOL_LEADERBOARD_URL}/{league_id}")
    response = FutbolStandingsResponse.model_validate(raw)
    return [
        map_futbol_standings(entry.table, entry.name)
        for group in response.tables_groups
        for entry in group.tables
        if entry.name not in IGNORE_TABLES
    ]


def fetch_nba_standings() -> NBAStandings:
    response = nba_standings_adapter.validate_python(fetch_json(NBA_LEADERBOARD_URL))
    return map_nba_standings(response.children)
