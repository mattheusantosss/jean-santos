import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


def _load_dotenv() -> None:
    env_file = BASE_DIR / ".env"
    if not env_file.exists():
        return

    for raw_line in env_file.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


_load_dotenv()


class Config:
    APP_NAME = os.getenv("APP_NAME", "Projeto FastAPI")
    APP_HOST = os.getenv("APP_HOST", "127.0.0.1")
    APP_PORT = int(os.getenv("APP_PORT", "8000"))
    APP_RELOAD = os.getenv("APP_RELOAD", "true").lower() == "true"

    SECRET_KEY = os.getenv("SECRET_KEY", "change-me")
    DATABASE_PATH = BASE_DIR / os.getenv("DATABASE_PATH", "instance/app.db")
