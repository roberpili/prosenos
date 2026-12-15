from typing import ClassVar

from pydantic import BaseModel, ConfigDict, Field


class FutbolStandingTeam(BaseModel):
    name: str
    position: int
    played: int
    wins: int
    losses: int
    draws: int
    gf: int
    ga: int
    gd: int
    points: int
    zone: str | None = None
    form: str = ""


class StandingStat(BaseModel):
    key: str
    value: str | int | list[int]


class StandingEntityObject(BaseModel):
    name: str


class StandingEntity(BaseModel):
    object: StandingEntityObject


class StandingRow(BaseModel):
    num: int
    values: list[StandingStat]
    entity: StandingEntity
    destination_color: str | None = None


class FutbolStandings(BaseModel):
    name: str = ""
    teams: list[FutbolStandingTeam] = Field(default_factory=list)


class StandingsTable(BaseModel):
    model_config: ClassVar[ConfigDict] = ConfigDict(extra="allow")

    is_live: bool = False
    destinations: list[dict[str, object]] = Field(default_factory=list)
    rows: list[StandingRow] = Field(default_factory=list)


class StandingsEntry(BaseModel):
    name: str = ""
    table: StandingsTable


class FutbolTableGroup(BaseModel):
    tables: list[StandingsEntry] = Field(default_factory=list)
