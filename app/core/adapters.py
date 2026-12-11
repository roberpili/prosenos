from pydantic import TypeAdapter

from app.domain.schemas.response_models import (
    FutbolMatchesResponse,
    FutbolStandingsResponse,
    NBAScoreboardResponse,
    NBAStandingsResponse,
)

futbol_adapter = TypeAdapter(FutbolMatchesResponse)
nba_adapter = TypeAdapter(NBAScoreboardResponse)
nba_standings_adapter = TypeAdapter(NBAStandingsResponse)
futbol_standings_adapter = TypeAdapter(FutbolStandingsResponse)
