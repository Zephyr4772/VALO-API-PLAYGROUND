"""
Teams API Endpoints
===================
Team info and rosters.
"""
from fastapi import APIRouter, HTTPException
from ...services.vlr_service import vlr_service
from ...schemas.responses import TeamInfo, RosterPlayer, ErrorResponse

router = APIRouter(prefix="/teams", tags=["Teams"])


@router.get(
    "/{team_id}",
    response_model=TeamInfo,
    responses={404: {"model": ErrorResponse}},
    summary="Get team info",
    description="Returns team information."
)
def get_team(team_id: str):
    """
    Get team information.
    
    - **team_id**: VLR.gg team ID
    """
    team = vlr_service.get_team(team_id)
    if not team:
        raise HTTPException(
            status_code=404,
            detail={
                "error": True,
                "message": f"Team {team_id} not found",
                "code": "TEAM_NOT_FOUND",
                "status": 404
            }
        )
    return team


@router.get(
    "/{team_id}/roster",
    response_model=list[RosterPlayer],
    summary="Get team roster",
    description="Returns the team's current roster."
)
def get_team_roster(team_id: str):
    """
    Get team's current roster.
    
    - **team_id**: VLR.gg team ID
    """
    roster = vlr_service.get_team_roster(team_id)
    return roster
