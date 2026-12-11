from pydantic import BaseModel, Field

from app.domain.schemas.data import FutbolGameData
from app.domain.schemas.futbol_standing import FutbolTableGroup
from app.domain.schemas.game import ExternalNBAGame
from app.domain.schemas.nba_standing import LeaderboardConference


class FutbolLeague(BaseModel):
    url_name: str
    games: list[FutbolGameData]


class FutbolMatchesResponse(BaseModel):
    leagues: list[FutbolLeague]


class NBAScoreboardResponse(BaseModel):
    events: list[ExternalNBAGame] = Field(default_factory=list)


class NBAStandingsResponse(BaseModel):
    children: list[LeaderboardConference] = Field(default_factory=list)


class FutbolStandingsResponse(BaseModel):
    tables_groups: list[FutbolTableGroup] = Field(default_factory=list)
