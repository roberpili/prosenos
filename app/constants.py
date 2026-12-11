import os
from zoneinfo import ZoneInfo

SOURCE_TZ = ZoneInfo(os.environ.get("SOURCE_TZ", "America/Argentina/Buenos_Aires"))


LEAGUES = {
    # ligas
    "brasileirao-serie-a",
    "liga-profesional",
    "liga-profesional-reserva",
    "laliga",
    "premier-league",
    "serie-a",
    # copas
    "uefa-champions-league",
    "conmebol-libertadores",
    "europa_league",
    "conmebol-sudamericana",
    "super-cup",
    "copa-argentina",
    "super-copa-international",
    "copa-del-rey",
    "efl-cup",
    # nations
    "Mundial",
    "friendly-international",
    "uefa-nations-league",
}

STANDINGS_LEAGUES = {
    "h": "premier-league",
    "bb": "laliga",
    "bh": "serie-a",
    "bbd": "brasileirao-serie-a",
    "fhc": "uefa-champions-league",
    "dij": "conmebol-sudamericana",
    "hc": "liga-profesional",
}
