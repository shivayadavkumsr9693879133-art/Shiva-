"""Small, dependency-free application configuration."""

from dataclasses import dataclass
import os
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    database_path: Path
    app_env: str = "development"

    @classmethod
    def from_env(cls) -> "Settings":
        raw_path = os.getenv(
            "SHIVA_DATABASE_PATH",
            str(Path.home() / ".shiva-ai" / "shiva.sqlite3"),
        )
        return cls(
            database_path=Path(raw_path).expanduser(),
            app_env=os.getenv("SHIVA_APP_ENV", "development"),
        )
