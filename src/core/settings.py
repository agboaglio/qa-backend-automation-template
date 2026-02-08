from pydantic import BaseModel
import os
from dotenv import load_dotenv


class Settings(BaseModel):
    env: str = "local"
    api_base_url: str = "https://httpbin.org"
    api_timeout_seconds: int = 10

    spanner_project_id: str | None = None
    spanner_instance_id: str | None = None
    spanner_database_id: str | None = None


def load_settings() -> Settings:
    load_dotenv()  # carga .env si existe
    return Settings(
        env=os.getenv("ENV", "local"),
        api_base_url=os.getenv("API_BASE_URL", "https://httpbin.org"),
        api_timeout_seconds=int(os.getenv("API_TIMEOUT_SECONDS", "10")),
        spanner_project_id=os.getenv("SPANNER_PROJECT_ID") or None,
        spanner_instance_id=os.getenv("SPANNER_INSTANCE_ID") or None,
        spanner_database_id=os.getenv("SPANNER_DATABASE_ID") or None,
    )
