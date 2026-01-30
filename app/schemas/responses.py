"""
Pydantic Response Schemas
=========================
Defines the structure of API responses.
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# =============================================================================
# COMMON
# =============================================================================

class TeamBrief(BaseModel):
    """Brief team info for match displays."""
    name: str
    score: Optional[int | str] = 0
    logo_url: Optional[str] = None


class MatchBase(BaseModel):
    """Base match info."""
    match_id: str
    team1: TeamBrief
    team2: TeamBrief
    event: str = ""
    status: str  # "live", "upcoming", "completed"
    time: Optional[str] = None


# =============================================================================
# MATCHES
# =============================================================================

class LiveMatch(MatchBase):
    """Live match with current scores."""
    current_map: Optional[str] = None
    

class UpcomingMatch(MatchBase):
    """Upcoming scheduled match."""
    scheduled_at: Optional[str] = None


class CompletedMatch(MatchBase):
    """Completed match with final scores."""
    winner: Optional[str] = None


class MatchesResponse(BaseModel):
    """Response for match list endpoints."""
    matches: list[MatchBase]
    count: int


class MatchDetail(BaseModel):
    """Detailed match info."""
    match_id: str
    team1: str
    team2: str
    score: str
    event: str
    date: str
    maps: list[dict] = []


# =============================================================================
# PLAYERS
# =============================================================================

class PlayerProfile(BaseModel):
    """Player profile response."""
    id: str
    handle: str
    name: str
    country: Optional[str] = None
    team: Optional[str] = None
    image_url: Optional[str] = None


class PlayerStats(BaseModel):
    """Player statistics."""
    rating: float
    acs: float
    kd: float
    kast: Optional[float] = None
    adr: float
    headshot_pct: Optional[float] = None


class PlayerMatch(BaseModel):
    """Player match history entry."""
    match_id: str
    opponent: str = ""  # Opponent team name
    score: str = ""  # e.g. "2-1"
    result: str = ""  # "win", "loss", "draw"
    date: str = ""
    event: str = ""
    phase: str = ""  # e.g. "Main Event", "Group Stage"


# =============================================================================
# TEAMS
# =============================================================================

class TeamInfo(BaseModel):
    """Team information."""
    id: str
    name: str
    tag: str
    region: str
    logo_url: Optional[str] = None


class RosterPlayer(BaseModel):
    """Team roster player."""
    player_id: str = ""
    handle: str
    name: str = ""
    role: Optional[str] = None
    country: Optional[str] = None
    is_captain: bool = False


class TeamWithRoster(TeamInfo):
    """Team with full roster."""
    roster: list[RosterPlayer] = []


# =============================================================================
# RANKINGS
# =============================================================================

class RankingEntry(BaseModel):
    """Team ranking entry."""
    rank: str
    team: str
    country: str
    record: str
    earnings: str
    logo: Optional[str] = None


class RankingsResponse(BaseModel):
    """Rankings response."""
    region: str
    rankings: list[RankingEntry]


# =============================================================================
# NEWS
# =============================================================================

class NewsArticle(BaseModel):
    """News article."""
    title: str
    description: str
    date: str
    author: str
    url: str


class NewsResponse(BaseModel):
    """News response."""
    articles: list[NewsArticle]
    count: int


# =============================================================================
# HEALTH & META
# =============================================================================

class HealthResponse(BaseModel):
    """Health check response."""
    status: str = "healthy"
    version: str
    database: str = "disconnected"


class ErrorResponse(BaseModel):
    """Error response."""
    error: bool = True
    message: str
    code: str
    status: int
