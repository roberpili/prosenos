from app.domain.schemas.futbol_standing import (
    FutbolStandings,
    FutbolStandingTeam,
    StandingsTable,
)

FORM_MAP = {1: "W", 2: "D", 0: "L"}


def map_futbol_standings(table: StandingsTable, name: str = "") -> FutbolStandings:
    zones = {
        str(dest["color"]): str(dest["name"])
        for dest in table.destinations
        if "color" in dest and "name" in dest
    }
    teams: list[FutbolStandingTeam] = []

    for row in table.rows:
        stats = {v.key: v.value for v in row.values}
        gf, ga = map(int, str(stats.get("Goals", "0:0")).split(":", maxsplit=1))
        team = row.entity.object

        destination_color = row.destination_color
        zone = zones.get(str(destination_color)) if destination_color else None

        trend = stats.get("{trend}", [])
        form = (
            "".join(FORM_MAP.get(result, "?") for result in trend)
            if isinstance(trend, list)
            else ""
        )

        teams.append(
            FutbolStandingTeam(
                name=team.name,
                position=row.num,
                played=int(str(stats.get("GamePlayed", 0))),
                wins=int(str(stats.get("GamesWon", 0))),
                draws=int(str(stats.get("GamesEven", 0))),
                losses=int(str(stats.get("GamesLost", 0))),
                gf=gf,
                ga=ga,
                gd=int(str(stats.get("Ratio", 0))),
                points=int(str(stats.get("Points", 0))),
                zone=zone,
                form=form,
            )
        )

    return FutbolStandings(name=name, teams=teams)
