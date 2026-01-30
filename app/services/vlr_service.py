"""
VLR Service
===========
Main service for fetching Valorant esports data.
Uses vlrdevapi as primary source, vlrggapi as backup.
"""
import httpx
from typing import Optional, Any
from ..core.config import settings
from ..core.cache import cache


class VLRService:
    """
    Service layer for fetching VLR.gg data.
    
    Data Sources:
    - vlrdevapi: Primary (Python library) - Players, Teams, Matches, Events
    - vlrggapi: Backup (REST API) - News, Rankings, Fallback
    - valorantproapi: Deep stats (our scraper) - KAST, HS%, FK/FD
    """
    
    def __init__(self):
        self.vlrggapi_base = settings.VLRGGAPI_BASE_URL
    
    # =========================================================================
    # MATCHES
    # =========================================================================
    
    def get_live_matches(self) -> list[dict]:
        """
        Get currently live matches.
        Uses vlrdevapi, falls back to vlrggapi.
        """
        cache_key = "matches:live"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            live_matches = vlr.matches.live()
            result = self._format_matches(live_matches, "live")
        except Exception as e:
            # Fallback to vlrggapi
            result = self._get_matches_from_vlrggapi("live_score")
        
        cache.set(cache_key, result, settings.CACHE_TTL_LIVE)
        return result
    
    def get_upcoming_matches(self, limit: int = 10) -> list[dict]:
        """Get upcoming scheduled matches."""
        cache_key = f"matches:upcoming:{limit}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            upcoming = vlr.matches.upcoming(limit=limit)
            result = self._format_matches(upcoming, "upcoming")
        except Exception:
            result = self._get_matches_from_vlrggapi("upcoming")
        
        cache.set(cache_key, result, settings.CACHE_TTL_UPCOMING)
        return result
    
    def get_results(self, limit: int = 10) -> list[dict]:
        """Get recently completed matches."""
        cache_key = f"matches:results:{limit}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            results = vlr.matches.completed(limit=limit)
            result = self._format_matches(results, "completed")
        except Exception:
            result = self._get_matches_from_vlrggapi("results")
        
        cache.set(cache_key, result, settings.CACHE_TTL_RESULTS)
        return result
    
    def get_match_details(self, match_id: str) -> Optional[dict]:
        """Get detailed match info including maps."""
        cache_key = f"match:{match_id}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            match_info = vlr.series.info(match_id=int(match_id))
            result = self._format_match_details(match_info)
            cache.set(cache_key, result, settings.CACHE_TTL_RESULTS)
            return result
        except Exception as e:
            return None
    
    # =========================================================================
    # PLAYERS
    # =========================================================================
    
    def get_player(self, player_id: str) -> Optional[dict]:
        """Get player profile."""
        cache_key = f"player:{player_id}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            profile = vlr.players.profile(player_id=int(player_id))
            result = self._format_player(profile)
            cache.set(cache_key, result, settings.CACHE_TTL_PLAYER)
            return result
        except Exception:
            return None
    
    def get_player_matches(self, player_id: str, limit: int = 20) -> list[dict]:
        """Get player's recent match history."""
        cache_key = f"player:{player_id}:matches:{limit}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            matches = vlr.players.matches(player_id=int(player_id), limit=limit)
            result = [self._format_player_match(m) for m in matches]
            cache.set(cache_key, result, settings.CACHE_TTL_PLAYER)
            return result
        except Exception:
            return []
    
    # =========================================================================
    # TEAMS
    # =========================================================================
    
    def get_team(self, team_id: str) -> Optional[dict]:
        """Get team info."""
        cache_key = f"team:{team_id}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            team = vlr.teams.info(team_id=int(team_id))
            result = self._format_team(team)
            cache.set(cache_key, result, settings.CACHE_TTL_TEAM)
            return result
        except Exception:
            return None
    
    def get_team_roster(self, team_id: str) -> list[dict]:
        """Get team's current roster."""
        cache_key = f"team:{team_id}:roster"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            roster = vlr.teams.roster(team_id=int(team_id))
            result = [self._format_roster_player(p) for p in roster]
            cache.set(cache_key, result, settings.CACHE_TTL_TEAM)
            return result
        except Exception:
            return []
    
    def get_rankings(self, region: str = "na") -> list[dict]:
        """Get team power rankings by region."""
        cache_key = f"rankings:{region}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        # Rankings come from vlrggapi
        result = self._get_rankings_from_vlrggapi(region)
        cache.set(cache_key, result, settings.CACHE_TTL_TEAM)
        return result
    
    # =========================================================================
    # NEWS
    # =========================================================================
    
    def get_news(self) -> list[dict]:
        """Get latest news articles."""
        cache_key = "news:latest"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        result = self._get_news_from_vlrggapi()
        cache.set(cache_key, result, settings.CACHE_TTL_NEWS)
        return result
    
    # =========================================================================
    # EVENTS
    # =========================================================================
    
    def get_events(self, status: str = "all", region: str = "all", limit: int = 20) -> list[dict]:
        """Get list of events/tournaments."""
        cache_key = f"events:{status}:{region}:{limit}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            # vlrdevapi doesn't have events.list, use search.search_events instead
            # For browsing, search for common event keywords
            search_terms = ["VCT", "Champions", "Masters", "Challengers"]
            all_events = []
            seen_ids = set()
            
            for term in search_terms:
                try:
                    events = vlr.search.search_events(term)
                    for e in events:
                        event_id = getattr(e, 'event_id', None)
                        if event_id and event_id not in seen_ids:
                            seen_ids.add(event_id)
                            all_events.append(self._format_event(e))
                except:
                    pass
            
            # Sort by event_id (higher = more recent) and limit
            result = sorted(all_events, key=lambda x: int(x.get('id', 0)), reverse=True)[:limit]
        except Exception:
            result = []
        
        cache.set(cache_key, result, settings.CACHE_TTL_RESULTS)
        return result
    
    def get_event_details(self, event_id: str) -> Optional[dict]:
        """Get detailed event info."""
        cache_key = f"event:{event_id}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            event = vlr.events.info(event_id=int(event_id))
            result = self._format_event_details(event)
            cache.set(cache_key, result, settings.CACHE_TTL_RESULTS)
            return result
        except Exception:
            return None
    
    def get_event_standings(self, event_id: str) -> list[dict]:
        """Get event standings."""
        cache_key = f"event:{event_id}:standings"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            standings = vlr.events.standings(event_id=int(event_id))
            result = [{"team": str(s), "placement": i+1} for i, s in enumerate(standings)]
        except Exception:
            result = []
        
        cache.set(cache_key, result, settings.CACHE_TTL_RESULTS)
        return result
    
    def get_event_matches(self, event_id: str, status: str = "all") -> list[dict]:
        """Get matches for an event."""
        cache_key = f"event:{event_id}:matches:{status}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            # Try to get matches for this event
            matches = vlr.events.matches(event_id=int(event_id))
            result = self._format_matches(matches, status)
        except Exception:
            result = []
        
        cache.set(cache_key, result, settings.CACHE_TTL_RESULTS)
        return result
    
    def get_event_teams(self, event_id: str) -> list[dict]:
        """Get teams participating in an event."""
        cache_key = f"event:{event_id}:teams"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            teams = vlr.events.teams(event_id=int(event_id))
            result = [self._format_team(t) for t in teams]
        except Exception:
            result = []
        
        cache.set(cache_key, result, settings.CACHE_TTL_RESULTS)
        return result
    
    # =========================================================================
    # PLAYER STATS
    # =========================================================================
    
    def get_player_agent_stats(self, player_id: str, timespan: str = "all") -> list[dict]:
        """Get player's agent usage statistics."""
        cache_key = f"player:{player_id}:agents:{timespan}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            stats = vlr.players.agent_stats(player_id=int(player_id))
            result = [self._format_agent_stat(s) for s in stats]
        except Exception:
            result = []
        
        cache.set(cache_key, result, settings.CACHE_TTL_PLAYER)
        return result
    
    def get_player_stats(self, player_id: str, timespan: str = "all") -> dict:
        """Get player's career statistics."""
        cache_key = f"player:{player_id}:stats:{timespan}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            profile = vlr.players.profile(player_id=int(player_id))
            result = {
                "rating": getattr(profile, "rating", None),
                "acs": getattr(profile, "acs", None),
                "kd": getattr(profile, "kd", None),
                "kast": getattr(profile, "kast", None),
                "adr": getattr(profile, "adr", None),
                "headshot_pct": getattr(profile, "headshot_pct", None),
                "clutch_pct": getattr(profile, "clutch_pct", None),
                "first_kills": getattr(profile, "first_kills", None),
                "first_deaths": getattr(profile, "first_deaths", None),
            }
        except Exception:
            result = {}
        
        cache.set(cache_key, result, settings.CACHE_TTL_PLAYER)
        return result
    
    # =========================================================================
    # TEAM EXTENDED
    # =========================================================================
    
    def get_team_matches(self, team_id: str, status: str = "all", limit: int = 20) -> list[dict]:
        """Get team's match history."""
        cache_key = f"team:{team_id}:matches:{status}:{limit}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            matches = vlr.teams.matches(team_id=int(team_id), limit=limit)
            result = self._format_matches(matches, status)
        except Exception:
            result = []
        
        cache.set(cache_key, result, settings.CACHE_TTL_TEAM)
        return result
    
    def get_team_stats(self, team_id: str, timespan: str = "all") -> dict:
        """Get team statistics."""
        cache_key = f"team:{team_id}:stats:{timespan}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            team = vlr.teams.info(team_id=int(team_id))
            result = {
                "win_rate": getattr(team, "win_rate", None),
                "maps_played": getattr(team, "maps_played", None),
                "avg_rating": getattr(team, "avg_rating", None),
            }
        except Exception:
            result = {}
        
        cache.set(cache_key, result, settings.CACHE_TTL_TEAM)
        return result
    
    def get_team_events(self, team_id: str, limit: int = 10) -> list[dict]:
        """Get team's event history."""
        cache_key = f"team:{team_id}:events:{limit}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        try:
            import vlrdevapi as vlr
            placements = vlr.teams.placements(team_id=int(team_id), limit=limit)
            result = [self._format_placement(p) for p in placements]
        except Exception:
            result = []
        
        cache.set(cache_key, result, settings.CACHE_TTL_TEAM)
        return result
    
    # =========================================================================
    # SEARCH
    # =========================================================================
    
    def search(self, query: str, search_type: str = "all", limit: int = 10) -> list[dict]:
        """Search for players, teams, or events."""
        cache_key = f"search:{query}:{search_type}:{limit}"
        cached_data = cache.get(cache_key)
        if cached_data:
            return cached_data
        
        results = []
        try:
            import vlrdevapi as vlr
            
            if search_type in ["all", "players"]:
                # Correct function name is search_players, not players
                players = vlr.search.search_players(query)
                for p in players[:limit]:
                    results.append({
                        "type": "player",
                        "id": str(getattr(p, "player_id", "")),
                        "name": getattr(p, "ign", ""),
                        "real_name": getattr(p, "real_name", ""),
                        "country": getattr(p, "country", ""),
                        "image_url": getattr(p, "image_url", ""),
                    })
            
            if search_type in ["all", "teams"]:
                # Correct function name is search_teams, not teams
                teams = vlr.search.search_teams(query)
                for t in teams[:limit]:
                    results.append({
                        "type": "team",
                        "id": str(getattr(t, "team_id", "")),
                        "name": getattr(t, "name", ""),
                        "tag": getattr(t, "tag", ""),
                        "country": getattr(t, "country", ""),
                        "logo_url": getattr(t, "logo_url", ""),
                    })
            
            if search_type in ["all", "events"]:
                # Search events too
                events = vlr.search.search_events(query)
                for e in events[:limit]:
                    results.append({
                        "type": "event",
                        "id": str(getattr(e, "event_id", "")),
                        "name": getattr(e, "name", ""),
                        "date_range": getattr(e, "date_range", ""),
                        "prize": getattr(e, "prize", ""),
                        "image_url": getattr(e, "image_url", ""),
                    })
        except Exception:
            pass
        
        cache.set(cache_key, results, 60)  # Cache for 1 minute
        return results[:limit]
    
    # =========================================================================
    # VLRGGAPI HELPERS (Backup/News source)
    # =========================================================================
    
    def _get_matches_from_vlrggapi(self, match_type: str) -> list[dict]:
        """Fetch matches from vlrggapi REST API."""
        try:
            with httpx.Client(timeout=10.0) as client:
                response = client.get(f"{self.vlrggapi_base}/match?q={match_type}")
                response.raise_for_status()
                data = response.json()
                
                segments = data.get("data", {}).get("segments", [])
                return [self._format_vlrggapi_match(m) for m in segments]
        except Exception:
            return []
    
    def _get_rankings_from_vlrggapi(self, region: str) -> list[dict]:
        """Fetch rankings from vlrggapi."""
        try:
            with httpx.Client(timeout=10.0) as client:
                response = client.get(f"{self.vlrggapi_base}/rankings?region={region}")
                response.raise_for_status()
                data = response.json()
                
                rankings = data.get("data", [])
                return [self._format_ranking(r) for r in rankings]
        except Exception:
            return []
    
    def _get_news_from_vlrggapi(self) -> list[dict]:
        """Fetch news from vlrggapi."""
        try:
            with httpx.Client(timeout=10.0) as client:
                response = client.get(f"{self.vlrggapi_base}/news")
                response.raise_for_status()
                data = response.json()
                
                segments = data.get("data", {}).get("segments", [])
                return [self._format_news(n) for n in segments]
        except Exception:
            return []
    
    # =========================================================================
    # FORMATTERS
    # =========================================================================
    
    def _format_matches(self, matches: Any, status: str) -> list[dict]:
        """Format vlrdevapi match objects to dict."""
        result = []
        for m in matches:
            try:
                result.append({
                    "match_id": str(getattr(m, "match_id", getattr(m, "id", ""))),
                    "team1": {
                        "name": getattr(m.team1, "name", "TBD") if hasattr(m, "team1") else "TBD",
                        "score": getattr(m, "score1", 0) if hasattr(m, "score1") else 0,
                    },
                    "team2": {
                        "name": getattr(m.team2, "name", "TBD") if hasattr(m, "team2") else "TBD",
                        "score": getattr(m, "score2", 0) if hasattr(m, "score2") else 0,
                    },
                    "event": getattr(m, "event", ""),
                    "status": status,
                    "time": getattr(m, "time", ""),
                })
            except Exception:
                continue
        return result
    
    def _format_vlrggapi_match(self, match: dict) -> dict:
        """Format vlrggapi match response."""
        return {
            "match_id": match.get("match_page", "").split("/")[0] if match.get("match_page") else "",
            "team1": {
                "name": match.get("team1", "TBD"),
                "score": match.get("score1", "0"),
            },
            "team2": {
                "name": match.get("team2", "TBD"),
                "score": match.get("score2", "0"),
            },
            "event": match.get("tournament_name", ""),
            "status": match.get("status", ""),
            "time": match.get("time_until_match", ""),
        }
    
    def _format_match_details(self, match: Any) -> dict:
        """Format detailed match info."""
        # Convert date objects to strings
        date_val = getattr(match, "date", "")
        if hasattr(date_val, 'isoformat'):
            date_val = date_val.isoformat()
        elif date_val and not isinstance(date_val, str):
            date_val = str(date_val)
        
        # Convert score to string safely
        score_val = getattr(match, "score", "")
        if score_val and not isinstance(score_val, str):
            score_val = str(score_val)
        
        return {
            "match_id": str(getattr(match, "series_id", getattr(match, "match_id", ""))),
            "team1": getattr(match.team1, "name", "TBD") if hasattr(match, "team1") and match.team1 else "TBD",
            "team2": getattr(match.team2, "name", "TBD") if hasattr(match, "team2") and match.team2 else "TBD",
            "score": score_val,
            "event": str(getattr(match, "event", getattr(match, "event_name", ""))),
            "date": date_val,
            "maps": [],  # TODO: Parse maps
        }
    
    def _format_player(self, profile: Any) -> dict:
        """Format player profile."""
        # Get player IGN from aliases (array) or try ign attribute
        aliases = getattr(profile, 'aliases', None) or []
        ign = aliases[0] if aliases else getattr(profile, 'ign', '')
        
        # Get team from current_team (not just team)
        team = None
        if hasattr(profile, 'current_team') and profile.current_team:
            team = getattr(profile.current_team, 'name', '')
        
        return {
            "id": str(getattr(profile, "player_id", getattr(profile, "id", ""))),
            "handle": ign,
            "name": getattr(profile, "real_name", ""),
            "country": getattr(profile, "country", ""),
            "team": team,
            "image_url": getattr(profile, "avatar_url", ""),
        }
    
    def _format_player_match(self, match: Any) -> dict:
        """Format player match history entry."""
        # Convert date objects to strings
        date_val = getattr(match, "date", "")
        if hasattr(date_val, 'isoformat'):
            date_val = date_val.isoformat()
        elif date_val and not isinstance(date_val, str):
            date_val = str(date_val)
        
        # Get opponent info (vlrdevapi uses opponent_team, not team1/team2)
        opponent = getattr(match, "opponent_team", None)
        opponent_name = ""
        if opponent:
            opponent_name = getattr(opponent, "name", str(opponent))
        
        # Build score string
        player_score = getattr(match, "player_score", "")
        opponent_score = getattr(match, "opponent_score", "")
        score = f"{player_score}-{opponent_score}" if player_score or opponent_score else ""
        
        # Get result
        result = getattr(match, "result", "")
        
        return {
            "match_id": str(getattr(match, "match_id", getattr(match, "series_id", ""))),
            "opponent": opponent_name,
            "score": score,
            "result": str(result) if result else "",
            "date": date_val,
            "event": str(getattr(match, "event", getattr(match, "event_name", ""))),
            "phase": str(getattr(match, "phase", "")),
        }
    
    def _format_team(self, team: Any) -> dict:
        """Format team info."""
        return {
            "id": str(getattr(team, "team_id", getattr(team, "id", ""))),
            "name": getattr(team, "name", ""),
            "tag": getattr(team, "tag", ""),
            "region": getattr(team, "country", getattr(team, "region", "")),
            "logo_url": getattr(team, "logo", getattr(team, "logo_url", getattr(team, "image_url", ""))),
        }
    
    def _format_roster_player(self, player: Any) -> dict:
        """Format roster player."""
        return {
            "player_id": str(getattr(player, "player_id", "")),
            "handle": getattr(player, "ign", getattr(player, "handle", "")),
            "name": getattr(player, "real_name", getattr(player, "name", "")),
            "role": getattr(player, "role", ""),
            "country": getattr(player, "country", ""),
            "is_captain": getattr(player, "is_captain", False),
        }
    
    def _format_ranking(self, ranking: dict) -> dict:
        """Format ranking entry."""
        return {
            "rank": ranking.get("rank", ""),
            "team": ranking.get("team", ""),
            "country": ranking.get("country", ""),
            "record": ranking.get("record", ""),
            "earnings": ranking.get("earnings", ""),
            "logo": ranking.get("logo", ""),
        }
    
    def _format_news(self, news: dict) -> dict:
        """Format news article."""
        return {
            "title": news.get("title", ""),
            "description": news.get("description", ""),
            "date": news.get("date", ""),
            "author": news.get("author", ""),
            "url": f"https://vlr.gg{news.get('url_path', '')}",
        }
    
    def _format_event(self, event: Any) -> dict:
        """Format event/tournament from search results."""
        return {
            "id": str(getattr(event, "event_id", getattr(event, "id", ""))),
            "name": getattr(event, "name", ""),
            "date_range": getattr(event, "date_range", ""),
            "prize": str(getattr(event, "prize", "")) if getattr(event, "prize", None) else "",
            "image_url": getattr(event, "image_url", ""),
            "url": getattr(event, "url", ""),
        }
    
    def _format_event_details(self, event: Any) -> dict:
        """Format detailed event info from events.info."""
        return {
            "id": str(getattr(event, "id", "")),
            "name": getattr(event, "name", ""),
            "subtitle": getattr(event, "subtitle", ""),
            "date_text": getattr(event, "date_text", ""),
            "location": getattr(event, "location", ""),
            "prize": str(getattr(event, "prize", "")) if getattr(event, "prize", None) else "",
            "regions": getattr(event, "regions", []),
        }
    
    def _format_agent_stat(self, stat: Any) -> dict:
        """Format agent statistics."""
        return {
            "agent": getattr(stat, "agent", ""),
            "games": getattr(stat, "games", 0),
            "win_pct": getattr(stat, "win_pct", None),
            "acs": getattr(stat, "acs", None),
            "kd": getattr(stat, "kd", None),
        }
    
    def _format_placement(self, placement: Any) -> dict:
        """Format team event placement."""
        return {
            "event": getattr(placement, "event", ""),
            "placement": getattr(placement, "placement", ""),
            "date": getattr(placement, "date", ""),
        }


# Service singleton
vlr_service = VLRService()

