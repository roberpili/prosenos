from app.domain.schemas.nba_standing import (
    LeaderboardConference,
    LeaderboardEntry,
    LeaderboardTeam,
    NBAStandings,
    NBAStandingTeam,
)


def map_nba_standings(conferences: list[LeaderboardConference]) -> NBAStandings:
    conference_data = {
        c["abbreviation"]: c["standings"]["entries"] for c in conferences
    }

    def build(entries: list[LeaderboardEntry]) -> list[NBAStandingTeam]:
        ranked = sorted(entries, key=sort_nba_standing, reverse=True)
        return [map_nba_standing_team(entry) for entry in ranked]

    return NBAStandings(
        eastern_conference=build(conference_data["East"]),
        western_conference=build(conference_data["West"]),
    )


def map_nba_standing_team(entry: LeaderboardEntry) -> NBAStandingTeam:
    team = entry["team"]
    stats = {s["name"]: s for s in entry["stats"]}

    def num(name: str) -> float:
        return float(stats[name].get("value", ""))

    return NBAStandingTeam(
        id=team["id"],
        name=team["displayName"],
        abbreviation=team["abbreviation"],
        logo=nba_default_logo(team),
        wins=int(num("wins")),
        losses=int(num("losses")),
        win_percentage=num("winPercent"),
        games_behind=num("gamesBehind"),
        streak=stats["streak"].get("displayValue", ""),
    )


def sort_nba_standing(entry: LeaderboardEntry) -> tuple[float, float]:
    stats = {s["name"]: s for s in entry["stats"]}

    return (
        stats["winPercent"].get("value", 0.0),
        stats["pointDifferential"].get("value", 0.0),
    )


def nba_default_logo(team: LeaderboardTeam) -> str:
    logos = team.get("logos") or []

    for logo in logos:
        if "default" in logo.get("rel", []):
            return logo["href"]

    return logos[0]["href"] if logos else ""
