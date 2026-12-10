"""Credentials for ScatterSpark (Supabase) are read from the environment or a local .env file (not in git)."""
import os
from pathlib import Path


def _load_dotenv():
    env_path = Path(__file__).resolve().parent / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def scatterspark_credentials():
    _load_dotenv()
    email = os.environ.get("SCATTERSPARK_EMAIL")
    password = os.environ.get("SCATTERSPARK_PASSWORD")
    if not email or not password:
        raise RuntimeError("Set SCATTERSPARK_EMAIL and SCATTERSPARK_PASSWORD in .env (see .env.example)")
    return email, password
