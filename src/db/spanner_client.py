from dataclasses import dataclass
from google.cloud import spanner


@dataclass(frozen=True)
class SpannerConfig:
    project_id: str
    instance_id: str
    database_id: str


class SpannerClient:
    def __init__(self, cfg: SpannerConfig):
        self._client = spanner.Client(project=cfg.project_id)
        self._instance = self._client.instance(cfg.instance_id)
        self._database = self._instance.database(cfg.database_id)

    def fetch_one(self, sql: str, params: dict | None = None, param_types: dict | None = None):
        params = params or {}
        with self._database.snapshot() as snapshot:
            rows = snapshot.execute_sql(sql, params=params, param_types=param_types)
            for row in rows:
                return row
        return None
