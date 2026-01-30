"""
Events API Endpoints
====================
Tournament and event data.
"""
from fastapi import APIRouter, HTTPException, Query
from ...services.vlr_service import vlr_service

router = APIRouter(prefix="/events", tags=["Events"])


@router.get(
    "",
    summary="List events",
    description="Get list of Valorant esports events/tournaments."
)
def list_events(
    limit: int = Query(default=20, ge=1, le=100)
):
    """
    Get list of events/tournaments.
    
    - **limit**: Number of events to return
    """
    events = vlr_service.get_events(limit=limit)
    return {"events": events, "count": len(events)}


@router.get(
    "/{event_id}",
    summary="Get event details",
    description="Get detailed information about a specific event."
)
def get_event(event_id: str):
    """Get event details including name, location, prize, and dates."""
    event = vlr_service.get_event_details(event_id)
    if not event:
        raise HTTPException(status_code=404, detail="Event not found")
    return event


@router.get(
    "/{event_id}/teams",
    summary="Get event teams",
    description="Get all teams participating in an event."
)
def get_event_teams(event_id: str):
    """Get participating teams for an event."""
    teams = vlr_service.get_event_teams(event_id)
    return {"event_id": event_id, "teams": teams, "count": len(teams)}
