"""
Matches API Endpoints
=====================
Match details lookup.
"""
from fastapi import APIRouter, HTTPException
from ...services.vlr_service import vlr_service
from ...schemas.responses import MatchDetail, ErrorResponse

router = APIRouter(prefix="/matches", tags=["Matches"])


@router.get(
    "/{match_id}",
    response_model=MatchDetail,
    responses={404: {"model": ErrorResponse}},
    summary="Get match details",
    description="Returns detailed information about a specific match."
)
def get_match(match_id: str):
    """
    Get detailed match information including maps and scores.
    
    - **match_id**: VLR.gg match ID
    """
    match = vlr_service.get_match_details(match_id)
    if not match:
        raise HTTPException(
            status_code=404,
            detail={
                "error": True,
                "message": f"Match {match_id} not found",
                "code": "MATCH_NOT_FOUND",
                "status": 404
            }
        )
    return match
