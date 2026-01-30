"""
Players API Endpoints
=====================
Player profiles and statistics.
"""
from fastapi import APIRouter, HTTPException, Query
from ...services.vlr_service import vlr_service
from ...schemas.responses import PlayerProfile, PlayerMatch, ErrorResponse

router = APIRouter(prefix="/players", tags=["Players"])


@router.get(
    "/{player_id}",
    response_model=PlayerProfile,
    responses={404: {"model": ErrorResponse}},
    summary="Get player profile",
    description="Returns player profile information."
)
def get_player(player_id: str):
    """
    Get player profile information.
    
    - **player_id**: VLR.gg player ID
    """
    player = vlr_service.get_player(player_id)
    if not player:
        raise HTTPException(
            status_code=404,
            detail={
                "error": True,
                "message": f"Player {player_id} not found",
                "code": "PLAYER_NOT_FOUND",
                "status": 404
            }
        )
    return player


@router.get(
    "/{player_id}/matches",
    response_model=list[PlayerMatch],
    summary="Get player match history",
    description="Returns the player's recent match history."
)
def get_player_matches(
    player_id: str,
    limit: int = Query(default=20, ge=1, le=100, description="Number of matches")
):
    """
    Get player's recent match history.
    
    - **player_id**: VLR.gg player ID
    - **limit**: Number of matches (1-100, default 20)
    """
    matches = vlr_service.get_player_matches(player_id, limit=limit)
    return matches


@router.get(
    "/{player_id}/agents",
    summary="Get player agent stats",
    description="Returns statistics for each agent the player has used."
)
def get_player_agent_stats(
    player_id: str,
    timespan: str = Query(default="all", description="Time period: all, 60d, 90d")
):
    """
    Get player's agent usage statistics.
    
    Returns picks, win rate, ACS, K/D for each agent.
    
    - **player_id**: VLR.gg player ID
    - **timespan**: Filter by time period
    """
    stats = vlr_service.get_player_agent_stats(player_id, timespan=timespan)
    return {"player_id": player_id, "agents": stats}
