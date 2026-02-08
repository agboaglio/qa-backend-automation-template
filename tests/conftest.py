import pytest
from src.core.settings import load_settings, Settings
from src.core.http import HttpClient
from src.clients.example_api import ExampleApi
from src.db.spanner_client import SpannerClient, SpannerConfig


@pytest.fixture(scope="session")
def settings() -> Settings:
    return load_settings()


@pytest.fixture(scope="session")
def api(settings) -> ExampleApi:
    client = HttpClient(base_url=settings.api_base_url, timeout=settings.api_timeout_seconds)
    return ExampleApi(client)


@pytest.fixture(scope="session")
def spanner(settings):
    if not (settings.spanner_project_id and settings.spanner_instance_id and settings.spanner_database_id):
        pytest.skip("Spanner not configured (set SPANNER_* in .env)")
    cfg = SpannerConfig(
        project_id=settings.spanner_project_id,
        instance_id=settings.spanner_instance_id,
        database_id=settings.spanner_database_id,
    )
    return SpannerClient(cfg)
