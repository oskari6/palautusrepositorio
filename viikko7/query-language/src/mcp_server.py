from pathlib import Path

from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_parser import parse

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")
LOG_FILE = Path(__file__).parent.parent / "mcp.log"


def log(message: str):
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        print(message, file=file)


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return all players whose team abbreviation exactly matches `team`.

    Use this when asked to list players on a specific team. Provide an NHL team
    abbreviation, for example `PHI` or `EDM`.
    """
    log(f"team_players(team={team!r})")
    return [str(player) for player in stats.team(team)]


@mcp.tool()
def query_players(query: str) -> list[str]:
    """Return players matching a query written in the NHL player query language.

    Syntax: `team = TEAM` or a numeric comparison using `goals`, `assists`, or
    `points` with `>= NUMBER` or `< NUMBER`. Combine conditions with lowercase
    `and` and `or`; `and` is evaluated before `or`. Team abbreviations are
    unquoted, and numbers are integers. Parentheses are not supported.

    Examples: `team = PHI and assists >= 10 and goals < 10 or team = EDM and
    points >= 50`; `goals >= 20 or assists >= 30`.
    """
    matcher = parse(query)
    return [str(player) for player in stats.matches(matcher)]


if __name__ == "__main__":
    mcp.run()
