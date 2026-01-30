"""
Application Configuration
=========================
Loads settings from environment variables or .env file.
"""
from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # App settings
    APP_NAME: str = "VCT Pro API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # API settings
    API_V1_PREFIX: str = "/api/v1"
    
    # Database settings (SQL Server)
    # Connection string format: mssql+pyodbc://user:pass@server/database?driver=ODBC+Driver+17+for+SQL+Server
    DB_SERVER: str = "localhost"
    DB_NAME: str = "vctpro"
    DB_USER: Optional[str] = None  # None = Windows Authentication
    DB_PASSWORD: Optional[str] = None
    DB_DRIVER: str = "ODBC Driver 17 for SQL Server"
    
    # Cache settings (in-memory for now)
    CACHE_TTL_LIVE: int = 10       # Live matches: 10 seconds
    CACHE_TTL_UPCOMING: int = 60   # Upcoming: 1 minute
    CACHE_TTL_RESULTS: int = 300   # Results: 5 minutes
    CACHE_TTL_PLAYER: int = 3600   # Player data: 1 hour
    CACHE_TTL_TEAM: int = 3600     # Team data: 1 hour
    CACHE_TTL_NEWS: int = 900      # News: 15 minutes
    
    # External API settings
    VLRGGAPI_BASE_URL: str = "https://vlrggapi.vercel.app"
    
    @property
    def database_url(self) -> str:
        """Build SQL Server connection string."""
        if self.DB_USER and self.DB_PASSWORD:
            # SQL Server Authentication
            return (
                f"mssql+pyodbc://{self.DB_USER}:{self.DB_PASSWORD}@"
                f"{self.DB_SERVER}/{self.DB_NAME}?"
                f"driver={self.DB_DRIVER.replace(' ', '+')}"
            )
        else:
            # Windows Authentication (Trusted Connection)
            return (
                f"mssql+pyodbc://@{self.DB_SERVER}/{self.DB_NAME}?"
                f"driver={self.DB_DRIVER.replace(' ', '+')}&"
                f"Trusted_Connection=yes"
            )
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()


# Export singleton
settings = get_settings()
