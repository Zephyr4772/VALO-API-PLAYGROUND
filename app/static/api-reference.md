# VCT Pro API Reference
> Complete endpoint documentation for the VCT Pro API Foundation

**Base URL:** `http://localhost:8001`  
**Version:** 1.0.0  
**Total Endpoints:** 22

---

## 🎮 Matches

### GET /api/v1/matches/live
Returns currently live matches.

**Parameters:** None

**Example:**
```
GET /api/v1/matches/live
```

---

### GET /api/v1/matches/upcoming
Returns scheduled upcoming matches.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| limit | integer | No | 10 | Number of matches (1-50) |

**Example:**
```
GET /api/v1/matches/upcoming?limit=25
```

---

### GET /api/v1/matches/results
Returns recently completed matches.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| limit | integer | No | 10 | Number of matches (1-50) |

**Example:**
```
GET /api/v1/matches/results?limit=10
```

---

### GET /api/v1/matches/{match_id}
Returns detailed information for a specific match.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| match_id | string | Yes | VLR.gg match ID |

**Example:**
```
GET /api/v1/matches/530935
```

---

## 👤 Players

### GET /api/v1/players/{player_id}
Returns player profile information.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| player_id | string | Yes | VLR.gg player ID |

**Popular Player IDs:**
- TenZ: `4164`
- yay: `2716`
- Demon1: `13898`
- Aspas: `9173`

**Example:**
```
GET /api/v1/players/4164
```

---

### GET /api/v1/players/{player_id}/matches
Returns player's match history.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| player_id | string | Yes | - | VLR.gg player ID |
| limit | integer | No | 20 | Number of matches (1-50) |

**Example:**
```
GET /api/v1/players/4164/matches?limit=10
```

---

### GET /api/v1/players/{player_id}/agents
Returns player's agent usage statistics.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| player_id | string | Yes | - | VLR.gg player ID |
| timespan | string | No | all | Time period: `all`, `60d`, `90d` |

**Example:**
```
GET /api/v1/players/4164/agents?timespan=60d
```

---

### GET /api/v1/players/{player_id}/stats
Returns player's career statistics (rating, ACS, K/D, KAST).

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| player_id | string | Yes | - | VLR.gg player ID |
| timespan | string | No | all | Time period: `all`, `60d`, `90d` |

**Example:**
```
GET /api/v1/players/4164/stats?timespan=all
```

---

## 🏆 Teams

### GET /api/v1/teams/{team_id}
Returns team information.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| team_id | string | Yes | VLR.gg team ID |

**Popular Team IDs:**
- Sentinels: `1034`
- LOUD: `2593`
- Fnatic: `8127`
- Gen.G: `8403`
- Paper Rex: `2260`
- DRX: `8226`

**Example:**
```
GET /api/v1/teams/1034
```

---

### GET /api/v1/teams/{team_id}/roster
Returns current team roster.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| team_id | string | Yes | VLR.gg team ID |

**Example:**
```
GET /api/v1/teams/1034/roster
```

---

### GET /api/v1/teams/{team_id}/matches
Returns team's match history.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| team_id | string | Yes | - | VLR.gg team ID |
| status | string | No | all | Filter: `all`, `upcoming`, `completed` |
| limit | integer | No | 20 | Number of matches (1-50) |

**Example:**
```
GET /api/v1/teams/1034/matches?status=completed&limit=10
```

---

### GET /api/v1/teams/{team_id}/stats
Returns team performance statistics.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| team_id | string | Yes | - | VLR.gg team ID |
| timespan | string | No | all | Time period: `all`, `60d` |

**Example:**
```
GET /api/v1/teams/1034/stats
```

---

### GET /api/v1/teams/{team_id}/events
Returns team's tournament placement history.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| team_id | string | Yes | - | VLR.gg team ID |
| limit | integer | No | 10 | Number of events (1-50) |

**Example:**
```
GET /api/v1/teams/1034/events?limit=5
```

---

### GET /api/v1/teams/rankings
Returns power rankings by region.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| region | string | No | na | Region code |

**Region Codes:**
- `na` - North America
- `eu` - Europe
- `ap` - Asia Pacific
- `kr` - Korea
- `jp` - Japan
- `br` - Brazil
- `latam` - Latin America

**Example:**
```
GET /api/v1/teams/rankings?region=eu
```

---

## 🎪 Events

### GET /api/v1/events
Returns list of tournaments and events.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| status | string | No | all | Filter: `all`, `ongoing`, `upcoming`, `completed` |
| region | string | No | all | Region: `all`, `na`, `eu`, `ap` |
| limit | integer | No | 20 | Number of events (1-50) |

**Example:**
```
GET /api/v1/events?status=ongoing&region=na&limit=10
```

---

### GET /api/v1/events/{event_id}
Returns detailed event information.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| event_id | string | Yes | VLR.gg event ID |

**Example:**
```
GET /api/v1/events/2094
```

---

### GET /api/v1/events/{event_id}/standings
Returns event standings/leaderboard.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| event_id | string | Yes | VLR.gg event ID |

**Example:**
```
GET /api/v1/events/2094/standings
```

---

### GET /api/v1/events/{event_id}/matches
Returns all matches in an event.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| event_id | string | Yes | - | VLR.gg event ID |
| status | string | No | all | Filter: `all`, `upcoming`, `completed` |

**Example:**
```
GET /api/v1/events/2094/matches?status=upcoming
```

---

### GET /api/v1/events/{event_id}/teams
Returns teams participating in an event.

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| event_id | string | Yes | VLR.gg event ID |

**Example:**
```
GET /api/v1/events/2094/teams
```

---

## 🔧 Utilities

### GET /api/v1/news
Returns latest Valorant esports news.

**Parameters:** None

**Example:**
```
GET /api/v1/news
```

---

### GET /api/v1/search
Search for players, teams, or events.

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| q | string | Yes | - | Search query (min 2 characters) |
| type | string | No | all | Filter: `all`, `players`, `teams` |
| limit | integer | No | 10 | Max results (1-20) |

**Example:**
```
GET /api/v1/search?q=TenZ&type=players&limit=5
```

---

### GET /health
Returns API health status.

**Parameters:** None

**Example:**
```
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0"
}
```

---

## Quick Reference Table

| Category | Endpoint | Description |
|----------|----------|-------------|
| Matches | `/matches/live` | Live matches |
| Matches | `/matches/upcoming` | Scheduled matches |
| Matches | `/matches/results` | Completed matches |
| Matches | `/matches/{id}` | Match details |
| Players | `/players/{id}` | Player profile |
| Players | `/players/{id}/matches` | Player match history |
| Players | `/players/{id}/agents` | Agent statistics |
| Players | `/players/{id}/stats` | Career statistics |
| Teams | `/teams/{id}` | Team info |
| Teams | `/teams/{id}/roster` | Team roster |
| Teams | `/teams/{id}/matches` | Team matches |
| Teams | `/teams/{id}/stats` | Team statistics |
| Teams | `/teams/{id}/events` | Event placements |
| Teams | `/teams/rankings` | Power rankings |
| Events | `/events` | List events |
| Events | `/events/{id}` | Event details |
| Events | `/events/{id}/standings` | Event standings |
| Events | `/events/{id}/matches` | Event matches |
| Events | `/events/{id}/teams` | Event teams |
| Utils | `/news` | Latest news |
| Utils | `/search` | Search all |
| Utils | `/health` | API status |

---

*Generated by VCT Pro API Foundation*
