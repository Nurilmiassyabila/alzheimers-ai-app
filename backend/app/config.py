import os

# CORS: read from env var, fallback to permissive local-dev defaults
_raw = os.getenv(
    "CORS_ORIGINS",
    "http://127.0.0.1:5500,http://localhost:5500,http://127.0.0.1:8000,null"
)
CORS_ORIGINS: list[str] = [o.strip() for o in _raw.split(",") if o.strip()]

APP_ENV: str = os.getenv("APP_ENV", "development")
