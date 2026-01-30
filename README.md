# VALO API Playground

<div align="center">

![Valorant](https://img.shields.io/badge/VALORANT-ff4655?style=for-the-badge&logo=valorant&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-3776ab?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

**A production-ready REST API for Valorant esports data with an interactive playground UI.**

[Live Demo](#-quick-start) • [API Docs](#-api-endpoints) • [Credits](#-credits)

</div>

---

## 🎯 What is This?

**VALO API Playground** is an open-source FastAPI backend that provides clean, structured access to Valorant esports data. It wraps the complexity of web scraping and data normalization into simple REST endpoints.

### Built For:
- � **Developers** building Valorant companion apps, stat trackers, or fantasy leagues
- 📊 **Data analysts** who need structured esports data for analysis
- 🎓 **Learners** looking for a well-structured FastAPI project example

### Key Features:
- **12 Working Endpoints** - Players, teams, matches, events, news, and search
- **Interactive Playground** - Test APIs directly in your browser with a beautiful UI
- **Real-time Data** - Live data fetched from VLR.gg
- **Zero Config** - Clone, install, run - no database or API keys required
- **Proper Caching** - In-memory cache with configurable TTL

---

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/Zephyr4772/VALO-API-PLAYGROUND.git
cd VALO-API-PLAYGROUND

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload --port 8000
```

🎮 **Open http://localhost:8000** → Interactive API Playground

---

## 📡 API Endpoints

### Players
| Endpoint | Description |
|----------|-------------|
| `GET /api/v1/players/{id}` | Player profile (name, team, country, avatar) |
| `GET /api/v1/players/{id}/agents` | Agent usage stats with ACS, K/D, win rate |
| `GET /api/v1/players/{id}/matches` | Recent match history with results |

### Teams
| Endpoint | Description |
|----------|-------------|
| `GET /api/v1/teams/{id}` | Team info (name, tag, region, logo) |
| `GET /api/v1/teams/{id}/roster` | Full roster with player roles |

### Matches
| Endpoint | Description |
|----------|-------------|
| `GET /api/v1/matches/{id}` | Match details with maps and scores |

### Events
| Endpoint | Description |
|----------|-------------|
| `GET /api/v1/events` | List of tournaments |
| `GET /api/v1/events/{id}` | Event details (location, prize, dates) |
| `GET /api/v1/events/{id}/teams` | Participating teams |

### Utilities
| Endpoint | Description |
|----------|-------------|
| `GET /api/v1/news` | Latest Valorant esports news |
| `GET /api/v1/search?q={query}&type={type}` | Search players, teams, or events |
| `GET /health` | API health check |

---

## 📂 Project Structure

```
VALO-API-PLAYGROUND/
├── app/
│   ├── main.py                 # FastAPI application entry
│   ├── api/v1/                 # Route handlers
│   │   ├── players.py
│   │   ├── teams.py
│   │   ├── matches.py
│   │   ├── events.py
│   │   ├── news.py
│   │   └── search.py
│   ├── services/
│   │   └── vlr_service.py      # Data fetching & formatting
│   ├── schemas/
│   │   └── responses.py        # Pydantic models
│   ├── core/
│   │   ├── config.py           # App settings
│   │   └── cache.py            # In-memory caching
│   └── static/
│       ├── playground.html     # Interactive UI
│       └── api-reference.md    # API documentation
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🔗 Available URLs

| URL | Description |
|-----|-------------|
| `/` | Redirects to Playground |
| `/playground` | Interactive API testing UI |
| `/docs` | Swagger UI documentation |
| `/redoc` | ReDoc documentation |
| `/health` | Health check endpoint |

---

## ⚙️ Configuration

Copy `.env.example` to `.env` and customize:

```env
APP_NAME=VALO API Playground
DEBUG=true

# Cache TTLs (seconds)
CACHE_TTL_LIVE=10
CACHE_TTL_PLAYER=300
CACHE_TTL_TEAM=600
CACHE_TTL_RESULTS=300
```

---

## � Credits

This project wouldn't be possible without these amazing open-source resources:

### Data Sources

| Source | Purpose | Link |
|--------|---------|------|
| **vlrdevapi** | Primary data library for players, teams, matches, events | [GitHub](https://github.com/Vanshbordia/vlrdevapi) |
| **vlrggapi** | News feed API | [API](https://vlrggapi.vercel.app) |
| **VLR.gg** | Original data source | [Website](https://vlr.gg) |

### Special Thanks

- **[Vansh Bordia](https://github.com/Vanshbordia)** - Creator of vlrdevapi, the backbone of this API
- **VLR.gg Team** - For maintaining the best Valorant esports database
- **FastAPI** - For an incredible Python web framework

### Built With

![Python](https://img.shields.io/badge/Python-3776ab?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-e92063?style=flat-square&logo=pydantic&logoColor=white)
![HTTPX](https://img.shields.io/badge/HTTPX-4051b5?style=flat-square)

---

## 📜 License

MIT License - see [LICENSE](LICENSE)

---

## ⚠️ Disclaimer

This project is not affiliated with, endorsed by, or connected to Riot Games, VALORANT, or VLR.gg. All esports data is sourced from publicly available information through third-party libraries.

---

<div align="center">

**Made with ❤️ by [Zephyr4772](https://github.com/Zephyr4772)**

⭐ **Star this repo if you find it useful!**

</div>
